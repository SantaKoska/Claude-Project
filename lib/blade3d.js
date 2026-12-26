// blade3d.js - the real-3D world of TEN TON BLADE (ES module, three r186).
//   import { BladeWorld } from './lib/blade3d.js';  const W = await BladeWorld.create(canvas);  W.render(shotFn)
// Characters are the CC0 Quaternius mannequins (assets3d/quaternius) driven by their motion-capture clips, dressed in code:
// hood, cloak, a red scarf that streams in the wind, and the black ten-ton greatsword. Every frame is a pure function of time.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import { SimplexNoise } from 'three/addons/math/SimplexNoise.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { FXAAShader } from 'three/addons/shaders/FXAAShader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const W = 1080, H = 1920, TAU = Math.PI * 2;
export const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
export const eo = u => 1 - Math.pow(1 - cl(u), 3);
export const lerp = (a, b, u) => a + (b - a) * u;
const rng = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const noise = new SimplexNoise({ random: rng(7) });
export const n2 = (x, y) => noise.noise(x, y);

function ctex(w, h, draw, srgb = true, rep = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); t.anisotropy = 4; return t;
}
// wool / cloth texture: fine noise + weave
const clothTex = (base, seed) => ctex(256, 256, (g, w, h) => { const r = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(${r() < .5 ? '0,0,0' : '255,255,255'},${.03 + r() * .05})`; g.fillRect(r() * w, r() * h, 1 + r() * 2, 1); }
  g.globalAlpha = .06; for (let y = 0; y < h; y += 3) { g.fillStyle = y % 6 ? '#000' : '#fff'; g.fillRect(0, y, w, 1); } }, true, 3);
const soft = ctex(64, 64, (g) => { const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.5, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); });

// ------------------------------------------------------------------ the blade (2.25 m black steel greatsword, M.Y. near the guard)
export function makeBlade(o = {}) {
  const G = new THREE.Group(), L = 1.62, Wd = .2;
  const steelMap = ctex(128, 1024, (g, w, h) => { g.fillStyle = '#30343c'; g.fillRect(0, 0, w, h); const r = rng(11);
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(255,255,255,${.02 + r() * .05})`; g.fillRect(r() * w, r() * h, 1, 6 + r() * 40); }
    g.fillStyle = 'rgba(140,150,170,.25)'; g.fillRect(w * .46, h * .2, w * .08, h * .8);   // fuller
    // engraved M.Y. near the guard
    g.save(); g.translate(w / 2, h * .13); g.rotate(-Math.PI / 2); g.font = '700 44px Georgia'; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = 'rgba(0,0,0,.85)'; g.fillText('Y . M', 0, 0); g.fillStyle = 'rgba(210,190,140,.55)'; g.fillText('Y . M', 1.5, 1.5); g.restore();
    if (o.blood) { for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(${70 + r() * 30},4,6,${.55 + r() * .4})`; const x = r() * w, y = h * (.01 + r() * .2); g.beginPath(); g.ellipse(x, y, 1 + r() * 3, 2 + r() * 12, 0, 0, 7); g.fill(); } }
  }, true, 1);
  steelMap.wrapS = steelMap.wrapT = THREE.ClampToEdgeWrapping; steelMap.repeat.set(1, 1);
  const shape = new THREE.Shape(); shape.moveTo(-Wd / 2, 0); shape.lineTo(Wd / 2, 0); shape.lineTo(Wd / 2 * .92, L * .82); shape.lineTo(0, L); shape.lineTo(-Wd / 2 * .92, L * .82); shape.closePath();
  const geo = new THREE.ExtrudeGeometry(shape, { depth: .035, bevelEnabled: true, bevelThickness: .012, bevelSize: .03, bevelSegments: 2, steps: 1 }); geo.translate(0, 0, -.0175);
  // planar uv along the blade
  const pos = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + Wd / 2 + .03) / (Wd + .06), 1 - pos.getY(i) / L);
  const steel = new THREE.MeshPhysicalMaterial({ color: '#c9ced8', map: steelMap, metalness: 1, roughness: .32, clearcoat: .6, clearcoatRoughness: .25, envMapIntensity: 1.3 });
  const blade = new THREE.Mesh(geo, steel); blade.castShadow = true; G.add(blade);
  const brass = new THREE.MeshStandardMaterial({ color: '#7a5a2c', metalness: .9, roughness: .38 });
  const guard = new THREE.Mesh(new THREE.BoxGeometry(.56, .06, .09), brass); guard.position.y = -.02; guard.castShadow = true; G.add(guard);
  [-1, 1].forEach(s => { const k = new THREE.Mesh(new THREE.SphereGeometry(.045, 16, 12), brass); k.position.set(s * .29, -.02, 0); G.add(k); });
  const gripMap = ctex(64, 256, (g, w, h) => { g.fillStyle = '#2a1a10'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 14) { g.fillStyle = 'rgba(0,0,0,.6)'; g.fillRect(0, y, w, 3); g.fillStyle = 'rgba(255,220,180,.08)'; g.fillRect(0, y + 4, w, 4); }
    if (o.blood) { const r = rng(5); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(90,0,4,${.5 + r() * .5})`; g.beginPath(); g.ellipse(r() * w, r() * h, 4 + r() * 9, 6 + r() * 20, 0, 0, 7); g.fill(); } } }, true, 1);
  const grip = new THREE.Mesh(new THREE.CylinderGeometry(.03, .034, .5, 16), new THREE.MeshStandardMaterial({ map: gripMap, roughness: .8 })); grip.position.y = -.3; grip.castShadow = true; G.add(grip);
  const pommel = new THREE.Mesh(new THREE.SphereGeometry(.06, 20, 14), brass); pommel.position.y = -.57; G.add(pommel);
  G.userData = { steel, steelMap };
  return G;   // origin at the guard; blade points +y, length 1.62 + .62 grip
}

// ------------------------------------------------------------------ cloth pieces
function makeScarf() {   // a ribbon from the neck, streaming in the wind (vertices animated in update)
  const seg = 18, geo = new THREE.PlaneGeometry(.16, 1.1, 1, seg); geo.translate(0, -.55, 0);
  const red = clothTex('#9a1218', 3);
  const mat = new THREE.MeshStandardMaterial({ color: '#ffffff', map: red, roughness: .85, side: THREE.DoubleSide, emissive: '#3a0306', emissiveIntensity: .25 });
  const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.userData.base = geo.attributes.position.array.slice(); return m;
}
export function animateScarf(m, t, wind = 1, k = 0) {
  const p = m.geometry.attributes.position, b = m.userData.base;
  for (let i = 0; i < p.count; i++) { const y = b[i * 3 + 1], u = -y / 1.1;   // 0 at the knot, 1 at the tip
    const flap = Math.sin(t * 9 * wind - u * 7 + k) * .09 * u * wind + n2(t * 1.7 + k, u * 2) * .06 * u;
    p.setXYZ(i, b[i * 3] + flap * .3, y * (1 - .35 * wind * u), -u * u * .75 * wind + flap); }
  p.needsUpdate = true; m.geometry.computeVertexNormals();
}

// ------------------------------------------------------------------ actors (motion capture on CC0 mannequins)
const BONES = { // UAL2 / Mannequin_F (UE names)  vs  UAL1 (rigify DEF- names)
  ue: { head: 'Head', neck: 'neck_01', chest: 'spine_03', spine: 'spine_02', handR: 'hand_r', handL: 'hand_l', hips: 'pelvis' },
  rig: { head: 'DEF-head', neck: 'DEF-neck', chest: 'DEF-spine.003', spine: 'DEF-spine.002', handR: 'DEF-hand.R', handL: 'DEF-hand.L', hips: 'DEF-hips' } };

// clothing by zones of the bind pose (T-pose, y 0..1.83 m, arms out to |x| .97): boots, trousers, belt, tunic, gloves, skin
function dressed(o) {
  const P = Object.assign({ tunic: o.cloth || '#5a4a3a', trousers: '#2e2a26', boots: '#1e1712', belt: '#3a2616', gloves: '#3a2a1e', skin: o.skin || '#9a7258' }, o.palette || {});
  const m = new THREE.MeshStandardMaterial({ map: clothTex('#b8b8b8', o.seed || 1), roughness: .9, color: '#ffffff' });
  const col = k => new THREE.Color(P[k]);
  m.onBeforeCompile = sh => {
    ['tunic', 'trousers', 'boots', 'belt', 'gloves', 'skin'].forEach(k => sh.uniforms['c_' + k] = { value: col(k) });
    sh.vertexShader = 'varying vec3 vB;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vB = position;');
    sh.fragmentShader = 'varying vec3 vB; uniform vec3 c_tunic, c_trousers, c_boots, c_belt, c_gloves, c_skin;\n' + sh.fragmentShader.replace('vec4 diffuseColor = vec4( diffuse, opacity );',
      `vec3 zc = c_tunic; float ax = abs(vB.x);
       if (vB.y < 1.0 && ax < .32) zc = c_trousers;
       if (vB.y > .93 && vB.y < 1.0 && ax < .3) zc = c_belt;
       if (vB.y < .16) zc = c_boots;
       if (ax > .7) zc = c_gloves;
       if (vB.y > 1.56 && ax < .16) zc = c_skin;
       if (ax > .38 && ax < .7 && vB.y > 1.3) zc = mix(c_tunic, c_tunic * .8, step(.62, ax));
       vec4 diffuseColor = vec4( zc, opacity );`);
  };
  m.customProgramCacheKey = () => 'dressed' + JSON.stringify(P);
  return m;
}
export class Actor {
  constructor(src, clips, o = {}) {
    this.root = SkeletonUtils.clone(src); this.clips = clips; this.o = o; this.kind = o.kind || 'ue';
    this.mixer = new THREE.AnimationMixer(this.root); this.bones = {};
    this.root.traverse(n => { if (n.isBone) this.bones[n.name] = n; if (n.isMesh) { n.castShadow = true; n.receiveShadow = true; n.frustumCulled = false; } });
    const body = dressed(o);
    this.root.traverse(n => { if (n.isMesh) n.material = body; });
    const s = o.scale || 1; this.root.scale.setScalar(s);
    const B = BONES[this.kind];
    this.att = {};
    if (o.hood) { // a cloth hood on the head
      const hm = new THREE.MeshStandardMaterial({ map: clothTex(o.hoodColor || '#3b342d', 9), roughness: .95, side: THREE.DoubleSide });
      const hood = new THREE.Mesh(new THREE.SphereGeometry(.15, 24, 16, 0, TAU, 0, Math.PI * .62), hm); hood.scale.set(1.05, 1.15, 1.18); hood.position.set(0, .07, -.02); hood.rotation.x = -.35; hood.castShadow = true;
      this.attach(B.head, hood, 'hood');
    }
    if (o.cloak) { const cm = new THREE.MeshStandardMaterial({ map: clothTex(o.cloakColor || '#2f2a25', 13), roughness: .95, side: THREE.DoubleSide });
      const g = new THREE.CylinderGeometry(.2, .42, 1.05, 24, 10, true, Math.PI * .15, Math.PI * 1.7); g.translate(0, -.5, -.02);
      const cloak = new THREE.Mesh(g, cm); cloak.castShadow = true; cloak.userData.base = g.attributes.position.array.slice(); this.attach(B.chest, cloak, 'cloak'); cloak.position.set(0, .12, 0); }
    if (o.scarf) { const sc = makeScarf(); sc.position.set(.04, .02, -.09); this.attach(B.neck, sc, 'scarf');
      const ring = new THREE.Mesh(new THREE.TorusGeometry(.085, .035, 10, 24), sc.material); ring.rotation.x = Math.PI / 2; ring.position.y = .03; this.attach(B.neck, ring, 'scarfRing'); }
    if (o.bladeOnBack) { const bl = makeBlade(); bl.rotation.set(0, 0, Math.PI * .82); bl.position.set(.05, .05, -.2); bl.scale.setScalar(1 / s * (o.bladeScale || 1)); this.attach(B.chest, bl, 'blade'); }
    if (o.bladeInHand) { const bl = makeBlade(); bl.rotation.set(Math.PI / 2, 0, 0); bl.position.set(0, .08, .02); bl.scale.setScalar(1 / s * .8); this.attach(B.handR, bl, 'blade'); }
  }
  attach(bone, obj, key) { const b = this.bones[bone] || this.bones[bone.replace(/[\[\].:\/]/g, '')]; if (!b) { console.warn('no bone', bone); return; } b.add(obj); this.att[key] = obj; }
  pose(name, t, name2, t2, w2 = 0) {   // deterministic pose: clip at time t (looped), optional blend with a second clip
    this.mixer.stopAllAction();
    const c1 = this.clips[name]; if (!c1) throw new Error('no clip ' + name);
    const a1 = this.mixer.clipAction(c1); a1.reset(); a1.play(); a1.setEffectiveWeight(1 - w2); a1.time = ((t % c1.duration) + c1.duration) % c1.duration;
    if (name2 && w2 > 0) { const c2 = this.clips[name2]; const a2 = this.mixer.clipAction(c2); a2.reset(); a2.play(); a2.setEffectiveWeight(w2); a2.time = ((t2 % c2.duration) + c2.duration) % c2.duration; }
    this.mixer.update(0);
  }
  cloth(t, wind = 1) {
    if (this.att.scarf) animateScarf(this.att.scarf, t, wind, this.o.seed || 0);
    const c = this.att.cloak; if (c) { const p = c.geometry.attributes.position, b = c.userData.base;
      for (let i = 0; i < p.count; i++) { const y = b[i * 3 + 1], u = cl(-y / 1.05); const f = n2(t * 1.3 + b[i * 3] * 3, u * 2 + (this.o.seed || 0)) * .07 * u * wind + Math.sin(t * 5 + u * 5 + b[i * 3] * 6) * .03 * u * wind;
        p.setXYZ(i, b[i * 3] + f * .4, y, b[i * 3 + 2] - u * u * .18 * wind + f); } p.needsUpdate = true; c.geometry.computeVertexNormals(); }
  }
  place(x, y, z, ry = 0) { this.root.position.set(x, y, z); this.root.rotation.y = ry; }
}

// ------------------------------------------------------------------ terrain, trees, props
function terrain(size, seg, hFn, colFn, rough = .95) {
  const g = new THREE.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2);
  const p = g.attributes.position, col = new Float32Array(p.count * 3), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), y = hFn(x, z); p.setY(i, y); colFn(x, y, z, c); col.set([c.r, c.g, c.b], i * 3); }
  g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.computeVertexNormals();
  const grain = ctex(256, 256, (gg, w, h) => { const r = rng(3); gg.fillStyle = '#808080'; gg.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const v = 100 + r() * 60 | 0; gg.fillStyle = `rgb(${v},${v},${v})`; gg.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); } }, false, 60);
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: rough, bumpMap: grain, bumpScale: 1.2 })); m.receiveShadow = true; return m;
}
function pines(n, area, hAt, seed, o = {}) {
  const r = rng(seed), G = new THREE.Group();
  const trunkG = new THREE.CylinderGeometry(.06, .12, 1, 6); trunkG.translate(0, .5, 0);
  const coneG = new THREE.ConeGeometry(1, 1.6, 9); coneG.translate(0, .8, 0);
  const trunk = new THREE.InstancedMesh(trunkG, new THREE.MeshStandardMaterial({ color: '#3a2a1e', roughness: .9 }), n);
  const tiers = 4, leaf = new THREE.InstancedMesh(coneG, new THREE.MeshStandardMaterial({ color: o.leaf || '#1f3a2a', roughness: .9 }), n * tiers);
  const snow = o.snow ? new THREE.InstancedMesh(coneG, new THREE.MeshStandardMaterial({ color: '#e8eef6', roughness: .8 }), n * tiers) : null;
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), S = new THREE.Vector3(), P = new THREE.Vector3(); let k = 0;
  for (let i = 0; i < n; i++) { let x, z; do { x = (r() - .5) * area[0] + (area[2] || 0); z = (r() - .5) * area[1] + (area[3] || 0); } while (o.avoid && o.avoid(x, z));
    const h = 3 + r() * 5, y = hAt(x, z); q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), r() * TAU);
    M.compose(P.set(x, y, z), q, S.set(1, h * .35, 1)); trunk.setMatrixAt(i, M);
    for (let j = 0; j < tiers; j++) { const u = j / tiers, rad = (1 - u * .75) * h * .22, yy = y + h * (.22 + u * .55);
      M.compose(P.set(x, yy, z), q, S.set(rad, h * .2, rad)); leaf.setMatrixAt(k, M);
      if (snow) { M.compose(P.set(x, yy + h * .06, z), q, S.set(rad * .8, h * .16, rad * .8)); snow.setMatrixAt(k, M); } k++; } }
  [trunk, leaf, snow].forEach(m => { if (m) { m.castShadow = true; m.receiveShadow = true; G.add(m); } }); return G;
}
function rocks(n, area, hAt, seed, color = '#6b6e72') {
  const r = rng(seed), G = new THREE.Group(), mat = new THREE.MeshStandardMaterial({ color, roughness: .9, flatShading: true });
  for (let i = 0; i < n; i++) { const g = new THREE.IcosahedronGeometry(1, 1), p = g.attributes.position; for (let j = 0; j < p.count; j++) p.setXYZ(j, p.getX(j) * (.8 + r() * .4), p.getY(j) * (.5 + r() * .3), p.getZ(j) * (.8 + r() * .4)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, mat), x = (r() - .5) * area[0] + (area[2] || 0), z = (r() - .5) * area[1] + (area[3] || 0), s = .3 + r() * r() * 2.2; m.scale.setScalar(s); m.position.set(x, hAt(x, z) + s * .1, z); m.rotation.y = r() * 6; m.castShadow = m.receiveShadow = true; G.add(m); }
  return G;
}
function house() {
  const G = new THREE.Group(), wood = new THREE.MeshStandardMaterial({ map: ctex(256, 256, (g, w, h) => { g.fillStyle = '#6e4a2e'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) { g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, y, w, 2); } const r = rng(4); for (let i = 0; i < 600; i++) { g.fillStyle = `rgba(0,0,0,${r() * .15})`; g.fillRect(r() * w, r() * h, 20 + r() * 40, 1); } }, true, 2), roughness: .85 });
  const body = new THREE.Mesh(new THREE.BoxGeometry(5, 2.8, 4), wood); body.position.y = 1.4; G.add(body);
  const rs = new THREE.Shape(); rs.moveTo(-2.9, 0); rs.lineTo(2.9, 0); rs.lineTo(0, 1.9); rs.closePath();
  const roof = new THREE.Mesh(new THREE.ExtrudeGeometry(rs, { depth: 4.6, bevelEnabled: false }), new THREE.MeshStandardMaterial({ color: '#4a3424', roughness: .9 })); roof.position.set(0, 2.8, -2.3); G.add(roof);
  const win = new THREE.MeshStandardMaterial({ color: '#ffcf8a', emissive: '#ffae55', emissiveIntensity: 1.6 });
  [[-1.4, 1.5], [1.4, 1.5]].forEach(([x, y]) => { const w = new THREE.Mesh(new THREE.PlaneGeometry(.8, .7), win); w.position.set(x, y, 2.01); G.add(w); });
  const door = new THREE.Mesh(new THREE.PlaneGeometry(.95, 1.9), new THREE.MeshStandardMaterial({ color: '#3a2618', roughness: .8 })); door.position.set(0, .95, 2.01); G.add(door);
  const chim = new THREE.Mesh(new THREE.BoxGeometry(.5, 1.6, .5), new THREE.MeshStandardMaterial({ color: '#5d5a56', roughness: .95 })); chim.position.set(1.6, 3.9, -.8); G.add(chim);
  G.traverse(m => { if (m.isMesh) { m.castShadow = m.receiveShadow = true; } }); return G;
}
function fence(n, x0, z0, dx, dz, hAt) { const G = new THREE.Group(), mat = new THREE.MeshStandardMaterial({ color: '#5b4330', roughness: .9 });
  for (let i = 0; i < n; i++) { const x = x0 + dx * i, z = z0 + dz * i, p = new THREE.Mesh(new THREE.BoxGeometry(.12, 1.1, .12), mat); p.position.set(x, hAt(x, z) + .55, z); p.castShadow = true; G.add(p);
    if (i < n - 1) { [.4, .85].forEach(h => { const rl = new THREE.Mesh(new THREE.BoxGeometry(Math.hypot(dx, dz), .07, .05), mat); rl.position.set(x + dx / 2, hAt(x, z) + h, z + dz / 2); rl.rotation.y = -Math.atan2(dz, dx); rl.castShadow = true; G.add(rl); }); } }
  return G; }
function footprints(path, hAt, color = '#2a2622', size = .13) {   // path: [[x,z],...] dense points; prints alternate left/right
  const n = path.length, geo = new THREE.CircleGeometry(1, 12); geo.rotateX(-Math.PI / 2);
  const m = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ color, roughness: 1, transparent: true, opacity: .75, depthWrite: false }), n);
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), S = new THREE.Vector3(), P = new THREE.Vector3();
  for (let i = 0; i < n; i++) { const [x, z] = path[i], [x2, z2] = path[Math.min(n - 1, i + 1)], a = Math.atan2(x2 - x, z2 - z), side = i % 2 ? 1 : -1;
    const ox = Math.cos(a) * .12 * side, oz = -Math.sin(a) * .12 * side; q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), a);
    M.compose(P.set(x + ox, hAt(x + ox, z + oz) + .012, z + oz), q, S.set(size * .55, 1, size)); m.setMatrixAt(i, M); }
  m.receiveShadow = true; m.renderOrder = 1; return m;
}
function snowfall(n, box, seed, size = .06, opacity = .85) {   // deterministic flakes: position = start + wind * t (wrapped in the box)
  const r = rng(seed), base = new Float32Array(n * 3), ph = new Float32Array(n);
  for (let i = 0; i < n; i++) { base.set([r() * box[0], r() * box[1], r() * box[2]], i * 3); ph[i] = r(); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
  const pts = new THREE.Points(g, new THREE.PointsMaterial({ size, map: soft, transparent: true, opacity, depthWrite: false, color: '#f4f7ff', sizeAttenuation: true }));
  pts.frustumCulled = false; pts.userData = { base, ph, box, n }; return pts;
}
function animSnow(pts, t, wind, center) {
  const { base, ph, box, n } = pts.userData, p = pts.geometry.attributes.position;
  for (let i = 0; i < n; i++) { const w = 1 + ph[i];
    const x = ((base[i * 3] + wind[0] * t * w + Math.sin(t * 2 + ph[i] * 9) * .3) % box[0] + box[0]) % box[0] - box[0] / 2;
    const y = ((base[i * 3 + 1] + wind[1] * t * w) % box[1] + box[1]) % box[1];
    const z = ((base[i * 3 + 2] + wind[2] * t * w) % box[2] + box[2]) % box[2] - box[2] / 2;
    p.setXYZ(i, center.x + x, center.y - box[1] / 2 + y, center.z + z); }
  p.needsUpdate = true;
}
const skyTex = (stops) => ctex(16, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); stops.forEach(([o, c]) => gr.addColorStop(o, c)); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, true, 1);

// ------------------------------------------------------------------ the world
export class BladeWorld {
  static async create(canvas, root = './') {
    const L = new GLTFLoader(), [u1, u2, mf] = await Promise.all(['UAL1', 'UAL2', 'Mannequin_F'].map(f => L.loadAsync(root + 'assets3d/quaternius/' + f + '.glb')));
    const w = new BladeWorld(canvas, u1, u2, mf); return w;
  }
  constructor(canvas, u1, u2, mf) {
    const r = this.renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
    r.setPixelRatio(1); r.setSize(W, H, false); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
    this.clips = {}; [u1, u2].forEach(g => g.animations.forEach(a => this.clips[a.name] = a));
    this.src = { rig: u1.scene, ue: u2.scene, female: mf.scene };
    this.camera = new THREE.PerspectiveCamera(35, W / H, .05, 600);
    this.scenes = {}; this.buildStorm(); this.buildFarm(); this.buildRiver(); this.buildForest(); this.buildClearing(); this.buildMacro();
    // post
    const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType });
    const c = this.composer = new EffectComposer(r, rt); c.setPixelRatio(1); c.setSize(W, H);
    this.rp = new RenderPass(this.scenes.storm.scene, this.camera); c.addPass(this.rp);
    this.bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .35, .5, .82); c.addPass(this.bloom);
    c.addPass(new OutputPass());
    this.grade = new ShaderPass({ uniforms: { tDiffuse: { value: null }, t: { value: 0 }, vig: { value: .45 }, tint: { value: new THREE.Vector3(1, 1, 1) }, grain: { value: .05 }, flash: { value: 0 }, fade: { value: 0 } },
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
      fragmentShader: `uniform sampler2D tDiffuse; uniform float t, vig, grain, flash, fade; uniform vec3 tint; varying vec2 vUv;
        float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
        void main(){ vec3 c = texture2D(tDiffuse, vUv).rgb; c *= tint; float l = dot(c, vec3(.299,.587,.114));
          c = mix(vec3(l), c, 1.08); c = c * 1.04 - .01;
          vec2 q = vUv - .5; q.x *= .62; c *= 1. - vig * smoothstep(.25, .8, length(q) * 1.25);
          c += (h(vUv * 1000. + t * 37.) - .5) * grain; c = mix(c, vec3(1.), flash); c = mix(c, vec3(0.), fade); gl_FragColor = vec4(c, 1.); }` });
    c.addPass(this.grade);
    const fx = this.fxaa = new ShaderPass(FXAAShader); fx.uniforms.resolution.value.set(1 / W, 1 / H); c.addPass(fx);
  }
  actor(kind, clipsKind, o) { const src = kind === 'female' ? this.src.female : this.src[kind]; return new Actor(src, this.clips, Object.assign({ kind: kind === 'rig' ? 'rig' : 'ue' }, o)); }
  env(scene, intensity) { const pm = new THREE.PMREMGenerator(this.renderer); const e = new THREE.Scene(); e.background = scene.background; scene.environment = pm.fromScene(e, .02).texture; scene.environmentIntensity = intensity; }
  sun(scene, color, inten, pos, area = 30) { const d = new THREE.DirectionalLight(color, inten); d.position.copy(pos); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); d.shadow.bias = -.0004; d.shadow.normalBias = .03;
    Object.assign(d.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: .5, far: 300 }); d.shadow.camera.updateProjectionMatrix(); scene.add(d); scene.add(d.target); return d; }

  // ---- 1. the snowstorm pass (present day)
  buildStorm() {
    const s = new THREE.Scene(), bg = '#7d8a9a'; s.background = skyTex([[0, '#5b6676'], [.55, '#8d99a8'], [1, '#b9c2cc']]); s.fog = new THREE.FogExp2(bg, .055);
    const hAt = (x, z) => n2(x * .04, z * .04) * 3 + n2(x * .15, z * .15) * .5 + Math.max(0, Math.abs(x) - 6) * .35;
    s.add(terrain(160, 200, hAt, (x, y, z, c) => c.setRGB(.86 + n2(x * .3, z * .3) * .04, .9, .96)));
    s.add(pines(160, [120, 140, 0, -30], hAt, 21, { snow: true, leaf: '#22362c', avoid: (x, z) => Math.abs(x) < 7 }));
    s.add(rocks(40, [60, 90, 0, -20], hAt, 4, '#59606a'));
    // distant peaks
    const pk = new THREE.MeshStandardMaterial({ color: '#c9d2dc', roughness: 1, fog: true });
    for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(new THREE.ConeGeometry(14 + (i * 7) % 11, 30 + (i * 13) % 22, 7), pk); m.position.set(-70 + i * 18, 8, -95 - (i % 3) * 12); m.rotation.y = i; s.add(m); }
    s.add(new THREE.HemisphereLight('#c8d4e6', '#59606a', 1.1));
    this.sun(s, '#dfe8ff', 1.6, new THREE.Vector3(-15, 30, 10));
    // monastery light high on a peak (shown at the end)
    const mon = new THREE.Group(); const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft, color: '#ffbb66', transparent: true, depthWrite: false, fog: false })); glow.scale.set(6, 6, 1); mon.add(glow);
    const dot = new THREE.Mesh(new THREE.SphereGeometry(.4, 10, 8), new THREE.MeshBasicMaterial({ color: '#ffd9a0', fog: false })); mon.add(dot); mon.position.set(8, 34, -110); s.add(mon);
    const hero = this.actor('ue', 'ue', { scale: 1, hood: true, cloak: true, scarf: true, bladeOnBack: true, bladeScale: 1.35, cloth: '#5b4a3a', cloakColor: '#3a312a', hoodColor: '#3a312a', palette: { trousers: '#3b3530' }, seed: 2 });
    s.add(hero.root);
    const flakes = snowfall(5000, [40, 24, 40], 9, .09, .9), near = snowfall(400, [8, 8, 8], 19, .12, .5); s.add(flakes, near);
    this.env(s, .6);
    this.scenes.storm = { scene: s, hAt, hero, flakes, near, mon };
  }
  // ---- 2. the valley farm (memory, warm)
  buildFarm() {
    const s = new THREE.Scene(); s.background = skyTex([[0, '#4f86c6'], [.5, '#f3c48c'], [1, '#ffd9a8']]); s.fog = new THREE.Fog('#f2cfa2', 25, 140);
    const hAt = (x, z) => n2(x * .03, z * .03) * 2.2 + Math.max(0, -z - 40) * .25 + Math.max(0, Math.abs(x) - 30) * .3;
    s.add(terrain(220, 200, hAt, (x, y, z, c) => { const d = Math.abs(x - 3 - Math.sin(z * .1) * 2); const path = d < 1.2 ? 1 - d / 1.2 : 0; c.setRGB(lerp(.32 + n2(x * .2, z * .2) * .05, .55, path), lerp(.5, .44, path), lerp(.18, .32, path)); }, .9));
    const h = house(); h.position.set(-4, hAt(-4, -6), -6); h.rotation.y = .25; s.add(h);
    s.add(fence(12, 2, 2, 1.6, -.4, hAt));
    s.add(pines(120, [200, 120, 0, -70], hAt, 33, { leaf: '#2a4a2c', avoid: (x, z) => Math.abs(x) < 22 && z > -30 }));
    s.add(rocks(18, [60, 40, 0, -10], hAt, 8, '#7d7466'));
    const pk = new THREE.MeshStandardMaterial({ color: '#e9eef5', roughness: 1 }); for (let i = 0; i < 7; i++) { const m = new THREE.Mesh(new THREE.ConeGeometry(22, 50, 7), pk); m.position.set(-90 + i * 30, 12, -150); s.add(m); }
    s.add(new THREE.HemisphereLight('#ffe7c4', '#4a5a30', 1.0));
    this.sun(s, '#ffc98a', 3.2, new THREE.Vector3(30, 18, 25), 25);
    const father = this.actor('ue', 'ue', { scale: 1.04, bladeInHand: true, hood: true, hoodColor: '#3d3128', cloth: '#6a553f', seed: 4 });
    const mother = this.actor('female', 'ue', { scale: .98, cloth: '#3f5a7a', hood: true, hoodColor: '#7d6448', palette: { trousers: '#3f5a7a' }, seed: 5 });
    const kid = this.actor('ue', 'ue', { scale: .74, cloth: '#7a5b3c', hood: true, hoodColor: '#5d4630', seed: 6 });
    const fatherWalk = this.actor('rig', 'rig', { scale: 1.04, bladeOnBack: true, bladeScale: .9, hood: true, hoodColor: '#3d3128', cloth: '#6a553f', seed: 4 });
    const fatherNo = this.actor('ue', 'ue', { scale: 1.04, bladeOnBack: true, bladeScale: .9, hood: true, hoodColor: '#3d3128', cloth: '#6a553f', seed: 4 });
    s.add(father.root, mother.root, kid.root, fatherWalk.root, fatherNo.root);
    this.env(s, .7);
    this.scenes.farm = { scene: s, hAt, father, mother, kid, fatherWalk, fatherNo, house: h, sunL: s.children.find(c => c.isDirectionalLight) };
  }
  // ---- 3. the river at dawn
  buildRiver() {
    const s = new THREE.Scene(); s.background = skyTex([[0, '#2c3f63'], [.55, '#c98d7a'], [1, '#f2c39a']]); s.fog = new THREE.Fog('#d9a98e', 12, 90);
    const hAt = (x, z) => { const d = Math.abs(x); return d < 4 ? -.6 - (4 - d) * .05 : -.6 + (d - 4) * .25 + n2(x * .1, z * .1) * .6; };
    s.add(terrain(160, 180, hAt, (x, y, z, c) => { const d = Math.abs(x); c.setRGB(d < 5.5 ? .45 : .3, d < 5.5 ? .42 : .45, d < 5.5 ? .38 : .2); }));
    const nrm = ctex(256, 256, (g, w, h) => { const r = rng(2); g.fillStyle = 'rgb(128,128,255)'; g.fillRect(0, 0, w, h); for (let i = 0; i < 400; i++) { g.strokeStyle = `rgba(${100 + r() * 56},${110 + r() * 40},255,.5)`; g.lineWidth = 1 + r() * 2; g.beginPath(); const y = r() * h; g.moveTo(0, y); g.bezierCurveTo(w * .3, y + r() * 6 - 3, w * .6, y + r() * 6 - 3, w, y); g.stroke(); } }, false, 8);
    const water = new THREE.Mesh(new THREE.PlaneGeometry(8, 200), new THREE.MeshPhysicalMaterial({ color: '#3d5a6a', roughness: .08, metalness: .1, normalMap: nrm, normalScale: new THREE.Vector2(.5, .5), clearcoat: 1 }));
    water.rotation.x = -Math.PI / 2; water.position.y = -.7; s.add(water);
    s.add(pines(90, [140, 160, 0, -20], hAt, 44, { leaf: '#24402c', avoid: (x) => Math.abs(x) < 9 }));
    s.add(rocks(30, [14, 60, 0, 0], hAt, 12, '#6f6a62'));
    s.add(new THREE.HemisphereLight('#f6c9a8', '#40402e', .9));
    this.sun(s, '#ffb37a', 2.6, new THREE.Vector3(-20, 8, -30), 20);
    const mother = this.actor('rig', 'rig', { scale: .98, cloth: '#3f5a7a', hood: true, hoodColor: '#7d6448', palette: { trousers: '#3f5a7a' }, seed: 5 });
    s.add(mother.root);
    // wooden bucket
    const bk = new THREE.Group(), bm = new THREE.MeshStandardMaterial({ color: '#6b4a2e', roughness: .8 }); const cyl = new THREE.Mesh(new THREE.CylinderGeometry(.2, .16, .32, 16, 1, true), bm); bk.add(cyl);
    const bot = new THREE.Mesh(new THREE.CircleGeometry(.16, 16), bm); bot.rotation.x = -Math.PI / 2; bot.position.y = -.16; bk.add(bot);
    [-.08, .08].forEach(y => { const r2 = new THREE.Mesh(new THREE.TorusGeometry(.19 - y * .1, .012, 6, 24), new THREE.MeshStandardMaterial({ color: '#333', metalness: .8, roughness: .4 })); r2.rotation.x = Math.PI / 2; r2.position.y = y; bk.add(r2); });
    bk.traverse(m => { if (m.isMesh) m.castShadow = true; }); s.add(bk);
    this.env(s, .6);
    this.scenes.river = { scene: s, hAt, water, mother, bucket: bk, nrm };
  }
  // ---- 4. the forest trail (tracks in mud and early snow)
  buildForest() {
    const s = new THREE.Scene(); s.background = skyTex([[0, '#6d7b86'], [1, '#a9b3b8']]); s.fog = new THREE.FogExp2('#8e9aa2', .045);
    const trail = z => Math.sin(z * .07) * 3;
    const hAt = (x, z) => n2(x * .06, z * .06) * 1.4 + Math.abs(x - trail(z)) * .06;
    s.add(terrain(160, 200, hAt, (x, y, z, c) => { const d = Math.abs(x - trail(z)), sn = cl((n2(x * .4, z * .4) + .3) * 1.2); c.setRGB(lerp(.34, .85, sn * cl(d / 3)), lerp(.3, .88, sn * cl(d / 3)), lerp(.24, .92, sn * cl(d / 3))); }));
    s.add(pines(260, [120, 180, 0, -50], hAt, 55, { snow: true, leaf: '#1e3328', avoid: (x, z) => Math.abs(x - trail(z)) < 3 }));
    s.add(rocks(40, [40, 120, 0, -40], hAt, 15, '#5d5f5c'));
    s.add(new THREE.HemisphereLight('#cfd8de', '#3d3a30', 1.0));
    this.sun(s, '#e8eef2', 1.3, new THREE.Vector3(10, 30, 15), 25);
    const path = []; for (let z = 12; z > -60; z -= .42) path.push([trail(z) + Math.sin(z * 1.3) * .08, z]);
    s.add(footprints(path, hAt, '#2b241e', .15));
    const kid = this.actor('rig', 'rig', { scale: .74, cloth: '#7a5b3c', seed: 6, hood: true, hoodColor: '#5d4630' });
    const father = this.actor('ue', 'ue', { scale: 1.04, bladeInHand: true, hood: true, cloth: '#6a553f', seed: 4 });
    s.add(kid.root, father.root);
    const flakes = snowfall(2500, [30, 16, 30], 29, .05, .7); s.add(flakes);
    this.env(s, .6);
    this.scenes.forest = { scene: s, hAt, trail, kid, father, flakes };
  }
  // ---- 5. the clearing: the blade in the soil, blood, the red scarf on a branch, the tracks end
  buildClearing() {
    const s = new THREE.Scene(); s.background = skyTex([[0, '#59646f'], [1, '#9aa3a8']]); s.fog = new THREE.FogExp2('#7f8a92', .06);
    const hAt = (x, z) => n2(x * .07, z * .07) * .8;
    const blood = ctex(512, 512, (g, w, h) => { g.fillStyle = 'rgba(0,0,0,0)'; g.clearRect(0, 0, w, h); const r = rng(77); for (let i = 0; i < 70; i++) { const x = w / 2 + (r() - .5) * w * .7 * r(), y = h / 2 + (r() - .5) * h * .7 * r(), rad = 4 + r() * 26; g.fillStyle = `rgba(${60 + r() * 30},2,4,${.5 + r() * .45})`; g.beginPath(); g.ellipse(x, y, rad, rad * (.4 + r() * .6), r() * 3, 0, 7); g.fill(); } }, true, 1);
    s.add(terrain(140, 180, hAt, (x, y, z, c) => { const sn = cl((n2(x * .3, z * .3) + .2) * 1.3), d = Math.hypot(x, z); c.setRGB(lerp(.3, .82, sn * cl(d / 3)), lerp(.26, .85, sn * cl(d / 3)), lerp(.2, .9, sn * cl(d / 3))); }));
    const bl = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.MeshStandardMaterial({ map: blood, transparent: true, roughness: .4, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 })); bl.rotation.x = -Math.PI / 2; bl.position.y = hAt(0, 0) + .02; s.add(bl);
    s.add(pines(220, [120, 120, 0, -20], hAt, 66, { snow: true, leaf: '#1d3127', avoid: (x, z) => Math.hypot(x, z) < 8 }));
    s.add(rocks(30, [30, 30, 0, 0], hAt, 16, '#5a5c5a'));
    s.add(new THREE.HemisphereLight('#c9d2da', '#3a362e', .9));
    this.sun(s, '#f0e6d6', 1.6, new THREE.Vector3(-8, 26, 6), 15);
    // the blade standing in the soil, handle up (bloodied), tilted
    const blade = makeBlade({ blood: true }); blade.rotation.set(0, .4, Math.PI + .12); blade.position.set(0, hAt(0, 0) + .72, 0); s.add(blade);
    // light shaft through the trees
    const shaft = new THREE.Mesh(new THREE.ConeGeometry(2.4, 14, 24, 1, true), new THREE.MeshBasicMaterial({ color: '#fff2da', transparent: true, opacity: .08, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false }));
    shaft.position.set(-2.2, 6.5, 1); shaft.rotation.z = -.3; s.add(shaft);
    // tracks that end: many prints (a struggle) around the blade, then nothing
    const P = []; for (let i = 0; i < 80; i++) { const a = i * 2.3, r = .8 + (i % 7) * .35; P.push([Math.cos(a) * r, Math.sin(a) * r]); } s.add(footprints(P, hAt, '#2a2420', .16));
    const P2 = []; for (let z = 14; z > 1.5; z -= .45) P2.push([.6 + Math.sin(z) * .1, z]); s.add(footprints(P2, hAt, '#2a2420', .17));
    // the red scarf on a broken branch
    const branch = new THREE.Mesh(new THREE.CylinderGeometry(.03, .05, 1.4, 6), new THREE.MeshStandardMaterial({ color: '#3a2a1e', roughness: .9 })); branch.position.set(2.6, 1.5, -1.4); branch.rotation.z = 1.2; s.add(branch);
    const scarf = makeScarf(); scarf.position.set(2.2, 1.66, -1.4); s.add(scarf);
    // the symbol (closed eye in a circle) stitched in gold, on a patch of the scarf
    const sym = ctex(256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.strokeStyle = '#e2b55a'; g.lineWidth = 10; g.beginPath(); g.arc(128, 128, 96, 0, 7); g.stroke(); g.beginPath(); g.moveTo(52, 128); g.quadraticCurveTo(128, 186, 204, 128); g.stroke();
      for (let i = 0; i < 7; i++) { const x = 70 + i * 19; g.beginPath(); g.moveTo(x, 128 + 30 * Math.sin(Math.PI * (x - 52) / 152) * .9); g.lineTo(x - 4 + i * 1.3, 168 + 24 * Math.sin(Math.PI * (x - 52) / 152)); g.lineWidth = 6; g.stroke(); } }, true, 1);
    const symM = new THREE.Mesh(new THREE.PlaneGeometry(.14, .14), new THREE.MeshStandardMaterial({ map: sym, transparent: true, roughness: .5, metalness: .4, emissive: '#5a3a00', emissiveIntensity: .4, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 })); symM.position.set(0, -.62, .004); scarf.add(symM);
    const kid = this.actor('rig', 'rig', { scale: .74, cloth: '#7a5b3c', seed: 6, hood: true, hoodColor: '#5d4630' });
    const kidB = this.actor('ue', 'ue', { scale: .74, cloth: '#7a5b3c', seed: 6, hood: true, hoodColor: '#5d4630', scarf: true, bladeOnBack: true, bladeScale: 1.25 });
    s.add(kid.root, kidB.root);
    const flakes = snowfall(2500, [24, 14, 24], 39, .05, .7); s.add(flakes);
    this.env(s, .6);
    this.scenes.clearing = { scene: s, hAt, blade, scarf, kid, kidB, flakes, shaft, blood: bl };
  }
  // ---- 6. macro studio: the engraved letters, light sweeping across the steel
  buildMacro() {
    const s = new THREE.Scene(); s.background = new THREE.Color('#07080a');
    const blade = makeBlade({ blood: true }); blade.rotation.set(0, 0, -Math.PI / 2); s.add(blade);
    const key = new THREE.SpotLight('#ffe6c0', 40, 6, .5, .6, 1.5); key.position.set(0, .6, 1.2); s.add(key); s.add(key.target);
    s.add(new THREE.HemisphereLight('#8090a0', '#101010', .4));
    this.env(s, .4);
    const pm = new THREE.PMREMGenerator(this.renderer); s.environment = pm.fromScene(new RoomEnvironment(), .03).texture; s.environmentIntensity = .55;
    s.background = new THREE.Color('#0c0d10'); blade.userData.steel.color.set('#ffffff'); blade.userData.steel.roughness = .26;
    const lightBar = new THREE.PointLight('#fff1d8', 3, 3, 1.2); lightBar.position.set(1, .25, .4); s.add(lightBar);
    this.scenes.macro = { scene: s, blade, key, lightBar };
  }
  // ---- per frame
  frame(sceneKey, cam, t, post = {}) {
    const S = this.scenes[sceneKey]; this.rp.scene = S.scene;
    const c = this.camera; c.position.set(...cam.pos); c.lookAt(new THREE.Vector3(...cam.look)); c.fov = cam.fov || 35; c.updateProjectionMatrix(); if (cam.roll) c.rotateZ(cam.roll);
    const g = this.grade.uniforms; g.t.value = t; g.flash.value = post.flash || 0; g.fade.value = post.fade || 0; g.vig.value = post.vig ?? .45; g.tint.value.set(...(post.tint || [1, 1, 1]));
    this.bloom.strength = post.bloom ?? .35;
    this.composer.render();
  }
  snow(S, t, wind, center) { if (S.flakes) animSnow(S.flakes, t, wind, center); if (S.near) animSnow(S.near, t, wind.map(v => v * 1.4), center); }
}
