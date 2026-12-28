// naturekit.js - Quaternius Stylized Nature MegaKit (CC0) for three r186: load models by name, scatter them as instances,
// foliage that sways in the wind (time uniform), optional snow on upward faces, alpha-tested leaves and grass.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

export const WIND = { value: 0 };           // seconds; set every frame
const L = new GLTFLoader(), CACHE = new Map();
const isLeaf = n => /leaf|leaves|grass|flower|petal|fern|clover|plant|bush/i.test(n);

function patch(m, o) {
  const leafy = isLeaf(m.name || '') || o.leafy;
  if (m.map) m.map.colorSpace = THREE.SRGBColorSpace;
  if (!m.map && m.opacity < .02) { m.opacity = 1; m.alphaTest = 0; m.transparent = false; }
  if (leafy) { m.alphaTest = .45; m.transparent = false; m.side = THREE.DoubleSide; }
  m.roughness = Math.max(m.roughness ?? 1, .75); m.metalness = 0;
  const snow = o.snow || 0, sway = leafy ? (o.sway ?? .06) : (o.trunkSway ?? .012), tint = new THREE.Color(o.tint || '#ffffff');
  m.color.multiply(tint);
  m.onBeforeCompile = s => {
    s.uniforms.uTime = WIND; s.uniforms.uSnow = { value: snow }; s.uniforms.uSway = { value: sway };
    s.vertexShader = 'uniform float uTime; uniform float uSway; varying vec3 vWN;\n' + s.vertexShader
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        vec4 wp0 = modelMatrix * vec4(position, 1.0);
        #ifdef USE_INSTANCING
          wp0 = modelMatrix * instanceMatrix * vec4(position, 1.0);
        #endif
        float hgt = max(position.y, 0.0);
        float ph = wp0.x * .21 + wp0.z * .17;
        transformed.x += sin(uTime * 1.7 + ph) * uSway * hgt * hgt * .35 + sin(uTime * 4.3 + ph * 3.) * uSway * .25 * hgt;
        transformed.z += cos(uTime * 1.3 + ph) * uSway * hgt * hgt * .2;`)
      .replace('#include <defaultnormal_vertex>', `#include <defaultnormal_vertex>
        vWN = normalize(mat3(modelMatrix) * objectNormal);`);
    s.fragmentShader = 'uniform float uSnow; varying vec3 vWN;\n' + s.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
        float sn = uSnow * smoothstep(.25, .7, vWN.y);
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.93, .96, 1.0), sn);`);
  };
  m.customProgramCacheKey = () => `nk${snow}_${sway}_${o.tint || ''}_${leafy}`;
  m.needsUpdate = true;
}

// load a model by file name (no extension); returns a Group template (cloned materials per option set)
export async function nature(name, o = {}, base = o.base || './assets3d/quaternius/nature/') {
  const key = name + JSON.stringify(o);
  if (CACHE.has(key)) return CACHE.get(key);
  const p = (async () => { const g = (await L.loadAsync(base + (/\.(glb|gltf)$/.test(name) ? name : name + '.gltf'))).scene;
    const mats = new Map();
    g.traverse(n => { if (n.isMesh) { n.castShadow = o.shadow !== false; n.receiveShadow = true;
      const arr = Array.isArray(n.material) ? n.material : [n.material];
      const nm = arr.map(m => { if (!mats.has(m)) { const c = m.clone(); c.name = m.name; patch(c, o); mats.set(m, c); } return mats.get(m); });
      n.material = Array.isArray(n.material) ? nm : nm[0]; } });
    return g; })();
  CACHE.set(key, p); return p;
}
// place a clone
export async function put(parent, name, x, y, z, ry = 0, s = 1, o = {}) { const t = await nature(name, o); const c = t.clone(); c.position.set(x, y, z); c.rotation.y = ry; c.scale.setScalar(s); parent.add(c); return c; }
// scatter many copies as InstancedMeshes (one per sub-mesh). list = [[x,y,z,ry,s], ...]
export async function scatter(parent, name, list, o = {}) {
  const t = await nature(name, o); t.updateMatrixWorld(true); const out = [];
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(), P = new THREE.Vector3();
  t.traverse(n => { if (!n.isMesh) return; const im = new THREE.InstancedMesh(n.geometry, n.material, list.length); im.castShadow = o.shadow !== false; im.receiveShadow = true;
    list.forEach(([x, y, z, ry = 0, s = 1], i) => { M.compose(P.set(x, y, z), Q.setFromEuler(E.set(0, ry, 0)), S.set(s, s, s)); M.multiply(n.matrixWorld); im.setMatrixAt(i, M); });
    im.computeBoundingSphere(); im.frustumCulled = false; parent.add(im); out.push(im); });
  return out;
}
