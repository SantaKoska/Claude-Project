// kappa3d.js - real 3D boiled kappa (tapioca) plate + chammanthi bowl, a ₹1 coin stack and raw tapioca roots for split EP28. Built from puttu3d.js.
// three r186, transparent canvas laid over the split page's SVG (tile wall + wooden counter show through).
//
//   const P = await import('./lib/puttu3d.js'); const w = new P.PuttuWorld(canvas);
//   w.update(t, S)   S = { explode, plateShow, coinsShow, coconut, glow, camA, camR, camH, camTY, events:[{t, n, to:'puttu'|'bowl'|'off'}] }
//   w.project([x,y,z]) -> [px, py] for 2D labels;  w.anchor(name) -> world point of a named part
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };
const W = 1080, H = 1920;

let seed = 11; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
function ctex(w, h, draw, srgb = false, rx = 1, ry = 1) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 8; return t; }
// steamed rice flour: cream with fine grain clumps
const riceMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#DCC8A2'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 9000; i++) { const v = 190 + rnd() * 45 | 0; x.fillStyle = `rgba(${v},${v - 6},${v - 18},${.35 + rnd() * .4})`; const r = .6 + rnd() * 2.4; x.beginPath(); x.arc(rnd() * w, rnd() * h, r, 0, 7); x.fill(); }
  for (let i = 0; i < 700; i++) { x.fillStyle = `rgba(150,130,100,${.08 + rnd() * .1})`; x.beginPath(); x.arc(rnd() * w, rnd() * h, .6 + rnd() * 1.2, 0, 7); x.fill(); } }, true, 2, 1);
const riceBump = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#777'; x.fillRect(0, 0, w, h); for (let i = 0; i < 12000; i++) { const v = 90 + rnd() * 150 | 0; x.fillStyle = `rgb(${v},${v},${v})`; x.beginPath(); x.arc(rnd() * w, rnd() * h, .5 + rnd() * 2.2, 0, 7); x.fill(); } }, false, 2, 1);
// grated coconut: bright white shreds with a few brown skin flecks
const cocoMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#FBFAF6'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 2600; i++) { const a = rnd() * 7, l = 4 + rnd() * 10, X = rnd() * w, Y = rnd() * h; x.strokeStyle = `rgba(${225 + rnd() * 30 | 0},${222 + rnd() * 30 | 0},${212 + rnd() * 30 | 0},.9)`; x.lineWidth = 1 + rnd() * 1.6; x.beginPath(); x.moveTo(X, Y); x.lineTo(X + Math.cos(a) * l, Y + Math.sin(a) * l); x.stroke(); }
  for (let i = 0; i < 160; i++) { x.fillStyle = `rgba(120,80,45,${.35 + rnd() * .4})`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 2); } }, true, 2, 1);
const cocoBump = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#555'; x.fillRect(0, 0, w, h); for (let i = 0; i < 3200; i++) { const a = rnd() * 7, l = 4 + rnd() * 10, X = rnd() * w, Y = rnd() * h; const v = 150 + rnd() * 105 | 0; x.strokeStyle = `rgb(${v},${v},${v})`; x.lineWidth = 1 + rnd() * 2; x.beginPath(); x.moveTo(X, Y); x.lineTo(X + Math.cos(a) * l, Y + Math.sin(a) * l); x.stroke(); } }, false, 2, 1);
// boiled kappa: pale yellow, fibrous, a little glossy
const kappaMap = () => ctex(512, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#F3D271'); g.addColorStop(1, '#EBC55E'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 220; i++) { const v = rnd(); x.strokeStyle = `rgba(${235 + v * 20 | 0},${200 + v * 25 | 0},${110 + v * 30 | 0},.35)`; x.lineWidth = 1 + rnd() * 2; const X = rnd() * w, Y = rnd() * h; x.beginPath(); x.moveTo(X, Y); x.lineTo(X + 20 + rnd() * 40, Y + (rnd() - .5) * 6); x.stroke(); }
  for (let i = 0; i < 120; i++) { x.fillStyle = `rgba(255,245,200,${.15 + rnd() * .25})`; x.beginPath(); x.arc(rnd() * w, rnd() * h, 3 + rnd() * 10, 0, 7); x.fill(); } }, true);
// kanthari chammanthi: crushed red chilli, shallot and coconut oil
const chamMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#B5341C'; x.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { const v = rnd(); x.fillStyle = v < .7 ? `rgba(${170 + rnd() * 60 | 0},${30 + rnd() * 40 | 0},20,.8)` : `rgba(240,${180 + rnd() * 60 | 0},150,.7)`; x.beginPath(); x.arc(rnd() * w, rnd() * h, 1 + rnd() * 4, 0, 7); x.fill(); }
  for (let i = 0; i < 50; i++) { x.fillStyle = 'rgba(255,170,60,.25)'; x.beginPath(); x.ellipse(rnd() * w, rnd() * h, 10 + rnd() * 20, 6 + rnd() * 10, rnd() * 3, 0, 7); x.fill(); } }, true);
// tapioca bark: pink-brown, ringed
const barkMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#7A4A32'; x.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { const v = rnd(); x.fillStyle = `rgba(${110 + v * 70 | 0},${60 + v * 40 | 0},${40 + v * 30 | 0},.5)`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 6 + rnd() * 18); }
  for (let i = 0; i < 26; i++) { x.strokeStyle = 'rgba(60,30,20,.45)'; x.lineWidth = 2 + rnd() * 3; const y = rnd() * h; x.beginPath(); x.moveTo(0, y); x.lineTo(w, y + (rnd() - .5) * 20); x.stroke(); } }, true, 1, 3);
// brushed steel
const brushed = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#888'; x.fillRect(0, 0, w, h); for (let i = 0; i < 1400; i++) { const v = 100 + rnd() * 110 | 0; x.strokeStyle = `rgba(${v},${v},${v},.5)`; x.lineWidth = .6 + rnd(); const y = rnd() * h; x.beginPath(); x.moveTo(0, y); x.lineTo(w, y + (rnd() - .5) * 4); x.stroke(); } });
// curry surface: red-brown gravy with oil sheen blobs and masala specks
const curryMap = () => ctex(512, 512, (x, w, h) => { const g = x.createRadialGradient(w / 2, h / 2, 10, w / 2, h / 2, w / 2); g.addColorStop(0, '#7A3417'); g.addColorStop(1, '#5A2310'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { x.fillStyle = `rgba(200,90,20,${.15 + rnd() * .2})`; x.beginPath(); x.ellipse(rnd() * w, rnd() * h, 6 + rnd() * 24, 4 + rnd() * 14, rnd() * 3, 0, 7); x.fill(); }
  for (let i = 0; i < 1800; i++) { x.fillStyle = `rgba(${40 + rnd() * 40 | 0},${15 + rnd() * 15 | 0},5,.6)`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 2, 1 + rnd() * 2); }
  for (let i = 0; i < 40; i++) { x.fillStyle = `rgba(60,110,30,.7)`; x.save(); x.translate(rnd() * w, rnd() * h); x.rotate(rnd() * 3); x.beginPath(); x.ellipse(0, 0, 9, 3.5, 0, 0, 7); x.fill(); x.restore(); } }, true);
// coconut shell fibre
const shellMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#5B3A1E'; x.fillRect(0, 0, w, h); for (let i = 0; i < 5000; i++) { const v = rnd(); x.strokeStyle = `rgba(${90 + v * 70 | 0},${55 + v * 45 | 0},${25 + v * 25 | 0},.55)`; x.lineWidth = .7 + rnd() * 1.3; const X = rnd() * w, Y = rnd() * h; x.beginPath(); x.moveTo(X, Y); x.lineTo(X + (rnd() - .5) * 6, Y + 10 + rnd() * 18); x.stroke(); } }, true, 2, 1);
const coinFace = () => ctex(256, 256, (x, w, h) => { x.fillStyle = '#9A9A9A'; x.fillRect(0, 0, w, h); x.strokeStyle = '#C8C8C8'; x.lineWidth = 6; x.beginPath(); x.arc(128, 128, 112, 0, 7); x.stroke();
  x.fillStyle = '#D6D6D6'; x.font = 'bold 120px Inter, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('₹1', 128, 136); });

function lathe(pts, seg = 96) { return new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), seg); }

export class KappaWorld {
  constructor(canvas) {
    const r = this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
    r.setPixelRatio(1); r.setSize(W, H, false); r.setClearColor(0x000000, 0); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = .82; r.outputColorSpace = THREE.SRGBColorSpace;
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
    const s = this.scene = new THREE.Scene();
    const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = .8;
    this.camera = new THREE.PerspectiveCamera(26, W / H, 1, 1000);
    const key = new THREE.SpotLight('#FFF1DE', 3800, 0, .5, .7, 1.7); key.position.set(30, 70, 45); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0004; key.shadow.radius = 6; key.target.position.set(0, 0, 0); s.add(key, key.target);
    const rimW = new THREE.DirectionalLight('#FFD3A0', 1.2); rimW.position.set(-40, 25, -30); s.add(rimW);
    const rimC = new THREE.DirectionalLight('#CFE2FF', .9); rimC.position.set(40, 15, -40); s.add(rimC);
    s.add(new THREE.HemisphereLight('#FFF7EC', '#6A4A30', .55));
    const gnd = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.ShadowMaterial({ opacity: .32 })); gnd.rotation.x = -Math.PI / 2; gnd.receiveShadow = true; s.add(gnd);

    const steel = new THREE.MeshStandardMaterial({ color: '#D9DDE1', metalness: 1, roughness: .22, roughnessMap: brushed(), envMapIntensity: 1.1 });
    // ---- plate group: steel plate, puttu cylinder (layers), kadala bowl
    const plate = this.plate = new THREE.Group(); plate.position.x = -2.5; s.add(plate);
    const pl = new THREE.Mesh(lathe([[0, .25], [10.5, .25], [11.6, .5], [12.6, 1.3], [12.9, 1.35], [12.6, 1.05], [11.4, .25], [10.4, 0], [0, 0]]), steel); pl.castShadow = pl.receiveShadow = true; plate.add(pl);
    const puttu = this.puttu = new THREE.Group(); puttu.position.set(-3.6, .3, 1); plate.add(puttu);
    const kapM = new THREE.MeshStandardMaterial({ map: kappaMap(), bumpMap: riceBump(), bumpScale: .5, roughness: .42, color: '#FFFFFF' });
    const cocoM = new THREE.MeshStandardMaterial({ map: cocoMap(), bumpMap: cocoBump(), bumpScale: 3, roughness: .85, color: '#FFFFFF' });
    const leafM = new THREE.MeshStandardMaterial({ color: '#2F6B1E', roughness: .5 }), chiliM = new THREE.MeshStandardMaterial({ color: '#4E9A22', roughness: .4 });
    this.layers = []; const chunkG = new THREE.SphereGeometry(1, 28, 18);
    for (let i = 0; i < 30; i++) { const g = chunkG.clone(); const p = g.attributes.position, ph = rnd() * 6, cut = .45 + rnd() * .3; for (let v = 0; v < p.count; v++) { let X = p.getX(v), Y = p.getY(v), Z = p.getZ(v); const k = 1 + .1 * Math.sin(3 * X + ph) + .07 * Math.sin(4 * Z + ph * 2); X *= k; Y *= k; Z *= k; if (Y > cut) Y = cut + (Y - cut) * .12; if (X > .7) X = .7 + (X - .7) * .15; p.setXYZ(v, X, Y, Z); } g.computeVertexNormals();
      const m = new THREE.Mesh(g, kapM); const a = rnd() * 7, rr = Math.sqrt(rnd()) * 5.4, hh = (1 - (rr / 5.8) ** 2) * 4.2 * rnd() + .9;
      m.scale.set(1.6 + rnd() * .8, 1.1 + rnd() * .4, 1.3 + rnd() * .6); m.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3); m.position.set(Math.cos(a) * rr, hh, Math.sin(a) * rr);
      m.castShadow = m.receiveShadow = true; m.userData = { k: 'kappa', base: m.position.clone(), dir: new THREE.Vector3(Math.cos(a), .9 + rnd() * .6, Math.sin(a)).normalize(), i }; puttu.add(m); this.layers.push(m); }
    this.flakes = []; const flG = new THREE.BoxGeometry(.5, .07, .14);
    for (let i = 0; i < 55; i++) { const a = rnd() * 7, rr = Math.sqrt(rnd()) * 4.6; const m = new THREE.Mesh(flG, cocoM); m.position.set(Math.cos(a) * rr, (1 - (rr / 5.6) ** 2) * 4.6 + 1, Math.sin(a) * rr); m.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3); m.userData = { base: m.position.clone() }; puttu.add(m); this.flakes.push(m); }
    for (let i = 0; i < 9; i++) { const a = rnd() * 7, rr = Math.sqrt(rnd()) * 4.4; const lf = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 8), leafM); lf.scale.set(.9, .06, .38); lf.position.set(Math.cos(a) * rr, (1 - (rr / 5.6) ** 2) * 4.4 + 1.2, Math.sin(a) * rr); lf.rotation.set(rnd() * .6, rnd() * 3, rnd() * .6); lf.userData = { base: lf.position.clone() }; puttu.add(lf); this.flakes.push(lf); }
    for (let i = 0; i < 6; i++) { const a = rnd() * 7, rr = Math.sqrt(rnd()) * 4; const ch = new THREE.Mesh(new THREE.TorusGeometry(.32, .12, 8, 16), chiliM); ch.position.set(Math.cos(a) * rr, (1 - (rr / 5.6) ** 2) * 4.4 + 1.2, Math.sin(a) * rr); ch.rotation.set(Math.PI / 2 + rnd() * .5, 0, rnd()); ch.userData = { base: ch.position.clone() }; puttu.add(ch); this.flakes.push(ch); }
    this.puttuH = 5.6;
    const bowl = this.bowl = new THREE.Group(); bowl.position.set(6.4, .3, 2.4); bowl.scale.setScalar(.8); plate.add(bowl);
    const bw = new THREE.Mesh(lathe([[0, 0], [2.6, 0], [3.8, .6], [4.6, 2.6], [4.75, 2.7], [4.5, 2.6], [3.6, .75], [2.4, .25], [0, .25]]), steel); bw.castShadow = bw.receiveShadow = true; bowl.add(bw);
    const cur = new THREE.Mesh(new THREE.CircleGeometry(4.3, 64), new THREE.MeshStandardMaterial({ map: chamMap(), roughness: .6, metalness: 0, color: '#FFFFFF', bumpMap: riceBump(), bumpScale: 2 })); cur.rotation.x = -Math.PI / 2; cur.position.y = 2.15; bowl.add(cur);
    this.peas = [];
    // ---- ₹1 coin stack (50 coins)
    const coinM = new THREE.MeshStandardMaterial({ color: '#E3E5E8', metalness: 1, roughness: .28, roughnessMap: brushed(), emissive: '#C8F53A', emissiveIntensity: 0 });
    const faceM = new THREE.MeshStandardMaterial({ color: '#E8EAEE', metalness: 1, roughness: .3, bumpMap: coinFace(), bumpScale: 1.5, emissive: '#C8F53A', emissiveIntensity: 0 });
    this.coinMats = [coinM, faceM];
    const cg = new THREE.CylinderGeometry(1.35, 1.35, .2, 48); this.coins = []; this.stackPos = new THREE.Vector3(8.6, 0, -9);
    for (let i = 0; i < 40; i++) { const m = new THREE.Mesh(cg, [coinM, faceM, faceM]); m.castShadow = m.receiveShadow = true; m.userData.home = new THREE.Vector3(this.stackPos.x + (rnd() - .5) * .14, .1 + i * .205, this.stackPos.z + (rnd() - .5) * .14); m.userData.rot = (rnd() - .5) * .5; s.add(m); this.coins.push(m); }
    // ---- split coconut (twist)
    const coco = this.coco = new THREE.Group(); coco.position.set(0, 0, 0); s.add(coco);
    const barkM = new THREE.MeshStandardMaterial({ map: barkMap(), bumpMap: barkMap(), bumpScale: 3, roughness: .9 });
    const fleshM = new THREE.MeshStandardMaterial({ color: '#FBF6EA', roughness: .55, bumpMap: riceBump(), bumpScale: .8 });
    const ringM = new THREE.MeshStandardMaterial({ color: '#E9D3C4', roughness: .6 });
    const prof = []; for (let i = 0; i <= 40; i++) { const u = i / 40; prof.push([Math.max(.05, Math.sin(Math.PI * Math.pow(u, .75)) * 2.1 * (1 - u * .35)), u * 22 - 11]); }
    this.halves = [[-3.2, 0, -1, .25], [3.4, .1, 1, -.2], [0, .4, 0, .05]].map(([x0, y0, sd, rz], i) => { const g = new THREE.Group();
      const body = new THREE.Mesh(lathe(prof.slice(0, i === 2 ? 23 : 41), 48), barkM); body.castShadow = true; g.add(body);
      if (i === 2) { const yc = prof[22][1], rc = prof[22][0]; const cap = new THREE.Mesh(new THREE.CircleGeometry(rc * .97, 48), fleshM); cap.rotation.x = -Math.PI / 2; cap.position.y = yc; g.add(cap);
        const ring = new THREE.Mesh(new THREE.RingGeometry(rc * .82, rc * .97, 48), ringM); ring.rotation.x = -Math.PI / 2; ring.position.y = yc + .01; g.add(ring); g.userData.cut = true; }
      g.rotation.set(0, i === 2 ? .9 : rz, Math.PI / 2); g.position.set(i === 2 ? 4 : x0 * .5, 2.2, i === 2 ? 3 : (i ? -1 : -4.5)); g.userData.sd = sd; g.userData.base = g.position.clone(); g.userData.rz = rz; coco.add(g); return g; });
    this.scratch = new THREE.Vector3();
  }
  // coin i is taken by event e (consecutive from the top of the stack); returns its flight progress
  update(t, S) {
    const L = this.layers, sp = S.explode || 0;
    L.forEach((m, i) => { const u = THREE.MathUtils.smoothstep(sp, (i % 12) * .03, .5 + (i % 12) * .03); m.position.copy(m.userData.base).addScaledVector(m.userData.dir, u * 2.0); });
    this.flakes.forEach((m, i) => { const u = THREE.MathUtils.smoothstep(sp, .3, .9); m.position.copy(m.userData.base); m.position.y += u * 4.5; });
    this.plate.visible = (S.plateShow ?? 1) > .01; this.plate.scale.setScalar(Math.max(.001, S.plateShow ?? 1));
    // coins
    let top = 40; const evs = (S.events || []).slice().sort((a, b) => a.t - b.t); const taken = [];
    evs.forEach(e => { for (let k = 0; k < e.n; k++) { top--; taken[top] = { e, k }; } });
    const glow = S.glow || 0; this.coinMats.forEach(m => m.emissiveIntensity = glow * .35);
    const tgt = { puttu: this.puttu.localToWorld(new THREE.Vector3(0, this.puttuH + 1, 0)), bowl: this.bowl.localToWorld(new THREE.Vector3(0, 3, 0)), off: new THREE.Vector3(-30, 6, 4) };
    const cs = S.coinsShow ?? 1;
    this.coins.forEach((m, i) => { const h = m.userData.home; m.visible = cs > .01; const tk = taken[i];
      if (!tk) { m.position.copy(h); m.rotation.set(0, m.userData.rot, 0); m.scale.setScalar(Math.max(.001, cs)); return; }
      const st = tk.e.t + tk.k * .07, u = Math.min(1, Math.max(0, (t - st) / .55));
      if (u <= 0) { m.position.copy(h); m.rotation.set(0, m.userData.rot, 0); m.scale.setScalar(Math.max(.001, cs)); return; }
      const to = tgt[tk.e.to] || tgt.off; const e = u * u * (3 - 2 * u);
      m.position.lerpVectors(h, to, e); m.position.y += Math.sin(u * Math.PI) * 9; m.rotation.set(u * 6, m.userData.rot, u * 3); m.scale.setScalar(Math.max(.001, (1 - u * u) * cs)); m.visible = u < 1 && cs > .01; });
    // coconut
    const cc = S.coconut || 0; this.coco.visible = cc > .01; const op = S.cocoOpen || 0;
    this.halves.forEach((g, i) => { g.scale.setScalar(Math.max(.001, cc)); g.position.copy(g.userData.base); if (g.userData.cut) { g.position.z += op * 5; g.position.y += op * 2; g.rotation.set(0, .9 + op * .5, Math.PI / 2 - op * .2); } });
    this.coco.rotation.y = .3 + (1 - op) * .15 * Math.sin(t * .6);
    // camera
    const a = (S.camA || 0) * Math.PI / 180, R = S.camR ?? 70, Hh = S.camH ?? 34, TY = S.camTY ?? 3, TX = S.camTX ?? 2;
    this.camera.position.set(TX + R * Math.sin(a), Hh, R * Math.cos(a)); this.camera.lookAt(TX, TY, 0);
    this.renderer.render(this.scene, this.camera);
  }
  anchor(name) { if (name === 'rice') return this.layers[5].localToWorld(new THREE.Vector3(0, 0, 0)); if (name === 'coco') return this.flakes[3].localToWorld(new THREE.Vector3(0, 0, 0));
    if (name === 'bowl') return this.bowl.localToWorld(new THREE.Vector3(4.6, 2.4, 0)); if (name === 'stack') return new THREE.Vector3(this.stackPos.x, (this.left ?? 40) * .205 + 1.2, this.stackPos.z); if (name === 'puttuTop') return this.puttu.localToWorld(new THREE.Vector3(0, this.puttuH, 0)); return new THREE.Vector3(); }
  project(v) { const p = v.clone().project(this.camera); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; }
}
