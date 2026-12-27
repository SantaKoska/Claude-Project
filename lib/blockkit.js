// blockkit.js - smooth blocky-character story look (ES module, three r186). Our own generic blocky avatars
// (box torso, box limbs, cube head with a painted expressive face, chunky hair), a bright low-poly world
// (rolling hills, cone pines with snow tiers, faceted mountains, gradient/aurora sky), glowing rune blade, bloom.
// Owner reference (27 Dec 2026): a blocky-avatar story reel. Generic style only: no platform names, logos or copied avatars.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const TAU = Math.PI * 2;
export const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
export const lerp = (a, b, u) => a + (b - a) * u;
export const rng = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const boxes = new Map();
export const rbox = (w, h, d, r = .08) => { const k = [w, h, d, r].join(); if (!boxes.has(k)) boxes.set(k, new RoundedBoxGeometry(w, h, d, 3, r)); return boxes.get(k); };
const mats = new Map();
export function mat(color, o = {}) { const k = color + JSON.stringify(o); if (!mats.has(k)) mats.set(k, new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? .55, metalness: o.metal ?? 0, flatShading: !!o.flat, emissive: o.emissive || '#000', emissiveIntensity: o.ei ?? 1, vertexColors: !!o.vc })); return mats.get(k); }
const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };

// ---------------------------------------------------------------- painted face (front of the cube head)
export function faceTex(o) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'); g.fillStyle = o.skin; g.fillRect(0, 0, 512, 512);
  const mood = o.mood, ey = 270, sq = mood === 'angry' ? .62 : mood === 'shock' ? 1.15 : 1;
  if (o.blush !== false) { g.fillStyle = 'rgba(255,110,120,.28)'; [[120, 360], [392, 360]].forEach(([x, y]) => { g.beginPath(); g.ellipse(x, y, 46, 24, 0, 0, TAU); g.fill(); }); }
  [[170, -1], [342, 1]].forEach(([x, s]) => {
    g.save(); g.translate(x, ey); g.scale(1, sq);
    g.fillStyle = '#fff'; g.beginPath(); g.ellipse(0, 0, 50, 62, 0, 0, TAU); g.fill(); g.lineWidth = 9; g.strokeStyle = '#1a1412'; g.stroke();
    g.fillStyle = o.eye || '#3b2a1e'; g.beginPath(); g.ellipse(s * 4, 10, 34, 42, 0, 0, TAU); g.fill();
    g.fillStyle = '#0d0a09'; g.beginPath(); g.ellipse(s * 4, 14, 17, 22, 0, 0, TAU); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(s * 4 - 14, -8, 11, 0, TAU); g.fill(); g.beginPath(); g.arc(s * 4 + 12, 26, 5, 0, TAU); g.fill();
    if (mood === 'angry') { g.fillStyle = o.skin; g.beginPath(); g.moveTo(-62, -80); g.lineTo(62, -80); g.lineTo(62, s > 0 ? -40 : -2); g.lineTo(-62, s > 0 ? -2 : -40); g.closePath(); g.fill(); }
    g.restore();
  });
  g.strokeStyle = o.brow || '#2a1d14'; g.lineCap = 'round'; g.lineWidth = 20;
  const B = { angry: [[110, 178, 222, 214], [402, 178, 290, 214]], sad: [[118, 200, 214, 178], [394, 200, 298, 178]], shock: [[118, 150, 214, 140], [298, 140, 394, 150]] }[mood] || [[118, 186, 216, 178], [296, 178, 394, 186]];
  B.forEach(([a, b, c2, d]) => { g.beginPath(); g.moveTo(a, b); g.lineTo(c2, d); g.stroke(); });
  g.lineWidth = 12; g.strokeStyle = '#3a1f18';
  if (mood === 'shock') { g.fillStyle = '#5a1018'; g.beginPath(); g.ellipse(256, 400, 30, 40, 0, 0, TAU); g.fill(); g.fillStyle = '#e9707a'; g.beginPath(); g.ellipse(256, 420, 18, 14, 0, 0, TAU); g.fill(); }
  else { g.beginPath(); if (mood === 'sad') g.arc(256, 430, 34, 1.2 * Math.PI, 1.8 * Math.PI); else if (mood === 'angry') { g.moveTo(222, 404); g.lineTo(290, 398); } else if (mood === 'flat') { g.moveTo(232, 400); g.lineTo(280, 400); } else g.arc(256, 372, 36, .2 * Math.PI, .8 * Math.PI); g.stroke(); }
  if (o.beard) { g.fillStyle = o.beard; g.beginPath(); g.moveTo(40, 330); g.quadraticCurveTo(80, 470, 256, 500); g.quadraticCurveTo(432, 470, 472, 330); g.lineTo(512, 512); g.lineTo(0, 512); g.fill(); g.fillStyle = o.skin; g.beginPath(); g.ellipse(256, 405, 52, 30, 0, 0, TAU); g.fill(); g.strokeStyle = '#3a1f18'; g.beginPath(); g.arc(256, 380, 30, .2 * Math.PI, .8 * Math.PI); g.stroke(); }
  if (o.stache) { g.fillStyle = o.stache; [-1, 1].forEach(s => { g.beginPath(); g.ellipse(256 + s * 52, 360, 60, 22, s * .25, 0, TAU); g.fill(); }); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

// ---------------------------------------------------------------- blocky avatar: height about 5.3 (legs 2, torso 2, head 1.25)
export class Avatar {
  constructor(o = {}) {
    o = this.o = Object.assign({ skin: '#f2c49b', shirt: '#2a2a30', pants: '#3a3f4a', shoes: '#1d1d22', hair: '#15110f', mood: 'calm', scale: 1, seed: 7 }, o);
    const R = this.root = new THREE.Group(), P = this.p = {};
    const sk = mat(o.skin), sh = mat(o.shirt), pa = mat(o.pants);
    P.hips = new THREE.Group(); P.hips.position.y = 2; R.add(P.hips);
    [-1, 1].forEach(s => { const L = new THREE.Group(); L.position.x = s * .5; L.add(mesh(rbox(.96, 1.75, .98), pa, 0, -.82, 0)); L.add(mesh(rbox(.98, .34, 1.02), mat(o.shoes), 0, -1.83, .02)); P.hips.add(L); P[s < 0 ? 'legL' : 'legR'] = L; });
    P.torso = new THREE.Group(); P.hips.add(P.torso);
    P.torso.add(mesh(rbox(2, 2, 1, .1), sh, 0, 1, 0));
    if (o.belt) P.torso.add(mesh(rbox(2.04, .22, 1.04, .05), mat(o.belt), 0, .2, 0));
    if (o.sash) { const s = mesh(rbox(.42, 2.6, 1.06, .05), mat(o.sash), 0, 1, 0); s.rotation.z = .72; s.scale.z = 1.02; P.torso.add(s); }
    if (o.necklace) { const n = mesh(new THREE.TorusGeometry(.34, .03, 6, 24, Math.PI), mat('#e8e2d0', { metal: .8, rough: .25 }), 0, 1.92, .52); n.rotation.z = Math.PI; P.torso.add(n); }
    if (o.cloak) { const c = mesh(rbox(2.1, 3.3, .16, .06), mat(o.cloak, { rough: .8 }), 0, .55, -.6); P.torso.add(c); P.cloak = c; }
    [-1, 1].forEach(s => { const A = new THREE.Group(); A.position.set(s * 1.5, 1.82, 0); A.add(mesh(rbox(.98, 1.25, .98), o.sleeves === false ? sk : sh, 0, -.55, 0)); A.add(mesh(rbox(.96, .82, .96), o.gloves ? mat(o.gloves) : sk, 0, -1.52, 0)); P.torso.add(A); P[s < 0 ? 'armL' : 'armR'] = A; });
    P.head = new THREE.Group(); P.head.position.y = 2; P.torso.add(P.head);
    P.head.add(mesh(new THREE.CylinderGeometry(.34, .34, .2, 16), sk, 0, .06, 0));
    const fm = new THREE.MeshStandardMaterial({ map: faceTex(o), roughness: .55 });
    const head = mesh(rbox(1.3, 1.25, 1.25, .16), [sk, sk, sk, sk, fm, sk], 0, .78, 0); P.head.add(head); P.faceMat = fm;
    const r = rng(o.seed), hm = mat(o.hair, { rough: .7 });
    if (o.hood) { const h = mat(o.hood, { rough: .8 }); P.head.add(mesh(rbox(1.56, .42, 1.5, .18), h, 0, 1.52, -.04)); P.head.add(mesh(rbox(1.56, 1.4, .3, .12), h, 0, .86, -.72)); [-1, 1].forEach(s => P.head.add(mesh(rbox(.16, 1.2, 1.4, .06), h, s * .76, .86, -.02))); }
    else if (o.hairStyle !== 'bald') {
      P.head.add(mesh(rbox(1.42, .36, 1.38, .14), hm, 0, 1.46, -.02)); P.head.add(mesh(rbox(1.42, .9, .26, .1), hm, 0, 1.0, -.62)); [-1, 1].forEach(s => P.head.add(mesh(rbox(.14, .6, 1.2, .05), hm, s * .7, 1.2, -.05)));
      if (o.longHair) P.head.add(mesh(rbox(1.46, 1.7, .3, .1), hm, 0, .55, -.66));
      const cone = new THREE.ConeGeometry(.2, .7, 5);
      for (let i = 0; i < (o.hairStyle === 'neat' ? 0 : 16); i++) { const a = r() * TAU, k = mesh(cone, hm, Math.cos(a) * .62, 1.45 + r() * .2, Math.sin(a) * .6 - .05); k.rotation.set(Math.sin(a) * 1.6 + (r() - .5) * .6, 0, -Math.cos(a) * 1.6 + (r() - .5) * .6); P.head.add(k); }
      for (let i = 0; i < (o.hairStyle === 'neat' ? 3 : 6); i++) { const k = mesh(cone, hm, -.5 + i * (1 / (o.hairStyle === 'neat' ? 2 : 5)), 1.38, .62); k.scale.set(1.1, 1 + r() * .4, .6); k.rotation.set(Math.PI - .5, 0, (r() - .5) * .7); P.head.add(k); }
    }
    if (o.hat === 'crown') { const c = mesh(new THREE.CylinderGeometry(.62, .66, .4, 8, 1, true), mat('#e3b23c', { metal: .7, rough: .3 }), 0, 1.78, 0); c.material.side = THREE.DoubleSide; P.head.add(c); }
    if (o.scarf) { const sm2 = mat(o.scarf, { rough: .65 }); const ring = mesh(new THREE.TorusGeometry(.62, .2, 10, 24), sm2, 0, 2.02, 0); ring.rotation.x = Math.PI / 2; ring.scale.set(1.12, .9, 1); P.torso.add(ring);
      P.tail = new THREE.Group(); P.tail.position.set(.4, 1.98, -.55); P.torso.add(P.tail); P.tailSegs = []; let prev = P.tail;
      for (let i = 0; i < 7; i++) { const s = new THREE.Group(); s.position.y = i ? -.36 : 0; s.add(mesh(rbox(.42, .38, .1, .04), sm2, 0, -.18, 0)); prev.add(s); prev = s; P.tailSegs.push(s); } }
    R.scale.setScalar(o.scale);
  }
  setMood(m) { if (this.o.mood === m) return; this._faces = this._faces || {}; const cur = this.o.mood; this._faces[cur] = this._faces[cur] || this.p.faceMat.map;
    this.o.mood = m; if (!this._faces[m]) this._faces[m] = faceTex(this.o); this.p.faceMat.map = this._faces[m]; this.p.faceMat.needsUpdate = true; }
  reset() { const P = this.p; ['legL', 'legR', 'armL', 'armR', 'torso', 'head'].forEach(k => P[k].rotation.set(0, 0, 0)); P.hips.position.y = 2; P.hips.rotation.set(0, 0, 0); }
  walk(ph, amp = .55) { this.reset(); const P = this.p, s = Math.sin(ph * TAU); P.legL.rotation.x = s * amp; P.legR.rotation.x = -s * amp; P.armL.rotation.x = -s * amp * .9; P.armR.rotation.x = s * amp * .9; P.hips.position.y = 2 + Math.abs(Math.cos(ph * TAU)) * .1; P.torso.rotation.y = s * .06; }
  trudge(ph) { this.walk(ph, .4); const P = this.p; P.torso.rotation.x = .22; P.head.rotation.x = -.12; P.armL.rotation.x -= .2; P.armR.rotation.x -= .2; }
  idle(t) { this.reset(); const P = this.p; P.torso.rotation.x = Math.sin(t * 1.6) * .015; P.armL.rotation.z = -.06; P.armR.rotation.z = .06; P.head.rotation.y = Math.sin(t * .7) * .08; }
  wind(t, k = 1) { (this.p.tailSegs || []).forEach((s, i) => { s.rotation.x = (i ? .2 : 1.3) * k + Math.sin(t * 8 + i * .9) * .16 * k; s.rotation.z = Math.sin(t * 6 + i * 1.3) * .12 * k; }); if (this.p.cloak) this.p.cloak.rotation.x = .12 + Math.sin(t * 3) * .05 * k; }
}

// ---------------------------------------------------------------- the blade: steel with glowing cyan runes, gold guard, blue gem
export function runeBlade(o = {}) {
  const len = o.len || 7, G = new THREE.Group();
  const mk = (glow) => { const c = document.createElement('canvas'); c.width = 128; c.height = 1024; const g = c.getContext('2d');
    if (!glow) { const gr = g.createLinearGradient(0, 0, 128, 0); gr.addColorStop(0, '#7f8ba0'); gr.addColorStop(.5, '#e4ebf5'); gr.addColorStop(1, '#8d98ac'); g.fillStyle = gr; g.fillRect(0, 0, 128, 1024); g.fillStyle = '#27304a'; g.fillRect(34, 20, 60, 984); }
    else { g.fillStyle = '#000'; g.fillRect(0, 0, 128, 1024); }
    g.strokeStyle = g.fillStyle = glow ? '#7ff0ff' : '#8eeaff'; g.lineWidth = 6; const r = rng(o.seed || 11);
    for (let y = 60; y < (o.mark ? 820 : 980); y += 70) { const k = r() * 4 | 0, cx = 64; g.beginPath();
      if (k === 0) { g.moveTo(cx, y - 22); g.lineTo(cx + 20, y); g.lineTo(cx, y + 22); g.lineTo(cx - 20, y); g.closePath(); g.stroke(); g.fillRect(cx - 5, y - 5, 10, 10); }
      else if (k === 1) { g.moveTo(cx - 20, y + 18); g.lineTo(cx, y - 20); g.lineTo(cx + 20, y + 18); g.closePath(); g.stroke(); }
      else if (k === 2) { g.moveTo(cx - 20, y - 16); g.lineTo(cx + 20, y - 4); g.lineTo(cx - 20, y + 8); g.lineTo(cx + 20, y + 20); g.stroke(); }
      else { g.arc(cx, y, 16, 0, TAU); g.stroke(); g.fillRect(cx - 4, y - 4, 8, 8); } }
    if (o.mark && !glow) { g.save(); g.translate(64, 900); g.rotate(-Math.PI / 2); g.font = '700 62px Georgia'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#ffd77a'; g.fillText('M.Y.', 0, 0); g.restore(); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const bm = new THREE.MeshStandardMaterial({ map: mk(false), emissiveMap: mk(true), emissive: '#ffffff', emissiveIntensity: o.glow ?? 1.6, metalness: .6, roughness: .3 });
  const blade = mesh(rbox(.9, len, .18, .06), bm, 0, len / 2 + .2, 0); G.add(blade); G.userData.bladeMat = bm;
  const tip = mesh(new THREE.ConeGeometry(.64, 1.1, 4), mat('#c9d3e2', { metal: .6, rough: .3 }), 0, len + .75, 0); tip.rotation.y = Math.PI / 4; tip.scale.z = .2; G.add(tip);
  const gold = mat('#f0c23a', { metal: .7, rough: .28 });
  G.add(mesh(rbox(2.6, .34, .44, .14), gold, 0, 0, 0)); [-1, 1].forEach(s => G.add(mesh(new THREE.SphereGeometry(.26, 16, 12), gold, s * 1.38, 0, 0)));
  G.add(mesh(new THREE.SphereGeometry(.24, 20, 14), mat('#4fd7ff', { emissive: '#3fc8ff', ei: 1.4, rough: .2 }), 0, 0, .24));
  for (let i = 0; i < 5; i++) G.add(mesh(new THREE.CylinderGeometry(.2, .2, .26, 12), mat(i % 2 ? '#f0c23a' : '#2a2346', { metal: i % 2 ? .7 : 0, rough: .4 }), 0, -.3 - i * .26, 0));
  G.add(mesh(new THREE.SphereGeometry(.3, 18, 14), gold, 0, -1.7, 0)); G.add(mesh(new THREE.SphereGeometry(.15, 14, 10), mat('#4fd7ff', { emissive: '#3fc8ff', ei: 1.4 }), 0, -1.7, .24));
  return G;   // origin at the guard, blade along +y
}

// ---------------------------------------------------------------- world pieces
export function hills(size, seg, hFn, colFn) { const g = new THREE.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2); const p = g.attributes.position, col = new Float32Array(p.count * 3), C = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), y = hFn(x, z); p.setY(i, y); C.set(colFn(x, z, y)); col.set([C.r, C.g, C.b], i * 3); }
  g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.computeVertexNormals(); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .9 })); m.receiveShadow = true; return m; }
export function pine(h = 10, o = {}) { const G = new THREE.Group(), gm = mat(o.green || '#1f5b4c', { flat: true, rough: .8 }), sn = mat(o.snow || '#e9f2fb', { flat: true, rough: .7 });
  G.add(mesh(new THREE.CylinderGeometry(.35, .45, h * .25, 6), mat('#4a3426', { flat: true }), 0, h * .12, 0));
  const tiers = 4; for (let i = 0; i < tiers; i++) { const r = (1 - i / tiers) * h * .32 + .6, y = h * .22 + i * h * .19, th = h * .3; G.add(mesh(new THREE.ConeGeometry(r, th, 8), gm, 0, y + th / 2, 0)); if (o.snow !== false) { const s = mesh(new THREE.ConeGeometry(r * .62, th * .45, 8), sn, 0, y + th * .82, 0); G.add(s); } }
  return G; }
export function blobTree(h = 6, o = {}) { const G = new THREE.Group(); G.add(mesh(rbox(.6, h * .55, .6, .1), mat('#6b4528'), 0, h * .27, 0)); const gm = mat(o.green || '#4fc04a', { rough: .75 });
  const r = rng(o.seed || 3); G.add(mesh(rbox(h * .5, h * .42, h * .5, h * .12), gm, 0, h * .7, 0)); for (let i = 0; i < 3; i++) { const b = mesh(rbox(h * .3, h * .28, h * .3, h * .08), mat(o.green2 || '#5fd257', { rough: .75 }), (r() - .5) * h * .4, h * (.78 + r() * .2), (r() - .5) * h * .4); b.rotation.y = r(); G.add(b); } return G; }
export function mountain(r, h, col = '#24396b', snowCol = '#dfe9f6') { const G = new THREE.Group(); G.add(mesh(new THREE.ConeGeometry(r, h, 6, 1), mat(col, { flat: true, rough: .9 }), 0, h / 2, 0)); G.add(mesh(new THREE.ConeGeometry(r * .34, h * .34, 6, 1), mat(snowCol, { flat: true, rough: .8 }), 0, h * .83 + .02, 0)); G.children.forEach(m => m.castShadow = false); return G; }
export function crystal(o = {}) { const G = new THREE.Group(), m = mat(o.color || '#bfe9ff', { emissive: '#6fd0ff', ei: .5, flat: true, rough: .2 }); const r = rng(o.seed || 5); for (let i = 0; i < 4; i++) { const c = mesh(new THREE.ConeGeometry(.3, 1.6 + r() * 1.4, 4), m, (r() - .5), 0, (r() - .5)); c.position.y = .7; c.rotation.set((r() - .5) * .8, 0, (r() - .5) * .8); G.add(c); } return G; }
export function skyDome(top, mid, bot, aurora = 0) { const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: new THREE.Color(top) }, mid: { value: new THREE.Color(mid) }, bot: { value: new THREE.Color(bot) }, aur: { value: aurora }, time: { value: 0 },
    cloud: { value: 0 }, cloudCol: { value: new THREE.Color('#ffffff') }, cloudShade: { value: new THREE.Color('#b8c4e0') }, sunDir: { value: new THREE.Vector3(.5, .2, -.8).normalize() }, sunCol: { value: new THREE.Color('#fff2d0') }, sunAmt: { value: 0 }, stars: { value: 1 } },
  vertexShader: 'varying vec3 vP; void main(){ vP=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform vec3 top,mid,bot,cloudCol,cloudShade,sunDir,sunCol; uniform float aur,time,cloud,sunAmt,stars; varying vec3 vP;
    float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
    float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
    float fbm(vec2 p){ float v=0.,a=.5; for(int i=0;i<5;i++){ v+=a*n(p); p=p*2.03+vec2(1.7,9.2); a*=.5; } return v; }
    void main(){ float y=vP.y; vec3 c = y>0.08 ? mix(mid,top,smoothstep(.08,.7,y)) : mix(bot,mid,smoothstep(-.1,.08,y));
      float sd=max(dot(vP,sunDir),0.); c += sunCol*sunAmt*(pow(sd,8.)*.35+pow(sd,90.)*1.2);
      if(aur>0.){ float a=atan(vP.z,vP.x); float band=sin(a*3.+time*.15+sin(a*7.)*.6)*.5+.5; float yy=smoothstep(.12,.32,y)*smoothstep(.75,.38,y);
        c += aur*yy*(mix(vec3(.1,.95,.6),vec3(.7,.25,1.),band)*.55*pow(band,1.5)+vec3(.05,.3,.25)*.3); }
      if(stars>0.){ float a=atan(vP.z,vP.x); vec2 g=floor(vec2(a*220.,y*220.)); float s=step(.997,h(g))*smoothstep(.05,.3,y); c += s*vec3(1.)*.9*stars*(aur>0.?1.:0.); }
      if(cloud>0.){ vec2 uv=vP.xz/(y+.12)*1.4+vec2(time*.012,0.); float d=fbm(uv*.9); float d2=fbm(uv*.9+vec2(.06,.08));
        float cm=smoothstep(.55-cloud*.25,.78-cloud*.2,d)*smoothstep(.02,.18,y); vec3 cc=mix(cloudShade,cloudCol,clamp((d-d2)*4.+.6,0.,1.));
        cc += sunCol*sunAmt*pow(sd,6.)*.6; c=mix(c,cc,cm*.92); }
      gl_FragColor=vec4(c,1.); }` });
  return new THREE.Mesh(new THREE.SphereGeometry(400, 48, 24), m); }
export function snowfall(n, box, seed) { const r = rng(seed), pos = new Float32Array(n * 3), base = []; for (let i = 0; i < n; i++) base.push([r() * box[0], r() * box[1], r() * box[2], .6 + r() * .8, r() * TAU]);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.5, 'rgba(255,255,255,.8)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64);
  const p = new THREE.Points(g, new THREE.PointsMaterial({ size: .32, map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false })); p.userData = { base, box }; p.frustumCulled = false; return p; }
export function snowAt(p, t, wind = [-1.5, -2.2, .4], c = [0, 0, 0]) { const { base, box } = p.userData, a = p.geometry.attributes.position.array;
  base.forEach(([x, y, z, sp, ph], i) => { const w = (v, b) => ((v % b) + b) % b; a[i * 3] = c[0] + w(x + wind[0] * t * sp + Math.sin(t + ph) * .4, box[0]) - box[0] / 2; a[i * 3 + 1] = c[1] + w(y + wind[1] * t * sp, box[1]); a[i * 3 + 2] = c[2] + w(z + wind[2] * t * sp, box[2]) - box[2] / 2; });
  p.geometry.attributes.position.needsUpdate = true; }

// ---------------------------------------------------------------- stage: renderer, light rig, bloom, soft vignette
const GradeShader = { uniforms: { tDiffuse: { value: null }, vig: { value: .28 }, fade: { value: 0 }, sat: { value: 1.12 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float vig,fade,sat; varying vec2 vUv;
    void main(){ vec4 c=texture2D(tDiffuse,vUv); float l=dot(c.rgb,vec3(.299,.587,.114)); c.rgb=mix(vec3(l),c.rgb,sat);
      vec2 d=vUv-.5; c.rgb*=1.-vig*smoothstep(.25,.85,length(d*vec2(1.,.72))*1.6); c.rgb=mix(c.rgb,vec3(0.),fade); gl_FragColor=c; }` };
export class Stage {
  constructor(canvas, o = {}) {
    const W = o.w || 1080, H = o.h || 1920; this.W = W; this.H = H;
    const r = this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true }); r.setPixelRatio(1); r.setSize(W, H, false);
    r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = o.exposure ?? 1; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
    const s = this.scene = new THREE.Scene(); if (o.fog) s.fog = new THREE.Fog(o.fog[0], o.fog[1], o.fog[2]);
    this.sky = skyDome(...(o.sky || ['#3b6fd8', '#9cc4f0', '#dfe9f6']), o.aurora || 0); s.add(this.sky);
    this.camera = new THREE.PerspectiveCamera(o.fov || 35, W / H, .3, 900);
    const key = this.key = new THREE.DirectionalLight(o.keyColor || '#fff4e0', o.key ?? 2.4); key.position.set(...(o.keyPos || [20, 30, 14])); key.castShadow = true; key.shadow.mapSize.set(o.shadowMap || 2048, o.shadowMap || 2048);
    const sz = o.shadow || 26; Object.assign(key.shadow.camera, { left: -sz, right: sz, top: sz, bottom: -sz, near: 1, far: 150 }); key.shadow.bias = -.0004; key.shadow.normalBias = .03; s.add(key, key.target);
    this.hemi = new THREE.HemisphereLight(o.skyLight || '#cfe2ff', o.groundLight || '#6a7a8a', o.hemi ?? 1.3); s.add(this.hemi);
    this.rim = new THREE.DirectionalLight(o.rimColor || '#9fd8ff', o.rim ?? 1.2); this.rim.position.set(...(o.rimPos || [-20, 12, -24])); s.add(this.rim);
    const C = this.composer = new EffectComposer(r); C.setSize(W, H); C.addPass(new RenderPass(s, this.camera));
    this.bloom = new UnrealBloomPass(new THREE.Vector2(W, H), o.bloom ?? .55, .5, o.bloomThr ?? .82); C.addPass(this.bloom);
    C.addPass(new OutputPass()); this.grade = new ShaderPass(GradeShader); this.grade.uniforms.vig.value = o.vig ?? .28; C.addPass(this.grade);
  }
  look(pos, at, fov, roll = 0) { const c = this.camera; c.position.set(...pos); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(...at); if (fov) { c.fov = fov; c.updateProjectionMatrix(); } }
  render(t = 0) { this.sky.material.uniforms.time.value = t; this.composer.render(); }
}
