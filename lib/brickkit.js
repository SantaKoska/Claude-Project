// brickkit.js - a toy-brick stop-motion kit (ES module, three r186). Our own generic building-brick look:
// studded plastic bricks and plates, blocky toy figures of our own design (not a copy of any brand's figure),
// a tabletop diorama under soft studio light, time on twos (12 poses a second) and a tilt-shift macro lens (lib/claypost.js, MIT).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { clayLens } from './claypost.js';

export const U = 1, PLATE = .4, BRICK = 1.2, STUD_R = .3, STUD_H = .18;   // 1 unit = one stud pitch
const TAU = Math.PI * 2;
export const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
export const lerp = (a, b, u) => a + (b - a) * u;
export const rng = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
export const onTwos = (t, fps = 12) => Math.floor(t * fps + 1e-6) / fps;    // stop-motion time

const MATS = new Map();
export function plastic(color, o = {}) {
  const k = color + JSON.stringify(o); if (MATS.has(k)) return MATS.get(k);
  const m = new THREE.MeshPhysicalMaterial({ color, roughness: o.rough ?? .3, metalness: o.metal ?? 0, clearcoat: o.coat ?? .7, clearcoatRoughness: .22,
    transparent: !!o.opacity, opacity: o.opacity ?? 1, emissive: o.emissive || '#000000', emissiveIntensity: o.ei ?? 1, map: o.map || null });
  MATS.set(k, m); return m;
}
const studGeo = new THREE.CylinderGeometry(STUD_R, STUD_R, STUD_H, 20); studGeo.translate(0, STUD_H / 2, 0);
const boxCache = new Map();
const rbox = (w, h, d, r = .06) => { const k = [w, h, d, r].join(); if (!boxCache.has(k)) boxCache.set(k, new RoundedBoxGeometry(w, h, d, 3, r)); return boxCache.get(k); };

// a brick or plate w x d studs, h high, origin at the bottom centre; studs on top unless smooth (a tile)
export function brick(w, d, h, color, o = {}) {
  const G = new THREE.Group(), mat = plastic(color, o);
  const b = new THREE.Mesh(rbox(w * U - .04, h - .02, d * U - .04, Math.min(.08, h * .2)), mat); b.position.y = h / 2; G.add(b);
  if (!o.smooth) { const n = w * d, s = new THREE.InstancedMesh(studGeo, mat, n), M = new THREE.Matrix4(); let i = 0;
    for (let x = 0; x < w; x++) for (let z = 0; z < d; z++) { M.makeTranslation((x - (w - 1) / 2) * U, h, (z - (d - 1) / 2) * U); s.setMatrixAt(i++, M); }
    G.add(s); }
  G.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return G;
}
// a studded ground plate: heightmap of plate layers (hFn(x,z) -> layers), colour by layer
export function terrain(nx, nz, hFn, colFn) {
  const G = new THREE.Group(), cols = new Map();
  for (let x = 0; x < nx; x++) for (let z = 0; z < nz; z++) { const X = x - nx / 2 + .5, Z = z - nz / 2 + .5, n = Math.max(1, hFn(X, Z) | 0), c = colFn(X, Z, n); if (!cols.has(c)) cols.set(c, []); cols.get(c).push([X, Z, n]); }
  const M = new THREE.Matrix4(), S = new THREE.Vector3(), P = new THREE.Vector3(), Q = new THREE.Quaternion(), col = rbox(U - .03, 1, U - .03, .05);
  cols.forEach((list, c) => { const mat = plastic(c, { coat: .5, rough: .38 });
    const box = new THREE.InstancedMesh(col, mat, list.length), st = new THREE.InstancedMesh(studGeo, mat, list.length);
    list.forEach(([X, Z, n], i) => { const h = n * PLATE; M.compose(P.set(X, h / 2, Z), Q, S.set(1, h, 1)); box.setMatrixAt(i, M); M.makeTranslation(X, h, Z); st.setMatrixAt(i, M); });
    [box, st].forEach(m => { m.castShadow = true; m.receiveShadow = true; G.add(m); }); });
  G.userData.top = (X, Z) => Math.max(1, hFn(Math.round(X - .5) + .5, Math.round(Z - .5) + .5) | 0) * PLATE + STUD_H * 0;
  return G;
}
// a brick-built pine: stacked square plates shrinking upward, with white snow plates on top of each tier
export function pine(h = 6, snow = true, green = '#1f5a34') {
  const G = new THREE.Group(); G.add(brick(1, 1, BRICK * 2, '#5a3a22'));
  let y = BRICK * 2; for (let i = 0; i < h; i++) { const s = Math.max(1, Math.round((h - i) * .9)); const p = brick(s, s, PLATE, green, { smooth: false }); p.position.y = y; G.add(p);
    if (snow && i % 2 === 1) { const sp = brick(Math.max(1, s - 1), Math.max(1, s - 1), PLATE, '#f4f7fb'); sp.position.y = y + PLATE; G.add(sp); y += PLATE; } y += PLATE * 1.5; }
  const top = brick(1, 1, PLATE, snow ? '#f4f7fb' : green); top.position.y = y; G.add(top); return G;
}
export function rock(seed, color = '#7b7e83') { const r = rng(seed), G = new THREE.Group();
  for (let i = 0; i < 4; i++) { const w = 1 + (r() * 2 | 0), d = 1 + (r() * 2 | 0), b = brick(w, d, BRICK * (r() < .5 ? 1 : 2 / 3), i % 2 ? color : '#676a70'); b.position.set((r() - .5) * 1.5, i < 2 ? 0 : BRICK * .8, (r() - .5) * 1.5); G.add(b); } return G; }

// ------------------------------------------------------------------ our toy figure ("brickling"): cube head with a printed face, block body
function faceTex(o) { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); g.fillStyle = o.skin; g.fillRect(0, 0, 256, 256);
  g.fillStyle = '#16120f'; const ey = o.mood === 'sad' ? 120 : 112; [[86, ey], [170, ey]].forEach(([x, y]) => { g.beginPath(); g.ellipse(x, y, 13, 18, 0, 0, TAU); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 4, y - 6, 4, 0, TAU); g.fill(); g.fillStyle = '#16120f'; });
  g.lineWidth = 9; g.lineCap = 'round'; g.strokeStyle = '#2a1d14';
  const br = o.mood === 'angry' ? [[60, 72, 106, 86], [196, 72, 150, 86]] : o.mood === 'sad' ? [[62, 86, 106, 74], [194, 86, 150, 74]] : [[62, 80, 106, 76], [150, 76, 194, 80]];
  br.forEach(([a, b, c2, d]) => { g.beginPath(); g.moveTo(a, b); g.lineTo(c2, d); g.stroke(); });
  g.lineWidth = 7; g.beginPath(); if (o.mood === 'sad') g.arc(128, 196, 22, 1.15 * Math.PI, 1.85 * Math.PI); else if (o.mood === 'angry') { g.moveTo(104, 178); g.lineTo(152, 178); } else g.arc(128, 160, 24, .15 * Math.PI, .85 * Math.PI); g.stroke();
  if (o.beard) { g.fillStyle = o.beard; g.beginPath(); g.moveTo(30, 150); g.quadraticCurveTo(128, 280, 226, 150); g.lineTo(226, 256); g.lineTo(30, 256); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }

export class Figure {
  constructor(o = {}) {
    this.o = o = Object.assign({ skin: '#f0c493', shirt: '#7a4b2c', pants: '#3b3a40', hair: '#3a2a1e', hat: null, scale: 1, mood: 'calm' }, o);
    const R = this.root = new THREE.Group(), P = this.parts = {};
    const sk = plastic(o.skin), sh = plastic(o.shirt), pa = plastic(o.pants);
    // hips + legs (pivot at hip)
    P.hips = new THREE.Group(); P.hips.position.y = 1.5; R.add(P.hips);
    const hipBlock = new THREE.Mesh(rbox(1.5, .35, .8), pa); hipBlock.position.y = .05; P.hips.add(hipBlock);
    [-1, 1].forEach(s => { const leg = new THREE.Group(); leg.position.set(s * .38, 0, 0); const m = new THREE.Mesh(rbox(.7, 1.45, .78), pa); m.position.y = -.72; leg.add(m);
      const foot = new THREE.Mesh(rbox(.72, .3, .95), plastic(o.boots || '#2b211b')); foot.position.set(0, -1.35, .08); leg.add(foot); P.hips.add(leg); P[s < 0 ? 'legL' : 'legR'] = leg; });
    // torso (tapered block) + arms (pivot at shoulder)
    P.torso = new THREE.Group(); P.torso.position.y = .2; P.hips.add(P.torso);
    const tg = new THREE.CylinderGeometry(.62, .78, 1.55, 4, 1); tg.rotateY(Math.PI / 4); tg.scale(1.1, 1, .62); const torso = new THREE.Mesh(tg, sh); torso.position.y = .78; P.torso.add(torso);
    if (o.belt) { const b = new THREE.Mesh(rbox(1.62, .16, .9), plastic(o.belt)); b.position.y = .12; P.torso.add(b); }
    [-1, 1].forEach(s => { const arm = new THREE.Group(); arm.position.set(s * .86, 1.42, 0); const up = new THREE.Mesh(rbox(.42, 1.2, .46), sh); up.position.y = -.55; arm.add(up);
      const hand = new THREE.Mesh(rbox(.42, .36, .46, .12), sk); hand.position.y = -1.28; arm.add(hand); arm.userData.hand = hand; P.torso.add(arm); P[s < 0 ? 'armL' : 'armR'] = arm; });
    // neck + head (cube with printed face) + hair / hood
    P.head = new THREE.Group(); P.head.position.y = 1.62; P.torso.add(P.head);
    const neck = new THREE.Mesh(new THREE.CylinderGeometry(.22, .22, .18, 16), sk); neck.position.y = .05; P.head.add(neck);
    const ft = faceTex(o), fm = new THREE.MeshPhysicalMaterial({ map: ft, roughness: .3, clearcoat: .7, clearcoatRoughness: .22 });
    const headMats = [sk, sk, sk, sk, fm, sk]; const head = new THREE.Mesh(rbox(1.05, 1.0, 1.0, .14), headMats); head.position.y = .64; P.head.add(head); P.face = head;
    if (o.hood) { const hm = plastic(o.hood); const hood = new THREE.Mesh(rbox(1.25, .55, 1.2, .2), hm); hood.position.set(0, 1.2, -.05); P.head.add(hood);
      const back = new THREE.Mesh(rbox(1.25, 1.05, .32, .14), hm); back.position.set(0, .7, -.52); P.head.add(back);
      [-1, 1].forEach(s => { const side = new THREE.Mesh(rbox(.14, .9, 1.0, .06), hm); side.position.set(s * .6, .74, -.04); P.head.add(side); }); }
    else if (o.hair) { const hair = new THREE.Mesh(rbox(1.12, .32, 1.08, .12), plastic(o.hair)); hair.position.y = 1.2; P.head.add(hair);
      const hb = new THREE.Mesh(rbox(1.12, .6, .2, .08), plastic(o.hair)); hb.position.set(0, .95, -.48); P.head.add(hb); if (o.longHair) { hb.scale.y = 2; hb.position.y = .7; } }
    if (o.scarf) { const sm2 = plastic(o.scarf, { coat: .3, rough: .6 }); const ring = new THREE.Mesh(new THREE.TorusGeometry(.42, .14, 8, 4), sm2); ring.rotation.set(Math.PI / 2, 0, Math.PI / 4); ring.scale.set(1.2, .9, 1); ring.position.y = 1.58; P.torso.add(ring);
      P.tail = new THREE.Group(); P.tail.position.set(.25, 1.55, -.45); P.torso.add(P.tail); let prev = P.tail;
      for (let i = 0; i < 6; i++) { const seg = new THREE.Group(); seg.position.y = i ? -.32 : 0; const m = new THREE.Mesh(rbox(.34, .34, .1, .04), sm2); m.position.y = -.16; seg.add(m); prev.add(seg); prev = seg; (P.tailSegs = P.tailSegs || []).push(seg); } }
    R.scale.setScalar(o.scale); R.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  }
  // poses (all angles in radians); call one per frame with stop-motion time
  reset() { const P = this.parts; ['legL', 'legR', 'armL', 'armR'].forEach(k => P[k].rotation.set(0, 0, 0)); P.torso.rotation.set(0, 0, 0); P.head.rotation.set(0, 0, 0); P.hips.position.y = 1.5; }
  walk(ph, amp = .5) { this.reset(); const P = this.parts, s = Math.sin(ph * TAU); P.legL.rotation.x = s * amp; P.legR.rotation.x = -s * amp; P.armL.rotation.x = -s * amp * .8; P.armR.rotation.x = s * amp * .8; P.hips.position.y = 1.5 + Math.abs(Math.cos(ph * TAU)) * .08; }
  trudge(ph) { this.walk(ph, .35); const P = this.parts; P.torso.rotation.x = .28; P.head.rotation.x = -.15; P.armL.rotation.x += -.3; P.armR.rotation.x += -.3; }
  wind(t, k = 1) { const T = this.parts.tailSegs; if (!T) return; T.forEach((s, i) => { s.rotation.x = (i ? .25 : 1.25) * k + Math.sin(t * 9 + i) * .18 * k; s.rotation.z = Math.sin(t * 7 + i * 1.3) * .1 * k; }); }
}

// the ten-ton blade, brick-built: a long dark slab with studs down the fuller, a gold guard, a wrapped grip
export function bigBlade(o = {}) {
  const G = new THREE.Group(), steel = '#3d4148';
  const bl = new THREE.Group(); G.add(bl);
  for (let i = 0; i < 7; i++) { const w = i === 6 ? 1 : 2; const b = brick(w, 1, PLATE * 1.2, i === 6 ? '#4a4f57' : steel, { metal: .55, rough: .35 }); b.rotation.x = -Math.PI / 2; b.position.set(0, .6 + i * U, 0); bl.add(b); }
  const tip = new THREE.Mesh(new THREE.ConeGeometry(.72, 1.3, 4), plastic('#4a4f57', { metal: .55, rough: .35 })); tip.rotation.y = Math.PI / 4; tip.scale.z = .3; tip.position.y = 7.6; bl.add(tip);
  const guard = brick(4, 1, PLATE * 1.5, '#c9962c', { metal: .7, rough: .3 }); guard.position.y = -.25; guard.rotation.x = -Math.PI / 2; G.add(guard);
  const grip = new THREE.Mesh(new THREE.CylinderGeometry(.28, .28, 2.2, 12), plastic('#4a2a18', { rough: .6 })); grip.position.y = -1.4; G.add(grip);
  const pom = new THREE.Mesh(new THREE.SphereGeometry(.42, 16, 12), plastic('#c9962c', { metal: .7, rough: .3 })); pom.position.y = -2.6; G.add(pom);
  if (o.letters) { const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'); g.font = '700 84px Georgia'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#e8c875'; g.fillText('M.Y.', 128, 66);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const p = new THREE.Mesh(new THREE.PlaneGeometry(1.8, .9), new THREE.MeshPhysicalMaterial({ map: t, transparent: true, metalness: .6, roughness: .3, clearcoat: 1 })); p.position.set(0, 1.6, .5); p.rotation.z = Math.PI / 2; G.add(p); }
  G.traverse(m => { if (m.isMesh) { m.castShadow = true; } }); return G;   // origin at the guard, blade along +y (about 8 studs)
}
// falling snow: little round white plates, deterministic
export function snow(n, box, seed) {
  const r = rng(seed), g = new THREE.CylinderGeometry(.16, .16, .08, 10), m = new THREE.InstancedMesh(g, plastic('#ffffff', { coat: .4, rough: .4 }), n);
  m.userData = { base: Array.from({ length: n }, () => [r() * box[0], r() * box[1], r() * box[2], r() * TAU, .6 + r() * .8]), box }; m.frustumCulled = false; return m;
}
export function snowAt(m, t, wind = [-2.5, -2.2, .6], c = [0, 0, 0]) { const { base, box } = m.userData, M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(1, 1, 1), P = new THREE.Vector3();
  base.forEach(([x, y, z, a, sp], i) => { const X = ((x + wind[0] * t * sp) % box[0] + box[0]) % box[0] - box[0] / 2, Y = ((y + wind[1] * t * sp) % box[1] + box[1]) % box[1], Z = ((z + wind[2] * t * sp) % box[2] + box[2]) % box[2] - box[2] / 2;
    Q.setFromEuler(E.set(a + t * sp * 2, a, t * sp)); M.compose(P.set(c[0] + X, c[1] + Y, c[2] + Z), Q, S); m.setMatrixAt(i, M); }); m.instanceMatrix.needsUpdate = true; }

// the stage: renderer, soft studio light, a room environment for plastic reflections, the macro lens
export class Stage {
  constructor(canvas, o = {}) {
    const W = o.w || 1080, H = o.h || 1920; this.W = W; this.H = H;
    const r = this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true }); r.setPixelRatio(1); r.setSize(W, H, false);
    r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = o.exposure ?? 1; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
    const s = this.scene = new THREE.Scene(); s.background = new THREE.Color(o.bg || '#9fb3c8'); if (o.fog) s.fog = new THREE.Fog(o.fog[0], o.fog[1], o.fog[2]);
    s.environment = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = o.env ?? .55;
    this.camera = new THREE.PerspectiveCamera(o.fov || 30, W / H, .25, 400);
    const key = this.key = new THREE.DirectionalLight(o.keyColor || '#fff1dc', o.key ?? 2.6); key.position.set(...(o.keyPos || [14, 26, 18])); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
    const sz = o.shadow || 30; Object.assign(key.shadow.camera, { left: -sz, right: sz, top: sz, bottom: -sz, near: 1, far: 120 }); key.shadow.normalBias = .03; key.shadow.radius = 4; s.add(key); s.add(key.target);
    this.fill = new THREE.HemisphereLight(o.sky || '#cfe0ff', o.ground || '#6b5a48', o.fillI ?? .9); s.add(this.fill);
    this.lens = clayLens(r, s, this.camera, Object.assign({ focus: .45, band: .16, blur: 2.6, vignette: .3, grain: .03 }, o.lens || {}));
  }
  look(pos, at, fov) { this.camera.position.set(...pos); this.camera.lookAt(...at); if (fov) { this.camera.fov = fov; this.camera.updateProjectionMatrix(); } }
  render(frame = 0) { this.lens.render(frame); }
}
