# Inside EP3 (Idukki dam has no shutters): path-traced Cycles film on real terrain. 1 unit = 10 m; origin = middle of the arch dam; z 0 = the lake.
# python3 tools/blender/idukki03.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# ground: AWS terrain tiles (SRTM), pictures: Sentinel-2 cloudless by EOX; prepared by build/inside03/geo/get.py + prep.py
import os, sys
__file__ = os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__), 'auto31.py')).read().split("# ---------------------------------------------------------------- the auto\n")[0])
import numpy as np
B3 = os.path.join(ROOT, 'build', 'inside03'); G = os.path.join(B3, 'geo'); S = json.load(open(os.path.join(B3, 'shots.json'))); END = 69.95; U = .1
def empty(n, loc=(0, 0, 0), par=None): e = bpy.data.objects.new(n, None); sc.collection.objects.link(e); e.location = loc; e.parent = par; return e
def kids(e): return [q for c_ in e.children for q in [c_] + kids(c_)]
def vis(e, on): [setattr(q, 'hide_render', not on) for q in kids(e) + [e]]
GEO, SEC, CUT, HALL = empty('GEO'), empty('SEC', (3000, 0, 0)), empty('CUT', (0, 3000, 0)), empty('HALL', (-3000, 0, 0))
def nodes(m): return m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
def mesh(V, Fc, m, par, name='m', smooth=True, uv=None):
    me = bpy.data.meshes.new(name); V = np.asarray(V, np.float32); Fc = np.asarray(Fc, np.int32); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); k = Fc.shape[1]; me.loops.add(len(Fc) * k); me.loops.foreach_set('vertex_index', Fc.ravel()); me.polygons.add(len(Fc)); me.polygons.foreach_set('loop_start', np.arange(len(Fc), dtype=np.int32) * k); me.polygons.foreach_set('loop_total', np.full(len(Fc), k, np.int32))
    if uv is not None: l = me.uv_layers.new(); l.data.foreach_set('uv', np.asarray(uv, np.float32)[Fc.ravel()].ravel())
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth', np.full(len(me.polygons), smooth)); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M[m] if isinstance(m, str) else m); o.parent = par; return o
def quads(ny, nx, keep=None): i = np.arange(ny * nx).reshape(ny, nx); q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1); return q[keep] if keep is not None else q.reshape(-1, 4)
# ---------------------------------------------------------------- ground
D = np.load(os.path.join(G, 'ground.npz')); nx, ny, nz, fx, fy, fz = (D[k] for k in ('nx', 'ny', 'nz', 'fx', 'fy', 'fz')); MM = 4.707; KX, KY, KZ, KW = (D[k] for k in ('kx', 'ky', 'kz', 'kw'))
def ground_mat(name, img, detail):
    m = mat(name, (.1, .2, .05), 0, .95, 0, .5, .8); N, L, b = nodes(m); t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(G, img)); t.interpolation = 'Cubic'; t.extension = 'EXTEND'; g = N.new('ShaderNodeNewGeometry'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = detail; n.inputs['Detail'].default_value = 10; n.inputs['Roughness'].default_value = .7; L.new(g.outputs['Position'], n.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .3; mr.inputs['From Max'].default_value = .7; mr.inputs['To Min'].default_value = .45; mr.inputs['To Max'].default_value = 1.05; L.new(n.outputs['Fac'], mr.inputs['Value']); mu = N.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; L.new(t.outputs['Color'], mu.inputs[6]); L.new(mr.outputs[0], mu.inputs[7])
    sx = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], sx.inputs[0]); sl = N.new('ShaderNodeMapRange'); sl.inputs['From Min'].default_value = .80; sl.inputs['From Max'].default_value = .62; L.new(sx.outputs['Z'], sl.inputs['Value']); rk = N.new('ShaderNodeValToRGB'); rk.color_ramp.elements[0].color = (.045, .036, .028, 1); rk.color_ramp.elements[1].color = (.24, .19, .14, 1); rk.color_ramp.elements[0].position = .3; rk.color_ramp.elements[1].position = .7; L.new(n.outputs['Fac'], rk.inputs['Fac'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(sl.outputs[0], mx.inputs[0]); L.new(mu.outputs[2], mx.inputs[6]); L.new(rk.outputs['Color'], mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color']); return m
X, Y = np.meshgrid(nx, ny); V = np.stack([X * U, Y * U, nz * U], -1).reshape(-1, 3); uv = np.stack([(667 + X / MM) / 1024, 1 - (411 - Y / MM) / 768], -1).reshape(-1, 2); NEAR = mesh(V, quads(*nz.shape), ground_mat('gnear', 'tex15.jpg', .55), GEO, 'near', True, uv)
Xf, Yf = np.meshgrid(fx, fy); V = np.stack([Xf * U, Yf * U, fz * U], -1).reshape(-1, 3); uv = np.stack([(4096 + 667 + Xf / MM) / 4 / 1792, 1 - (3584 + 411 - Yf / MM) / 4 / 2304], -1).reshape(-1, 2); xc, yc = Xf[:-1, :-1] + 18, Yf[:-1, :-1] + 18
FAR = mesh(V, quads(*fz.shape, ~((xc > nx[0] + 30) & (xc < nx[-1] - 30) & (yc > ny[0] + 30) & (yc < ny[-1] - 30)) & ~((xc > KX[0] + 30) & (xc < KX[-1] - 30) & (yc > KY[0] + 30) & (yc < KY[-1] - 30))), ground_mat('gfar', 'tex13.jpg', .12), GEO, 'far', True, uv)
def wmat(name, col, sc_, bump, rough=.06):
    m = mat(name, col, 0, rough, 0, bump, sc_); N, L, b = nodes(m); g = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); L.new(g.outputs['Position'], mp.inputs['Vector']); t = [q for q in N if q.type == 'TEX_NOISE'][0]; L.new(mp.outputs[0], t.inputs['Vector']); b.inputs['IOR'].default_value = 1.33; m['mp'] = mp.name; return m
M['lake'] = wmat('lake', (.010, .045, .062), 1.4, .10); M['river'] = wmat('river', (.03, .07, .06), 3, .3, .12)
nw, fw = D['nw'], D['fw']; k = nw[:-1, :-1] & nw[1:, 1:] & nw[:-1, 1:] & nw[1:, :-1]; c4 = lambda q: np.stack([q[:-1, :-1], q[1:, 1:], q[:-1, 1:], q[1:, :-1]]); xq, yq = c4(X).mean(0), c4(Y).mean(0); uq, vq = (xq + 1073) * .768 + (yq - 287) * .64, -(xq + 1073) * .64 + (yq - 287) * .768
k |= c4(nw).any(0) & ((c4(nw) | (c4(nz) > 0)).all(0) | (np.abs(uq) < 335) & (vq < 3.5))   # water runs in under the shore and up to the dam, no saw-tooth edge
mesh(np.stack([X * U, Y * U, 0 * X], -1).reshape(-1, 3), quads(*nz.shape, k), 'lake', GEO, 'lake')
k = (fw[:-1, :-1] | fw[1:, 1:]) & ~((xc > nx[0] + 20) & (xc < nx[-1] - 20) & (yc > ny[0] + 20) & (yc < ny[-1] - 20)) & ~((xc > KX[0] + 20) & (xc < KX[-1] - 20) & (yc > KY[0] + 20) & (yc < KY[-1] - 20)); mesh(np.stack([Xf * U, Yf * U, 0 * Xf - .02], -1).reshape(-1, 3), quads(*fz.shape, k), 'lake', GEO, 'lakef')
Xk, Yk = np.meshgrid(KX, KY); uk_, vk_ = (Xk + 9936) * .814 + (Yk + 4448) * .581, -(Xk + 9936) * .581 + (Yk + 4448) * .814; m_ = (np.abs(uk_) < 262) & (vk_ > -4) & (vk_ < 62); KZ = np.where(m_, np.minimum(KZ, -(np.maximum(vk_, 0) - 8) / .74 - 18), KZ); uv = np.stack([(4096 + 667 + Xk / MM) / 4 / 1792, 1 - (3584 + 411 - Yk / MM) / 4 / 2304], -1).reshape(-1, 2); mesh(np.stack([Xk * U, Yk * U, KZ * U], -1).reshape(-1, 3), quads(*KZ.shape), ground_mat('gkul', 'tex13.jpg', .45), GEO, 'kul', True, uv)
k = KW[:-1, :-1] | KW[1:, 1:]; mesh(np.stack([Xk * U, Yk * U, 0 * Xk], -1).reshape(-1, 3), quads(*KZ.shape, k), 'lake', GEO, 'lakek')
dn, al = Vector((.916, .402, 0)), Vector((.402, -.916, 0)); W2 = lambda s, a, z: (dn * s + al * a) * U + Vector((0, 0, z * U))
# trees: leafy crowns on the green, not too steep ground close to the dams
def crown_mesh(seed, n=950):
    rr = random.Random(seed); bm = bmesh.new()
    for _ in range(n):
        d = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1))).normalized(); q = Vector((d.x, d.y, d.z * .85 + .55)) * rr.uniform(.8, 1.05); a1 = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, .6))).normalized() * .13; b1 = a1.cross(d).normalized() * .09; bm.faces.new([bm.verts.new(v) for v in (q - a1, q + b1, q + a1, q - b1)])
    me = bpy.data.meshes.new('cr'); bm.to_mesh(me); bm.free(); return me
lf = mat('tree', (.03, .09, .015), 0, .6, .1); N_, L_n, b_ = nodes(lf); oi = N_.new('ShaderNodeObjectInfo'); cr = N_.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (.018, .065, .012, 1); cr.color_ramp.elements[1].color = (.10, .19, .035, 1); L_n.new(oi.outputs['Random'], cr.inputs['Fac']); L_n.new(cr.outputs[0], b_.inputs['Base Color'])
def forest(P, sizes, par, nm):
    rr = np.random.default_rng(5); w_ = np.arange(len(P)) % 3
    for q in range(3):
        p = P[w_ == q]; s = sizes[w_ == q]; a = rr.uniform(0, 6.28, len(p)); h = s / 2; c, d = np.cos(a) * h * 1.414, np.sin(a) * h * 1.414; Q = np.stack([np.stack([p[:, 0] + e, p[:, 1] + f, p[:, 2]], -1) for e, f in ((c, d), (-d, c), (-c, -d), (d, -c))], 1).reshape(-1, 3); o = mesh(Q, np.arange(len(Q)).reshape(-1, 4), lf, par, nm, False)
        me = crown_mesh(q); me.materials.append(lf); t = bpy.data.objects.new('tr', me); sc.collection.objects.link(t); t.parent = o; o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False
tx = np.asarray(bpy.data.images['tex15.jpg'].pixels[:], np.float32).reshape(1536, 2048, 4); rg = np.random.default_rng(9); n_ = 130000; px, py = rg.uniform(nx[0], nx[-1], n_), rg.uniform(ny[0], ny[-1], n_); ii, jj = ((px - nx[0]) / 5).astype(int).clip(1, len(nx) - 2), ((py - ny[0]) / 5).astype(int).clip(1, len(ny) - 2); h_ = nz[jj, ii]; sl_ = np.hypot(nz[jj, ii + 1] - nz[jj, ii - 1], nz[jj + 1, ii] - nz[jj - 1, ii]) / 10
c_ = tx[((1 - (411 - py / MM) / 768) * 1535).astype(int).clip(0, 1535), ((667 + px / MM) / 1024 * 2047).astype(int).clip(0, 2047)]; s_, a_ = px * .916 + py * .402, px * .402 - py * .916; u_, v_ = (px + 1073) * .768 + (py - 287) * .64, -(px + 1073) * .64 + (py - 287) * .768
ok = ((h_ > 3) | ((h_ < -5) & ~((np.abs(s_) < 90) & (np.abs(a_) < 60)))) & (sl_ < .95) & (c_[:, 1] > c_[:, 0] * .92) & ~nw[jj, ii] & ~((np.abs(u_) < 340) & (v_ > -20) & (v_ < 105)) & ~((np.abs(u_) < 45) & (v_ > 0) & (v_ < 420)) & ~((np.abs(a_) < 200) & (s_ > -60) & (s_ < 45)) & ~((a_ > -22) & (a_ < 100) & (s_ > 0) & (s_ < 268)); dd = np.minimum(np.hypot(px, py), np.hypot(px + 1073, py - 287)); ok &= rg.uniform(0, 1, n_) < np.clip(1.5 - dd / 900, .16, 1)
forest(np.stack([px[ok] * U, py[ok] * U, h_[ok] * U - .1], -1), rg.uniform(.34, .78, ok.sum()), GEO, 'forest'); print('trees', ok.sum())
from mathutils import noise as mno
n_ = 15000; s1, a1_ = rg.uniform(45, 275, n_), rg.uniform(-140, 150, n_); px, py = s1 * .916 + a1_ * .402, s1 * .402 - a1_ * .916; ii, jj = ((px - nx[0]) / 5).astype(int), ((py - ny[0]) / 5).astype(int); h_ = nz[jj, ii]; sl_ = np.hypot(nz[jj, ii + 1] - nz[jj, ii - 1], nz[jj + 1, ii] - nz[jj - 1, ii]) / 10; ok = (h_ > -157) & (sl_ < 1.0) & (np.array([mno.noise(Vector((a_1 * .03, b_1 * .03, 7.))) for a_1, b_1 in zip(s1, a1_)]) > -.12); forest(np.stack([px[ok] * U, py[ok] * U, h_[ok] * U - .03], -1), rg.uniform(.05, .17, ok.sum()), GEO, 'forestb'); print('bushes', ok.sum())
n_ = 26000; px, py = rg.uniform(KX[0], KX[-1], n_), rg.uniform(KY[0], KY[-1], n_); ii, jj = ((px - KX[0]) / 10).astype(int).clip(1, len(KX) - 2), ((py - KY[0]) / 10).astype(int).clip(1, len(KY) - 2); h_ = KZ[jj, ii]; u_, v_ = (px + 9936) * .814 + (py + 4448) * .581, -(px + 9936) * .581 + (py + 4448) * .814
ok = ((h_ > 4) & ~((np.abs(u_) < 230) & (np.abs(v_) < 110))) | ((h_ < -20) & (v_ > 72) & ~KW[jj, ii] & (np.array([mno.noise(Vector((a_1 * .012, b_1 * .012, 3.))) for a_1, b_1 in zip(u_, v_)]) > -.16)); forest(np.stack([px[ok] * U, py[ok] * U, h_[ok] * U - .1], -1), rg.uniform(.7, 1.6, ok.sum()), GEO, 'forestk')
# ---------------------------------------------------------------- the arch wall
def concrete(name, base=(.40, .385, .35), jx=1.5, jz=.3):
    m = mat(name, base, 0, .85, 0, .15, 3); N, L, b = nodes(m); tc = N.new('ShaderNodeUVMap'); br = N.new('ShaderNodeTexBrick'); br.offset = 0; br.inputs['Color1'].default_value = (*[c_ * 1.06 for c_ in base], 1); br.inputs['Color2'].default_value = (*[c_ * .93 for c_ in base], 1); br.inputs['Mortar'].default_value = (*[c_ * .62 for c_ in base], 1); br.inputs['Scale'].default_value = 1; br.inputs['Mortar Size'].default_value = .014; br.inputs['Brick Width'].default_value = jx; br.inputs['Row Height'].default_value = jz; L.new(tc.outputs[0], br.inputs['Vector'])
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.6, .10, 1); n = N.new('ShaderNodeTexNoise'); n.inputs['Detail'].default_value = 8; n.inputs['Scale'].default_value = 1.2; L.new(tc.outputs[0], mp.inputs[0]); L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .35; r.inputs['From Max'].default_value = .62; r.inputs['To Min'].default_value = .50; r.inputs['To Max'].default_value = 1.05; L.new(n.outputs['Fac'], r.inputs['Value']); mu = N.new('ShaderNodeMix'); mu.data_type = 'RGBA'; mu.blend_type = 'MULTIPLY'; mu.inputs[0].default_value = 1; L.new(br.outputs['Color'], mu.inputs[6]); L.new(r.outputs[0], mu.inputs[7]); L.new(mu.outputs[2], b.inputs['Base Color']); return m
M['conc'] = concrete('conc'); M['core'] = mat('core', (.62, .30, .10), 0, .8, 0, .3, 6, (.70, .38, .15)); M['grass'] = mat('grass', (.07, .16, .03), 0, .95, 0, .6, 3, (.13, .20, .05)); M['strata'] = mat('strata', (.20, .13, .085), 0, .95, 0, .5, .35, (.13, .085, .06)); M['rock'] = mat('rock', (.17, .12, .085), 0, .95, 0, .9, 1.2, (.10, .075, .06)); M['wblue'] = mat('wblue', (.03, .20, .42), 0, .08, .4)
M['arrowW'] = mat('arrowW', (.03, .35, 1.), 0, .3, .3, emit=.9); M['arrowH'] = mat('arrowH', (1., .32, .02), 0, .3, .3, emit=.9); M['limeE'] = mat('limeE', (.42, 1., .03), 0, .4, emit=1.1); M['redE'] = mat('redE', (1, .05, .03), 0, .4, emit=.9)
def lev(e): th = .775 * (.36 + .64 * e); R = 236 * (.74 + .26 * e); s0 = -40 + 16 * (1 - e) ** 1.5 - 26 * e * (1 - e); return th, R, s0, 19.81 + (7.62 - 19.81) * e ** .85
def wall_pt(e, q, off=0.):   # e 0..1 height, q -1..1 along the arc, off metres from the lake face
    th, R, s0, _ = lev(e); r = R - off; a = q * th * 1.05; return s0 + R - r * math.cos(a), r * math.sin(a), -163 + 169 * e
def wall(par, q0, q1, f, nq=90, ne=40):
    V, uv, Fc = [], [], []
    for side in (0, 1):
        for i in range(ne + 1):
            e = i / ne
            for j in range(nq + 1): q = q0 + (q1 - q0) * j / nq; s, a, z = wall_pt(e, q, side * lev(e)[3]); V.append(f(s, a, z)); uv.append((q * 18.3, 16.9 * e))
    w = nq + 1; h = (ne + 1) * w
    for i in range(ne):
        for j in range(nq): p = i * w + j; Fc += [(p, p + w, p + w + 1, p + 1), (h + p, h + p + 1, h + p + w + 1, h + p + w)]
    for j in range(nq): p = ne * w + j; Fc.append((p, h + p, h + p + 1, p + 1))
    o = mesh(V, Fc, 'conc', par, 'wall', True, uv); return o
WALL = wall(GEO, -1, 1, W2); [tube([W2(*(lambda p: (p[0], p[1], 6.0 + dz))(wall_pt(1, -1 + j / 20, off))) for j in range(41)], .012, 'white', GEO) for off in (.4, 7.2) for dz in (.6, 1.1)]
CLINE = tube([W2(*(lambda p: (p[0], p[1], 8.5))(wall_pt(1, -1 + j / 20, 3.8))) for j in range(41)], .22, 'limeE', GEO)
def bus(par, loc, rz, k=1.):
    e = empty('bus', loc, par); e.rotation_euler.z = rz; e.scale = (k,) * 3; box((1.05, .25, .24), (0, 0, .17), 'red', .03, e); box((.98, .256, .09), (0, 0, .21), 'black', .01, e); box((1.0, .24, .02), (0, 0, .295), 'white', .01, e); [cyl(.05, .27, (x, 0, .05), 'rubber', (P2, 0, 0), e, 20, 0) for x in (-.33, .33)]; return e
P2 = math.pi / 2; BUS = bus(GEO, W2(*wall_pt(1, -.35, 3.8)), math.atan2(-.916, .402)); BUSF = bus(GEO, W2(62, 8, -158), .6)
bpy.ops.mesh.primitive_plane_add(size=1); POOL = bpy.context.object; POOL.parent = GEO; POOL.location = W2(60, 0, -160.5); POOL.scale = (22, 9, 1); POOL.rotation_euler.z = math.atan2(.402, .916); POOL.data.materials.append(M['river'])
def arrow(par, m, p, q, r=.35, nm='arr'):
    p, q = Vector(p), Vector(q); d = q - p; L_ = d.length; e = empty(nm, p, par); e.rotation_euler = d.to_track_quat('X', 'Z').to_euler(); hd = min(L_ * .4, r * 3.4); cyl(r, L_ - hd, ((L_ - hd) / 2, 0, 0), m, (0, P2, 0), e, 28, .02); cyl(r * 2.1, hd, (L_ - hd / 2, 0, 0), m, (0, P2, 0), e, 28, .02, 0.); return e
AW = [arrow(GEO, 'arrowW', W2(wall_pt(1, q)[0] - 105 - 14 * abs(q), wall_pt(1, q)[1] * 1.18, 9), W2(wall_pt(1, q)[0] - 12, wall_pt(1, q)[1] * 1.02, 9), .55) for q in (-.78, -.4, 0, .4, .78)]
AH = [arrow(GEO, 'arrowH', W2(8 + 6, sg * 142, 16), W2(62, sg * 232, 26), 1.0) for sg in (-1, 1)]; AB = [arrow(GEO, 'arrowH', W2(*(lambda p: (p[0], p[1], 14))(wall_pt(1, sg * q0, 3.8))), W2(*(lambda p: (p[0], p[1], 14))(wall_pt(1, sg * q1, 3.8))), .62) for sg in (-1, 1) for q0, q1 in ((.08, .36), (.42, .70))]
# height tape in front of the wall
TAPE = empty('TAPE', (0, 0, 0), GEO); tube([W2(70, 0, -163), W2(70, 0, 6)], .10, 'limeE', TAPE); [tube([W2(70, -9, z), W2(70, 9, z)], .10, 'limeE', TAPE) for z in (-163, 6)]
# ---------------------------------------------------------------- Cheruthoni: straight gravity dam with five gates
CH = empty('CH', (-107.3, 28.7, 0), GEO); CH.rotation_euler.z = math.atan2(.64, .768)      # local x along the dam, local y downstream
def prof(z): return .8 if z > -.4 else .8 + (-.4 - z) * .74     # thickness below the crest
def dampart(x0, x1, par, top=.6, y0=-.2):
    zs = [top, -.4] + [-.4 - i * 1.2 for i in range(1, 11)]; V = []; uv = []; Fc = []
    for x in (x0, x1):
        for z in zs: V += [(x, y0, z), (x, y0 + prof(z), z)]; uv += [(x, z), (x, z)]
    m = len(zs) * 2
    for i in range(len(zs) - 1): a = 2 * i; Fc += [(a + 1, a + 3, m + a + 3, m + a + 1), (a, m + a, m + a + 2, a + 2), (a, a + 2, a + 3, a + 1), (m + a, m + a + 1, m + a + 3, m + a + 2)]
    Fc.append((0, 1, m + 1, m)); return mesh(V, Fc, 'conc', par, 'dam', False, uv)
dampart(-33, -3.75, CH); dampart(3.75, 33, CH); [tube([(x0, y_, .6 + .07), (x1, y_, .6 + .07)], .014, 'white', CH) for x0, x1 in ((-33, 33),) for y_ in (-.15, .55)]
SILL = -.95; chute = lambda y: SILL - .02 * y - .10 * y * y if y < 3 else (SILL - .06 - .9 - (y - 3) * .72 if y < 9.2 else SILL - .96 - 4.464 + (y - 9.2) ** 2 * .10)
ys_ = [-.2 + i * .25 for i in range(43)]; V = [(x, y, chute(max(0, y))) for x in (-3.75, 3.75) for y in ys_]; m_ = len(ys_); mesh(V, [(i, i + 1, m_ + i + 1, m_ + i) for i in range(m_ - 1)], 'conc', CH, 'chute', True, [(v[0], v[1]) for v in V])
for x in (-3.75, 3.75): V = [(x + w_, y, chute(max(0, y)) + dz) for w_ in (-.12, .12) for y in ys_ for dz in (-7, .75)]; n2 = m_ * 2; Fc = [f for i in range(m_ - 1) for a in [2 * i] for f in ((a, a + 2, a + 3, a + 1), (n2 + a, n2 + a + 1, n2 + a + 3, n2 + a + 2), (a + 1, a + 3, n2 + a + 3, n2 + a + 1))] + [(n2 - 2, n2 - 1, 2 * n2 - 1, 2 * n2 - 2)]; mesh(V, Fc, 'conc', CH, 'cw', False, [(v[1], v[2]) for v in V])
V = [(x, ys_[-1], chute(ys_[-1]) - dz) for x in (-3.75, 3.75) for dz in (0, 7)]; mesh(V, [(0, 1, 3, 2)], 'conc', CH, 'lip', False, [(v[0], v[2]) for v in V])
GX = [(-2 + i) * 1.46 for i in range(5)]; GATES = []
for i in range(6): x = (-2.5 + i) * 1.46; box((.24, 1.9, 3.6), (x, .55, -1.02), 'conc', .02, CH); box((.24, .24, .7), (x, -.1, 1.0), 'conc', .02, CH)
box((7.7, .55, .14), (0, .25, .72), 'conc', .02, CH); box((7.7, .34, .30), (0, -.1, 1.45), 'cream' if 'cream' in M else 'white', .03, CH)
for x in GX:
    e = empty('gate', (x, .95, -.35), CH); GATES.append(e); a0 = [math.radians(140 + 7 * k_) for k_ in range(12)]; V = [(sx, 1.05 * math.cos(a), 1.05 * math.sin(a)) for a in a0 for sx in (-.6, .6)]; o = mesh(V, [(2 * k_, 2 * k_ + 1, 2 * k_ + 3, 2 * k_ + 2) for k_ in range(11)], 'red', e, 'skin'); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05
    [tube([(sx, 0, 0), (sx, 1.02 * math.cos(a), 1.02 * math.sin(a))], .03, 'red', e) for sx in (-.5, .5) for a in (math.radians(155), math.radians(195))]
def foam(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L, b = nodes(m); b.inputs['Base Color'].default_value = (.86, .90, .92, 1); b.inputs['Roughness'].default_value = .55; b.inputs['Emission Color'].default_value = (.8, .9, 1, 1); b.inputs['Emission Strength'].default_value = .10; tc = N.new('ShaderNodeUVMap'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3.2, .55, 1); L.new(tc.outputs[0], mp.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .68; L.new(mp.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .33; r.color_ramp.elements[1].position = .60; r.color_ramp.elements[0].color = (.26, .36, .38, 1); r.color_ramp.elements[1].color = (.93, .95, .96, 1); L.new(n.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .9; q.inputs['Distance'].default_value = .25; L.new(n.outputs['Fac'], q.inputs['Height']); L.new(q.outputs[0], b.inputs['Normal']); return m, mp
FOAM, FMP = foam('foam'); JETS = []
for x in GX:      # one sheet per gate: along the chute, off the lip, down to the river
    V, uv, L0 = [], [], 0; ny_ = 80
    for i in range(ny_ + 1):
        y = .15 + 16.8 * i / ny_; lip = ys_[-1]; z = chute(max(0, y)) + .16 if y < lip else chute(lip) + .16 + .26 * (y - lip) - .30 * (y - lip) ** 2; sp = .56 + .17 * min(1, y / 3) + .06 * max(0, y - lip)
        for j in range(9): w_ = -1 + j / 4; V.append((x + w_ * sp, y, max(-11.6, z) + (.10 + .02 * y) * (1 - w_ * w_) + .05 * math.sin(i * 1.7 + j * 2.3 + x))); uv.append((x + w_ * sp, y))
    o = mesh(V, [(i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j) for i in range(ny_) for j in range(8)], FOAM, CH, 'jet', True, uv); JETS.append(o)
bpy.ops.mesh.primitive_plane_add(size=1); RIV = bpy.context.object; RIV.parent = CH; RIV.location = (0, 34, -11.2); RIV.scale = (13, 50, 1); RIV.data.materials.append(M['river'])
def mist_mat():
    m = bpy.data.materials.new('mist'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; o = N('ShaderNodeOutputMaterial'); x = N('ShaderNodeMixShader'); t = N('ShaderNodeBsdfTransparent'); e = N('ShaderNodeEmission'); e.inputs[0].default_value = (.86, .92, .97, 1); e.inputs[1].default_value = .62; tc = N('ShaderNodeTexCoord'); gr = N('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; mp = N('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-1, -1, 0); mp.inputs['Scale'].default_value = (2, 2, 2); L(tc.outputs['UV'], mp.inputs[0]); L(mp.outputs[0], gr.inputs[0]); oi = N('ShaderNodeObjectInfo'); n = N('ShaderNodeTexNoise'); n.noise_dimensions = '4D'; n.inputs['Scale'].default_value = 3.2; n.inputs['Detail'].default_value = 6; L(tc.outputs['UV'], n.inputs['Vector']); L(oi.outputs['Object Index'], n.inputs['W']); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(gr.outputs['Fac'], mu.inputs[0]); L(n.outputs['Fac'], mu.inputs[1]); mg = N('ShaderNodeMath'); mg.operation = 'MULTIPLY'; mg.inputs[1].default_value = .42; mg.use_clamp = True; L(mu.outputs[0], mg.inputs[0]); L(mg.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
MIST = []; mm = mist_mat(); rr = random.Random(3)
for i in range(26): bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.parent = CH; o.data.materials.append(mm); o.pass_index = i * 7; o['p'] = (rr.uniform(-5, 5), rr.uniform(11.5, 15.5), rr.uniform(-11, -9.6)); o['s'] = rr.uniform(3, 6); o['v'] = rr.uniform(.5, 1.3); o.visible_shadow = False; MIST.append(o)
c.transparent_max_bounces = 24
PIN = {}; [PIN.__setitem__(k_, Vector(p)) for k_, p in dict(idukki=(0, 0, 3), cheru=(-107.3, 28.7, 3), kula=(-993.6, -444.8, 4)).items()]
KD = empty('KD', (-993.6, -444.8, 0), GEO); KD.rotation_euler.z = math.atan2(.581, .814); dampart(-25, 25, KD)
# ---------------------------------------------------------------- the wall cut in half
W3 = lambda s, a, z: Vector((s * U, a * U, z * U)); wall(SEC, 0, 1, W3)
ev = [i / 30 for i in range(31)]; V = [W3(*(lambda p: (p[0], p[1] - .3, p[2]))(wall_pt(e, 0, sd * lev(e)[3]))) for e in ev for sd in (0, 1)]; mesh(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(30)], 'core', SEC, 'cut', False)
def lakeface(e): return wall_pt(e, 0)[0]
V = [W3(s, -.2, z) for e in ev[:30] for s, z in ((-190, -163 + 169 * e), (lakeface(e) - .1, -163 + 169 * e))]; V[-2] = W3(-190, -.2, 0); V[-1] = W3(lakeface(.965), -.2, 0); mesh(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], 'wblue', SEC, 'wface', False)
V = [W3(-190, 0, 0), W3(-190, 260, 0)] + [W3(wall_pt(.965, q / 20)[0], wall_pt(.965, q / 20)[1], 0) for q in range(21)]; mesh([V[0], V[1]] + V[2:], [(0, 2 + i, 3 + i, 1) for i in range(20)], 'lake', SEC, 'wtop', False)
box((60, 6, 30), (3, 2.9, -31.35), 'strata', .1, SEC); BR = (0, 0)
hx = [(-19 + i * 1.0, 0 + j * 1.0) for i in range(45) for j in range(32)]; Vh = []
from mathutils import noise as mno
for i in range(61):
    for j in range(41): x, y = -19 + i * .75, j * .75; bz = -16.35 if y < 4.4 else -16.35 + 17.2 * ((y - 4.4) / 11.6) ** 1.08; bz = min(bz, 6.5 + .3 * (y - 16)); Vh.append((x, y, bz + .35 * mno.noise(Vector((x * .5, y * .5, 1))) * min(1, y / 2)))
mesh(Vh, quads(61, 41), 'rock', SEC, 'hill'); BUSS = bus(SEC, (6.6, .35, -16.3), .25)
ph = np.array([(x, y, z) for (x, y, z) in Vh if z > 1.4 or (x > 6 and z > -12)]); ph = ph[np.random.default_rng(1).uniform(0, 1, len(ph)) < .55]; forest(ph + np.random.default_rng(2).uniform(-.3, .3, ph.shape) * [1, 1, 0], np.random.default_rng(3).uniform(.5, 1.0, len(ph)), SEC, 'f2')
DIMB = empty('DIMB', (0, 0, 0), SEC); sb = wall_pt(0, 0)[0]; tube([W3(sb, -3, -168), W3(sb + 19.8, -3, -168)], .10, 'limeE', DIMB); [tube([W3(s, -3, -172), W3(s, -3, -164)], .10, 'limeE', DIMB) for s in (sb, sb + 19.8)]
# ---------------------------------------------------------------- the mountain cut open (a diagram: real profile, not to scale underground)
C = np.load(os.path.join(G, 'cut.npz')); r_, z_ = C['r'] * U, C['z'] * U; X0 = lambda r: r; lake_end = 0.
z_ = np.where(r_ < 28, np.minimum(z_, -1.2), z_); z_ = np.convolve(np.pad(z_, 2, mode='edge'), np.ones(5) / 5, 'valid'); BOT = -190.; nl = 12; dep = 60.
V = [(r_[i], 0, z_[i] if q else BOT) for i in range(len(r_)) for q in (0, 1)]; N, L, b = nodes(M['strata']); g = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.012, .05, .16); mp.inputs['Rotation'].default_value = (0, .10, 0); wn = N.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value = 1; wn.inputs['Detail'].default_value = 9; wn.inputs['Roughness'].default_value = .62; wr = N.new('ShaderNodeValToRGB'); wr.color_ramp.elements[0].position = .34; wr.color_ramp.elements[1].position = .66; wr.color_ramp.elements[0].color = (.030, .020, .016, 1); wr.color_ramp.elements[1].color = (.20, .115, .065, 1); L.new(g.outputs['Position'], mp.inputs[0]); L.new(mp.outputs[0], wn.inputs['Vector']); L.new(wn.outputs['Fac'], wr.inputs[0]); L.new(wr.outputs[0], b.inputs['Base Color']); mesh(V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(r_) - 1)], 'strata', CUT, 'face', False)
V = [(r_[i], y, z_[i] + (1.6 * mno.noise(Vector((r_[i] * .05, y * .06, 2))) * min(1, y / 10) if z_[i] > 0 or r_[i] > 28 else 0)) for i in range(len(r_)) for y in np.linspace(0, dep, nl)]; mesh(V, [(i * nl + j, i * nl + j + 1, (i + 1) * nl + j + 1, (i + 1) * nl + j) for i in range(len(r_) - 1) for j in range(nl - 1)], 'grass', CUT, 'top')
mesh([(r_[0], -.05, -9), (27, -.05, -4), (27, -.05, 0), (r_[0], -.05, 0)], [(0, 1, 2, 3)], 'wblue', CUT, 'lf', False); mesh([(r_[0], -.05, 0), (30, -.05, 0), (30, dep, 0), (r_[0], dep, 0)], [(0, 1, 2, 3)], 'lake', CUT, 'lt', False)
rq = np.random.default_rng(7); q_ = rq.integers(12, len(r_) - 1, 2600); yy_ = rq.uniform(.6, dep, 2600); P = np.stack([r_[q_] + rq.uniform(-1.5, 1.5, 2600), yy_, z_[q_] + 0 * yy_ + 1.6 * np.array([mno.noise(Vector((r_[a] * .05, y * .06, 2))) * min(1, y / 10) for a, y in zip(q_, yy_)]) - .2], -1); P = P[(P[:, 0] > 31)]; forest(P, rq.uniform(1.6, 3.4, len(P)), CUT, 'f3')
TUN = [(26, -.2, -3.6), (228, -.2, -7.5)]; SH = [(228, -.2, -7.5), (286, -.2, -62)]; PHX = (301, -.2, -62)
M['tube'] = mat('tube', (.05, .055, .06), 0, .6); M['flow'] = mat('flow', (.02, .42, 1.), 0, .3, emit=1.6)
for p, q in (TUN, SH, (SH[1], (292, -.2, -62))): tube([p, tuple((np.array(p) + q) / 2), q], 1.75, 'tube', CUT)
def along(d):   # metres/10 along intake -> tunnel -> shaft
    for (p, q) in (TUN, SH):
        l_ = (Vector(q) - Vector(p)).length
        if d < l_: return Vector(p).lerp(Vector(q), d / l_), (Vector(q) - Vector(p))
        d -= l_
    return Vector(SH[1]), Vector((1, 0, 0))
LT = sum((Vector(q) - Vector(p)).length for p, q in (TUN, SH)); FL = [cyl(1.15, 5.4, (0, 0, 0), 'flow', (0, 0, 0), CUT, 24, .3) for _ in range(38)]
box((20, 1.2, 12), (302, -.1, -60), 'dark' if 'dark' in M else 'black', .3, CUT); M['warm'] = mat('warm', (1, .72, .35), 0, .4, emit=3.2); box((18.6, .4, .5), (302, -.8, -54.7), 'warm', .1, CUT); M['gen'] = mat('gen', (.04, .30, .20), .2, .3, .5)
for i in range(3): cyl(1.9, 3.4, (296 + i * 6, -1.2, -62.6), 'gen', (0, 0, 0), CUT, 40, .15); cyl(1.0, 1.0, (296 + i * 6, -1.2, -60.5), 'chrome', (0, 0, 0), CUT, 30, .1)
box((20, 1.4, .6), (302, -.4, -65.4), 'conc', .1, CUT)
# ---------------------------------------------------------------- the power house hall
def arch_hall(R=10.5, L_=70):
    n = 28; V = [(x, R * math.cos(a), 5.5 + R * .72 * math.sin(a)) for x in (-6, L_) for a in [math.pi * i / n for i in range(n + 1)]]; V2 = [(x, s * R, z) for x in (-6, L_) for s in (-1, 1) for z in (0, 5.5)]
    mesh(V, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], 'hallw', HALL, 'vault'); mesh(V2, [(0, 1, 5, 4), (2, 6, 7, 3)], 'hallw', HALL, 'side', False); mesh([(L_, -R, 0), (L_, R, 0), (L_, R, 14), (L_, -R, 14)], [(0, 1, 2, 3)], 'hallw', HALL, 'end', False)
M['hallw'] = mat('hallw', (.50, .45, .37), 0, .85, 0, .5, 1.4, (.40, .36, .30)); M['floor'] = mat('floor', (.20, .08, .05), 0, .22, .6, .02, 5); M['yel'] = mat('yel', (.85, .45, .02), 0, .4, .3); arch_hall(); box((80, 21, .2), (32, 0, -.1), 'floor', 0, HALL); ROT = []
for i in range(6):
    x = 6 + i * 10.2; cyl(3.3, .5, (x, 0, .25), 'yel', (0, 0, 0), HALL, 72, .05); cyl(3.0, 2.1, (x, 0, 1.4), 'gen', (0, 0, 0), HALL, 72, .12); cyl(2.35, .35, (x, 0, 2.6), 'steel', (0, 0, 0), HALL, 64, .08); e = empty('rot', (x, 0, 2.8), HALL); ROT.append(e); cyl(1.15, .9, (0, 0, .45), 'gen', (0, 0, 0), e, 48, .08); cyl(.55, .5, (0, 0, 1.1), 'chrome', (0, 0, 0), e, 40, .05); [box((.26, .10, .75), (1.16 * math.cos(k_ * 1.0472), 1.16 * math.sin(k_ * 1.0472), .45), 'yel', .02, e, (0, 0, k_ * 1.0472)) for k_ in range(6)]
    for k_ in range(16): a = k_ * math.pi / 8; box((.07, .07, .85), (x + 3.15 * math.cos(a), 3.15 * math.sin(a), .85), 'yel', .01, HALL)
    bpy.ops.mesh.primitive_torus_add(major_radius=3.15, minor_radius=.05, location=(x, 0, 1.3)); t_ = bpy.context.object; t_.data.materials.append(M['yel']); t_.parent = HALL; label(str(i + 1), 1.0, (x - 3.02, 0, 1.45), (P2, 0, -P2), 'white', HALL, .02)
for i in range(9):
    for s in (-1, 1): box((3.4, .45, .10), (i * 7.6, s * 5.6, 11.35), 'lampw' if 'lampw' in M else 'warm', .02, HALL)
for s in (-1, 1): box((76, .5, .7), (32, s * 9.7, 6.4), 'yel', .04, HALL)
box((1.4, 19.6, 1.1), (31, 0, 7.2), 'yel', .08, HALL); [box((1.0, .5, 2.4), (x, 9.6, 1.2), 'steel', .04, HALL) for x in range(1, 66, 3)]
for i in range(4): bpy.ops.object.light_add(type='AREA', location=(8 + i * 17, 0, 11)); q = bpy.context.object; q.parent = HALL; q.data.size = 9; q.data.energy = 2600; q.data.color = (1, .86, .66)
# ---------------------------------------------------------------- light and camera
w = sc.world = bpy.data.worlds.new('w'); w.use_nodes = True; bg = w.node_tree.nodes['Background']; sky = w.node_tree.nodes.new('ShaderNodeTexSky')
try: sky.sky_type = 'MULTIPLE_SCATTERING'
except Exception: pass
sky.sun_elevation = math.radians(32); sky.sun_rotation = math.radians(120); sky.sun_disc = False; _tc = w.node_tree.nodes.new('ShaderNodeTexCoord'); _s = w.node_tree.nodes.new('ShaderNodeSeparateXYZ'); _c = w.node_tree.nodes.new('ShaderNodeCombineXYZ'); _m = w.node_tree.nodes.new('ShaderNodeMath'); _m.operation = 'MAXIMUM'; _m.inputs[1].default_value = .03; _L = w.node_tree.links.new; _L(_tc.outputs['Generated'], _s.inputs[0]); _L(_s.outputs[0], _c.inputs[0]); _L(_s.outputs[1], _c.inputs[1]); _L(_s.outputs[2], _m.inputs[0]); _L(_m.outputs[0], _c.inputs[2]); _L(_c.outputs[0], sky.inputs['Vector']); w.node_tree.links.new(sky.outputs[0], bg.inputs['Color'])
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object; SUN.data.angle = math.radians(1.2)
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.clip_start = .05; cam.data.clip_end = 6000
def look(pos, tgt, lens, f=0, focus=None):
    p, q = Vector(pos), Vector(tgt); cam.location = p; cam.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.use_dof = f > 0
    if f: cam.data.dof.focus_distance = ((Vector(focus) if focus else q) - p).length; cam.data.dof.aperture_fstop = f
def light(d, e, col, skye): SUN.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); SUN.data.energy = e; SUN.data.color = col; bg.inputs['Strength'].default_value = skye
hz = w.node_tree   # distance haze is added in post from the depth-free anchors
c2w = lambda x, y, z: CH.matrix_world @ Vector((x, y, z)); s2w = lambda x, y, z: Vector((3000 + x, y, z)); k2w = lambda x, y, z: Vector((x, 3000 + y, z)); h2w = lambda x, y, z: Vector((-3000 + x, y, z))
ALLO = [GEO, SEC, CUT, HALL]
def state(t):
    sky.sun_elevation = math.radians(5 if t >= S[21] else 32); sky.sun_rotation = math.radians(250 if t >= S[21] else 120)
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n)
    place = SEC if n == 6 else CUT if n in (16, 17, 18) else HALL if n in (19, 21) else GEO; [vis(q, q is place) for q in ALLO]
    for m_ in ('lake', 'river'): M[m_].node_tree.nodes[M[m_]['mp']].inputs['Location'].default_value = (t * .10, t * .06, t * .12)
    if place is GEO:
        wet = n in (1, 3, 20); light((-.75, .25, -.75), 4.2, (1, .90, .76), .10); vis(CLINE, False); CLINE.hide_render = n not in (8, 9); [vis(q, False) for q in AW + AH + AB + [TAPE]]; vis(TAPE, n == 5); vis(BUSF, n == 5); vis(KD, n in (14, 15))
        op = [1.] * 5
        if n == 13: op = [ramp(t, 42.40 + .26 * i, .35) for i in range(5)]
        elif n in (12,): op = [0.] * 5
        elif n not in (1, 3, 13, 20): op = [0.] * 5
        for i, g in enumerate(GATES): g.rotation_euler.x = -.62 * op[i]; JETS[i].hide_render = op[i] < .05
        FMP.inputs['Location'].default_value = (0, -t * 4.2, t * .15); act = max(op)
        for o in MIST: o.hide_render = act < .4
        if wet: light((-.45, -.55, -.80), 2.3, (.92, .96, 1), .17)
    SUN.visible_glossy = n != 7   # no burnt sun spot on the still lake
    if n == 14: [setattr(q, 'hide_render', True) for q in kids(GEO) if q.name.startswith('forest') or q.parent and q.parent.name.startswith('forest')]
    if n == 1: look(c2w(lerp(5.6, 3.6, u), lerp(27, 22.5, u), lerp(-6.0, -5.2, u)), c2w(lerp(.3, 0, u), 3, lerp(-4.4, -3.7, u)), 38)
    elif n == 2: q = lerp(-.55, .30, e); look(dn * lerp(46, 40, e) + al * lerp(-19, 11, e) + Vector((0, 0, lerp(-2.5, -5.0, e))), dn * .5 + Vector((0, 0, -7.0)), 27)
    elif n == 3: look(c2w(lerp(-3.2, -2.4, u), lerp(20, 18, u), -4.0), c2w(0, 3, -3.4), 36)
    elif n == 4: look(dn * lerp(24, 15, e) + al * 5 + Vector((0, 0, lerp(-3.5, 14, e))), dn * lerp(-6, -34, e) + Vector((0, 0, lerp(-4, -3, e))), 25)
    elif n == 5: look(dn * lerp(18.5, 24, e) + al * lerp(4.4, 6.5, e) + Vector((0, 0, lerp(-13.2, -12.0, e))), dn * lerp(-1, 0, e) + al * .3 + Vector((0, 0, lerp(-5.8, -7.0, e))), 17)
    elif n == 6: light((-.35, .80, -.55), 4.6, (1, .92, .80), .12); look(s2w(lerp(9, 4.5, e), lerp(-40, -20, e), lerp(-1.5, -12.5, e)), s2w(lerp(-2.0, -2.2, e), 1, lerp(-6.4, -13.6, e)), lerp(33, 40, e))
    elif n == 7: look(dn * lerp(-13, -7, e) + al * lerp(-10, -11.5, e) + Vector((0, 0, lerp(7.5, 6.0, e))), dn * lerp(-2, 1, e) + al * lerp(3, 5, e) + Vector((0, 0, lerp(-3.0, -4.0, e))), 24)
    elif n in (8, 9):
        top = (dn * -12 + Vector((0, 0, 58)), dn * -3.5 + Vector((0, 0, 0))); p2 = (dn * -40 + al * 10 + Vector((0, 0, 40)), dn * 0 + al * 0); k = 0 if n == 8 else sm((t - 27.3) / 3.5)
        look(top[0].lerp(p2[0], k * .55), top[1].lerp(p2[1], k), lerp(30, 28, k)); cam.rotation_euler = (Vector(top[1].lerp(p2[1], k)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        if n == 9:
            for i, q in enumerate(AW): on = t > 27.7 + .08 * i; vis(q, on); q.scale = (max(.01, ramp(t, 27.7 + .08 * i, .4)),) * 3
            for i, q in enumerate(AB): t0 = 28.8 + .45 * (i % 2); vis(q, t > t0); q.scale = (max(.01, ramp(t, t0, .4)),) * 3
            for q in AH: vis(q, t > 29.8); q.scale = (max(.01, ramp(t, 29.8, .5)) * (1 + .05 * math.sin(t * 7)),) * 3
    elif n == 10: an = lerp(-.5, .15, e); look(dn * (62 * math.cos(an)) + al * (62 * math.sin(an)) + Vector((0, 0, 7)), Vector((0, 0, -1.5)), 25)
    elif n == 11: look(dn * lerp(44, 34, e) + al * lerp(-6, 2, e) + Vector((0, 0, lerp(-6, -4, e))), Vector((0, 0, -5.4)), 27); [vis(q, True) for q in AH]; [setattr(q, 'scale', (1 + .07 * math.sin(t * 7),) * 3) for q in AH]
    elif n == 12: q = sm((t - 37.6) / 3.6); p0, p1 = Vector((58, 62, 14)), c2w(6, 30, 5.0); t0, t1 = Vector((0, 0, -5)), c2w(0, 1, -3.4); look(p0.lerp(p1, q) + Vector((0, 0, 16 * math.sin(math.pi * q))), t0.lerp(t1, sm(q * 1.15)), lerp(26, 36, q))
    elif n == 13: look(c2w(lerp(2.4, 1.6, e), lerp(15.5, 13.5, e), lerp(.8, 1.2, e)), c2w(0, 1, -1.2), 34)
    elif n == 14: light((-.45, .55, -.70), 4.4, (1, .93, .82), .12); q = e; look((lerp(-500, -470, q), lerp(-250, -330, q), lerp(1250, 1700, q)), (lerp(-500, -470, q), lerp(-100, -170, q), 0), 27); info['map'] = 1
    elif n == 15: light((-.45, .55, -.70), 4.4, (1, .93, .82), .12); k = PIN['kula']; look(k + Vector((-.581, .814, 0)) * lerp(62, 44, e) + Vector((.814, .581, 0)) * lerp(-20, 4, e) + Vector((0, 0, lerp(34, 24, e))), k + Vector((.581, -.814, 0)) * 8 + Vector((0, 0, -2)), 28)
    elif place is CUT:
        light((-.25, .80, -.55), 3.6, (1, .93, .82), .10)
        d0 = max(0, t - 49.75) * 62
        for i, o in enumerate(FL): d = d0 - i * 8.6; on = 0 <= d < LT; o.hide_render = not on; p, dr = along(max(0, min(LT - 1, d))); o.location = p + Vector((0, -1.3, 0)); o.rotation_euler = dr.to_track_quat('Z', 'Y').to_euler()
        if n == 16: look(k2w(lerp(20, 58, e), lerp(-105, -72, e), lerp(26, 12, e)), k2w(lerp(24, 60, e), 4, lerp(-2, -3, e)), 31)
        elif n == 17: look(k2w(lerp(58, 196, e), lerp(-72, -84, e), lerp(12, 4, e)), k2w(lerp(60, 202, e), 4, lerp(-3, -10, e)), 31)
        else: look(k2w(lerp(196, 286, e), lerp(-84, -66, e), lerp(4, -46, e)), k2w(lerp(202, 292, e), 4, lerp(-10, -57, e)), lerp(31, 33, e))
    elif place is HALL:
        light((0, 0, -1), 0, (1, 1, 1), .02); [setattr(q.rotation_euler, 'z', t * 5.2 + i) for i, q in enumerate(ROT)]
        if n == 19: look(h2w(lerp(-4.6, -1.5, e), lerp(-5.6, -6.2, e), lerp(7.6, 5.8, e)), h2w(lerp(16, 17, e), .6, lerp(3.0, 2.2, e)), 22)
        else: look(h2w(lerp(.2, 1.4, e), lerp(-4.6, -3.6, e), lerp(4.9, 4.6, e)), h2w(6.4, 0, 2.6), 27)
    elif n == 20: look(c2w(lerp(-7.5, -5.0, e), lerp(24, 21, e), lerp(-1.5, -2.5, e)), c2w(0, 4, -4.2), 36)
    elif n == 22: light((-.62, -.55, -.42), 2.6, (1, .62, .36), .20); look(dn * lerp(41, 31, sm(u)) + al * lerp(5, 1.5, e) + Vector((0, 0, lerp(-3.0, -5.5, e))), Vector((0, 0, -6.4)), 28)
    if place is GEO and any(not o.hide_render for o in MIST):
        for o in MIST:
            p = o['p']; ph_ = (t * o['v'] * .35 + p[0]) % 1; o.location = (p[0] + ph_ * 1.2, p[1] + ph_ * 2, p[2] + ph_ * 2.6); s_ = o['s'] * (.7 + .6 * ph_) * act; o.scale = (s_, s_, s_); o.rotation_euler = (CH.matrix_world.to_3x3().inverted() @ (cam.location - CH.matrix_world @ o.location)).to_track_quat('Z', 'Y').to_euler()
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = dict(PIN); P.update({'g%d' % i: c2w(x, .6, -.3) for i, x in enumerate(GX)}); P.update(top=W2(70, 0, 6), bot=W2(70, 0, -163), secb=s2w(sb * U + 1, -.3, -16.8), sect=s2w(-4.0, -.3, 1.4), tun=k2w(130, 0, -5.5), sh=k2w(258, 0, -36), ph=k2w(302, 0, -54), intake=k2w(30, 0, 0), hl=W2(40, -215, 40), hr=W2(40, 225, 40))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
if __name__ == '__main__':
    import time
    L_ = [int(x) for x in os.environ['LIST'].split(',')] if os.environ.get('LIST') else range(F0, F1 + 1, ST)
    for f in L_:
        j = os.path.join(OUT, 'a%05d.json' % f)
        if os.path.exists(j) and not os.environ.get('FORCE'): continue
        t0 = time.time(); inf = state(f / FPS); sc.render.filepath = os.path.join(OUT, 'f%05d.jpg' % f); bpy.ops.render.render(write_still=True); json.dump(anchors(inf), open(j, 'w')); print('frame', f, round(time.time() - t0, 1), flush=True)
