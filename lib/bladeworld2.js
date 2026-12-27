// bladeworld2.js - TEN TON BLADE worlds, film-quality pass: Quaternius Stylized Nature MegaKit (CC0) dressing, mocap blocky cast
// (lib/blockrig.js), painted skies, stable shadows, and a film renderer that averages sub-frames (motion blur + anti-aliasing).
import * as THREE from 'three';
import { hills, mat, rbox, rng, cl, sm, lerp, runeBlade } from './blockkit.js';
import { nature, put, scatter, WIND } from './naturekit.js';

const M = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
const hash = (x, z) => { const s = Math.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - Math.floor(s); };
const vnoise = (x, z) => { const ix = Math.floor(x), iz = Math.floor(z), fx = x - ix, fz = z - iz, u = fx * fx * (3 - 2 * fx), v = fz * fz * (3 - 2 * fz);
  return lerp(lerp(hash(ix, iz), hash(ix + 1, iz), u), lerp(hash(ix, iz + 1), hash(ix + 1, iz + 1), u), v); };
export const fbm = (x, z) => vnoise(x, z) * .5 + vnoise(x * 2.1, z * 2.1) * .3 + vnoise(x * 4.3, z * 4.3) * .2;
const C = new THREE.Color();
const mix3 = (a, b, u) => C.set(a).lerp(new THREE.Color(b), cl(u)).getHexString();

// ---------------------------------------------------------------- FARM: a sunset valley, cottage, crops, a path down to the river
export async function buildFarm(parent, o = {}) {
  const G = new THREE.Group(); parent.add(G); const r = rng(11);
  const RZ = 46;                                   // river centre line (z)
  const path = z => -2 + Math.sin(z * .07) * 3;    // dirt path x(z) from the cottage door down to the river
  const h = (x, z) => Math.sin(x * .045) * 1.4 + Math.cos(z * .04) * 1.3 + fbm(x * .05, z * .05) * 1.6 + (z < -40 ? (-z - 40) * .3 : 0) + (Math.abs(x) > 70 ? (Math.abs(x) - 70) * .25 : 0)
    - 3.4 * Math.exp(-Math.pow((z - RZ) / 6, 2));
  const onPath = (x, z) => z > -12 && z < RZ - 4 && Math.abs(x - path(z)) < 1.6;
  G.add(hills(360, 260, h, (x, z, y) => { const n = fbm(x * .15, z * .15);
    if (onPath(x, z)) return '#' + mix3('#b58a55', '#9a7244', n);
    if (Math.abs(z - RZ) < 8 && y < -.9) return '#' + mix3('#c9b27a', '#a79868', n);
    return '#' + mix3('#5aa83c', '#86c94a', n * 1.2 - .1); }));
  const water = new THREE.Mesh(new THREE.PlaneGeometry(400, 11, 80, 4), new THREE.MeshStandardMaterial({ color: '#3fa6d8', roughness: .08, metalness: .2, emissive: '#16507a', emissiveIntensity: .35, transparent: true, opacity: .92 }));
  water.rotation.x = -Math.PI / 2; water.position.set(0, -2.1, RZ); water.receiveShadow = true; G.add(water);
  // the cottage and yard: Quaternius Medieval Village Pack + Fantasy Props MegaKit (CC0)
  const V = { base: './assets3d/quaternius/village/' }, PR = { base: './assets3d/quaternius/props/' };
  const hx = -11, hz = -15, house = await put(G, 'House_2.glb', hx, h(hx, hz) - .3, hz, .3, 4.6, V);
  await put(G, 'Well.glb', 9, h(9, -12) - .1, -12, -.6, 3.6, V);
  await put(G, 'Cart.glb', -22, h(-22, -6), -6, 1.1, 4.4, V);
  for (let i = 0; i < 5; i++) await put(G, 'Hay.glb', -20 + (i % 3) * 1.6, h(-20, -12), -12 - Math.floor(i / 3) * 1.5, i, 9 + (i % 2) * 2, V);
  for (let i = 0; i < 3; i++) await put(G, 'Barrel.glb', -3.5 + i * 1.3, h(-3, -10), -10 + (i % 2) * .8, i, 7.5, V);
  await put(G, 'Barrel_Apples.gltf', -1, h(-1, -9), -9.2, .4, 2, PR); await put(G, 'FarmCrate_Carrot.gltf', .4, h(.4, -8), -8.2, -.3, 2.2, PR); await put(G, 'Crate_Wooden.gltf', -6, h(-6, -7), -7.5, .2, 2, PR);
  await put(G, 'Bucket_Wooden_1.gltf', 7.5, h(7.5, -10.6), -10.6, 0, 2.2, PR);
  const dummy = await put(G, 'Dummy.gltf', -6.9, h(-6.9, 10.2), 10.2, .9 + Math.PI, 2.1, PR); await put(G, 'WeaponStand.gltf', -14, h(-14, 6), 6, .6, 2.1, PR);
  await put(G, 'Workbench.gltf', -18, h(-18, -9), -9, 1.2, 2.1, PR);
  const fenceLine = async (x0, z0, x1, z1) => { const n = Math.round(Math.hypot(x1 - x0, z1 - z0) / 3.4), a = Math.atan2(-(z1 - z0), x1 - x0); for (let i = 0; i < n; i++) { const u = (i + .5) / n, x = lerp(x0, x1, u), z = lerp(z0, z1, u); await put(G, 'Fence.glb', x, h(x, z) - .05, z, a, 4.4, V); } };
  await fenceLine(4, -4, 44, -4); await fenceLine(44, -4, 44, -30); await fenceLine(-30, 2, -30, -26);
  // nature dressing
  const yard = (x, z) => Math.abs(x) < 46 && z > -34 && z < RZ - 2;
  const near = (x, z) => yard(x, z) || Math.abs(z - RZ) < 6;
  const tr = []; for (let i = 0; i < 140; i++) { const x = (r() - .5) * 240, z = 30 - r() * 170; if (near(x, z) || (Math.abs(x) < 26 && z > -36 && z < 40)) continue; tr.push([x, h(x, z) - .2, z, r() * 6, 1.3 + r() * .7]); }
  for (let k = 1; k <= 5; k++) await scatter(G, 'CommonTree_' + k, tr.filter((_, i) => i % 5 === k - 1), { sway: .05, tint: k % 2 ? '#ffffff' : '#e0ffd0' });
  const far = []; for (let i = 0; i < 18; i++) { const x = (r() - .5) * 300, z = -120 - r() * 80; far.push([x, h(x, z) - .5, z, r() * 6, 1.4 + r() * .6]); }
  await scatter(G, 'TwistedTree_1', far.filter((_, i) => i % 2), { sway: .03 }); await scatter(G, 'TwistedTree_3', far.filter((_, i) => !(i % 2)), { sway: .03 });
  const riv = []; for (let i = 0; i < 40; i++) { const x = (r() - .5) * 160, z = RZ + 8 + r() * 30; riv.push([x, h(x, z) - .2, z, r() * 6, 1.2 + r() * .6]); } await scatter(G, 'CommonTree_2', riv, { sway: .05 });
  const bush = [], flw = [], rock = [], fern = [];
  for (let i = 0; i < 260; i++) { const x = (r() - .5) * 150, z = 40 - r() * 100; if (near(x, z)) continue; const k = r(); const y = h(x, z);
    if (k < .3) bush.push([x, y, z, r() * 6, .8 + r() * .6]); else if (k < .7) flw.push([x, y, z, r() * 6, .5 + r() * .4]); else if (k < .85) rock.push([x, y - .3, z, r() * 6, .5 + r() * .8]); else fern.push([x, y, z, r() * 6, .25 + r() * .2]); }
  await scatter(G, 'Bush_Common', bush.filter((_, i) => i % 2)); await scatter(G, 'Bush_Common_Flowers', bush.filter((_, i) => !(i % 2)));
  await scatter(G, 'Flower_3_Group', flw.filter((_, i) => i % 2), { sway: .08 }); await scatter(G, 'Flower_4_Group', flw.filter((_, i) => !(i % 2)), { sway: .08 });
  for (let k = 1; k <= 3; k++) await scatter(G, 'Rock_Medium_' + k, rock.filter((_, i) => i % 3 === k - 1));
  await scatter(G, 'Fern_1', fern, { sway: .05 });
  const edge = [[-40, -30], [-44, 6], [-38, 28], [40, -30], [44, 4], [38, 30], [-28, -36], [26, -36]]; await scatter(G, 'CommonTree_3', edge.map(([x, z]) => [x, h(x, z) - .2, z, r() * 6, 1.5 + r() * .4]), { sway: .05 });
  const eb = [[-34, -8], [-30, 20], [33, -12], [30, 22], [-14, -30], [14, -30], [20, 36], [-22, 37]]; await scatter(G, 'Bush_Common_Flowers', eb.map(([x, z]) => [x, h(x, z), z, r() * 6, 1 + r() * .4]));
  const ef = []; for (let i = 0; i < 90; i++) { const x = (r() - .5) * 90, z = -30 + r() * 70; if (onPath(x, z) || Math.hypot(x + 11, z + 15) < 10 || Math.abs(z - RZ) < 6 || Math.hypot(x, z) < 14) continue; ef.push([x, h(x, z), z, r() * 6, .35 + r() * .2]); }
  await scatter(G, 'Flower_3_Group', ef.filter((_, i) => i % 2), { sway: .08 }); await scatter(G, 'Flower_4_Group', ef.filter((_, i) => !(i % 2)), { sway: .08 });
  const pb = []; for (let z = -10; z < RZ - 5; z += .9) { const x = path(z) + (r() - .5) * 3.4; if (r() < .5) pb.push([x, h(x, z), z, r() * 6, .8 + r() * .8]); }
  for (let k = 1; k <= 3; k++) await scatter(G, 'Pebble_Round_' + k, pb.filter((_, i) => i % 3 === k - 1), { shadow: false });
  const grass = []; for (let i = 0; i < 26000; i++) { const a = r() * Math.PI * 2, d = Math.pow(r(), .7) * 80, x = Math.cos(a) * d, z = 6 + Math.sin(a) * d * .8; if (onPath(x, z) || Math.abs(z - RZ) < 5.5 || Math.hypot(x + 11, z + 15) < 9) continue; grass.push([x, h(x, z) - .05, z, r() * 6, yard(x, z) ? .22 + r() * .2 : .45 + r() * .4]); }
  await scatter(G, 'Grass_Common_Short', grass.filter((_, i) => i % 3 === 0), { sway: .1, shadow: false, tint: '#d8f0b0' }); await scatter(G, 'Grass_Common_Tall', grass.filter((_, i) => i % 3 === 1), { sway: .1, shadow: false, tint: '#d8f0b0' });
  await scatter(G, 'Grass_Wispy_Short', grass.filter((_, i) => i % 3 === 2), { sway: .12, shadow: false, tint: '#d8f0b0' });
  const rg = []; for (let i = 0; i < 700; i++) { const x = (r() - .5) * 120, z = RZ + (r() < .5 ? -1 : 1) * (5.5 + r() * 2.5); rg.push([x, h(x, z) - .05, z, r() * 6, .6 + r() * .4]); } await scatter(G, 'Grass_Wispy_Tall', rg, { sway: .14, shadow: false });
  // distant mountains, layered and hazy
  const mtn = (x, z, rad, hh, col) => { const m = new THREE.Mesh(new THREE.ConeGeometry(rad, hh, 7, 3), mat(col, { flat: true, rough: 1 })); const p = m.geometry.attributes.position;
    for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y < hh / 2 - .1) { p.setX(i, p.getX(i) * (1 + (hash(i, 3) - .5) * .25)); p.setZ(i, p.getZ(i) * (1 + (hash(i, 7) - .5) * .25)); } } m.geometry.computeVertexNormals(); m.position.set(x, hh / 2 - 6, z); G.add(m); };
  [[-150, -300, 90, 110, '#8a64b8'], [20, -330, 110, 150, '#7a5aaa'], [190, -290, 90, 120, '#8a64b8'], [-60, -240, 60, 70, '#9a72b0'], [110, -230, 60, 60, '#9a72b0']].forEach(a => mtn(...a));
  const bucket = new THREE.Group(); bucket.add(M(new THREE.CylinderGeometry(.6, .5, 1.1, 16, 1, true), mat('#8a5a32', { rough: .8 }), 0, .55, 0)); bucket.children[0].material.side = THREE.DoubleSide;
  bucket.add(M(new THREE.CylinderGeometry(.5, .5, .06, 16), mat('#6a4224'), 0, .03, 0)); [.2, .9].forEach(y => bucket.add(M(new THREE.TorusGeometry(.56 + (y - .2) * .09, .04, 6, 20), mat('#4a4a50', { metal: .6 }), 0, y, 0)));
  bucket.children.slice(2).forEach(t => t.rotation.x = Math.PI / 2); G.add(bucket);
  return { group: G, h, RZ, path, house, water, bucket, dummy };
}

// ---------------------------------------------------------------- SNOW: storm fields, the forest trail, the clearing, the peak
export async function buildSnow(parent, o = {}) {
  const G = new THREE.Group(); parent.add(G); const r = rng(4);
  const trail = z => Math.sin(z * .05) * 5;
  const CLR = [0, -90];
  const h0 = (x, z) => Math.sin(x * .04) * 2.2 + Math.cos(z * .035) * 2 + fbm(x * .06, z * .06) * 2.2;
  const g0 = h0(...CLR) - .3;
  const h = (x, z) => { const d = Math.hypot(x - CLR[0], z - CLR[1]); return lerp(g0, h0(x, z), sm((d - 6) / 16)); };
  G.add(hills(460, 280, h, (x, z, y) => '#' + mix3('#e6f0fb', '#c6daf2', fbm(x * .2, z * .2) * 1.3 - .3)));
  // forest of snowy pines (kit pines with snow on top faces), dead trees, rocks
  const keep = (x, z) => (Math.abs(x - trail(z)) < 7 && z > CLR[1] + 8 && z < 40) || Math.hypot(x - CLR[0], z - CLR[1]) < 16 || (x > 40 && x < 80 && z > -30 && z < 60);
  const pines = []; for (let i = 0; i < 420; i++) { const x = (r() - .5) * 260, z = 80 - r() * 260; if (keep(x, z)) continue; pines.push([x, h(x, z) - .3, z, r() * 6, 1.1 + r() * .8]); }
  for (let k = 1; k <= 5; k++) await scatter(G, 'Pine_' + k, pines.filter((_, i) => i % 5 === k - 1), { snow: .85, sway: .03 });
  const rocks = []; for (let i = 0; i < 70; i++) { const x = (r() - .5) * 200, z = 60 - r() * 200; if (keep(x, z) && Math.hypot(x - CLR[0], z - CLR[1]) < 12) continue; rocks.push([x, h(x, z) - .4, z, r() * 6, .5 + r() * 1.2]); }
  for (let k = 1; k <= 3; k++) await scatter(G, 'Rock_Medium_' + k, rocks.filter((_, i) => i % 3 === k - 1), { snow: .9 });
  const deads = []; for (let i = 0; i < 26; i++) { const x = (r() - .5) * 160, z = 40 - r() * 160; if (keep(x, z)) continue; deads.push([x, h(x, z) - .2, z, r() * 6, .7 + r() * .4]); }
  await scatter(G, 'DeadTree_2', deads.filter((_, i) => i % 2), { snow: .7 }); await scatter(G, 'DeadTree_4', deads.filter((_, i) => !(i % 2)), { snow: .7 });
  const sg = []; for (let i = 0; i < 5000; i++) { const x = (r() - .5) * 160, z = 60 - r() * 170; if (Math.abs(x - trail(z)) < 2.2) continue; sg.push([x, h(x, z) - .1, z, r() * 6, .4 + r() * .35]); }
  await scatter(G, 'Grass_Wispy_Short', sg, { snow: .55, sway: .1, shadow: false, tint: '#9fb8a0' });
  const dm = mat('#eef5fd', { rough: .9 }); for (let i = 0; i < 160; i++) { const x = (r() - .5) * 160, z = 60 - r() * 170; if (Math.abs(x - trail(z)) < 2.5 || Math.hypot(x - CLR[0], z - CLR[1]) < 10) continue;
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), dm); m.scale.set(1.5 + r() * 3, .35 + r() * .6, 1.2 + r() * 2.5); m.position.set(x, h(x, z) - .15, z); m.rotation.y = r() * 6; m.receiveShadow = true; m.castShadow = true; G.add(m); }
  const sp = []; for (let i = 0; i < 400; i++) { const x = (r() - .5) * 160, z = 60 - r() * 170; if (Math.abs(x - trail(z)) < 2) continue; sp.push([x, h(x, z) - .05, z, r() * 6, .6 + r() * .9]); }
  for (let k = 1; k <= 3; k++) await scatter(G, 'Pebble_Round_' + k, sp.filter((_, i) => i % 3 === k - 1), { snow: .5, shadow: false });
  // the clearing: a big dead tree with the red scarf on a branch, rocks around
  const deadBig = await put(G, 'DeadTree_3', CLR[0] + 9, g0 - .3, CLR[1] - 5, 2.2, 1.0, { snow: .6 });
  for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2 + .4, d = 13 + r() * 3; await put(G, 'Rock_Medium_' + (1 + i % 3), CLR[0] + Math.cos(a) * d, h(CLR[0] + Math.cos(a) * d, CLR[1] + Math.sin(a) * d) - .5, CLR[1] + Math.sin(a) * d, r() * 6, .8 + r() * .6, { snow: .9 }); }
  // mountains + the peak with the monastery light
  const haze = new THREE.Color('#6d86c4'); const mtn = (x, z, rad, hh, col, hz = .3) => { // jagged peak: noisy ridges, snow above the tree line by vertex colour
    const g = new THREE.ConeGeometry(rad, hh, 28, 14).toNonIndexed(), p = g.attributes.position, C = new Float32Array(p.count * 3), base = new THREE.Color(col), snowC = new THREE.Color('#f2f6fc'), rock = base.clone().multiplyScalar(.75), c = new THREE.Color(), sd = x * .13 + z * .07;
    for (let i = 0; i < p.count; i++) { const px = p.getX(i), py = p.getY(i), pz = p.getZ(i), u = (py + hh / 2) / hh, a = Math.atan2(pz, px);
      const ridge = Math.abs(Math.sin(a * 3.5 + sd)) * .22 + Math.sin(a * 9 + sd * 2) * .07 + Math.sin(a * 17 + u * 9) * .04, k = u < .99 ? 1 + ridge * (1 - u * .4) : 1; p.setX(i, px * k); p.setZ(i, pz * k); p.setY(i, py + Math.sin(a * 5 + sd) * hh * .03 * (1 - u)); }
    g.computeVertexNormals(); const n = g.attributes.normal;
    for (let i = 0; i < p.count; i += 3) { const u = ((p.getY(i) + p.getY(i + 1) + p.getY(i + 2)) / 3 + hh / 2) / hh, ny = (n.getY(i) + n.getY(i + 1) + n.getY(i + 2)) / 3, line = .5 + Math.sin(i * .37 + sd) * .06;
      if (u > line && ny > .25) c.copy(snowC); else if (u > line - .12) c.copy(rock).lerp(snowC, ny > .5 ? .5 : .1); else c.copy(u < .3 ? base : rock);
      for (let k = 0; k < 3; k++) C.set([c.r, c.g, c.b], (i + k) * 3); }
    for (let i = 0; i < C.length; i += 3) { c.setRGB(C[i], C[i + 1], C[i + 2]).lerp(haze, hz); C.set([c.r, c.g, c.b], i); }
    g.setAttribute('color', new THREE.BufferAttribute(C, 3)); const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: .95, fog: false })); m.position.set(x, hh / 2 - 6, z); G.add(m); return m; };
  [[-160, -360, 90, 150, '#2a4690'], [30, -420, 120, 230, '#24408a'], [200, -350, 90, 140, '#2a4690'], [-260, -300, 70, 110, '#3150a0'], [280, -280, 70, 100, '#3150a0'], [-80, -300, 60, 90, '#3858a8']].forEach(a => mtn(...a));
  const PEAK = new THREE.Vector3(30, 224, -420);
  const beacon = new THREE.Mesh(new THREE.SphereGeometry(3.5, 20, 14), new THREE.MeshBasicMaterial({ color: new THREE.Color('#ffe2a0').multiplyScalar(3), fog: false })); beacon.position.copy(PEAK).add(new THREE.Vector3(0, 11, 0)); beacon.scale.setScalar(1.3); G.add(beacon);
  const temple = new THREE.Group(); temple.add(M(rbox(12, 6, 10, .3), mat('#e8dcc8'), 0, 3, 0)); const trf = M(new THREE.ConeGeometry(10, 6, 4), mat("#b8323a", { flat: true }), 0, 9, 0); trf.rotation.y = Math.PI / 4; temple.add(trf);
  temple.traverse(o => { if (o.material) { o.material = o.material.clone(); o.material.fog = false; } }); temple.position.copy(PEAK).add(new THREE.Vector3(0, -6, 0)); G.add(temple);
  // footprints along the trail, a struggle swirl in the clearing
  const fpG = rbox(.34, .03, .58, .012), fpM = mat('#a9bfdc', { rough: 1 }), FP = [];
  for (let z = 34; z > CLR[1] + 5; z -= .95) { const s = FP.length % 2 ? 1 : -1; FP.push([trail(z) + s * .3, z, Math.cos(z * .05) * .25]); }
  for (let i = 0; i < 60; i++) { const a = r() * Math.PI * 2, d = 1.8 + r() * 5; FP.push([CLR[0] + Math.cos(a) * d, CLR[1] + Math.sin(a) * d, r() * 6]); }
  const fpI = new THREE.InstancedMesh(fpG, fpM, FP.length); { const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), sc = new THREE.Vector3(1, 1, 1), p = new THREE.Vector3();
    FP.forEach(([x, z, a], i) => { m4.compose(p.set(x, h(x, z) + .005, z), q.setFromEuler(e.set(0, a, 0)), sc); fpI.setMatrixAt(i, m4); }); } fpI.receiveShadow = true; G.add(fpI);
  // blood in the clearing (small dark drops; toy-like, not gore)
  const bloodM = mat('#7a0d12', { rough: .3 }); for (let i = 0; i < 30; i++) { const a = r() * 6.28, d = .8 + r() * 4; const R = .1 + r() * .35; G.add(M(new THREE.CylinderGeometry(R, R, .05, 14), bloodM, CLR[0] + Math.cos(a) * d, g0 + .03, CLR[1] + Math.sin(a) * d)); }
  return { group: G, h, trail, CLR, g0, PEAK, beacon, deadBig };
}

// ---------------------------------------------------------------- snowfall: soft flakes in a box that follows the camera
export function snowfall(n, box, seed) { const r = rng(seed), pos = new Float32Array(n * 3), base = []; for (let i = 0; i < n; i++) base.push([r() * box[0], r() * box[1], r() * box[2], .6 + r() * .8, r() * 6.28]);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const gr = x.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.45, 'rgba(255,255,255,.7)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64);
  const p = new THREE.Points(g, new THREE.PointsMaterial({ size: .5, map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false, opacity: .9 })); p.userData = { base, box }; p.frustumCulled = false; return p; }
export function snowAt(p, t, wind, c) { const { base, box } = p.userData, a = p.geometry.attributes.position.array, w = (v, b) => ((v % b) + b) % b;
  base.forEach(([x, y, z, sp, ph], i) => { a[i * 3] = c[0] + w(x + wind[0] * t * sp + Math.sin(t * .8 + ph) * .6, box[0]) - box[0] / 2; a[i * 3 + 1] = c[1] + w(y + wind[1] * t * sp, box[1]); a[i * 3 + 2] = c[2] + w(z + wind[2] * t * sp + Math.cos(t * .7 + ph) * .5, box[2]) - box[2] / 2; });
  p.geometry.attributes.position.needsUpdate = true; }

// ---------------------------------------------------------------- film renderer: average N sub-frames across a shutter with sub-pixel jitter
export class Film {
  constructor(stage, outCanvas, o = {}) { this.st = stage; this.out = outCanvas.getContext('2d'); this.n = o.samples || 4; this.shutter = o.shutter ?? .5; this.fps = o.fps || 30; }
  frame(t, draw) {
    const cam = this.st.camera, W = this.st.W, H = this.st.H, J = [[.25, -.25], [-.25, .25], [.375, .125], [-.125, -.375], [.125, .375], [-.375, -.125], [0, 0], [.5, .5]];
    for (let k = 0; k < this.n; k++) { const tk = t + (this.n > 1 ? (k / (this.n - 1) - .5) * this.shutter / this.fps : 0); WIND.value = tk; draw(tk);
      cam.setViewOffset(W, H, J[k % 8][0], J[k % 8][1], W, H); this.st.render(tk); cam.clearViewOffset();
      this.out.globalAlpha = 1 / (k + 1); this.out.drawImage(this.st.renderer.domElement, 0, 0); }
    this.out.globalAlpha = 1;
  }
}
