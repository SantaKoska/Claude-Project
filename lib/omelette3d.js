// omelette3d.js - real 3D thattukada omelette on a steel plate, an oil bowl, a ₹1 coin stack, an egg tray and maize cobs for split EP29. Built from kappa3d.js.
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
// omelette: egg yellow, golden-brown fried patches
const omMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#F4CB4E'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 160; i++) { x.fillStyle = `rgba(${190 + rnd() * 40 | 0},${120 + rnd() * 40 | 0},${30 + rnd() * 20 | 0},${.12 + rnd() * .25})`; x.beginPath(); x.ellipse(rnd() * w, rnd() * h, 8 + rnd() * 40, 6 + rnd() * 26, rnd() * 3, 0, 7); x.fill(); }
  for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(255,236,150,${.2 + rnd() * .3})`; x.beginPath(); x.arc(rnd() * w, rnd() * h, 2 + rnd() * 7, 0, 7); x.fill(); } }, true);
const omBump = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#777'; x.fillRect(0, 0, w, h); for (let i = 0; i < 2200; i++) { const v = 70 + rnd() * 160 | 0; x.fillStyle = `rgba(${v},${v},${v},.35)`; x.beginPath(); x.arc(rnd() * w, rnd() * h, 2 + rnd() * 9, 0, 7); x.fill(); } });
const pulpMap = () => ctex(512, 512, (x, w, h) => { x.fillStyle = '#B9A88E'; x.fillRect(0, 0, w, h); for (let i = 0; i < 6000; i++) { const v = rnd(); x.fillStyle = `rgba(${150 + v * 60 | 0},${135 + v * 55 | 0},${110 + v * 45 | 0},.5)`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 3, 1 + rnd() * 3); } }, true);
const cornMap = () => ctex(256, 512, (x, w, h) => { x.fillStyle = '#B57E12'; x.fillRect(0, 0, w, h); for (let r = 0; r < 32; r++) for (let c = 0; c < 14; c++) { const g = x.createRadialGradient(c * 18.3 + 9, r * 16 + 7, 1, c * 18.3 + 9, r * 16 + 8, 10); g.addColorStop(0, '#FFD34A'); g.addColorStop(1, '#D99A1A'); x.fillStyle = g; x.beginPath(); x.ellipse(c * 18.3 + 9, r * 16 + 8, 8.2, 7.2, 0, 0, 7); x.fill(); } }, true, 1, 1);
const oilMap = () => ctex(256, 256, (x, w, h) => { const g = x.createRadialGradient(w * .4, h * .4, 5, w / 2, h / 2, w / 2); g.addColorStop(0, '#FFE9A0'); g.addColorStop(1, '#D9A830'); x.fillStyle = g; x.fillRect(0, 0, w, h); }, true);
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

export class OmeletteWorld {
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
    const puttu = this.puttu = new THREE.Group(); puttu.position.set(-2.6, .3, 1); plate.add(puttu);
    const omM = new THREE.MeshStandardMaterial({ map: omMap(), bumpMap: omBump(), bumpScale: 2.5, roughness: .48, color: '#FFFFFF', side: THREE.DoubleSide });
    const og = new THREE.RingGeometry(.001, 1, 120, 30); { const p = og.attributes.position; for (let v = 0; v < p.count; v++) { const X = p.getX(v), Y = p.getY(v), rr = Math.hypot(X, Y), an = Math.atan2(Y, X);
      const R0 = 6.4 * (1 + .05 * Math.sin(an * 5 + 1) + .03 * Math.sin(an * 11)), k = rr * R0; p.setXYZ(v, Math.cos(an) * k * 1.15, Math.sin(an) * k * .92, (1 - rr * rr) * .9 + .12 * Math.sin(X * 9) * Math.cos(Y * 7) - (rr > .92 ? (rr - .92) * 4 : 0)); } og.computeVertexNormals(); }
    const omelet = this.omelet = new THREE.Mesh(og, omM); omelet.rotation.x = -Math.PI / 2; omelet.position.y = .35; omelet.castShadow = omelet.receiveShadow = true; puttu.add(omelet);
    this.layers = [omelet];
    const onM = new THREE.MeshStandardMaterial({ color: '#C98BB0', roughness: .35, transparent: true, opacity: .92 }), onW = new THREE.MeshStandardMaterial({ color: '#F3E6EE', roughness: .35 });
    const leafM = new THREE.MeshStandardMaterial({ color: '#2F6B1E', roughness: .5 }), chiliM = new THREE.MeshStandardMaterial({ color: '#4E9A22', roughness: .35 });
    const top = (rr) => .35 + (1 - (rr / 6.4) ** 2) * .9 + .12;
    this.flakes = []; const add = (m, rr, a) => { m.position.set(Math.cos(a) * rr * 1.1, top(rr), Math.sin(a) * rr * .9); m.userData = { base: m.position.clone() }; m.castShadow = true; puttu.add(m); this.flakes.push(m); };
    for (let i = 0; i < 70; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(.36, .12, .3), rnd() < .6 ? onM : onW); m.rotation.set(rnd() * .4, rnd() * 3, rnd() * .4); add(m, Math.sqrt(rnd()) * 5.3, rnd() * 7); }
    for (let i = 0; i < 16; i++) { const m = new THREE.Mesh(new THREE.TorusGeometry(.3, .1, 8, 16), chiliM); m.rotation.set(Math.PI / 2 + (rnd() - .5) * .5, 0, rnd()); add(m, Math.sqrt(rnd()) * 5, rnd() * 7); }
    for (let i = 0; i < 7; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 8), leafM); m.scale.set(.8, .05, .34); m.rotation.y = rnd() * 3; add(m, Math.sqrt(rnd()) * 4.6, rnd() * 7); }
    // whole ingredients that rise out of the omelette in the split
    const shellM = this.shellM = new THREE.MeshStandardMaterial({ color: '#F7F1E6', roughness: .42, bumpMap: omBump(), bumpScale: .3 });
    const ep = []; for (let i = 0; i <= 32; i++) { const u = i / 32, y = -Math.cos(Math.PI * u); ep.push([Math.max(.001, Math.sin(Math.PI * u) * (1 - .14 * y)) * 1.5, y * 2]); }
    this.eggG = lathe(ep, 48);
    const egg = this.egg = new THREE.Mesh(this.eggG, shellM); egg.castShadow = true; egg.userData.base = new THREE.Vector3(-2.2, 9.5, 1); puttu.add(egg);
    const onion = this.onion = new THREE.Group(); const oh = new THREE.Mesh(new THREE.SphereGeometry(1.7, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2), onM); onion.add(oh);
    for (let k = 0; k < 5; k++) { const rg = new THREE.Mesh(new THREE.RingGeometry(.3 * k + .15, .3 * k + .27, 40), onW); rg.rotation.x = -Math.PI / 2; rg.position.y = .01; onion.add(rg); }
    onion.rotation.x = .9; onion.userData.base = new THREE.Vector3(2.8, 8.6, 1.5); puttu.add(onion);
    const cc = new THREE.CatmullRomCurve3([new THREE.Vector3(-2.2, 0, 0), new THREE.Vector3(-.8, .4, 0), new THREE.Vector3(.8, .3, 0), new THREE.Vector3(2.2, -.4, 0)]);
    const chili = this.chili = new THREE.Mesh(new THREE.TubeGeometry(cc, 40, .34, 14), chiliM); chili.userData.base = new THREE.Vector3(.3, 12.4, 1.2); chili.rotation.z = .2; puttu.add(chili);
    this.parts = [egg, onion, chili];
    this.puttuH = 2;
    const bowl = this.bowl = new THREE.Group(); bowl.position.set(7.2, .3, 3.2); bowl.scale.setScalar(.62); plate.add(bowl);
    const bw = new THREE.Mesh(lathe([[0, 0], [2.6, 0], [3.8, .6], [4.6, 2.6], [4.75, 2.7], [4.5, 2.6], [3.6, .75], [2.4, .25], [0, .25]]), steel); bw.castShadow = bw.receiveShadow = true; bowl.add(bw);
    const cur = new THREE.Mesh(new THREE.CircleGeometry(4.3, 64), new THREE.MeshStandardMaterial({ map: oilMap(), roughness: .08, metalness: 0, color: '#FFFFFF' })); cur.rotation.x = -Math.PI / 2; cur.position.y = 2.15; bowl.add(cur);
    this.peas = [];
    // ---- ₹1 coin stack (50 coins)
    const coinM = new THREE.MeshStandardMaterial({ color: '#E3E5E8', metalness: 1, roughness: .28, roughnessMap: brushed(), emissive: '#C8F53A', emissiveIntensity: 0 });
    const faceM = new THREE.MeshStandardMaterial({ color: '#E8EAEE', metalness: 1, roughness: .3, bumpMap: coinFace(), bumpScale: 1.5, emissive: '#C8F53A', emissiveIntensity: 0 });
    this.coinMats = [coinM, faceM];
    const cg = new THREE.CylinderGeometry(1.35, 1.35, .2, 48); this.coins = []; this.stackPos = new THREE.Vector3(6.5, 0, -8);
    for (let i = 0; i < 20; i++) { const m = new THREE.Mesh(cg, [coinM, faceM, faceM]); m.castShadow = m.receiveShadow = true; m.userData.home = new THREE.Vector3(this.stackPos.x + (rnd() - .5) * .14, .1 + i * .205, this.stackPos.z + (rnd() - .5) * .14); m.userData.rot = (rnd() - .5) * .5; s.add(m); this.coins.push(m); }
    // ---- split coconut (twist)
    const coco = this.coco = new THREE.Group(); coco.position.set(0, 0, 0); s.add(coco);
    const pulpM = new THREE.MeshStandardMaterial({ map: pulpMap(), roughness: 1, bumpMap: pulpMap(), bumpScale: 2 });
    const tray = new THREE.Group(); const base = new THREE.Mesh(new THREE.BoxGeometry(16, .8, 13.4), pulpM); base.position.y = .4; base.castShadow = base.receiveShadow = true; tray.add(base);
    const cupG = lathe([[0, 0], [1.25, .2], [1.35, 1.2], [1.2, 1.25], [1.1, .3], [0, .2]], 24);
    for (let i = 0; i < 6; i++) for (let j = 0; j < 5; j++) { const x = -6.6 + i * 2.64, z = -5.3 + j * 2.64; const c = new THREE.Mesh(cupG, pulpM); c.position.set(x, .8, z); c.receiveShadow = true; tray.add(c);
      const e = new THREE.Mesh(this.eggG, shellM); e.scale.setScalar(.62); e.position.set(x, 1.95, z); e.rotation.set((rnd() - .5) * .15, rnd() * 3, (rnd() - .5) * .15); e.castShadow = true; tray.add(e); }
    tray.position.set(-3.2, 0, 0); tray.rotation.y = -.12;
    const cornM = new THREE.MeshStandardMaterial({ map: cornMap(), bumpMap: cornMap(), bumpScale: 3, roughness: .45 }), huskM = new THREE.MeshStandardMaterial({ color: '#D8C690', roughness: .8, side: THREE.DoubleSide });
    const corn = new THREE.Group(); const cp = []; for (let i = 0; i <= 30; i++) { const u = i / 30; cp.push([Math.max(.05, Math.sin(Math.PI * Math.pow(u, .6)) * 1.6 * (1 - u * .3)), u * 11]); }
    [[0, 0, 0], [3.2, .2, 1.4]].forEach(([x, y, z], i) => { const cb = new THREE.Mesh(lathe(cp, 40), cornM); cb.castShadow = true; const g = new THREE.Group(); g.add(cb);
      const hk = new THREE.Mesh(new THREE.SphereGeometry(1.8, 16, 12, 0, 2.2, 0, Math.PI / 2.2), huskM); hk.scale.set(1, 2.4, 1); hk.position.y = -.5; g.add(hk);
      g.rotation.set(0, i * .6, Math.PI / 2 + .1); g.position.set(x, 1.8 + y, z); corn.add(g); });
    corn.position.set(11.2, 0, 3.5);
    this.halves = [tray, corn]; tray.userData.base = tray.position.clone(); corn.userData.base = corn.position.clone(); coco.add(tray); coco.add(corn);
    this.scratch = new THREE.Vector3();
  }
  // coin i is taken by event e (consecutive from the top of the stack); returns its flight progress
  update(t, S) {
    const L = this.layers, sp = S.explode || 0;
    const ue = THREE.MathUtils.smoothstep(sp, 0, .7); this.omelet.position.y = .35 + ue * 1.6; this.omelet.rotation.z = ue * .25;
    this.flakes.forEach(m => { m.position.copy(m.userData.base); m.position.y += ue * 1.6 + THREE.MathUtils.smoothstep(sp, .25, .9) * 2.2; });
    this.parts.forEach((m, i) => { const u = THREE.MathUtils.smoothstep(sp, .15 + i * .12, .6 + i * .12); m.visible = u > .01; m.scale.setScalar(Math.max(.001, u)); m.position.copy(m.userData.base); m.position.y -= (1 - u) * 5; m.rotation.y = t * .5 + i; });
    this.plate.visible = (S.plateShow ?? 1) > .01; this.plate.scale.setScalar(Math.max(.001, S.plateShow ?? 1));
    // coins
    let top = 20; const evs = (S.events || []).slice().sort((a, b) => a.t - b.t); const taken = [];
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
    const [tray, corn] = this.halves; tray.scale.setScalar(Math.max(.001, cc)); corn.scale.setScalar(Math.max(.001, THREE.MathUtils.smoothstep(op, 0, .6)) * Math.max(.001, cc)); corn.visible = op > .01;
    tray.position.copy(tray.userData.base); tray.position.x -= op * 2.2;
    this.coco.rotation.y = .1 * Math.sin(t * .4);
    // camera
    const a = (S.camA || 0) * Math.PI / 180, R = S.camR ?? 70, Hh = S.camH ?? 34, TY = S.camTY ?? 3, TX = S.camTX ?? 2;
    this.camera.position.set(TX + R * Math.sin(a), Hh, R * Math.cos(a)); this.camera.lookAt(TX, TY, 0);
    this.renderer.render(this.scene, this.camera);
  }
  anchor(name) { if (name === 'rice') return this.egg.localToWorld(new THREE.Vector3(-1.5, 0, 0)); if (name === 'coco') return this.onion.localToWorld(new THREE.Vector3(1.6, 0, 0)); if (name === 'chili') return this.chili.localToWorld(new THREE.Vector3(2.2, -.4, 0));
    if (name === 'bowl') return this.bowl.localToWorld(new THREE.Vector3(4.6, 2.4, 0)); if (name === 'stack') return new THREE.Vector3(this.stackPos.x, (this.left ?? 20) * .205 + 1.2, this.stackPos.z); if (name === 'puttuTop') return this.puttu.localToWorld(new THREE.Vector3(-5, .6, 3)); return new THREE.Vector3(); }
  project(v) { const p = v.clone().project(this.camera); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; }
}
