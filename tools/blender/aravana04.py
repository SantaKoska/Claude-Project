# Inside EP4 (Sabarimala aravana: why only 10 tins?): path-traced Cycles film of the kitchen. 1 unit = 10 cm unless a set says otherwise.
# python3 tools/blender/aravana04.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Sets stand far apart on the x axis: LINE (tin belts), YARD (pans and cooling chambers), PAN (steam pan in section), TIN (one tin in section, 10x), ROOM (cooling chamber), NIGHT (milk payasam and aravana), MICRO (inside the syrup), PILE (made and sold)
import os, sys
__file__ = os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__), 'auto31.py')).read().split("# ---------------------------------------------------------------- the auto\n")[0])
from PIL import Image, ImageDraw, ImageFont
B4 = os.path.join(ROOT, 'build', 'inside04'); S = json.load(open(os.path.join(B4, 'shots.json'))); END = 69.8
c.transparent_max_bounces = 48; V3 = Vector; TAU = 2 * math.pi; rnd = random.Random(4)
def empty(n, loc=(0, 0, 0), par=None): e = bpy.data.objects.new(n, None); sc.collection.objects.link(e); e.location = loc; e.parent = par; return e
def kids(e): return [q for c_ in e.children for q in [c_] + kids(c_)]
def show(objs, on): [setattr(q, 'hide_render', not on) for q in objs]
SETS = {k: empty(k, (i * 500., 0, 0)) for i, k in enumerate(('LINE', 'YARD', 'PAN', 'TIN', 'ROOM', 'NIGHT', 'MICRO', 'PILE'))}
def inst(me, loc, par, rot=(0, 0, 0), sc_=1.): o = bpy.data.objects.new('i', me); sc.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = rot; o.scale = (sc_,) * 3 if isinstance(sc_, (int, float)) else sc_; return o
def bsdf(m): return M[m].node_tree.nodes['Principled BSDF'].inputs
# ---------------------------------------------------------------- materials
M.update(inox=mat('inox', (.62, .63, .65), 1, .26, 0, .04, 30), inox2=mat('inox2', (.40, .41, .43), 1, .38, 0, .05, 22), tinm=mat('tinm', (.80, .80, .80), 1, .2), belt=mat('belt', (.035, .05, .06), 0, .55, 0, .1, 40), tile=mat('tile4', (.80, .83, .84), 0, .3, .3), floor=mat('floor4', (.22, .27, .29), 0, .28, .3, .04, 3, (.26, .31, .33)),
         strip=mat('strip', (1, .97, .9), 0, .4, emit=5), aravana=mat('aravana', (.060, .017, .0035), 0, .34, .22, .12, 1.6, (.095, .030, .006)), grain=mat('grain', (.27, .105, .028), 0, .22, .6), rice=mat('rice', (.80, .74, .62), 0, .45), ghee=mat('ghee', (.95, .50, .04), 0, .08, .8), milk=mat('milk', (.86, .80, .70), 0, .3, .4), curd=mat('curd', (.70, .62, .38), 0, .6, 0, .6, 2, (.60, .55, .30)),
         drop=mat('drop', (.55, .74, .95), 0, .04, .5, trans=.75), mould=mat('mould', (.30, .40, .27), 0, .95, 0, 1., 8, (.62, .66, .58)), walnut=mat('walnut', (.17, .075, .03), 0, .45, .2, .2, 1.2, (.10, .042, .016)), plaster=mat('plaster', (.50, .40, .30), 0, .9, 0, .2, 4), jag=mat('jag', (.62, .22, .03), 0, .18, .8), jag2=mat('jag2', (.80, .36, .06), 0, .2, .8), water=mat('water4', (.03, .22, .95), 0, .08, 1.), germ=mat('germ', (.20, .50, .10), 0, .35, .5, .5, 3, (.32, .62, .16)), limeG=mat('limeG', (.36, .85, .02), 0, .5, emit=.5), redG=mat('redG', (.8, .03, .02), 0, .5, emit=.6), hot=mat('hot', (1, .13, .006), 0, .5, emit=3), cool=mat('cool', (.12, .45, 1), 0, .5, emit=3), bubm=mat('bubm', (.24, .085, .014), 0, .10, .9), lacq=mat('lacq', (.78, .74, .62), .25, .32, .3), jar=mat('jar', (.95, .97, 1), 0, .03, trans=1.))
for k_ in ('hot',): pass
def label_img():
    W_, H_ = 2048, 512; im = Image.new('RGB', (W_, H_), (126, 14, 18)); d = ImageDraw.Draw(im); f = ImageFont.truetype(os.path.join(ROOT, 'assets', 'fonts_ttf', 'baloo-chettan-2-800-full.ttf'), 168, layout_engine=ImageFont.Layout.RAQM); f2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 44)
    for y in (0, H_ - 62): d.rectangle([0, y, W_, y + 62], fill=(236, 176, 44))
    for x in range(0, W_, 64):
        for y in (31, H_ - 31): d.ellipse([x + 20, y - 12, x + 44, y + 12], fill=(126, 14, 18))
    for k in range(2):
        cx = 512 + k * 1024; d.text((cx, 244), 'അരവണ', font=f, fill=(255, 226, 130), anchor='mm'); d.text((cx, 392), '250 ml', font=f2, fill=(255, 240, 210), anchor='mm')
        for s in (-1, 1): d.polygon([(cx + s * 512, 160), (cx + s * 512 - 34, 256), (cx + s * 512, 352), (cx + s * 512 + 34, 256)], fill=(236, 176, 44))
    p = os.path.join(B4, 'label.png'); im.save(p); return p
def img_mat(name, path, rough=.35, coat=.4):
    m = mat(name, (1, 1, 1), 0, rough, coat); nt = m.node_tree; x = nt.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(path); nt.links.new(x.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); return m
M['label'] = img_mat('label', label_img())
def puff_mat(name, col=(1, 1, 1)):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; o = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = .85
    tc = N('ShaderNodeTexCoord'); g = N('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; oi = N('ShaderNodeObjectInfo'); mp = N('ShaderNodeMapping'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.7; n.inputs['Detail'].default_value = 5; r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .36; r.inputs['From Max'].default_value = .72; mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu2 = N('ShaderNodeMath'); mu2.operation = 'MULTIPLY'
    L(tc.outputs['Object'], g.inputs['Vector']); L(tc.outputs['Object'], mp.inputs['Vector']); cb = N('ShaderNodeCombineXYZ'); ml_ = N('ShaderNodeMath'); ml_.operation = 'MULTIPLY'; ml_.inputs[1].default_value = 37; L(oi.outputs['Random'], ml_.inputs[0]); L(ml_.outputs[0], cb.inputs[2]); L(cb.outputs[0], mp.inputs['Location']); L(mp.outputs[0], n.inputs['Vector']); L(n.outputs['Fac'], r.inputs['Value'])
    L(g.outputs['Fac'], mu.inputs[0]); L(r.outputs[0], mu.inputs[1]); L(mu.outputs[0], mu2.inputs[0]); sx = N('ShaderNodeSeparateColor'); L(oi.outputs['Color'], sx.inputs[0]); L(sx.outputs[0], mu2.inputs[1]); L(mu2.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); return m
M['puff'], M['puffh'], M['puffc'] = puff_mat('puff'), puff_mat('puffh', (1, .62, .35)), puff_mat('puffc', (.55, .78, 1))
QD = bpy.data.meshes.new('quad'); QD.from_pydata([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0)], [], [(0, 1, 2, 3)])
PUFFS = {}
def puffs(key, n, par, m='puff'):
    me = QD.copy(); me.materials.append(M[m]); PUFFS[key] = [inst(me, (0, 0, -99), par) for _ in range(n)]
    for i, o in enumerate(PUFFS[key]): o['h'] = rnd.random(); o['a'] = rnd.random() * TAU; o['v'] = rnd.uniform(.7, 1.3)
def steam(key, t, c_, rad, rise, size, amt, speed=.45):   # billboards that rise, grow and fade
    for i, o in enumerate(PUFFS[key]):
        ph = (t * speed * o['v'] + o['h']) % 1; r = rad * math.sqrt(((i * .618) % 1)); o.location = (c_[0] + r * math.cos(o['a']) + .18 * size * math.sin(t * 1.3 + i), c_[1] + r * math.sin(o['a']), c_[2] + rise * ph); s_ = size * (.45 + .85 * ph); o.scale = (s_, s_, s_)
        o.color = (amt * min(1, ph * 5) * (1 - ph) ** 1.2, 0, 0, 1); o.hide_render = amt <= .01; o.rotation_euler = (cam.location - o.parent.matrix_world @ o.location).to_track_quat('Z', 'Y').to_euler()
# ---------------------------------------------------------------- turned shapes (tin, pan, bowls)
def turned(pts, mats, a0=0., a1=TAU, seg=64, cap=None, smooth=True, name='turn'):
    """profile [(r, z)] turned about z between two angles; mats: one name, or one per profile segment; cap: material name that closes the two cut faces"""
    me = bpy.data.meshes.new(name); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); full = a1 - a0 > TAU - 1e-4; n = seg if full else max(6, int(seg * (a1 - a0) / TAU)); z0, z1 = min(p[1] for p in pts), max(p[1] for p in pts)
    ml_ = [mats] * (len(pts) - 1) if isinstance(mats, str) else mats; un = list(dict.fromkeys(ml_ + ([cap] if cap else []))); R = [[bm.verts.new((r * math.cos(a0 + (a1 - a0) * j / n), r * math.sin(a0 + (a1 - a0) * j / n), z)) for j in range(n if full else n + 1)] for r, z in pts]
    for i in range(len(pts) - 1):
        for j in range(n):
            k = (j + 1) % len(R[0]); q = (R[i][j], R[i][k], R[i + 1][k], R[i + 1][j]); f = bm.faces.new(q); f.material_index = un.index(ml_[i]); f.smooth = smooth
            for l_, (u_, v_) in zip(f.loops, ((j / n, pts[i][1]), ((j + 1) / n, pts[i][1]), ((j + 1) / n, pts[i + 1][1]), (j / n, pts[i + 1][1]))): l_[uv].uv = (u_ * (a1 - a0) / TAU, (v_ - z0) / max(1e-6, z1 - z0))
    if cap and not full:
        for j in (0, n): f = bm.faces.new([bm.verts.new(r[j].co) for r in R]); f.material_index = un.index(cap)
    bmesh.ops.remove_doubles(bm, verts=[v for r, (rr, z) in zip(R, pts) if rr < 1e-5 for v in r], dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free(); [me.materials.append(M[m]) for m in un]; return me
def tin_mesh(k=1., a0=0., a1=TAU, lid=True, inside=False, seg=40):
    r, h = .37 * k, .65 * k; e = .012 * k; p = [(0, 0), (r * .92, 0), (r * .93, e), (r + e, e * .4), (r + e, e * 2.4), (r, e * 3.2), (r, h - e * 3.2), (r + e, h - e * 2.4), (r + e, h - e * .4)]; m = ['tinm'] * 5 + ['label'] + ['tinm'] * 2
    if lid: p += [(r * .95, h), (r * .93, h - e * 1.6), (r * .74, h - e * 1.6), (r * .72, h - e), (r * .5, h - e), (r * .48, h - e * 1.6), (0, h - e * 1.6)]; m += ['tinm'] * 7
    else: p += [(r - e, h - e * .4), (r - e, e * 1.6), (0, e * 1.6)]; m += ['tinm'] + ['lacq'] * 2
    return turned(p, m, a0, a1, seg, cap='inox2' if a1 - a0 < TAU - .01 else None, name='tin')
TINM, TINO = tin_mesh(), tin_mesh(lid=False)
FILL = turned([(0, .52), (.35, .52), (.35, .50), (0, .50)], 'aravana', name='fill')
GR = bpy.data.meshes.new('grain'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=7, radius=1); bmesh.ops.scale(bm, vec=(1, .36, .34), verts=bm.verts); [setattr(f, 'smooth', True) for f in bm.faces]; bm.to_mesh(GR); bm.free(); GRB = GR.copy(); GR.materials.append(M['rice']); GRB.materials.append(M['grain'])
BL = bpy.data.meshes.new('blob'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1); [setattr(f, 'smooth', True) for f in bm.faces]; bm.to_mesh(BL); bm.free()
def blob(m): me = BL.copy(); me.materials.append(M[m]); return me
def rq(): return (rnd.random() * TAU, rnd.random() * TAU, rnd.random() * TAU)
# ---------------------------------------------------------------- the hall shared by LINE and YARD
def hall(par, y1=46, w_=26, h_=22):
    box((2 * w_ + 60, y1 + 130, .4), (0, y1 / 2 - 64, -.2), 'floor', 0, par)
    box((2 * w_ + 60, .5, h_ + 10), (0, y1, (h_ + 10) / 2), 'tile', 0, par)
    for i in range(-5, 6): box((.10, .1, h_ + 10), (i * 7.0, y1 - .3, (h_ + 10) / 2), 'inox2', 0, par)
    for z in (5, 10, 15): box((2 * w_ + 60, .1, .10), (0, y1 - .3, z), 'inox2', 0, par)
    for i in range(-2, 3): box((5.6, .2, 3.4), (i * 11, y1 - .4, 17.5), 'strip', .05, par)
    for i in range(-2, 3): tube([(i * 9 - 3, 4, 27), (i * 9 - 3, y1 - 1, 27)], .5, 'inox', par)
LN, YD, PN, TN, RM, NT, MC, PL = (SETS[k] for k in SETS)
# LINE: three belts of tins running to the camera, and a steel table with ten tins
hall(LN); BZ = 8.0; BX = (-2.6, 0, 2.6); LT = []; SP = 1.02; NB = 40
for x in BX:
    box((1.35, 60, .16), (x, 17, BZ), 'belt', .05, LN); [box((.10, 60, .34), (x + s * .72, 17, BZ + .04), 'inox', .03, LN) for s in (1, -1)]
    for y in range(-8, 44, 6): [cyl(.10, BZ, (x + s * .55, y, BZ / 2), 'inox2', par=LN, seg=16) for s in (1, -1)]
    for i in range(NB): o = inst(TINM, (x, i * SP, BZ + .08), LN, (0, 0, rnd.uniform(-.55, .55))); o['x'] = x; o['i'] = i; o['r'] = rnd.uniform(-.55, .55); LT.append(o)
_r = __import__('random').Random(7); LX = []   # extra tins, only in shot 1: there the row runs on past the camera (own random numbers, so nothing else moves)
for x in BX:
    for i in range(NB, NB + 6): o = inst(TINM, (x, i * SP, BZ + .08), LN); o['x'] = x; o['i'] = i; o['r'] = _r.uniform(-.55, .55); LX.append(o)
TT = empty('TT', (0, -8, 0), LN); box((7.4, 3.6, .22), (0, 0, 8.6), 'inox', .06, TT); [cyl(.14, 8.5, (sx * 3.3, sy * 1.4, 4.25), 'inox2', par=TT, seg=20) for sx in (1, -1) for sy in (1, -1)]
TEN = [inst(TINM, (x, y, 8.71 + z), TT, (0, 0, rnd.uniform(-.3, .3))) for x, y, z in [(-1.35 + .9 * i, 0, 0) for i in range(4)] + [(-.9 + .9 * i, 0, .66) for i in range(3)] + [(-.45 + .9 * i, 0, 1.32) for i in range(2)] + [(0, 0, 1.98)]]
# YARD: whole steam pans, a pipe, cooling chambers
hall(YD, 60, 34)
def kettle(par, a0=0., a1=TAU, k=1.):   # double wall: outer jacket and inner bowl
    q = [(x, y) for x, y in ((6.0 * math.sin(a), 6.0 - 6.0 * math.cos(a)) for a in [P2 * i / 14 for i in range(15)])]; inner = [(x, z + .9) for x, z in q] + [(6.0, 8.2), (6.35, 8.3), (6.35, 8.1), (6.12, 8.0), (6.12, 6.9)]
    b1 = [(x * 1.02, z + .78) for x, z in q[::-1]]; me = turned(inner + b1, 'inox', a0, a1, 96, 'inox2', name='bowl')
    j0 = [(x * 1.20, z * 1.0 - .10) for x, z in q[:13]] + [(7.02, 5.9), (6.12, 6.35)]; j1 = [(6.12, 6.23), (6.9, 5.82)] + [(x * 1.18, z + .04) for x, z in q[:13][::-1]]; return me, turned(j0 + j1, 'inox', a0, a1, 96, 'inox2', name='jacket')
KB, KJ = kettle(None); KF = turned([(0, 6.4), (6.02, 6.4), (6.0, 6.2), (0, 6.2)], 'aravana', seg=64)
def whole(par, loc):
    e = empty('pan', loc, par); inst(KB, (0, 0, 2.2), e); inst(KJ, (0, 0, 2.2), e); inst(KF, (0, 0, 2.6), e)
    for a in (.8, 2.35, 3.95, 5.5): cyl(.26, 5.4, (6.7 * math.cos(a), 6.7 * math.sin(a), 2.7), 'inox2', par=e, seg=20)
    box((15.4, 1.0, .8), (0, 0, 12.6), 'inox2', .1, e); [box((.8, .9, 6.0), (s * 7.3, 0, 9.9), 'inox2', .1, e) for s in (1, -1)]; cyl(1.0, 1.7, (0, 0, 13.7), 'belt', par=e, seg=32); cyl(.24, 7, (0, 0, 9.6), 'inox', par=e, seg=20); r = empty('st', (0, 0, 9.3), e); box((10.4, .3, .7), (0, 0, 0), 'inox', .08, r); return e, r
PANS = [whole(YD, p) for p in ((-9, 10, 0), (9, 10, 0), (-9, 30, 0), (9, 30, 0), (-26, 20, 0), (26, 20, 0))]; PX = [p[0].location.copy() for p in PANS]
def tray(par, loc, s=(5.4, 2.6)): e = empty('tray', loc, par); box((s[0], s[1], .5), (0, 0, 0), 'inox', .06, e); box((s[0] - .3, s[1] - .3, .06), (0, 0, .25), 'aravana', .02, e); return e
def chamber(par, loc):
    e = empty('chamber', loc, par); box((9.2, 7, .4), (0, 0, .2), 'inox2', .06, e); box((9.2, 7, .5), (0, 0, 13.0), 'inox', .1, e); box((9.2, .4, 12.6), (0, 3.4, 6.6), 'inox', .06, e); [box((.4, 7, 12.6), (s * 4.5, 0, 6.6), 'inox', .06, e) for s in (1, -1)]
    [tray(e, (0, .2, z), (8.0, 5.6)) for z in (2.0, 4.3, 6.6, 8.9)]; [box((.25, .25, 11.6), (s * 4.1, -2.9, 6.4), 'cool', .03, e) for s in (1, -1)]; box((8.6, .3, .5), (0, -3.3, 12.6), 'cool', .05, e); return e
CHB = [chamber(YD, p) for p in ((0, -46, 0), (-9.7, -46, 0), (9.7, -46, 0))]; CX_ = [c_.location.copy() for c_ in CHB]
QT = [inst(TINM, (0, 0, 0), YD, (0, 0, rnd.uniform(-.4, .4)), 2.4) for _ in range(9)]
box((46, 6, .5), (0, -57, .25), 'belt', .1, YD)
# ---------------------------------------------------------------- PAN: the steam pan in section (the front half is cut away)
CB, CJ = kettle(None, 0, math.pi); HB = 2.2; BP = empty('BP', (0, 0, 0), PN); inst(CB, (0, 0, HB), BP); inst(CJ, (0, 0, HB), BP)
sy = [(6.0 * math.sin(a) * .995, 6.0 - 6.0 * math.cos(a) + .93) for a in [P2 * i / 14 for i in range(15)]]; SYR = inst(turned(sy + [(5.97, 7.3), (0, 7.3)], 'aravana', .004, math.pi - .004, 96, 'aravana', name='syrup'), (0, 0, HB), BP)
box((60, 60, .4), (0, 0, -.2), 'floor', 0, PN); box((90, .5, 50), (0, 26, 20), 'tile', 0, PN); [box((6, .2, 9), (i * 13, 25.6, 22), 'strip', .05, PN) for i in (-1, 0, 1)]
for a in (.5, 2.64): cyl(.28, 5.4, (6.8 * math.cos(a), 6.8 * math.sin(a), 2.7), 'inox2', par=PN, seg=20)
tube([(-16, 3, 5.2), (-10, 3, 5.2), (-7.5, 2.4, 5.2), (-6.2, 1.4, 5.0)], .34, 'inox', PN); tube([(16, 3, 1.2), (9, 3, 1.2), (3, 1.5, 1.3), (.3, .8, 2.5)], .28, 'inox', PN); cyl(.7, .5, (-11.5, 2.6, 5.2), 'red', (P2, 0, 0), PN)
STIR = empty('STIR', (0, .6, HB + 5.2), PN); cyl(.22, 9.5, (0, 0, 4.5), 'inox', par=STIR, seg=20); box((9.6, .24, .7), (0, 0, 0), 'inox', .08, STIR)
GF = []   # grains on the cut face and on the surface
for i in range(330):
    a = rnd.random() * math.pi; r = 5.8 * math.sqrt(rnd.random()); x, z = r * math.cos(a), -r * math.sin(a)
    if z < -5.7: continue
    o = inst(GRB, (x, .0 + rnd.uniform(-.05, .02), HB + 6.93 + z * .98 + .25), BP, rq(), rnd.uniform(.15, .21)); GF.append(o)
BUB = [inst(blob('bubm'), (0, 0, 0), PN) for _ in range(70)]
for o in BUB: o['a'] = rnd.random() * math.pi; o['r'] = 5.6 * math.sqrt(rnd.random()); o['h'] = rnd.random(); o['s'] = rnd.uniform(.16, .5)
FALL = [inst(GR, (0, 0, 0), PN, rq(), rnd.uniform(.17, .23)) for _ in range(260)]
for i, o in enumerate(FALL): o['h'] = i / 260; o['x'] = rnd.gauss(0, .55); o['y'] = rnd.gauss(0, .4); o['q'] = rnd.uniform(-6, 6)
SCOOP = empty('SCOOP', (-3.6, 1.8, 17.5), PN); inst(turned([(0, 0), (1.7, .15), (2.1, 1.7), (2.0, 1.7), (1.62, .28), (0, .14)], 'inox', seg=48), (0, 0, 0), SCOOP); tube([(-2, 0, 1.2), (-4, 0, 1.8), (-7, 0, 2.6)], .2, 'inox', SCOOP); [inst(GR, (rnd.gauss(0, .8), rnd.gauss(0, .8), 1.15 + rnd.uniform(-.15, .2)), SCOOP, rq(), .2) for _ in range(150)]
GH = bpy.data.curves.new('ghee', 'CURVE'); GH.dimensions = '3D'; GH.bevel_depth = .2; GH.bevel_resolution = 5; gs = GH.splines.new('NURBS'); gs.points.add(13); gs.use_endpoint_u = True; gs.order_u = 4; GHO = bpy.data.objects.new('ghee', GH); sc.collection.objects.link(GHO); GH.materials.append(M['ghee']); GHO.parent = PN
JUG = empty('JUG', (3.4, 1.8, 17.2), PN); inst(turned([(0, 0), (1.3, 0), (1.45, 1.2), (1.2, 2.6), (1.35, 2.9), (1.27, 2.9), (1.1, 2.6), (1.33, 1.2), (1.2, .15), (0, .15)], 'brass4' if 'brass4' in M else 'gold', seg=48), (0, 0, 0), JUG); inst(turned([(0, 2.2), (1.2, 2.2)], 'ghee', seg=32), (0, 0, 0), JUG)
POOL = [inst(blob('ghee'), (0, 0, 0), PN) for _ in range(22)]
for o in POOL: o['a'] = rnd.random() * math.pi; o['r'] = rnd.uniform(0, 1); o['s'] = rnd.uniform(.25, .75)
JG = turned([(6.0 * math.sin(a) * 1.04, 6.0 - 6.0 * math.cos(a) + .70) for a in [P2 * i / 14 for i in range(13)]] + [(6.2, 5.8)], 'hot', .02, math.pi - .02, 96, name='glow'); JGO = inst(JG, (0, 0, HB), PN); M['gapm'] = mat('gapm', (.42, .47, .52), 0, .6, emit=.35); inst(turned([(6.0 * math.sin(a) * 1.175, 6.0 - 6.0 * math.cos(a) + .06) for a in [P2 * i / 14 for i in range(13)]] + [(6.85, 5.8)], 'gapm', .02, math.pi - .02, 96), (0, 0, HB), BP)
puffs('pan', 26, PN); puffs('jacket', 60, PN)
SJ = PUFFS['jacket']   # steam running inside the jacket
for i, o in enumerate(SJ): o['h'] = i / len(SJ); o['y'] = rnd.uniform(.05, .3); o['d'] = rnd.uniform(-.10, .10)
WHO = empty('WHO', (0, 0, 0), PN); inst(KB, (0, 0, HB), WHO); inst(KJ, (0, 0, HB), WHO); inst(turned([(0, 7.3), (5.97, 7.3), (5.97, 7.1), (0, 7.1)], 'aravana', seg=96), (0, 0, HB), WHO); [cyl(.28, 5.4, (6.8 * math.cos(a), -6.8 * math.sin(a), 2.7), 'inox2', par=WHO, seg=20) for a in (.5, 2.64)]
WG = [inst(GRB, (r * math.cos(a), r * math.sin(a), HB + 7.32), WHO, (0, 0, a * 7), rnd.uniform(.15, .21)) for r, a in [(5.7 * math.sqrt(rnd.random()), rnd.random() * TAU) for _ in range(420)]]
for o in WG: o['r'] = math.hypot(o.location.x, o.location.y); o['a'] = math.atan2(o.location.y, o.location.x)
# ---------------------------------------------------------------- TIN: one tin, ten times bigger, in section
K = 10.; box((80, 60, .4), (0, 10, -.2), 'inox2', 0, TN); box((120, .5, 60), (0, 34, 20), 'tile', 0, TN); [box((7, .2, 10), (i * 16, 33.4, 20), 'strip', .05, TN) for i in (-1, 0, 1)]
HALF = inst(tin_mesh(K, 0, math.pi, False, seg=128), (0, 0, 0), TN); FULLT = inst(tin_mesh(K, lid=False, seg=128), (0, 0, 0), TN)
FL4 = inst(turned([(0, 0), (3.56, 0), (3.56, 1), (0, 1)], 'aravana', .003, math.pi - .003, 128, 'aravana'), (0, 0, 0), TN); FL4F = inst(turned([(0, .96), (3.56, .96), (3.56, 1), (0, 1)], 'aravana', seg=128), (0, 0, 0), TN)
LIDM = [(0, .10), (1.8, .10), (1.85, .16), (2.7, .16), (2.75, .10), (3.5, .10), (3.6, .28), (3.86, .28), (3.86, .02), (3.72, .0), (3.58, .02), (3.45, -.02), (0, -.02)]
LIDH = inst(turned(LIDM, 'tinm', 0, math.pi, 128, 'inox2'), (0, 0, 6.5), TN); LIDF = inst(turned(LIDM, 'tinm', seg=128), (0, 0, 6.5), TN)
TG, TS = [], []
for i in range(210): x = rnd.uniform(-3.4, 3.4); TG.append(inst(GRB, (x, rnd.uniform(-.05, .02), rnd.uniform(.03, .96)), TN, rq(), rnd.uniform(.17, .25)))
for i in range(170): a = rnd.random() * TAU; r = 3.35 * math.sqrt(rnd.random()); TS.append(inst(GRB, (r * math.cos(a), r * math.sin(a), 0), TN, (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), rnd.random() * TAU), rnd.uniform(.17, .25)))
DR = [inst(blob('drop'), (0, 0, 0), TN) for _ in range(75)]
for i, o in enumerate(DR): a = rnd.random() * math.pi; r = 3.35 * math.sqrt(rnd.random()); o['x'] = r * math.cos(a); o['y'] = r * math.sin(a) * .9 + .1; o['s'] = rnd.uniform(.07, .2); o['h'] = rnd.random()
FD = inst(blob('drop'), (0, 0, 0), TN); RING = [inst(turned([(1, 0), (1.05, .05), (1.1, 0)], 'aravana', seg=64), (0, 0, 0), TN) for _ in range(3)]
MD = []
for cx, cy, R_ in ((.7, 1.1, .85), (-1.5, 1.6, .62), (2.2, 2.0, .55), (-.4, 2.5, .5)):
    for i in range(70): a = rnd.random() * TAU; r = R_ * math.sqrt(rnd.random()); o = inst(blob('mould'), (cx + r * math.cos(a), max(.06, cy + r * math.sin(a)), 0), TN, rq()); o['d'] = r / R_; o['s'] = rnd.uniform(.07, .15) * (1.35 - .6 * r / R_); o['c'] = math.hypot(cx - .7, cy - 1.1); MD.append(o)
NOZ = empty('NOZ', (0, .9, 11), TN); inst(turned([(.62, 0), (.8, .1), (.8, 1.4), (1.7, 3.2), (1.7, 7)], 'inox', seg=48), (0, 0, 0), NOZ)
PR = inst(turned([(0, 0), (.5, 0), (.5, 1), (0, 1)], 'aravana', seg=32), (0, .9, 0), TN); GLOW = inst(turned([(3.95, .02), (4.2, .02)], 'hot', seg=96), (0, 0, 0), TN)
puffs('tin', 20, TN, 'puffh'); puffs('tinc', 14, TN, 'puffc')
SIDE = [inst(tin_mesh(K, seg=64), (x, 9, 0), TN, (0, 0, .02 * x)) for x in (-16, -8, 8, 16)]
# ---------------------------------------------------------------- ROOM: the cooling chamber
box((40, 80, .4), (0, 28, -.2), 'floor', 0, RM); box((40, .5, 40), (0, 62, 14), 'inox', 0, RM); box((40, 80, .4), (0, 28, 21), 'inox2', 0, RM); TRY = []
for s in (1, -1):
    box((.4, 80, 22), (s * 12.5, 28, 10.5), 'inox', 0, RM)
    for y in range(0, 60, 7):
        for z in range(1, 8): TRY.append(tray(RM, (s * 8.2, y, 2.4 * z), (6.4, 6.0)))
        for x in (4.8, 11.6): box((.28, .28, 19), (s * x, y - 3.4, 9.5), 'inox2', .03, RM)
    box((.3, 78, .3), (s * 3.6, 28, 20.4), 'cool', .05, RM)
FAN = []
for s in (-1, 1):
    for zz in (8, 15): cyl(3.0, .8, (s * 3.1, 61.2, zz), 'belt', (P2, 0, 0), RM, 48); f_ = empty('fan', (s * 3.1, 60.4, zz), RM); [box((2.6, .12, .7), (1.35 * math.cos(a), 0, 1.35 * math.sin(a)), 'inox', .05, f_, (.5, -a, 0)) for a in (0, TAU / 3, 2 * TAU / 3)]; FAN.append(f_)
puffs('room', 26, RM, 'puffh'); puffs('roomc', 24, RM, 'puffc')
# ---------------------------------------------------------------- NIGHT: a bowl of milk payasam and an open tin, one night
box((60, 26, .8), (0, 4, -.4), 'walnut', .1, NT); box((90, .5, 60), (0, 20, 20), 'plaster', 0, NT); WIN = mat('win', (.5, .7, 1), 0, .5, emit=2.); M['win'] = WIN; box((15, .2, 17), (0, 19.6, 17), 'win', 0, NT)
for x in (-7.8, 0, 7.8): box((.7, .7, 18), (x, 19.3, 17), 'walnut', .05, NT)
for z in (8.2, 17, 25.8): box((16.3, .7, .7), (0, 19.3, z), 'walnut', .05, NT)
BOWL = inst(turned([(0, 0), (1.5, 0), (1.55, .3), (2.6, 1.3), (3.2, 3.2), (3.05, 3.2), (2.45, 1.4), (1.4, .45), (0, .45)], 'gold', seg=96), (-3.6, 0, 0), NT); MLK = inst(turned([(0, 2.72), (2.95, 2.72), (2.9, 2.6), (0, 2.6)], 'milk', seg=96), (-3.6, 0, 0), NT); MRC = [inst(GR, (-3.6 + r * math.cos(a), r * math.sin(a), 2.72), NT, (0, 0, a * 7), rnd.uniform(.16, .22)) for r, a in [(2.7 * math.sqrt(rnd.random()), rnd.random() * TAU) for _ in range(90)]]
CU = [inst(blob('curd'), (-3.6 + r * math.cos(a), r * math.sin(a), 2.70), NT, rq()) for r, a in [(2.65 * math.sqrt(rnd.random()), rnd.random() * TAU) for _ in range(70)]]; [o.__setitem__('s', rnd.uniform(.2, .5)) for o in CU]
AT = empty('AT', (3.8, 0, 0), NT); inst(tin_mesh(8., lid=False, seg=96), (0, 0, 0), AT, (0, 0, .15)); inst(turned([(0, 4.6), (2.86, 4.6), (2.86, 4.4), (0, 4.4)], 'aravana', seg=96), (0, 0, 0), AT); [inst(GRB, (r * math.cos(a), r * math.sin(a), 4.62), AT, (0, 0, a * 5), rnd.uniform(.15, .21)) for r, a in [(2.7 * math.sqrt(rnd.random()), rnd.random() * TAU) for _ in range(130)]]
# ---------------------------------------------------------------- MICRO: inside the syrup
JC = []; POS = [(0, 0, 0)]; 
while len(POS) < 26:
    p = (rnd.uniform(-9, 9), rnd.uniform(-3, 22), rnd.uniform(-13, 13))
    if all((V3(p) - V3(q)).length > 5.0 for q in POS): POS.append(p)
JB, JB2, WB = blob('jag'), blob('jag2'), blob('water')
for p in POS:
    e = empty('jc', p, MC); e['a'] = rnd.random() * TAU; e['p'] = p; JC.append(e); u, v = V3((.95, 0, .1)), V3((-.95, 0, -.1))
    for q, m_ in ((u, JB), (v, JB2)):
        inst(m_, q, e, rq(), (1.05, 1.0, .92))
        for a in range(5): d = V3((math.cos(a * TAU / 5), math.sin(a * TAU / 5) * .8, math.sin(a * TAU / 5 + .6) * .7)).normalized(); inst(m_, q + d * .95, e, rq(), .36)
    e['w'] = 0; W_ = []
    for k in range(7):
        d = V3((math.cos(k * TAU / 7) * 1.55, (.5 if k % 2 else -.7), math.sin(k * TAU / 7))); w_ = empty('w', (0, 0, 0), e); inst(WB, (0, 0, 0), w_, (0, 0, 0), rnd.uniform(.30, .44)); w_['d'] = tuple(d * 1.48); w_['h'] = rnd.random(); W_.append(w_)
    e['n'] = len(W_)
WTR = [w_ for e in JC for w_ in e.children if w_.type == 'EMPTY']
GERM = empty('GERM', (0, -5, 0), MC); gm = blob('germ'); inst(gm, (0, 0, 0), GERM, (0, 0, 0), (1.5, .78, .78)); [inst(gm, (1.35 * math.cos(a) * .95, -.35, .72 * math.sin(a)), GERM, rq(), .16) for a in [TAU * i / 16 for i in range(16)]]
FLG = []
for k in range(4): cu = bpy.data.curves.new('fl', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .06; s_ = cu.splines.new('NURBS'); s_.points.add(11); s_.use_endpoint_u = True; s_.order_u = 4; o = bpy.data.objects.new('fl', cu); sc.collection.objects.link(o); cu.materials.append(M['germ']); o.parent = GERM; FLG.append(s_)
bd = mat('amber', (.30, .075, .008), 0, .6, emit=.42); M['amber'] = bd; box((120, .5, 120), (0, 42, 0), 'amber', 0, MC)
# ---------------------------------------------------------------- PILE: a pillar of ten tins = one lakh
hall(PL, 40, 26); PIL = []
for g, n_ in ((0, 4), (1, 6)):
    for c_ in range(n_):
        for z in range(10 if not (g and c_ == 5) else 3): o = inst(TINM, (0, 0, 0), PL, (0, 0, rnd.uniform(-.25, .25)), 2.); o['g'] = g; o['c'] = c_; o['z'] = z; PIL.append(o)
PB = [box((7.4, 3, .5), (0, 0, .25), 'limeG', .1, PL), box((11.0, 3, .5), (0, 0, .25), 'redG', .1, PL)]
# ---------------------------------------------------------------- lights and camera
def area(name, size): bpy.ops.object.light_add(type='AREA'); l = bpy.context.object; l.data.shape = 'RECTANGLE'; l.data.size, l.data.size_y = size; return l
KEY, FIL, RIM, TOP, BOT = area('key', (9, 9)), area('fill', (18, 18)), area('rim', (6, 14)), area('top', (24, 24)), area('bot', (8, 8)); LGT = (KEY, FIL, RIM, TOP, BOT)
def put_l(l, loc, tgt, e, col): l.location = loc; l.rotation_euler = (V3(tgt) - V3(loc)).to_track_quat('-Z', 'Y').to_euler(); l.data.energy = e; l.data.color = col; l.hide_render = e <= 0
def rig(o, c_, d, key=1., fill=1., rim=1., top=1., kc=(1, .94, .86), fc=(.86, .93, 1), rc=(1, .9, .78), bot=0., bc=(1, .4, .1)):   # lights around point c_ of the set, scaled to a subject of size d
    q = o.location + V3(c_); k = d * d
    for l, s in ((KEY, .9), (FIL, 1.8), (RIM, 1.0), (TOP, 2.4), (BOT, .8)): l.data.size = d * s; l.data.size_y = d * s * (1.6 if l is RIM else 1)
    put_l(KEY, q + V3((-1.3, -1.5, 1.7)) * d, q, 46 * k * key, kc); put_l(FIL, q + V3((1.9, -2.1, .8)) * d, q, 26 * k * fill, fc); put_l(RIM, q + V3((1.5, 1.7, 1.4)) * d, q, 40 * k * rim, rc); put_l(TOP, q + V3((0, .2, 2.6)) * d, q, 30 * k * top, (1, 1, 1)); put_l(BOT, q + V3((0, -.6, -1.2)) * d, q, 40 * k * bot, bc)
w = sc.world = bpy.data.worlds.new('w'); w.use_nodes = True; BG = w.node_tree.nodes['Background']; BG.inputs[0].default_value = (.75, .82, .92, 1)
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.sensor_width = 36; cam.data.clip_end = 400; cam.data.dof.use_dof = True
def look(o, pos, tgt, lens, f=4., focus=None):
    p, q = o.location + V3(pos), o.location + V3(tgt); cam.location = p; cam.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.focus_distance = (o.location + V3(focus) - p).length if focus else (q - p).length; cam.data.dof.aperture_fstop = f
KID = {k: kids(e) for k, e in SETS.items()}; mix = lambda a, b, u: tuple(lerp(x, y, u) for x, y in zip(a, b)); back = lambda u: 1 + 2.2 * (min(1, max(0, u)) - 1) ** 3 + 1.2 * (min(1, max(0, u)) - 1) ** 2
def col(m, c1, c2=None): i = bsdf(m)['Base Color']; i.default_value = (*c1, 1)
ANC = {}
exec(open(os.path.join(os.path.dirname(__file__), 'aravana04_shots.py')).read())
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in ANC.items()}; out.update(info); return out
if __name__ == '__main__':
    import time
    L_ = [int(x) for x in os.environ['LIST'].split(',')] if os.environ.get('LIST') else range(F0, F1 + 1, ST)
    for f in L_:
        j = os.path.join(OUT, 'a%05d.json' % f)
        if os.path.exists(j) and not os.environ.get('FORCE'): continue
        t0 = time.time(); inf = state(f / FPS); sc.render.filepath = os.path.join(OUT, 'f%05d.jpg' % f); bpy.ops.render.render(write_still=True); json.dump(anchors(inf), open(j, 'w')); print('frame', f, round(time.time() - t0, 1), flush=True)
