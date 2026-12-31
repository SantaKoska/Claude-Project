// thumsup3d.js - real 3D Thums Up (250 ml) and Campa Cola (200 ml) PET bottles, sugar cubes and a ₹1 coin stack for split EP30. Built from cola3d.js.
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
// generic label: navy band, lime stripe, plain text (no brand)
const labelMap = (big, small, bg, fg, stripe) => ctex(1536, 256, (x, w, h) => { x.fillStyle = bg; x.fillRect(0, 0, w, h); x.fillStyle = stripe; x.fillRect(0, 26, w, 16); x.fillRect(0, h - 42, w, 16);
  x.textAlign = 'center'; x.textBaseline = 'middle'; for (let k = 0; k < 3; k++) { const cx = w * (k + .5) / 3; x.fillStyle = fg; x.font = 'italic 900 84px Inter, sans-serif'; x.fillText(big, cx, h / 2 - 10); x.font = '700 30px Inter, sans-serif'; x.fillStyle = '#FFFFFF'; x.fillText(small, cx, h / 2 + 52); } }, true);
const sugarMap = () => ctex(256, 256, (x, w, h) => { x.fillStyle = '#F7F7F4'; x.fillRect(0, 0, w, h); for (let i = 0; i < 5000; i++) { const v = 200 + rnd() * 55 | 0; x.fillStyle = `rgba(${v},${v},${v - 4},.6)`; x.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 2, 1 + rnd() * 2); } }, true);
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

export class ThumsWorld {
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
    const pl = this.pl = new THREE.Mesh(lathe([[0, .25], [10.5, .25], [11.6, .5], [12.6, 1.3], [12.9, 1.35], [12.6, 1.05], [11.4, .25], [10.4, 0], [0, 0]]), steel); pl.castShadow = pl.receiveShadow = true; plate.add(pl);
    pl.visible = false;
    const puttu = this.puttu = new THREE.Group(); puttu.position.set(-1.5, 0, 1); plate.add(puttu);
    const prof = [[0, 0], [2.3, 0], [2.6, .25], [2.7, 1], [2.55, 2.2], [2.7, 3.4], [2.7, 7.6], [2.5, 8.6], [1.6, 10.6], [1.05, 12.2], [1.05, 13.0], [1.25, 13.1], [1.25, 13.3], [1.0, 13.35]];
    const petM = new THREE.MeshPhysicalMaterial({ color: '#FFFFFF', roughness: .04, metalness: 0, transparent: true, opacity: .28, clearcoat: 1, clearcoatRoughness: .05, side: THREE.DoubleSide, depthWrite: false });
    const bottle = this.bottle = new THREE.Mesh(lathe(prof, 72), petM); bottle.renderOrder = 2; puttu.add(bottle);
    const liqM = new THREE.MeshPhysicalMaterial({ color: '#3B1206', roughness: .12, clearcoat: 1, emissive: '#5A1A08', emissiveIntensity: .25 });
    const lp = prof.slice(0, 10).map(([r, y]) => [Math.max(.01, r - .14), Math.min(y, 11.2)]); lp.push([0, 11.2]);
    const liquid = this.liquid = new THREE.Mesh(lathe(lp, 64), liqM); liquid.castShadow = true; liquid.userData.base = new THREE.Vector3(); puttu.add(liquid);
    const capM = new THREE.MeshStandardMaterial({ color: '#E8ECF0', metalness: .3, roughness: .35 });
    const cap = this.cap = new THREE.Mesh(new THREE.CylinderGeometry(1.2, 1.2, 1.2, 40), capM); cap.position.y = 13.9; cap.castShadow = true; cap.userData.base = cap.position.clone(); puttu.add(cap);
    const lab = this.label = new THREE.Mesh(new THREE.CylinderGeometry(2.74, 2.74, 3.6, 72, 1, true), new THREE.MeshStandardMaterial({ map: labelMap('Thums Up', '250 ml', '#1446A0', '#FFFFFF', '#E11B22'), roughness: .35, side: THREE.DoubleSide })); lab.position.y = 5.5; lab.castShadow = true; lab.userData.base = lab.position.clone(); puttu.add(lab);
    // bubbles inside
    this.bubbles = []; const bM = new THREE.MeshStandardMaterial({ color: '#C89070', roughness: .1, transparent: true, opacity: .55 }); const bG = new THREE.SphereGeometry(.09, 8, 6);
    for (let i = 0; i < 70; i++) { const m = new THREE.Mesh(bG, bM); const a = rnd() * 7, rr = rnd() * 2.2; m.userData = { a, rr, ph: rnd(), sp: .6 + rnd() * .8 }; puttu.add(m); this.bubbles.push(m); }
    // six sugar cubes (≈ 25 g)
    const sM = new THREE.MeshStandardMaterial({ map: sugarMap(), bumpMap: sugarMap(), bumpScale: 2, roughness: .85 }); const cG = new THREE.BoxGeometry(1.5, 1.5, 1.5);
    this.cubes = []; [[0, 0, 0], [1.65, 0, .1], [3.3, 0, -.1], [.8, 1.55, 0], [2.45, 1.55, .05], [1.65, 3.1, 0]].forEach(([x, y, z], i) => { const m = new THREE.Mesh(cG, sM); m.castShadow = m.receiveShadow = true; m.rotation.y = (rnd() - .5) * .3; m.userData.base = new THREE.Vector3(4.2 + x, .75 + y, 2.5 + z); puttu.add(m); this.cubes.push(m); });
    // Campa Cola 200 ml (twist): a smaller copy with its own label
    const campa = this.campa = new THREE.Group(); campa.add(bottle.clone(), liquid.clone(), cap.clone());
    const cl = new THREE.Mesh(lab.geometry, new THREE.MeshStandardMaterial({ map: labelMap('Campa', '200 ml', '#D3121B', '#FFFFFF', '#FFFFFF'), roughness: .35, side: THREE.DoubleSide })); cl.position.y = 5.5; campa.add(cl);
    campa.scale.setScalar(.86); campa.position.set(5.2, 0, -1.2); campa.userData.base = campa.position.clone(); puttu.add(campa);
    this.layers = [liquid]; this.flakes = []; this.parts = [];
    this.puttuH = 13;
    const bowl = this.bowl = new THREE.Group(); bowl.position.set(7.2, .3, 3.2); bowl.scale.setScalar(.62); bowl.visible = false; plate.add(bowl);
    const bw = new THREE.Mesh(lathe([[0, 0], [2.6, 0], [3.8, .6], [4.6, 2.6], [4.75, 2.7], [4.5, 2.6], [3.6, .75], [2.4, .25], [0, .25]]), steel); bw.castShadow = bw.receiveShadow = true; bowl.add(bw);
    const cur = new THREE.Mesh(new THREE.CircleGeometry(4.3, 64), new THREE.MeshStandardMaterial({ map: oilMap(), roughness: .08, metalness: 0, color: '#FFFFFF' })); cur.rotation.x = -Math.PI / 2; cur.position.y = 2.15; bowl.add(cur);
    this.peas = [];
    // ---- ₹1 coin stack (50 coins)
    const coinM = new THREE.MeshStandardMaterial({ color: '#E3E5E8', metalness: 1, roughness: .28, roughnessMap: brushed(), emissive: '#C8F53A', emissiveIntensity: 0 });
    const faceM = new THREE.MeshStandardMaterial({ color: '#E8EAEE', metalness: 1, roughness: .3, bumpMap: coinFace(), bumpScale: 1.5, emissive: '#C8F53A', emissiveIntensity: 0 });
    this.coinMats = [coinM, faceM];
    const cg = new THREE.CylinderGeometry(1.35, 1.35, .2, 48); this.coins = []; this.stackPos = new THREE.Vector3(-6.2, 0, -4);
    for (let i = 0; i < 20; i++) { const m = new THREE.Mesh(cg, [coinM, faceM, faceM]); m.castShadow = m.receiveShadow = true; m.userData.home = new THREE.Vector3(this.stackPos.x + (rnd() - .5) * .14, .1 + i * .205, this.stackPos.z + (rnd() - .5) * .14); m.userData.rot = (rnd() - .5) * .5; s.add(m); this.coins.push(m); }
    // ---- split coconut (twist)
    const coco = this.coco = new THREE.Group(); coco.position.set(0, 0, 0); s.add(coco);
    this.halves = [];
    this.scratch = new THREE.Vector3();
  }
  // coin i is taken by event e (consecutive from the top of the stack); returns its flight progress
  update(t, S) {
    const L = this.layers, sp = S.explode || 0;
    const u1 = THREE.MathUtils.smoothstep(sp, 0, .45), u2 = THREE.MathUtils.smoothstep(sp, .15, .7), u3 = THREE.MathUtils.smoothstep(sp, .3, .95);
    this.cap.position.copy(this.cap.userData.base); this.cap.position.y += u1 * 2.4; this.cap.rotation.y = u1 * 4;
    this.label.position.copy(this.label.userData.base); this.label.position.y += u2 * 3.2; this.label.scale.setScalar(1 + u2 * .12);
    this.liquid.position.set(-u3 * 0, u3 * 1.2, 0);
    this.cubes.forEach((m, i) => { const u = THREE.MathUtils.smoothstep(S.sugar ?? sp, i * .08, .45 + i * .08); m.visible = u > .01; m.scale.setScalar(Math.max(.001, u)); m.position.copy(m.userData.base); m.position.y += (1 - u) * 6; });
    this.bubbles.forEach(m => { const d = m.userData, f = (t * d.sp * .25 + d.ph) % 1; m.position.set(Math.cos(d.a + t * .3) * d.rr, .6 + f * 9.8 + u3 * 1.2, Math.sin(d.a + t * .3) * d.rr); });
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
    this.coco.visible = false; const ca = S.campa || 0; this.campa.visible = ca > .01; this.campa.scale.setScalar(Math.max(.001, ca) * .86); this.campa.position.copy(this.campa.userData.base); this.campa.position.y = (1 - ca) * -2;
    // camera
    const a = (S.camA || 0) * Math.PI / 180, R = S.camR ?? 70, Hh = S.camH ?? 34, TY = S.camTY ?? 3, TX = S.camTX ?? 2;
    this.camera.position.set(TX + R * Math.sin(a), Hh, R * Math.cos(a)); this.camera.lookAt(TX, TY, 0);
    this.renderer.render(this.scene, this.camera);
  }
  anchor(name) { const P = (o, x, y, z) => o.localToWorld(new THREE.Vector3(x, y, z));
    if (name === 'rice') return P(this.cubes[2], .75, 0, 0); if (name === 'coco') return P(this.label, -2.7, .8, 0); if (name === 'bowl') return P(this.label, 2.7, -.8, 0); if (name === 'cap') return P(this.cap, 1.2, 0, 0); if (name === 'campa') return P(this.campa.children[3], 2.7, 0, 0);
    if (name === 'stack') return new THREE.Vector3(this.stackPos.x, (this.left ?? 20) * .205 + 1.2, this.stackPos.z); if (name === 'puttuTop') return P(this.bottle, -2.6, 2, 0); return new THREE.Vector3(); }
  project(v) { const p = v.clone().project(this.camera); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; }
}
