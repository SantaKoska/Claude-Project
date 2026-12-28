// blockrig.js - blocky characters driven by real motion capture (ES module, three r186).
// Each character is a set of rigid rounded boxes (R15-style: head, upper/lower torso, upper arm, forearm, hand, thigh, shin, foot)
// parented to the bones of a CC0 Quaternius skeleton, so the mocap clips (walk, sword combos, crouch, push, farm work...) move it.
// Two skeletons exist (UAL1 rigify names, UAL2 UE names) with different clip sets; a Character holds one rig per skeleton
// and shows whichever owns the clip it is asked to play. Poses are deterministic: pose(clip, time), with optional cross-fade.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import { faceTex, rbox, mat, runeBlade, rng } from './blockkit.js';

const MAPS = {
  ual1: { hips: 'DEF-hips', spine: 'DEF-spine.001', mid: 'DEF-spine.002', chest: 'DEF-spine.003', neck: 'DEF-neck', head: 'DEF-head',
    uaL: 'DEF-upper_arm.L', faL: 'DEF-forearm.L', hL: 'DEF-hand.L', fiL: 'DEF-f_middle.01.L', uaR: 'DEF-upper_arm.R', faR: 'DEF-forearm.R', hR: 'DEF-hand.R', fiR: 'DEF-f_middle.01.R',
    thL: 'DEF-thigh.L', shL: 'DEF-shin.L', ftL: 'DEF-foot.L', toL: 'DEF-toe.L', thR: 'DEF-thigh.R', shR: 'DEF-shin.R', ftR: 'DEF-foot.R', toR: 'DEF-toe.R' },
  ue: { hips: 'pelvis', spine: 'spine_01', mid: 'spine_02', chest: 'spine_03', neck: 'neck_01', head: 'Head',
    uaL: 'upperarm_l', faL: 'lowerarm_l', hL: 'hand_l', fiL: 'middle_01_l', uaR: 'upperarm_r', faR: 'lowerarm_r', hR: 'hand_r', fiR: 'middle_01_r',
    thL: 'thigh_l', shL: 'calf_l', ftL: 'foot_l', toL: 'ball_l', thR: 'thigh_r', shR: 'calf_r', ftR: 'foot_r', toR: 'ball_r' },
};
const SRC = {};
export async function loadRigs(base = './assets3d/quaternius/') {
  const L = new GLTFLoader(); const [a, b] = await Promise.all([L.loadAsync(base + 'UAL1.glb'), L.loadAsync(base + 'UAL2.glb')]);
  SRC.ual1 = { scene: a.scene, clips: Object.fromEntries(a.animations.map(c => [c.name, c])) };
  SRC.ue = { scene: b.scene, clips: Object.fromEntries(b.animations.map(c => [c.name, c])) };
  return SRC;
}
const Y = new THREE.Vector3(0, 1, 0);

class Rig {
  constructor(kind, o, faceMat) {
    this.kind = kind; this.o = o; const S = SRC[kind];
    this.root = SkeletonUtils.clone(S.scene); this.clips = S.clips; this.bones = {};
    this.root.traverse(n => { if (n.isBone) this.bones[n.name] = n; if (n.isMesh || n.isSkinnedMesh) n.visible = false; });
    this.root.traverse(n => { if (n.isSkinnedMesh) n.skeleton.pose(); });
    this.root.updateMatrixWorld(true);
    const M = MAPS[kind], B = k => this.bones[M[k]] || this.bones[M[k].replace(/[.:\[\]\/]/g, '')];
    this.B = B; const P = k => B(k).getWorldPosition(new THREE.Vector3());
    const sk = mat(o.skin), sh = mat(o.shirt), pa = mat(o.pants), shoe = mat(o.shoes), hm = mat(o.hair, { rough: .7 });
    const seg = (bone, a, b, w, d, m, ext = 0, extA = 0) => { const dir = b.clone().sub(a), len = dir.length(); dir.normalize();
      const A = a.clone().addScaledVector(dir, -extA), Bp = b.clone().addScaledVector(dir, ext); return this.put(bone, new THREE.Mesh(rbox(w, len + ext + extA, d, Math.min(w, d) * .18), m), A.add(Bp).multiplyScalar(.5), new THREE.Quaternion().setFromUnitVectors(Y, dir)); };
    // proportions from the skeleton: heights in metres (the mocap character is ~1.83 m)
    const hips = P('hips'), mid = P('mid'), neck = P('neck'), head = P('head');
    const sw = .56, sd = .3, lw = .25;
    const neckY = neck.y;
    this.put('chest', new THREE.Mesh(rbox(sw, neckY - mid.y + .02, sd, .05), sh), new THREE.Vector3(0, (neckY + mid.y) / 2 + .01, mid.z));
    this.put('hips', new THREE.Mesh(rbox(sw * .96, mid.y - hips.y + .1, sd * .97, .05), o.belt ? mat(o.belt) : pa), new THREE.Vector3(0, (mid.y + hips.y) / 2 - .05, hips.z));
    if (o.belt) this.put('hips', new THREE.Mesh(rbox(sw * .99, .06, sd, .02), mat(o.belt)), new THREE.Vector3(0, mid.y - .01, hips.z));
    // head: a cube with the painted face on +z
    const hs = .42; this.headBox = this.put('head', new THREE.Mesh(rbox(hs, hs * .95, hs * .95, .06), [sk, sk, sk, sk, faceMat, sk]), new THREE.Vector3(0, head.y + hs * .42, head.z + .02));
    this.put('neck', new THREE.Mesh(new THREE.CylinderGeometry(.08, .08, .12, 14), sk), new THREE.Vector3(0, neckY + .02, neck.z));
    const hc = new THREE.Vector3(0, head.y + hs * .42, head.z + .02);
    // arms / legs
    ['L', 'R'].forEach(s => {
      const ua = P('ua' + s), fa = P('fa' + s), h = P('h' + s), fi = P('fi' + s), th = P('th' + s), shn = P('sh' + s), ft = P('ft' + s), to = P('to' + s);
      seg('ua' + s, ua, fa, lw, lw, o.sleeves === false ? sk : sh, .03, .05);
      seg('fa' + s, fa, h, lw * .94, lw * .94, o.longSleeves ? sh : sk, .0, .02);
      seg('h' + s, h, fi.clone().lerp(h, -.1), lw * .9, lw * .78, o.gloves ? mat(o.gloves) : sk, .02, .0);
      const thx = new THREE.Vector3(Math.sign(th.x) * .14, th.y, th.z), shx = new THREE.Vector3(Math.sign(th.x) * .14, shn.y, shn.z), ftx = new THREE.Vector3(Math.sign(th.x) * .14, ft.y, ft.z);
      seg('th' + s, thx, shx, lw * 1.08, lw * 1.12, pa, .03, .06); seg('sh' + s, shx, ftx, lw * 1.04, lw * 1.08, pa, .0, .02);
      this.put('ft' + s, new THREE.Mesh(rbox(lw * 1.1, .12, .34, .04), shoe), new THREE.Vector3(Math.sign(th.x) * .14, .06, (ft.z + to.z) / 2 + .03));
    });
    // hair / hood
    const r = rng(o.seed || 7);
    if (o.hood) { const h = mat(o.hood, { rough: .85 }); this.put('head', new THREE.Mesh(rbox(hs * 1.18, hs * .34, hs * 1.14, .05), h), hc.clone().add(new THREE.Vector3(0, hs * .55, -.01)));
      this.put('head', new THREE.Mesh(rbox(hs * 1.18, hs * 1.05, hs * .24, .04), h), hc.clone().add(new THREE.Vector3(0, .02, -hs * .56)));
      [-1, 1].forEach(sx => this.put('head', new THREE.Mesh(rbox(hs * .12, hs * .95, hs * 1.08, .02), h), hc.clone().add(new THREE.Vector3(sx * hs * .57, .02, 0)))); }
    else if (o.hair) {
      this.put('head', new THREE.Mesh(rbox(hs * 1.09, hs * .26, hs * 1.06, .05), hm), hc.clone().add(new THREE.Vector3(0, hs * .52, -.01)));
      this.put('head', new THREE.Mesh(rbox(hs * 1.09, hs * .7, hs * .2, .04), hm), hc.clone().add(new THREE.Vector3(0, hs * .2, -hs * .5)));
      [-1, 1].forEach(sx => this.put('head', new THREE.Mesh(rbox(hs * .1, hs * .45, hs * .9, .02), hm), hc.clone().add(new THREE.Vector3(sx * hs * .53, hs * .32, -.03))));
      if (o.longHair) this.put('head', new THREE.Mesh(rbox(hs * 1.12, hs * 1.4, hs * .24, .04), hm), hc.clone().add(new THREE.Vector3(0, -hs * .25, -hs * .52)));
      const cone = new THREE.ConeGeometry(hs * .15, hs * .55, 5), n = o.hairStyle === 'neat' ? 0 : 16;
      for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, m = new THREE.Mesh(cone, hm); const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.sin(a) * 1.6 + (r() - .5) * .6, 0, -Math.cos(a) * 1.6 + (r() - .5) * .6));
        this.put('head', m, hc.clone().add(new THREE.Vector3(Math.cos(a) * hs * .47, hs * (.55 + r() * .15), Math.sin(a) * hs * .45 - .01)), q); }
      const fr = o.hairStyle === 'neat' ? 3 : 6; for (let i = 0; i < fr; i++) { const m = new THREE.Mesh(cone, hm); m.scale.set(1.1, 1 + r() * .4, .6);
        this.put('head', m, hc.clone().add(new THREE.Vector3(-hs * .38 + i * hs * .76 / (fr - 1), hs * .47, hs * .47)), new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI - .5, 0, (r() - .5) * .7))); }
    }
    if (o.beardBlock) this.put('head', new THREE.Mesh(rbox(hs * 1.04, hs * .3, hs * .18, .04), mat(o.beardBlock)), hc.clone().add(new THREE.Vector3(0, -hs * .36, hs * .44)));
    if (o.scarf) { const smat = mat(o.scarf, { rough: .65 }); const ring = new THREE.Mesh(new THREE.TorusGeometry(.17, .055, 10, 24), smat); this.put('chest', ring, new THREE.Vector3(0, neckY + .0, neck.z - .01), new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2, 0, 0))); ring.scale.set(1.15, .95, 1);
      const tail = new THREE.Group(); this.put('chest', tail, new THREE.Vector3(.1, neckY - .01, neck.z - .16)); this.tail = []; let prev = tail;
      for (let i = 0; i < 7; i++) { const g = new THREE.Group(); g.position.y = i ? -.11 : 0; const m = new THREE.Mesh(rbox(.13, .12, .03, .01), smat); m.position.y = -.055; m.castShadow = true; g.add(m); prev.add(g); prev = g; this.tail.push(g); } }
    if (o.cloak) { const c = new THREE.Mesh(rbox(sw * 1.05, 1.0, .05, .02), mat(o.cloak, { rough: .85 })); const g = new THREE.Group(); this.put('chest', g, new THREE.Vector3(0, neckY - .02, mid.z - sd * .58)); c.position.y = -.5; c.castShadow = true; g.add(c); this.cloak = g; }
    this.bind = {}; Object.keys(M).forEach(k => { const b = B(k); if (b) this.bind[k] = b.getWorldPosition(new THREE.Vector3()); }); this.root.updateMatrixWorld(true); this._hip0 = this.root.worldToLocal(this.bind.hips.clone());
    this.props = {};
    this.root.traverse(n => { if (n.isMesh && n.visible) { n.castShadow = true; n.receiveShadow = true; } });
    this.mixer = new THREE.AnimationMixer(this.root);
  }
  // add obj to a bone so that it sits at world position/rotation (bind pose, character at origin facing +z)
  put(boneKey, obj, wpos, wq = new THREE.Quaternion()) {
    const bone = this.B(boneKey); bone.updateMatrixWorld(true);
    const W = new THREE.Matrix4().compose(wpos, wq, obj.scale.clone()), L = bone.matrixWorld.clone().invert().multiply(W);
    L.decompose(obj.position, obj.quaternion, obj.scale); obj.castShadow = obj.receiveShadow = true; bone.add(obj); return obj;
  }
  has(c) { return !!this.clips[c]; }
  pose(name, t, name2, t2, w2 = 0) {
    this.mixer.stopAllAction(); const c1 = this.clips[name]; const a1 = this.mixer.clipAction(c1); a1.reset(); a1.play(); a1.setEffectiveWeight(1 - w2);
    a1.time = this.o.noLoop?.[name] ? Math.min(t, c1.duration - 1e-3) : ((t % c1.duration) + c1.duration) % c1.duration;
    if (name2 && w2 > 0) { const c2 = this.clips[name2]; const a2 = this.mixer.clipAction(c2); a2.reset(); a2.play(); a2.setEffectiveWeight(w2); a2.time = ((t2 % c2.duration) + c2.duration) % c2.duration; }
    this.mixer.update(0); this.root.updateMatrixWorld(true);
    if (LOCK.has(name)) { // cancel horizontal root drift of combo clips: keep the hips over the bind spot
      const hb = this.B('hips'), arm = this.root.children[0]; if (!this._arm0) this._arm0 = arm.position.clone(); arm.position.copy(this._arm0); this.root.updateMatrixWorld(true);
      const w = hb.getWorldPosition(new THREE.Vector3()), b0 = this.root.localToWorld(this._hip0.clone());
      const pa = arm.parent, l1 = pa.worldToLocal(w.clone()), l0 = pa.worldToLocal(new THREE.Vector3(b0.x, w.y, b0.z)); arm.position.x += l0.x - l1.x; arm.position.z += l0.z - l1.z; this.root.updateMatrixWorld(true); }
  }
}
export const LOCK = new Set(['Sword_Regular_A', 'Sword_Regular_B', 'Sword_Regular_A_Rec', 'Sword_Regular_B_Rec', 'Sword_Regular_Combo', 'Sword_Regular_C', 'Sword_Dash_RM', 'Hit_Knockback', 'Hit_Knockback_RM', 'Roll_RM', 'Sword_Attack_RM']);

export class Character {
  constructor(o = {}) {
    this.o = o = Object.assign({ skin: '#f2c49b', shirt: '#2a2a30', pants: '#3a3f4a', shoes: '#1d1d22', hair: '#15110f', mood: 'calm', scale: 1, seed: 7 }, o);
    this.faceMat = new THREE.MeshStandardMaterial({ map: faceTex(o), roughness: .55 }); this.faces = { [o.mood]: this.faceMat.map };
    this.root = new THREE.Group(); this.rigs = { ual1: new Rig('ual1', o, this.faceMat), ue: new Rig('ue', o, this.faceMat) };
    Object.values(this.rigs).forEach(r => this.root.add(r.root)); this.root.scale.setScalar(o.scale); this.cur = this.rigs.ue;
  }
  setMood(m) { if (this.o.mood === m) return; this.o.mood = m; if (!this.faces[m]) this.faces[m] = faceTex(this.o); this.faceMat.map = this.faces[m]; this.faceMat.needsUpdate = true; }
  rigFor(c) { return this.rigs.ue.has(c) ? this.rigs.ue : this.rigs.ual1; }
  // pose with optional cross-fade into a second clip (both must live on the same skeleton; else the second wins when w2 > .5)
  pose(c, t, c2, t2, w2 = 0) { let r = this.rigFor(c); if (c2 && w2 > 0 && this.rigFor(c2) !== r) { if (w2 > .5) { r = this.rigFor(c2); c = c2; t = t2; } c2 = null; w2 = 0; }
    Object.values(this.rigs).forEach(x => x.root.visible = x === r); this.cur = r; r.pose(c, t, c2, t2, w2); return r; }
  place(x, y, z, ry = 0) { this.root.position.set(x, y, z); this.root.rotation.y = ry; }
  // add a prop to a bone on BOTH rigs (cloned), given its world placement in bind pose
  prop(key, boneKey, make, wpos, wq) { Object.values(this.rigs).forEach(r => { const o = make(); r.props[key] = r.put(boneKey, o, wpos.clone(), wq ? wq.clone() : undefined); }); }
  // prop at a bone: wq = world rotation in bind pose, off = world offset from the bone's bind position (or a function of the rig)
  propAt(key, boneKey, make, wq, off = new THREE.Vector3()) { Object.values(this.rigs).forEach(r => { const o = make(); const p = r.bind[boneKey].clone().add(typeof off === 'function' ? off(r) : off); r.props[key] = r.put(boneKey, o, p, wq ? wq.clone() : undefined); }); }
  showProp(key, v) { Object.values(this.rigs).forEach(r => { if (r.props[key]) r.props[key].visible = v; }); }
  wind(t, k = 1) { Object.values(this.rigs).forEach(r => { (r.tail || []).forEach((s, i) => { s.rotation.x = (i ? .05 : 1.05) * k + Math.sin(t * 7 + i * .9) * .15 * k; s.rotation.z = Math.sin(t * 5.5 + i * 1.3) * .12 * k; });
    if (r.cloak) r.cloak.rotation.x = .1 + (.12 + Math.sin(t * 2.6) * .06) * k; }); }
  headWorld() { return this.cur.headBox.getWorldPosition(new THREE.Vector3()); }
  boneWorld(k) { return this.cur.B(k).getWorldPosition(new THREE.Vector3()); }
}
export { MAPS };
