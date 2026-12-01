// claypot3d.js - clay pot vs steel bottle, a cutaway thermal simulation (SIM 01). three r186, Studio from anatomy3d.js.
//
//   import { ClayWorld } from './lib/claypot3d.js';
//   const w = new ClayWorld(canvas);
//   w.setCut(c)              // clipping plane z < c is kept (c = 40: whole, c = 0: front half removed)
//   w.pair / w.trio          // groups; w.pot.water.set(core, wall, strat), w.steel.water.set(...), w.trio.pots[i].water.set(...)
//   w.setRange(lo, hi)       // colour scale of the thermal sections (°C)
//   w.update(t, { wet, vapor, macro })  then  w.studio.render()
//
// Look: terracotta with speckle bump and darkening as it sweats, brushed steel, water beads, rising vapour,
// a thermal section through the water (cold wall -> warm core, cold water settling at the bottom).
import * as THREE from 'three';
import { Studio } from './anatomy3d.js';
export { THREE };

const RAMP = [[0, '#1D3CFF'], [.2, '#19A8FF'], [.42, '#3FE0B0'], [.6, '#FFE14D'], [.78, '#FF8A2E'], [1, '#E3202B']];
const rampGLSL = `vec3 ramp(float u){ u=clamp(u,0.,1.);
  ${RAMP.slice(1).map(([p, c], i) => { const a = RAMP[i], ca = new THREE.Color(a[1]), cb = new THREE.Color(c);
    return `if(u<=${p.toFixed(3)}) return mix(vec3(${ca.r.toFixed(3)},${ca.g.toFixed(3)},${ca.b.toFixed(3)}),vec3(${cb.r.toFixed(3)},${cb.g.toFixed(3)},${cb.b.toFixed(3)}),(u-${a[0].toFixed(3)})/${(p - a[0]).toFixed(3)});`; }).join('\n  ')}
  return vec3(1.); }`;
export const RAMP_STOPS = RAMP;

function canvasTex(w, h, draw, srgb = false) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 4; return t; }
let seed = 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };

// profiles (r, y): smooth outer curve, inner curve offset along the normal
function profile(ctrl, thick, n = 90) {
  const curve = new THREE.SplineCurve(ctrl.map(([r, y]) => new THREE.Vector2(r, y))), out = curve.getSpacedPoints(n), inn = [];
  for (let i = 0; i < out.length; i++) { const a = out[Math.max(0, i - 1)], b = out[Math.min(out.length - 1, i + 1)], tx = b.x - a.x, ty = b.y - a.y, l = Math.hypot(tx, ty) || 1;
    inn.push(new THREE.Vector2(out[i].x - ty / l * thick, out[i].y + tx / l * thick)); }
  return { out, inn };
}
function radiusAt(pts, y) { for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i]; if ((y - a.y) * (y - b.y) <= 0 && a.y !== b.y) return a.x + (b.x - a.x) * (y - a.y) / (b.y - a.y); } return pts[0].x; }

export class ClayWorld {
  constructor(canvas) {
    const st = this.studio = new Studio(canvas, { bg: ['#FFFFFF', '#D8CFC2'], floorY: 0, fov: 30, exposure: .8, floor: '#E6DDD0', env: .75, ao: false, dof: false, bloom: .05, key: 2400 });
    st.renderer.localClippingEnabled = true; this.scene = st.scene;
    this.clip = new THREE.Plane(new THREE.Vector3(0, 0, -1), 40); const CL = [this.clip];
    this.uRange = { value: new THREE.Vector2(26, 34) }; this.uTime = { value: 0 };
    // materials
    const speck = canvasTex(512, 512, (x, w, h) => { x.fillStyle = '#808080'; x.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const v = 90 + rnd() * 90 | 0; x.fillStyle = `rgb(${v},${v},${v})`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 2.5, 1 + rnd() * 2.5); } for (let i = 0; i < 40; i++) { x.strokeStyle = 'rgba(60,60,60,.35)'; x.lineWidth = 1.5; const yy = rnd() * h; x.beginPath(); x.moveTo(0, yy); x.lineTo(w, yy + (rnd() - .5) * 6); x.stroke(); } });
    speck.repeat.set(6, 3);
    this.clayMat = new THREE.MeshStandardMaterial({ color: '#A24B28', roughness: .93, metalness: 0, bumpMap: speck, bumpScale: 1.4, clippingPlanes: CL, side: THREE.DoubleSide });
    const brushed = canvasTex(256, 512, (x, w, h) => { x.fillStyle = '#808080'; x.fillRect(0, 0, w, h); for (let i = 0; i < 1400; i++) { const v = 100 + rnd() * 60 | 0; x.fillStyle = `rgb(${v},${v},${v})`; x.fillRect(rnd() * w, 0, 1, h); } });
    brushed.repeat.set(8, 1);
    this.steelMat = new THREE.MeshStandardMaterial({ color: '#E1E5EA', metalness: 1, roughness: .2, roughnessMap: brushed, bumpMap: brushed, bumpScale: .3, clippingPlanes: CL, side: THREE.DoubleSide, envMapIntensity: 1.2 });
    const capMat = new THREE.MeshStandardMaterial({ color: '#2B2F36', metalness: .4, roughness: .45, clippingPlanes: CL, side: THREE.DoubleSide });
    // the clay's cut face: terracotta with pores
    this.poreTex = canvasTex(256, 256, (x, w, h) => { x.fillStyle = '#B4603A'; x.fillRect(0, 0, w, h); for (let i = 0; i < 700; i++) { const v = rnd(); x.fillStyle = v < .5 ? 'rgba(120,52,26,.55)' : 'rgba(225,150,105,.5)'; x.beginPath(); x.ellipse(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 2, rnd() * 3, 0, 7); x.fill(); }
      for (let i = 0; i < 70; i++) { x.fillStyle = 'rgba(70,28,12,.8)'; x.beginPath(); x.ellipse(rnd() * w, rnd() * h, 2 + rnd() * 3, 1.5 + rnd() * 2, rnd() * 3, 0, 7); x.fill(); } }, true);
    this.poreTex.repeat.set(.35, .35);
    this.clayCutMat = new THREE.MeshStandardMaterial({ map: this.poreTex, roughness: .95, side: THREE.DoubleSide });
    this.steelCutMat = new THREE.MeshStandardMaterial({ color: '#C9CED6', metalness: .8, roughness: .3, side: THREE.DoubleSide });
    this.dropMat = new THREE.MeshPhysicalMaterial({ color: '#DDF1FA', roughness: .04, metalness: 0, clearcoat: 1, transparent: true, opacity: .85, clippingPlanes: CL, envMapIntensity: 2 });

    // pot + bottle profiles
    this.potP = profile([[8.2, 0], [11.5, 3.2], [14.6, 10], [15.1, 15], [13.6, 21.5], [9.6, 27.2], [6.1, 30.6], [5.7, 32.6], [7.1, 34.6], [7.3, 35.4]], 1.6);
    this.steelP = profile([[6.3, 0], [6.8, .9], [6.85, 6], [6.85, 24.5], [6.5, 27.5], [4.6, 30.8], [3.75, 32.1], [3.75, 33.6]], .45, 70);
    this.pair = new THREE.Group(); this.scene.add(this.pair);
    this.pot = this.makePot(this.pair, -15, 1, true); this.steel = this.makeSteel(this.pair, 14.5, capMat);
    this.trio = new THREE.Group(); this.trio.visible = false; this.scene.add(this.trio); this.trio.pots = [-25, 0, 25].map(x => this.makePot(this.trio, x, .62, false));
    // droplets on the pot (sweat)
    const NDROP = 170; this.drops = new THREE.InstancedMesh(new THREE.SphereGeometry(.3, 12, 8), this.dropMat, NDROP); this.drops.castShadow = false; this.pair.add(this.drops); this.dropData = [];
    for (let i = 0; i < NDROP; i++) { const y = 4 + rnd() * 21, a = rnd() * Math.PI * 2, r = radiusAt(this.potP.out, y) + .12; this.dropData.push({ p: new THREE.Vector3(-15 + Math.cos(a) * r, y, Math.sin(a) * r), s: .5 + rnd() * .9, at: rnd() }); }
    // vapour
    this.vapor = this.makeParticles(300, '#FFFFFF', 1); this.vapData = [];
    for (let i = 0; i < 300; i++) { const y = 5 + rnd() * 22, a = Math.PI * (1 + rnd()) + (rnd() < .3 ? Math.PI * rnd() : 0); this.vapData.push({ y, a, r: radiusAt(this.potP.out, y), ph: rnd(), sp: .25 + rnd() * .35, sz: 2 + rnd() * 2.5 }); }
    this.pair.add(this.vapor.pts);
    // macro: water moving through the pores of the cut wall, then leaving as vapour (right side of the belly)
    this.mole = this.makeParticles(70, '#2E8BFF', 0); this.moleData = [];
    for (let i = 0; i < 70; i++) this.moleData.push({ y: 11 + rnd() * 8, ph: rnd(), sp: .35 + rnd() * .3, j: rnd() });
    this.pair.add(this.mole.pts);
    // scan plane (the slicing light)
    this.scan = new THREE.Mesh(new THREE.PlaneGeometry(90, 52), new THREE.MeshBasicMaterial({ color: '#7FD3FF', transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
    this.scan.position.set(0, 20, 40); this.scene.add(this.scan);
  }
  makeParticles(n, color, soft) {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('aA', new THREE.BufferAttribute(new Float32Array(n), 1)); g.setAttribute('aS', new THREE.BufferAttribute(new Float32Array(n), 1));
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uC: { value: new THREE.Color(color) }, uK: { value: 1920 / (2 * Math.tan(15 * Math.PI / 180)) }, uSoft: { value: soft } },
      vertexShader: `attribute float aA; attribute float aS; varying float vA; uniform float uK; void main(){ vA=aA; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=aS*uK/-mv.z; gl_Position=projectionMatrix*mv; }`,
      fragmentShader: `varying float vA; uniform vec3 uC; uniform float uSoft; void main(){ float d=length(gl_PointCoord-.5)*2.; float a=uSoft>.5? (1.-smoothstep(0.,1.,d))*.55 : 1.-smoothstep(.75,1.,d); if(a<=0.) discard; gl_FragColor=vec4(uC, a*vA); }` });
    const pts = new THREE.Points(g, m); pts.frustumCulled = false; return { g, pts, n };
  }
  // a thermal section through the water: grid between the inner walls, attributes w (-1..1 across) and h (0..1 up)
  waterSection(group, x, scale, inner, y0, y1) {
    const R = 52, C = 36, pos = [], aw = [], ah = [], idx = [];
    for (let i = 0; i <= R; i++) { const y = y0 + (y1 - y0) * i / R, rr = radiusAt(inner, y) - .03; for (let j = 0; j <= C; j++) { const w = -1 + 2 * j / C; pos.push(w * rr, y, 0); aw.push(w); ah.push(i / R); } }
    for (let i = 0; i < R; i++) for (let j = 0; j < C; j++) { const a = i * (C + 1) + j, b = a + 1, c = a + C + 1, d = c + 1; idx.push(a, c, b, b, c, d); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('aW', new THREE.Float32BufferAttribute(aw, 1)); g.setAttribute('aH', new THREE.Float32BufferAttribute(ah, 1)); g.setIndex(idx);
    const U = { uCore: { value: 33 }, uWall: { value: 33 }, uStrat: { value: 0 }, uRange: this.uRange, uTime: this.uTime, uOn: { value: 0 } };
    const m = new THREE.ShaderMaterial({ uniforms: U, transparent: true, side: THREE.DoubleSide,
      vertexShader: `attribute float aW; attribute float aH; varying float vW; varying float vH; void main(){ vW=aW; vH=aH; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
      fragmentShader: `${rampGLSL} varying float vW; varying float vH; uniform float uCore,uWall,uStrat,uTime,uOn; uniform vec2 uRange;
        void main(){ float edge=pow(abs(vW),3.5); float T=mix(uCore,uWall,edge)+uStrat*(vH-.55);
          T+= (uCore-uWall)*.06*sin(vH*11.+vW*4.+uTime*1.7)*(1.-edge);
          vec3 c=ramp((T-uRange.x)/(uRange.y-uRange.x)); float top=smoothstep(1.,.985,vH); c=mix(c,vec3(1.),(1.-top)*.6);
          gl_FragColor=vec4(c*(.92+.08*vH), uOn); }` });
    const mesh = new THREE.Mesh(g, m); mesh.position.set(x, 0, -.03); mesh.scale.setScalar(scale); mesh.renderOrder = 2; group.add(mesh);
    return { mesh, U, set: (core, wall, strat = 0) => { U.uCore.value = core; U.uWall.value = wall; U.uStrat.value = strat; }, on: v => { U.uOn.value = v; mesh.visible = v > .001; } };
  }
  cutFace(group, x, scale, P, mat, yTop) {
    // the wall's cross-section (both sides) as a flat face at z = 0
    const out = P.out, inn = P.inn, mk = s => { const sh = new THREE.Shape(); sh.moveTo(s * out[0].x, out[0].y); out.forEach(p => sh.lineTo(s * p.x, p.y)); for (let i = inn.length - 1; i >= 0; i--) { if (inn[i].y < P.floorIn) continue; sh.lineTo(s * Math.max(0, inn[i].x), inn[i].y); } sh.lineTo(0, P.floorIn); sh.lineTo(0, 0); sh.lineTo(s * out[0].x, out[0].y); return sh; };
    const meshes = [1, -1].map(s => { const m = new THREE.Mesh(new THREE.ShapeGeometry(mk(s), 1), mat); m.position.set(x, 0, -.02); m.scale.setScalar(scale); group.add(m); return m; });
    return v => meshes.forEach(m => m.visible = v);
  }
  lathe(P) { // closed loop: base -> outer -> lip -> inner -> floor
    const pts = [new THREE.Vector2(0, 0)]; P.out.forEach(p => pts.push(p.clone())); const innTop = P.inn[P.inn.length - 1];
    for (let i = P.inn.length - 1; i >= 0; i--) { if (P.inn[i].y < P.floorIn) break; pts.push(new THREE.Vector2(Math.max(.01, P.inn[i].x), P.inn[i].y)); }
    pts.push(new THREE.Vector2(.01, P.floorIn)); return new THREE.LatheGeometry(pts, 160);
  }
  makePot(group, x, scale, main) {
    const P = this.potP; P.floorIn = 1.6;
    const mesh = new THREE.Mesh(this.lathe(P), this.clayMat); mesh.position.x = x; mesh.scale.setScalar(scale); mesh.castShadow = true; mesh.receiveShadow = true; group.add(mesh);
    const face = this.cutFace(group, x, scale, P, this.clayCutMat), water = this.waterSection(group, x, scale, P.inn, 1.65, 24);
    return { mesh, face, water, x, scale, top: new THREE.Vector3(x, 36.5 * scale, 0) };
  }
  makeSteel(group, x, capMat) {
    const P = this.steelP; P.floorIn = .5;
    const mesh = new THREE.Mesh(this.lathe(P), this.steelMat); mesh.position.x = x; mesh.castShadow = true; group.add(mesh);
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(4.05, 4.05, 5.2, 64), capMat); cap.position.set(x, 36.1, 0); cap.castShadow = true; group.add(cap);
    for (let k = 0; k < 6; k++) { const r = new THREE.Mesh(new THREE.TorusGeometry(4.08, .12, 8, 64), capMat); r.rotation.x = Math.PI / 2; r.position.set(x, 34.2 + k * .7, 0); group.add(r); }
    const face = this.cutFace(group, x, 1, P, this.steelCutMat), water = this.waterSection(group, x, 1, P.inn, .55, 24);
    return { mesh, face, water, x, scale: 1, top: new THREE.Vector3(x, 39.5, 0) };
  }
  setRange(lo, hi) { this.uRange.value.set(lo, hi); }
  setCut(c) { this.clip.constant = c; const open = c < .6;
    [this.pot, this.steel, ...this.trio.pots].forEach(v => { v.face(open); v.water.on(open ? 1 : 0); });
    this.scan.position.z = c; this.scan.material.opacity = c > .3 && c < 25 ? .1 * Math.sin(Math.PI * Math.min(1, c / 25)) + .03 : 0; }
  update(t, o = {}) {
    this.uTime.value = t; const wet = o.wet ?? 0, vap = o.vapor ?? 0, mac = o.macro ?? 0;
    // clay darkens and turns satin as it sweats
    this.clayMat.color.set('#A24B28').lerp(new THREE.Color('#7A341C'), wet * .8); this.clayMat.roughness = .93 - .28 * wet;
    const M = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3();
    this.dropData.forEach((d, i) => { const k = Math.max(0, Math.min(1, (wet - d.at * .7) / .3)) * d.s; s.set(k, k * 1.25, k); M.compose(d.p, q, s); this.drops.setMatrixAt(i, M); });
    this.drops.instanceMatrix.needsUpdate = true; this.drops.visible = wet > .01 && this.pair.visible;
    const P = this.vapor.g.attributes.position.array, A = this.vapor.g.attributes.aA.array, S = this.vapor.g.attributes.aS.array;
    this.vapData.forEach((d, i) => { const u = (t * d.sp + d.ph) % 1, rr = d.r + .6 + u * 5.5, a = d.a + Math.sin(t * .7 + d.ph * 9) * .08;
      P[i * 3] = -15 + Math.cos(a) * rr; P[i * 3 + 1] = d.y + u * 11 + Math.sin(u * 6 + d.ph * 5) * .6; P[i * 3 + 2] = Math.sin(a) * rr; A[i] = vap * Math.sin(Math.PI * u) * .55; S[i] = d.sz * (1 + u * 1.6); });
    this.vapor.g.attributes.position.needsUpdate = this.vapor.g.attributes.aA.needsUpdate = this.vapor.g.attributes.aS.needsUpdate = true;
    const Pm = this.mole.g.attributes.position.array, Am = this.mole.g.attributes.aA.array, Sm = this.mole.g.attributes.aS.array;
    this.moleData.forEach((d, i) => { const u = (t * d.sp + d.ph) % 1, ri = radiusAt(this.potP.inn, d.y), ro = radiusAt(this.potP.out, d.y), r = u < .7 ? ri + (ro - ri) * u / .7 : ro + (u - .7) / .3 * 2.4;
      const wig = Math.sin(u * 30 + d.j * 20) * .18 * (u < .7 ? 1 : 0); Pm[i * 3] = -15 + r; Pm[i * 3 + 1] = d.y + wig + (u > .7 ? (u - .7) * 4 : 0); Pm[i * 3 + 2] = .05;
      Am[i] = mac * (u < .7 ? 1 : 1 - (u - .7) / .3); Sm[i] = u < .7 ? .32 : .32 + (u - .7) * 1.2; });
    this.mole.pts.material.uniforms.uC.value.set('#2E8BFF');
    this.mole.g.attributes.position.needsUpdate = this.mole.g.attributes.aA.needsUpdate = this.mole.g.attributes.aS.needsUpdate = true; this.mole.pts.visible = mac > .01;
  }
}
