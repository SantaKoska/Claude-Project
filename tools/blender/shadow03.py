# THE BOY WHO BROKE THE NIGHT, Part 3 ("The last lamp"). Same world and helpers as shadow01.py and shadow02.py; everything timed to build/shadow3/timing.json.
#   python3 tools/blender/shadow03.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> [stride] | cover <out>
import sys, os, math, json, random, time, wave; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bpy
import numpy as np
import shadow02 as s2
globals().update({k: v for k, v in vars(s2).items() if not k.startswith('__')})
OUT = os.path.join(ROOT, 'build', 'shadow3'); TM = json.load(open(os.path.join(OUT, 'timing.json'))); LN = TM['lines']; DUR = TM['dur']; FR = int(math.ceil(DUR * FPS))
_w = wave.open(os.path.join(OUT, 'voice_cut.wav')); _a = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float) / 32768; ENV = np.sqrt(np.convolve(_a ** 2, np.ones(2400) / 2400, 'same'))[::480]
for m_ in (s1, s2): m_.TM, m_.LN, m_.DUR, m_.FR, m_.ENV = TM, LN, DUR, FR, ENV
S_ = lambda i: LN[i]['s']; E_ = lambda i: LN[i]['e']
SPOKEN = {'M': (29, 45), 'W': range(99), 'D': range(99)}; LOUD = (0, 22, 29, 31)
def talk(t, who, rest='closed'):
    L = next((l for l in LN if l['who'] == who and l['i'] in SPOKEN[who] and l['s'] - .03 <= t <= l['e'] + .03), None)
    if not L: return rest
    e = venv(t)
    if L['i'] in LOUD: return 'scream' if e > .05 else 'o'
    return 'wide' if e > .2 else 'open' if e > .1 else 'small' if e > .035 else 'closed'
s1.talk = s2.talk = talk
WORLDS['star'] = (('#4a5cb0', '#1a2468', '#070a2a', '#33408a', .35), .85, (.5, '#a8c4ff', 50, 200, 2)); WORLDS['dawn'] = (('#ffd2a0', '#ff9fb4', '#5a84e0', '#fff0dc', .85), 1.05, (3.0, '#ffd8a8', 24, -38, 2)); WORLDS['dusk'] = (('#ff9a6a', '#a05aa0', '#262a78', '#ffb8a0', .8), .95, (1.0, '#ffb890', 18, 160, 2))

# ---------------------------------------------------------------- sets: the last lamp (a tower over the roofs), stars, sea, small props
TW = V3(0, -147.6, 0); PZ = 14.0; TP = TW + UP * PZ
def _last():
    st, st2 = mat('la_stone', '#b89a86', .85), mat('la_stone2', '#8f7468', .85); ir = mat('la_iron', '#2f2c48', .4, .7); br = mat('la_brass', '#d8a040', .28, 1.); r = joint('last', None, TW)
    P = lambda o, c, rot=(0, 0, 0): (setattr(o, 'parent', r), setattr(o, 'location', c), setattr(o, 'rotation_euler', rot))
    P(cyl('la', 2.7, 1.0, st2, 12, 2.4), (0, 0, .5)); P(cyl('la', 1.35, PZ - 1.2, st, 10, .95), (0, 0, PZ / 2 + .3)); [P(cyl('la', 1.42 - i * .1, .3, st2, 10), (0, 0, 2.6 + i * 2.8)) for i in range(4)]; P(cyl('la', 1.0, 1.0, st2, 12, 2.7), (0, 0, PZ - .75)); P(cyl('la', 3.0, .3, st, 24), (0, 0, PZ - .15)); P(cyl('la', 3.08, .1, br, 24), (0, 0, PZ - .16))
    P(cyl('la', .34, .3, ir, 8), (0, 0, PZ + .15)); P(cyl('la', .13, 1.5, ir, 10), (0, 0, PZ + .8)); P(cyl('la', .62, .16, br, 6), (0, 0, PZ + 1.55)); g = glow('last_glass', '#ffb648', 9.); P(cyl('la', .46, 1.15, g, 6, .58), (0, 0, PZ + 2.2)); P(cyl('la', .82, .5, ir, 6, .12), (0, 0, PZ + 3.05)); P(cyl('la', .12, .3, br, 8, .04), (0, 0, PZ + 3.42))
    for i in range(6): a = i * math.tau / 6; P(rbox('la', .07, .07, 1.2, .02, br, 1), (.56 * math.cos(a), .56 * math.sin(a), PZ + 2.2))
    for z in range(17): P(rbox('la', 1.0, .1, .1, .02, ir, 1), (0, -1.45 - .02 * (16 - z), .9 + z * .75))
    [P(rbox('la', .1, .1, PZ - .6, .02, ir, 1), (s * .5, -1.5, PZ / 2)) for s in (-1, 1)]; return r
def last(on=1., e=11., at=TW, lamp=True): r = need('last', _last); r.location = at; [setattr(o, 'hide_render', not lamp and o.location.z > PZ + .1) for o in r.children]; bpy.data.materials['last_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .015 + e * on
def _hood():
    """a dark hood (head space of the kit character) and a cloak"""
    m = fabric('hood_m', '#2c2a55', .9, 70, .5); h = joint('hood', None, (0, 0, 0)); c = joint('cloak', None, (0, 0, 0))
    def bx(p, sz, l, rot=(0, 0, 0), b=.05): o = rbox('hd', *sz, b, m); o.parent = p; o.location = l; o.rotation_euler = rot; return o
    bx(h, (.80, .09, .82), (0, .36, .08)); [bx(h, (.09, .62, .82), (s * .37, .08, .08)) for s in (-1, 1)]; bx(h, (.82, .64, .09), (0, .08, .47)); bx(h, (.42, .30, .34), (0, .42, .34), (.6, 0, 0)); bx(h, (.72, .56, .10), (0, .10, -.33))
    k = cyl('ck', .60, 1.12, m, 8, .27); k.parent = c; k.location = (0, .03, -.40); k.scale = (1, .78, 1); k.rotation_euler = (0, 0, math.pi / 8); return h, c
def hooded(k, back=0., cloak=True):
    """back 0 = hood up, 1 = fallen on his shoulders"""
    h, c = need('hood', _hood); bpy.context.view_layer.update(); M = k.cur.head_obj.matrix_world; sz = M.to_scale().x; nk = k.cur.arm.matrix_world @ k.cur.bone('head').head; B = T(nk) @ Euler((0, 0, k.root.rotation_euler.z)).to_matrix().to_4x4() @ T((0, .50 * sz, -.16 * sz)) @ Euler((-1.5, 0, 0)).to_matrix().to_4x4() @ Matrix.Diagonal((sz, sz, sz * .62, 1)); h.matrix_world = M if back <= 0 else M.lerp(B, back)
    p = k.cur.arm.matrix_world @ k.cur.bone('chest').head; s = k.root.scale.x; c.location = p; c.rotation_euler = (0, 0, k.root.rotation_euler.z); c.scale = (s,) * 3
    for o in c.children: o.hide_render = not cloak
    return h
_lin = lambda v: v / 12.92 if v < .04045 else ((v + .055) / 1.055) ** 2.4
def _stars():
    """about 9,000 stars on a dome with a Milky Way; each has its own moment to appear (stored in the red channel)"""
    R = random.Random(77); C = {'w': [], 'b': [], 'y': []}; ax = V3(.80, .396, -.45).normalized()
    while sum(map(len, C.values())) < 9000:
        v = V3(R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1)).normalized(); d = v.dot(ax); band = math.exp(-(d / .15) ** 2) * (1 - .55 * math.exp(-((d - .02) / .035) ** 2))
        if v.z < .02 or R.random() > .10 + .90 * band: continue
        p = v * 640; s = (.75 + 2.4 * R.random() ** 6 - .15 * band) * (1.8 if R.random() < .012 else 1); C[R.choices('wby', (5, 3, 2))[0]].append((*p, s, s, s, R.uniform(0, 1.5), '#%02x0000' % int(255 * R.random())))
    L = []
    for k, col, e in (('w', '#f4f6ff', 7.), ('b', '#9fc4ff', 7.), ('y', '#ffdca0', 7.)):
        m = nosamp(glow('star_' + k, col, e)); nt = m.node_tree; b = nt.nodes['Principled BSDF']; N = nt.nodes.new; a = N('ShaderNodeVertexColor'); a.layer_name = 'col'; sp = N('ShaderNodeSeparateColor'); nt.links.new(a.outputs[0], sp.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'SUBTRACT'; q.name = 'rev'; q.inputs[0].default_value = 1.1; nt.links.new(sp.outputs[0], q.inputs[1]); u = N('ShaderNodeMath'); u.operation = 'MULTIPLY'; u.use_clamp = True; u.inputs[1].default_value = 14; nt.links.new(q.outputs[0], u.inputs[0]); f = N('ShaderNodeMath'); f.operation = 'MULTIPLY'; f.name = 'pow'; f.inputs[1].default_value = e; nt.links.new(u.outputs[0], f.inputs[0]); nt.links.new(f.outputs[0], b.inputs['Emission Strength']); o = box_cloud('stars', C[k], m); o.visible_shadow = False; L.append(o)
    one = rbox('star1', 5, 5, 5, .5, nosamp(glow('star_one', '#ffffff', 16.)), 1); one.rotation_euler = (.6, .6, .3); one.location = V3(-.03, .86, .48).normalized() * 640; return L, one
def stars(rev=1.1, e=7., one=True, size=1.):
    L, o = need('stars', _stars); o.hide_render = not one; o.scale = (size,) * 3
    for k in 'wby': n = bpy.data.materials['star_' + k].node_tree.nodes; n['rev'].inputs[0].default_value = _lin(max(0, min(1, rev))) + (.12 if rev >= 1 else 0); n['pow'].inputs[1].default_value = e
def _wallw():
    """a long city wall on arches: a road in the sky for one small boy"""
    R = random.Random(6); B = [(x * 3.0, 0, -.7, 2.94, 2.6, 1.4, 0, R.choice(('#c9a08a', '#b98f7c', '#d8b098'))) for x in range(-40, 41)] + [(x * 3.0, -1.2, .16, 2.6, .3, .34, 0, '#e6c8a8') for x in range(-40, 41)] + [(x * 12.0, 0, -9, 2.6, 2.4, 16, 0, '#a07c70') for x in range(-10, 11)]
    o = box_cloud('wallw', B, color_attr_mat('housem', .7)); o.location = (0, -176, 15); return o
wallw = lambda: need('wallw', _wallw); WZ = 15.0; WY = -176
def _roofp():
    r = joint('roofp', None, (0, 0, 0)); R = random.Random(3); m = [mat('rt%d' % i, c, .75) for i, c in enumerate(('#8a3a4e', '#a04a5a', '#74304a'))]; w = mat('rtw', '#f6e2b4', .8)
    for y in range(9):
        for x in range(12): o = rbox('rt', 1.28, 1.1, .22, .08, R.choice(m), 2); o.parent = r; o.location = (-7.2 + x * 1.3 + (.65 if y % 2 else 0), -4 + y * 1.0, -.10 + .05 * (y % 2)); o.rotation_euler = (.12, 0, R.uniform(-.02, .02))
    b = rbox('rtb', 15.5, 9, 7, .1, w, 1); b.parent = r; b.location = (.2, .2, -3.8); c = rbox('chim', 1.5, 1.5, 3.4, .12, mat('chm', '#b5654a', .85), 2); c.parent = r; c.location = (4.6, 3.0, 1.5); d = rbox('chimt', 1.9, 1.9, .4, .08, mat('chmt', '#e6c8a8', .8), 2); d.parent = r; d.location = (4.6, 3.0, 3.3); return r
RS = V3(86, -168, 14)
def roofp(p=RS): r = need('roofp', _roofp); r.location = p; return r
def _prints():
    m = mat('wetp', '#2a2140', .22); L = []
    for i in range(16):
        r = joint('pr', None, (0, 0, .012)); a = rbox('pa', .30, .40, .012, .005, m, 1); b = rbox('pb', .26, .17, .012, .005, m, 1)
        for o, y in ((a, .13), (b, -.21)): o.parent = r; o.location = (0, y, 0)
        L.append(r)
    return L
def prints(x, y, rz, n=16, gap=.62, s=1.25):
    for i, r in enumerate(need('prints', _prints)):
        v = i < n; [setattr(o, 'hide_render', not v) for o in r.children]; q = 1 if i % 2 else -1; f = V3(-math.sin(rz), math.cos(rz), 0); g = V3(math.cos(rz), math.sin(rz), 0); r.location = V3(x, y, .012) + f * i * gap + g * q * .24; r.rotation_euler = (0, 0, rz + q * -.12); r.scale = (s, s, 1)
def _bun():
    r = joint('bun', None, (0, 0, 0)); a = rbox('bn', .62, .5, .36, .16, mat('bun_m', '#e0a050', .5)); b = rbox('bn', .5, .4, .12, .05, mat('bun_t', '#fff0d0', .6)); b.location = (0, 0, .17)
    for o in (a, b): o.parent = r
    return r
def _soup():
    w = mat('tb_wood', '#8a5a3c', .6); r = joint('soup', None, (0, 0, 0)); P = lambda o, c, rot=(0, 0, 0): (setattr(o, 'parent', r), setattr(o, 'location', c), setattr(o, 'rotation_euler', rot))
    P(rbox('tt', 5.4, 2.6, .22, .06, w), (0, 0, 1.95)); [P(rbox('tl', .26, .26, 1.9, .05, w, 1), (x * 2.4, y * 1.0, .95)) for x in (-1, 1) for y in (-1, 1)]; bl = mat('bowl', '#e8e0f0', .25); P(cyl('bw', .5, .5, bl, 28, .86), (0, -.12, 2.3)); P(cyl('bw', .80, .06, mat('soupm', '#f08a2a', .12), 28), (0, -.12, 2.51)); P(cyl('sp', .035, 1.3, mat('spoon', '#d8dce8', .2, 1.), 8), (.75, -.5, 2.75), (.5, .8, 0)); P(rbox('br', .8, .5, .4, .16, mat('bun_m', '#e0a050', .5)), (-1.55, -.3, 2.25), (0, 0, .4)); P(cyl('cup', .26, .55, mat('cupm', '#1f8f96', .4), 20, .3), (1.75, .1, 2.33)); P(rbox('stl', 1.3, 1.1, .2, .05, w), (0, 1.65, 1.02)); return r
def _boots():
    a, b = mat('bt_r', '#c23a2a', .22), mat('bt_s', '#efe9dc', .6); r = joint('boots', None, (0, 0, 0)); wt = mat('puddle', '#2a3a58', .02)
    for s in (-1, 1):
        j = joint('bt', r, (s * .46, 0, 0)); j.rotation_euler = (0, 0, s * .14 + (.35 if s > 0 else 0))
        for sz, c, m, bv in (((.62, .95, .42), (0, -.14, .33), a, .15), ((.56, .52, 1.05), (0, .10, .80), a, .13), ((.66, 1.0, .14), (0, -.14, .07), b, .05), ((.62, .58, .16), (0, .10, 1.32), b, .06), ((.44, .40, .10), (0, .10, 1.40), mat('bt_in', '#1a1220', .9), .04)): o = rbox('bt', *sz, bv, m); o.parent = j; o.location = c
    for (x, y, q) in ((0, -.1, 1.25), (.9, -.7, .5), (-.9, .3, .42), (1.5, -1.2, .2)): p = cyl('pd', q, .015, wt, 40); p.scale = (1.2, .8, 1); p.location = (x, y, .035); p.parent = r
    return r
def _sea():
    m = bpy.data.materials.new('seam'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.006, .012, .05, 1); b.inputs['Roughness'].default_value = .13; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .32; no.inputs['Detail'].default_value = 4; mp = nt.nodes.new('ShaderNodeMapping'); mp.name = 'mv'; mp.inputs['Scale'].default_value = (.5, 1.6, 1); g = nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(g.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .55; bu.inputs['Distance'].default_value = .7; nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], b.inputs['Normal'])
    w = rbox('sea', 1700, 900, .1, .01, m, 1); w.location = (0, 445, -2.2); st = [mat('qs%d' % i, c, .85) for i, c in enumerate(('#a88878', '#947466', '#bc9a88'))]; R = random.Random(8)
    for x in range(-9, 10):
        for y in range(4): o = rbox('q', 2.3, 2.1, 1.2, .1, R.choice(st), 2); o.location = (x * 2.36 + (1.1 if y % 2 else 0), -3.6 - y * 2.16, -.6 + R.uniform(-.03, .03))
    q = rbox('qf', 46, .8, 5, .1, st[1], 2); q.location = (0, -2.4, -2.9); ir = mat('la_iron2', '#2f2c48', .4, .7)
    for x in (-6, 6): o = cyl('bol', .34, .9, ir, 14, .26); o.location = (x, -3.1, .45)
    E = []
    for i, (x, y, s, c) in enumerate(((22, 420, 1.35, '#7fe0ff'), (-105, 520, 1.1, '#c08aff'), (138, 560, 1.0, '#8affa0'), (-190, 600, .8, '#ff7a6a'))):
        r = joint('far%d' % i, None, (x, y, 0)); dk = mat('far_b', '#03030c', 1.); hd = rbox('fh', 62, 16, 54, 9, dk); hd.parent = r; hd.location = (0, 6, 14); bd = rbox('fb', 96, 20, 30, 9, dk); bd.parent = r; bd.location = (0, 12, -16); hn = [cone('fc', 7, 26, dk, 5) for _ in (0, 1)]
        for sx, o in zip((-1, 1), hn): o.parent = r; o.location = (sx * 22, 6, 48); o.rotation_euler = (0, sx * .35, 0)
        ey = []
        for sx in (-1, 1): j = joint('fe', r, (sx * 13, -3.2, 17)); vs = [(math.cos(a) * 8.6, 0, math.sin(a) * 3.9 * (1 - .5 * math.cos(a) ** 2) + math.cos(a) * sx * 2.4) for a in [k / 40 * math.tau for k in range(40)]]; me = bpy.data.meshes.new('fem'); me.from_pydata(vs, [], [list(range(40))]); me.materials.append(nosamp(glow('fe_%d' % i, c, 9.))); o = bpy.data.objects.new('fem', me); sc.collection.objects.link(o); o.parent = j; sl = rbox('fs', 1.9, .3, 6.4, .5, dk, 1); sl.parent = j; sl.location = (0, -.4, 0); ey.append(j)
        r.scale = (s,) * 3; E.append((r, ey))
    return E
def _ladder():
    w = mat('ldw', '#a8764a', .7); r = joint('ladder', None, (0, 0, 0))
    for s in (-1, 1): o = rbox('ld', .12, .12, 6.0, .03, w, 1); o.parent = r; o.location = (0, s * .42, 3.0)
    for i in range(10): o = rbox('ld', .1, .84, .1, .03, w, 1); o.parent = r; o.location = (0, 0, .5 + i * .58)
    return r
def _lids():
    m = mat('lidm', '#010103', 1.); L = [rbox('lid', 3, .02, 3, .001, m, 1) for _ in (0, 1)]; [setattr(o, 'visible_shadow', False) for o in L]; return L
def lids(u, a=1.35):
    """two black eyelids right in front of the lens; u 0 open .. 1 shut. Call after cam_at"""
    bpy.context.view_layer.update(); M = cam.matrix_world; half = a * 12 / cam.data.lens * .5
    for o, s in zip(need('lids', _lids), (1, -1)): o.matrix_world = M @ T((0, s * (1.5 + half * (1 - u)), -.5)) @ Euler((math.pi / 2, 0, s * .0)).to_matrix().to_4x4()

# ---------------------------------------------------------------- acting
def seat(k, z):
    """put the hips at height z"""
    bpy.context.view_layer.update(); k.root.location.z += z - (k.cur.arm.matrix_world @ k.cur.bone('hips').head).z
def knees_up(k, t, z, hug=1., head=0., w=1.):
    k.pose('Sitting_Idle_Loop', t) if w >= 1 else k.pose('Idle_Loop', t, 'Sitting_Idle_Loop', t, w)
    for s, sx in (('L', 1), ('R', -1)): aim(k, 'th' + s, (.16 * sx, -.86, .50), w); aim(k, 'sh' + s, (.02 * sx, -.18, -1), w); aim(k, 'ft' + s, (.05 * sx, -1, -.15), w); aim(k, 'ua' + s, (.42 * sx, -.80, -.42), hug); aim(k, 'fa' + s, (-.80 * sx, -.62, .05), hug)
    k.add_rot('head', x=head); seat(k, z)
def dangle(k, t, z, ph=0.):
    k.pose('Sitting_Idle_Loop', t)
    for s, sx in (('L', 1), ('R', -1)): q = .28 * math.sin(t * 2.6 + ph + sx * .9); aim(k, 'th' + s, (.10 * sx, -1, .02)); aim(k, 'sh' + s, (0, q, -1)); aim(k, 'ft' + s, (0, -1, -.35)); aim(k, 'ua' + s, (.50 * sx, .12, -1)); aim(k, 'fa' + s, (.12 * sx, -.12, -1))
    seat(k, z)
def reach(k, a=1., d=(1, -.12, .05), wob=0.):   # his left hand out to the lamp
    aim(k, 'uaL', (d[0], d[1], d[2] - .10), a); aim(k, 'faL', (d[0], d[1] - .05, d[2] + .10 + wob), a)
def soft(g, k):   # cat pupils grow round
    for (a, b), sx in g.eyes: b.scale = (1 + 2.6 * k, 1, b.scale[2])
def trio(h, a, b, c, ca='#ffe6c8', cb='#8a5cff', cc='#ff9a40', s=1.): light(0, h + V3(-2.6, -5, 1.8) * s, h, a, ca, 3 * s); light(1, h + V3(3.2, 3, 2.2) * s, h, b, cb, 1.8 * s); light(2, h + V3(-3.2, 3, 2.0) * s, h, c, cc, 1.8 * s)
def night_city(w='gloom', k=1., on=-50): bigcity(); lampwave(on); look(w, k)
def giantlight(k=1., y=74, z=90): light(3, (-140, y - 90, 60), (0, y, z), 460000 * k, '#6a5cff', 30); light(4, (60, y - 110, 50), (0, y, z), 160000 * k, '#ff9a3c', 20)
def lampkey(i, h, on, e=260): light(i, TP + V3(0, -.75, 2.6), h, e * on + .01, '#ffb452', .8)
MX = TP + V3(-1.72, -.55, 0)      # where he stands beside the last lamp
def at_lamp(t, rz=.35, **f): k = stand(kid('milo'), MX.x, MX.y, rz, t=t, z=PZ, **f); k.no_shadow(); return k
def gground(x, y, rz, s, clip, t, long=1.25):
    """his shadow on the ground: his own body lying flat, head away from the camera"""
    g = gkid(x, y, .03, 0, s, clip, t, 0., rim=0., flat=.012); pr = REG['gflat'][0]; pr.scale = (1, 1, .012); g.root.rotation_euler = (-math.pi / 2, 0, rz); g.root.scale = (s, s, s * long); b = bpy.data.materials['giantk'].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.030, .022, .075, 1)
    for (p, q), sx in g.eyes: p.hide_render = q.hide_render = True
    return g
def ground_eyes(g, rz, L=1., R=1., look_=0.):
    E = need('geyes', lambda: [(lambda j: (j, [setattr(q, 'parent', j) or q for q in (_eyem(.42, sx, 'gk_eye'), _eyem(.42, sx, 'slit2', .06))], sx))(joint('gej', None, (0, 0, 0))) for sx in (-1, 1)]); bpy.context.view_layer.update(); h = H(g); r = V3(math.cos(rz), math.sin(rz), 0)
    for j, (a, b), sx in E: o = L if sx > 0 else R; j.location = h + r * sx * .27; j.location.z = .085; j.rotation_euler = (-math.pi / 2, 0, rz); j.scale = (1.12, 1, max(.12, o) * 1.5); b.location = (look_, -.02, 0); b.hide_render = o < .3
# ================================================================ the shots: f(lt, D, t)
def _dark_figure(t, turn=0.):
    k = at_lamp(t, math.pi * .86 * (1 - turn) + .1 * turn, mood='calm'); k.face(blink=1.); reach(k, 1. - turn * .4, (.9, -.5 + .3 * turn, .1)); hooded(k); return k
def cold_lamp(lt, D, t):     # a small hooded figure, a hand on the last lamp; the giant right behind; violet light hits them
    night_city('gloom', 1.15); last(1., 13.); a = .35 + .65 * ease((lt + .06) / .22); u = lt / D; k = _dark_figure(t); g = gkid(6, -90, PZ - 1.55 * 60 + 24, 0, 60, 'Idle_Loop', t, 1., (-.2, -.7), rim=1.1); g.add_rot('head', x=.24, z=.05); h = H(k); light(0, h + V3(-7, -7, 1), h, 2600 * a, '#c08aff', 2.5); lampkey(1, h, 1., 460); light(2, TP + V3(-30, 10, 30), (6, -90, 26), 110000, '#7a5cff', 12); light(3, TP + V3(4, 14, 4), (6, -90, 24), 15000, '#ff9a3c', 5); light(4, h + V3(2.5, 3, 1.5), h, 420, '#8a6cff', 2)
    cam_at(cam, TP + V3(-1.6 + .3 * u, -13.2 + 1.3 * u, .2) + shake(t, .10, 8), TP + V3(-.5, 0, 4.0), 21, .04 - .05 * u, fstop=11, focus=13)
def cold_dax(lt, D, t):      # Show me your face!
    night_city('gloom', 1.2); r = roofp(); k = stand(kid('dax'), RS.x, RS.y, .05, t=t, z=RS.z, mood='angry', mouth=talk(t, 'D', 'open'), look=(0, .1)); e = venv(t); aim(k, 'uaR', (-.35, -1, .15 + .3 * e)); aim(k, 'faR', (-.05, -1, .12)); k.add_rot('head', x=-.10 - .2 * e); d = drag(); d.root.scale = (1.0,) * 3; d.root.location = RS + V3(2.7, 6.2, .2); d.root.rotation_euler = (0, 0, -.1); d.pose(P_IDLE, .45, .1 * math.sin(t * 3), .35 + .4 * e, .28 * math.sin(t * 5)); h = H(k); trio(h, 380, 900, 620, '#ffe6d0', '#a45cff', '#c08aff'); light(3, RS + V3(-5, 1, 9), RS + V3(1, 7, 5), 2600, '#a45cff', 4); cam_at(cam, RS + V3(-.5, -8.8 + 1.2 * lt, 1.2) + shake(t, .05 + .25 * e, 10), RS + V3(.3, 0, 3.7), 25, -.05, fstop=4)
def cold_turn(lt, D, t):     # it starts to turn...
    night_city('gloom', 1.1); last(1.); u = ease(lt / (D + .15)) * .52; k = _dark_figure(t, u); h = H(k); light(0, h + V3(-4, -5, 2), h, 900, '#b47aff', 2); lampkey(1, h, 1., 360); light(2, h + V3(-3, 3, 2), h, 420, '#8a6cff', 2); cam_at(cam, h + V3(-.4, -7.6 + 3.2 * lt, -.2) + shake(t, .06, 9), h + V3(.25, 0, -.35), 30, .03, fstop=3)
def three_nights(lt, D, t):  # THREE NIGHTS EARLIER: down over the city at golden hour
    bigcity(); lampwave(1e6); look('gold', 1.15); last(1.); u = ease(lt / D) * .6 + .4 * lt / D; light(0, (-120, -260, 120), (0, -100, 0), 500000, '#ffb870', 40); cam_at(cam, V3(-34 + 26 * u, -262 + 34 * u, 66 - 26 * u), V3(0, -60 + 20 * u, 16), 22, .10 - .09 * u)
def _wallwalk(lt, t, r, go=1., w='gold', kk=1.15, gx=None, s=112, gy=330, op=0.):
    bigcity(); lampwave(1e6 if w == 'gold' else -50); look(w, kk); wallw(); g = gkid(gx, gy, 6, math.pi / 2, s, 'Walk_Loop', r, op, rim=.6); light(3, (-160, 120, 120), (gx, gy, 110), 1500000, '#ffb060', 40); light(4, (200, 240, 160), (gx, gy, 110), 1200000, '#8a5cff', 40); return g
def bigger(lt, D, t):        # my shadow is bigger than this city: two walks, one step
    r = .3 + lt * .80; x = -2.4 + 2.0 * lt * .80; _wallwalk(lt, t, r, gx=-62 + 88 * lt * .8); k = kid('milo'); k.place(x, WY, WZ, math.pi / 2); k.pose('Walk_Loop', r); k.face(mood='calm', look=(.3, .1), blink=0., mouth='grin'); k.no_shadow(); h = H(k); light(0, h + V3(-2, -6, 3), h, 420, '#ffe0b0', 3); light(1, h + V3(-3, 4, 2), h, 700, '#ff9a50', 2); cam_at(cam, V3(x * .55 + .3, WY - 17.5 + .8 * lt, WZ + 1.6), V3(x * .55 + .3, WY, WZ + 5.4), 21.5, fstop=11, focus=17)
def without_me(lt, D, t):    # it had started moving without me: he stops, it walks on
    _wallwalk(lt, t, 1.9 + lt * .85, gx=6 + 88 * lt * .85); k = kid('milo'); k.place(-.3, WY, WZ, math.pi / 2 + .5 * ease((lt - .25) / .3)); k.pose('Walk_Loop', 1.9, 'Idle_Loop', t, ease(lt / .22)); k.face(mood='shock' if lt > .35 else 'calm', look=(.2, .3), blink=0., mouth='o' if lt > .4 else 'closed'); k.no_shadow(); h = H(k); light(0, h + V3(-2, -6, 3), h, 420, '#ffe0b0', 3); light(1, h + V3(-3, 4, 2), h, 700, '#ff9a50', 2); cam_at(cam, V3(.2, WY - 16.3 + .5 * lt, WZ + 1.5), V3(.5, WY, WZ + 5.6), 21.5, .02, fstop=11, focus=16)
def without_cu(lt, D, t):    # his face; behind him it keeps walking
    g = _wallwalk(lt, t, 2.8 + lt * .8, gx=-10 + 88 * lt * .8, s=150, gy=330); k = stand(kid('milo'), 0, WY, -.15, t=t, z=WZ, mood='shock', mouth='small', look=(round(.7 * ease(lt / .5), 1), .2)); k.add_rot('head', y=.30 * ease(lt / .5)); k.no_shadow(); h = H(k); trio(h, 280, 620, 420, '#ffe6c8', '#ff9a50', '#a06cff'); cam_at(cam, h + V3(-1.1, -5.4 + .4 * lt, -.5), h + V3(-.45, 0, .42), 30, .02, fstop=5, focus=5)
def lamps_street(lt, D, t):  # then the lamps began to go out, one by one towards us
    city(); n = int(max(0, lt - .10) / .115); lampwave(-50 if False else 1e6, 1e6) if n < 1 else lampwave(-50, 128 + 10 * min(n, 12), (0, 215), 0, 0); look('night', 1.35 - .05 * min(n, 12)); L = n >= 12; light(0, (0, -9, 7), (0, 0, 2), 700 if not L else 30, '#ffb060', 3); light(1, (0, max(6, 70 - n * 6), 10), (0, max(2, 60 - n * 6), 0), 3200 * (n < 11), '#ffa84a', 6); cam_at(cam, V3(.9 - .5 * lt / D, -15 + .8 * lt, 2.0) + shake(t, .05, 4), (0, 12, 5.4), 20, .03)
def one_street(lt, D, t):    # one street, every night: rows of gold turn black
    bigcity(); a = need('arena', _arena); a.cheer(0, 0); a.lamps((0,) * 6); n = min(5, 1 + int(max(0, lt - .05) / .27)); lampwave(-50, 215 + 52 * n, (-260, 330), 0, 3); look('gloom', .7); light(0, (0, -40, 90), (0, 20, 0), 90000, '#7a6cff', 40); u = lt / D; cam_at(cam, V3(0, -140 + 8 * u, 200 - 10 * u), (0, 18, 0), 24, .04 - .08 * u)
def wick_kneels(lt, D, t):   # someone is doing this
    city(); DARK(); look('gloom', .95); prints(-.95, -1.9, -.22); w = stand(kid('wick'), .55, .3, -.35, 'Fixing_Kneeling', t * .5, mood='shock', mouth=talk(t, 'W'), look=(-.3, -.6)); w.add_rot('head', x=-.62, z=-.08); aim(w, 'uaR', (-.55, -.75, -.05)); aim(w, 'faR', (-.35, -1, .35)); L = hold(w); L.scale = (1.1,) * 3; q = 1 + .06 * nz(t, 3, 7); light(0, L.location + V3(-.2, -.7, 1.1), (-.8, .4, 0), 150 * q, '#ffb050', .7); light(1, H(w) + V3(3, 3.4, 2), H(w), 420, '#7a6cff', 2); light(2, L.location + V3(.2, -1.3, .2), H(w), 120 * q, '#ffb860', .8); light(3, (-3, -7, 5), (0, 0, 1), 90, '#a8b0ff', 3); u = lt / D; cam_at(cam, V3(-1.3 + .5 * u, -7.8 + .8 * u, 2.7), (-.1, .1, 1.55), 30, .02, fstop=4)
def small_prints(lt, D, t):  # someone small: his boot beside the print
    city(); DARK(); look('gloom', .8); prints(-.15, -1.6, -.10, s=1.3); w = stand(kid('wick'), 1.35, .1, .2, t=t); u = ease(lt / D); p = V3(-.6 + .1 * u, -1.6 + 3.6 * u, 1.6); L = lant(); L.location = p + V3(-.9, .2, -.5); L.scale = (1.1,) * 3; light(0, p + V3(0, -.2, .3), p + V3(.4, .6, -1.6), 130, '#ffb050', .5); light(1, (4, 5, 3), (0, 1, 0), 520, '#7a6cff', 2.5); light(2, (-3, 6, 2.5), (0, 2, 0), 420, '#5a8cff', 2.5); cam_at(cam, V3(-1.0, -4.9 + .6 * u, 1.75), (.35, .55 + .5 * u, .30), 30, -.04, fstop=2.8, focus=4.4)
def hunters(lt, D, t):       # so we hunted
    city(); lampwave(1e6); look('night', 1.15); r = .2 + lt * 1.05; y = 3.0 - 2.1 * lt
    for n, x, dy, m, ph in (('milo', 0, 0, 'determined', 0), ('nora', -1.55, 1.3, 'determined', .3), ('otto', 1.75, 1.7, 'determined', .5), ('dax', -.55, 3.4, 'cocky', .7), ('wick', 1.0, 4.4, 'angry', .1)): k = kid(n); k.place(x, y + dy, 0, 0); k.pose('Walk_Loop', r + ph); k.face(mood=m, mouth='closed', look=(0, 0), blink=0.)
    kid('milo').no_shadow(); w = wolf(); w.run(t * .35); w.place(-3.6, y + 5.6, 0, .12, 1.0); b = bear(); b.upright(t, -.7, -.5, -1.35, .3); b.place(3.9, y + 7.0, 0, -.1, 1.0); light(0, (-2.5, y - 7, 1.2), (0, y, 2.4), 520, '#ffe6c8', 3); light(1, (4, y + 6, 6), (0, y, 3), 1300, '#ff9a40', 2.5); light(2, (-4, y + 6, 6), (0, y, 3), 1300, '#1fd6c4', 2.5); cam_at(cam, V3(.1, y - 8.6, 1.0) + shake(t, .05, 6), (.05, y, 3.1), 22, .03, fstop=6)
def wolf_roofs(lt, D, t):    # Nora's wolf took the roofs
    city(); lampwave(1e6); look('night', 1.25); w = wolf(); u = lt / D; w.run(t, 2.3); w.place(5.9 - .6 * u, -4 + 17 * u, 12.4 + 1.4 * abs(math.sin(u * 6)), math.pi + .06, 1.3); motes('t', 'teal').set((5.6, -4 + 17 * u, 13), (2, 4, 3), t * 2, .2, .5); light(0, (-5, -10, 20), (5, 3, 14), 4200, '#d8fff4', 4); light(1, (13, 14, 20), (5, 6, 14), 5600, '#1fd6c4', 4); light(2, (0, 4, 9), (0, 14, 12), 3600, '#ffb050', 5); cam_at(cam, V3(1.6 + .6 * u, -17 + 12 * u, 17.6 - .6 * u) + shake(t, .14, 9), (4.2, 8 + 8 * u, 13.4), 24, .06)
def bear_bridge(lt, D, t):   # Otto's bear took the bridge
    z = need('bridge', _bridge); look('night', 1.3); need('bridge_gap', lambda: None); [setattr(q, 'rotation_euler', (0, 0, 0)) for q in z['L']]; z['pp'].location = (0, 0, -90); b = bear(); b.upright(t, -.75, -.6, -1.35, .15 + .25 * (lt > .7)); b.rot(neck=(.7, 0, .5 * math.sin(lt * 2.6 - .8))); b.place(1.9, .5, 14.95, -.15, 1.0); o = stand(kid('otto'), -2.0, -.9, .12, 'Idle_FoldArms_Loop', t, 14.95, mood='determined', look=(round(.7 * math.sin(lt * 2.6 - .8), 1), 0)); L = lant(); L.location = (-3.9, -1.6, 14.95); L.scale = (1.6,) * 3; light(0, (-3.6, -6, 17.4), (-1, 0, 17), 760, '#ffc070', 1.5); light(1, (7, 7, 21), (1.5, 0, 18), 2600, '#ff8a1c', 3); light(2, (-7, 6, 20), (0, 0, 18), 1800, '#7a8cff', 3); light(3, (0, -20, 6), (0, 0, 10), 5200, '#8aa0ff', 8); u = lt / D; cam_at(cam, V3(-3.6 + 1.2 * u, -20 + 1.2 * u, 13.2), (.1, 0, 17.4), 25, -.03, fstop=9)
def dax_snacks(lt, D, t):    # and Dax brought snacks
    night_city('gloom', 1.15, 1e6); roofp(); k = kid('dax'); k.place(RS.x - .35, RS.y, RS.z, .10); dangle(k, t, RS.z + .75); c = math.sin(lt * 17); [aim(k, 'ua' + s, (sx * .55, -.55, -.75)) or aim(k, 'fa' + s, (-sx * .42, -.62, .72 + .05 * c)) for s, sx in (('L', 1), ('R', -1))]; k.face(mood='cocky' if lt < 1.0 else 'calm', mouth=('grin' if lt < .3 else 'open' if c > 0 else 'closed'), look=(round(.6 * ease((lt - .9) / .15), 1), 0), blink=0.); bpy.context.view_layer.update(); hd = (k.cur.arm.matrix_world @ k.cur.bone('hL').tail + k.cur.arm.matrix_world @ k.cur.bone('hR').tail) / 2; b = need('bun', _bun); b.location = hd + V3(0, -.16, .16); b.rotation_euler = (.5, 0, .1); b.scale = (1.15 - .2 * min(1, lt),) * 3
    d = tinydrag(RS.x + 1.9, RS.y + .1, RS.z + .05, -.25, .34, t, fold=1., jaw=.12 + .35 * max(0, math.sin(lt * 19)), yaw=.2 * math.sin(lt * 5), pitch=.1); b2 = need('bun2', _bun); b2.location = RS + V3(1.9, -.75, .32); b2.scale = (.95,) * 3; burst('crumb', '#ffd9a0', 26, plain=True, size=(.03, .09)).set(hd + V3(0, -.3, .3), lt % .5, 1.6, 6, floor=RS.z); h = H(k); trio(h, 340, 760, 520, '#ffe6d0', '#a45cff', '#ffb050'); light(3, RS + V3(3.5, -3, 3), RS + V3(1.9, 0, 1), 220, '#d8a8ff', 1.5); u = lt / D; cam_at(cam, RS + V3(.5, -9.6 + .9 * u, 2.4), RS + V3(.6, 0, 2.0), 29, .02, fstop=4)
def _guard(lt, t, out, who):
    city(); on = lt < out; n = int(max(0, lt - out) / .05); lampwave(1e6) if on else lampwave(-50, 150 + 22 * min(n, 9), (0, 170), 0, 0); look('night', 1.25 if on else 1.05); light(3, (0, 26, 9), (0, 14, 1), 3600 * on, '#ffa84a', 6)
def night_one(lt, D, t):     # night one. Nothing (behind her back the street goes dark)
    o = S_(12) - S_(11) + .0; _guard(lt, t, o, 'nora'); a = ease((lt - o - .22) / .15); k = stand(kid('nora'), -1.0, 0, .12, 'Idle_Shield_Loop', t, mood='determined' if a < .5 else 'shock', mouth='closed' if a < .5 else 'o', look=(round(.8 * math.sin(lt * 5.5) * (1 - a) + .5 * a, 1), 0)); k.add_rot('head', y=.25 * math.sin(lt * 5.5) * (1 - a)); w = wolf(); w.stand(t, .2); w.rot(neck=(-.1, 0, .35 * math.sin(lt * 5.5 + 2))); w.place(1.7, 1.4, 0, -.15, .95); h = H(k); trio(h, 340, 760, 620, '#ffe6c8', '#1fd6c4', '#ff9a40'); cam_at(cam, V3(.3, -9.4 + .7 * lt, 1.5) + hit(t, t - lt + o, .12), (.2, 0, 3.0), 26, .02, fstop=5)
def night_two(lt, D, t):     # night two. Nothing (Otto and the bear, fast asleep on their feet)
    o = S_(14) - S_(13) + .0; _guard(lt, t, o, 'otto'); a = ease((lt - o - .24) / .12); k = stand(kid('otto'), .95, 0, -.12, 'Idle_FoldArms_Loop', t, mood='calm' if a < .5 else 'shock', mouth='small' if a < .5 else 'o', look=(0, 0)); k.face(blink=1. if a < .5 else 0.); k.add_rot('head', x=.30 * (1 - a) + .05 * math.sin(lt * 3), z=.16 * (1 - a)); b = bear(); b.upright(t, -.5, -.4, -1.25, .3 + .2 * math.sin(lt * 4)); b.rot(neck=(1.0 - .3 * a, 0, -.2), head=(.6 - .3 * a, 0, 0)); b.place(-1.9, 2.6, 0, .15, .95); h = H(k); trio(h, 340, 760, 620, '#ffe6c8', '#ff8a1c', '#7a8cff'); cam_at(cam, V3(-.3, -9.4 + .7 * lt, 1.5) + hit(t, t - lt + o, .12), (-.1, 0, 3.15), 25, -.02, fstop=5)
def soup_sleep(lt, D, t):    # every morning I was so tired
    room(); lampwave(1e6); look('room', 1.); r = need('soup', _soup); r.location = (1.5, -1.6, 0); u = ease((lt - .12) / .38); q = .5 * math.exp(-max(0, lt - .5) * 7) * math.sin(max(0, lt - .5) * 26); k = kid('milo'); k.place(1.5, .05, 0, 0); k.pose('Sitting_Idle_Loop', t); seat(k, 1.45); k.face(mood='sad' if lt < .2 else 'calm', mouth='small', blink=0. if lt < .16 else 1., look=(0, -.4)); k.add_rot('spine', x=.30 * u); k.add_rot('chest', x=.52 * u); k.add_rot('head', x=.38 * u + .05 * q, z=.12 * u); [aim(k, 'ua' + s, (sx * .6, -.55, -.75)) or aim(k, 'fa' + s, (sx * .15, -1, -.12)) for s, sx in (('L', 1), ('R', -1))]; a = lt - .5; burst('soupd', '#f08a2a', 30, plain=True, size=(.04, .13)).set((1.5, -1.7, 2.6), a, 2.6, 9, floor=2.06); light(0, (-3.6, -5.5, 6.5), (1.4, -1, 2.6), 900, '#ffdcae', 2.5); light(1, (5.5, 1.5, 6), (1.5, 0, 2.6), 700, '#ffb870', 2.5); light(2, (1, -7, 3), (1.5, -1, 2.4), 160, '#cfd8ff', 3); cam_at(cam, V3(1.0 + .3 * lt, -10.4 + .6 * lt, 4.3) + hit(t, t - a, .06), (1.5, -.9, 2.75), 30, .02, fstop=4, focus=9)
def wet_boots(lt, D, t):     # clue: his boots by the door are wet
    room(); lampwave(1e6); look('room', .9); b = need('boots', _boots); b.location = (3.6, 1.3, 0); prints(3.2, -4.6, -.06, 9); f = (lt * 1.6) % 1; dr = need('drop', lambda: cyl('drp', .045, .13, mat('puddle', '#2a3a58', .02), 10, .02)); dr.location = (4.05, .85, .42 - .40 * f * f); light(0, (0.4, -3.5, 5), (3.6, 1, .4), 640, '#ffdcae', 1.6); light(1, (7, 1.8, 3.5), (3.6, 1, .5), 420, '#ffb870', 1.5); light(2, (3.6, 2.6, 2.2), (3.4, -1, 0), 160, '#a8c4ff', 1.5); u = ease(lt / D); cam_at(cam, V3(2.2 + .5 * u, -5.6 + 1.5 * u, 1.75 - .3 * u), (3.62, 1.1, .62), 33, -.02, fstop=2.8)
def one_dot(lt, D, t):       # night three: a black city, one gold dot
    night_city('gloom', .8); last(1., 60.); u = ease(lt / D); light(0, (0, -200, 120), (0, -140, 0), 160000, '#6a5cff', 40); light(1, TP + V3(0, -3, 16), TW, 60000, '#ffa030', 2); light(2, TP + V3(0, -9, 5), TW + V3(0, 0, 8), 9000, '#ffb040', 1); cam_at(cam, V3(0, -290 + 62 * u, 200 - 78 * u), (0, -122 - 20 * u, 4), 25, .06 * (1 - u))
ST = V3(0, 15, 0)            # the same tower at the end of the main street, for ground-level shots
def _street_tower(k=1.05, e=16., gy=78, s=96, dz=-30, tilt=.25, gx=0): city(); DARK(); look('gloom', k); last(1., e, ST); g = gkid(gx, gy, dz, 0, s, 'Idle_Loop', 1.7, 1., rim=.7); g.add_rot('chest', x=.12); g.add_rot('head', x=tilt); giantlight(1.2, gy, 90); return g
def last_left(lt, D, t):     # one lamp left: five of them under it
    _street_tower(); u = lt / D
    for n, x, y, rz in (('milo', -.2, -7.4, math.pi), ('nora', -2.5, -6.0, math.pi - .3), ('otto', 2.6, -6.2, math.pi + .3), ('dax', -4.2, -3.6, math.pi - .8), ('wick', 4.4, -3.8, math.pi + .9)): k = stand(kid(n), ST.x + x, ST.y + y, rz, t=t + x); k.add_rot('head', x=-.30)
    kid('milo').no_shadow(); P = ST + UP * PZ; light(0, P + V3(0, -5, 7), ST + V3(0, -6, 1), 5200, '#ffb050', 2.5); light(1, ST + V3(-6, -18, 7), ST + V3(0, -5, 2), 900, '#8a9cff', 4); light(2, P + V3(0, -9, 1), ST + UP * 9, 2200, '#ffb050', 1.5); cam_at(cam, ST + V3(.8 - .8 * u, -24.5 + 1.5 * u, 2.0), ST + V3(0, 0, 11.6), 18.5, .02)
def wick_warns(lt, D, t):    # if it goes out, boy...
    _street_tower(1.05, 11., 78, 96, -34, .30, 14); w = stand(kid('wick'), .6, 5.5, .12, t=t, mood='shock', mouth=talk(t, 'W'), look=(-.1, .1)); w.add_rot('head', x=.04); h = H(w); light(0, h + V3(-1.8, -4.4, 2.6), h, 420, '#ffc878', 1.8); light(1, h + V3(3.2, 3, 2), h, 520, '#7a6cff', 2); light(2, h + V3(-3.2, 3, 2.2), h, 420, '#ffa040', 2); cam_at(cam, h + V3(-.55, -5.6 + .5 * lt, -.9) + shake(t, .03, 5), h + V3(-.25, 0, .25), 31, .03, fstop=6, focus=5.2)
def nothing_holds(lt, D, t): # ...nothing can hold it: its face over the little light
    night_city('gloom', 1.0); q = 1 - .25 * max(0, nz(t, 3, 9)); last(q, 13.); u = ease(lt / D); g = gkid(5, -88 - 4 * u, PZ - 1.55 * 60 + 27 - 4 * u, 0, 60, 'Idle_Loop', t, 1., (0, -.7), rim=.9); g.add_rot('head', x=.22 + .12 * u, z=.05 * math.sin(lt * 2)); k = at_lamp(t, math.pi - .4); k.add_rot('head', x=-.3); light(0, TP + V3(0, -2, 5), H(k), 420 * q, '#ffb050', 1.); light(1, TP + V3(-30, 10, 30), (3, -88, 26), 90000, '#6a5cff', 12); light(2, TP + V3(4, 14, 4), (3, -88, 24), 14000 * q, '#ff9a3c', 5); cam_at(cam, TP + V3(-1.0, -17.5 + 1.2 * u, -1.6) + shake(t, .07, 6), TP + V3(.6, 0, 5.8), 19, -.03, fstop=12, focus=18)
def eyes_fall(lt, D, t):     # I closed my eyes
    night_city('gloom', 1.0); last(1.); a = min(1, max(0, .10 + .55 * math.sin(max(0, lt - .15) * 5) ** 2 * (lt < .85) + ease((lt - .72) / .35))); k = at_lamp(t, .10, mood='sad', mouth='closed', look=(0, -.3)); k.face(blink=round(a, 1)); k.add_rot('head', x=.10 + .16 * ease((lt - .6) / .5), z=.10 * ease((lt - .6) / .5)); h = H(k); lampkey(0, h, 1., 170); light(1, h + V3(-3, 3, 2), h, 420, '#7a6cff', 2); light(2, h + V3(-1.5, -5, 1), h, 130, '#ffd8a8', 3); cam_at(cam, h + V3(.15, -4.2 + .4 * lt, .0), h + V3(.05, 0, -.12), 44, .02 + .03 * lt, fstop=2.2)
def lids_close(lt, D, t):    # just for a second: the lamp through closing eyelids, then nothing
    if lt > 1.12: look('dark', 0., 0.); return
    night_city('gloom', 1.0); last(1., 14.); u = ease(lt / 1.05); q = .22 + .55 * max(0, math.sin(lt * 6.5)) * (lt < .5) * .4 + .78 * u; light(0, TP + V3(0, -4, 5), TP, 300, '#ffb050', 1); cam_at(cam, MX + V3(-.6, -5.2, 3.0) + shake(t, .10, 2), TP + V3(0, 0, 2.2 - .5 * u), 26, .10 * u, fstop=1.4 if lt < .3 else 1.0, focus=lerp(5.8, 2.2, u)); lids(min(1, q))
def show_again(lt, D, t):    # Show me your face! (second 0 again, closer)
    night_city('gloom', 1.15); last(1.); a = ease((lt + .06) / .28); k = _dark_figure(t); d = drag(); d.root.scale = (.8,) * 3; d.root.location = TP + V3(-8.0, 3.5, -5.0); d.root.rotation_euler = (0, 0, 1.15); d.pose(P_IDLE, .35, .1 * math.sin(t * 3), .4 + .5 * venv(t), .35 * math.sin(t * 6)); h = H(k); light(0, h + V3(-7, -7, 3), h, 2300 * a, '#b47aff', 2.5); lampkey(1, h, 1., 340); light(2, TP + V3(-4, -6, 6), TP + V3(-8, 3, 1), 2200, '#a45cff', 4); light(3, h + V3(3, 4, 2), h, 520, '#8a6cff', 2); u = lt / D; cam_at(cam, TP + V3(3.6 - .8 * u, -13.6 + 1.5 * u, .6) + shake(t, .10, 9), TP + V3(-1.9, 0, 1.75), 26, -.05, fstop=6)
def turns(lt, D, t):         # it turns. The face is asleep
    night_city('gloom', 1.1); last(1.); u = ease(lt / .72); k = _dark_figure(t, u); k.face(mood='calm', blink=1., mouth='closed'); k.add_rot('head', x=.10, z=.08 * u); h = H(k); light(0, h + V3(-3.5, -5, 1.6), h, 620, '#c49aff', 2); lampkey(1, h, 1., 330); light(2, h + V3(-3, 3, 2), h, 420, '#8a6cff', 2); cam_at(cam, h + V3(-.2, -6.8 + 2.4 * ease(lt / D), -.1) + shake(t, .05, 8), h + V3(.05, 0, -.15), 34, .03 - .03 * u, fstop=2.6)
def woke(lt, D, t):          # and I woke up
    night_city('gloom', 1.1); last(1.); T0 = .16; a = ease((lt - T0) / .07); b = back((lt - T0 - .08) / .4) if lt > T0 + .08 else 0.; k = at_lamp(t, .05, mood='shock', mouth='closed' if lt < T0 else 'o', look=(0, 0) if lt < .55 else (round(.8 * ease((lt - .55) / .12), 1), -.2)); k.face(blink=round(1 - a, 1)); k.add_rot('head', x=.10 - .22 * a * math.exp(-max(0, lt - T0) * 5), z=.06 * (1 - a)); reach(k, .8, (.95, -.3, .02)); hooded(k, min(1.05, b), False); h = H(k); light(0, h + V3(-3, -5, 1.6), h, 300 + 150 * a, '#ffe6d8', 2.5); lampkey(1, h, 1., 300); light(2, h + V3(-3, 3, 2), h, 520, '#a45cff', 2); cam_at(cam, h + V3(-.1, -4.1 - .5 * a + .3 * lt, .0) + hit(t, t - lt + T0, .14), h + V3(.05, 0, -.10), 41, fstop=2.2)
def hand_on(lt, D, t):       # my hand was on the lamp
    night_city('gloom', 1.05); last(1., 8.); u = ease((lt - .35) / .9); k = at_lamp(t, .30, mood='shock', mouth='o', look=(.8, -.2)); reach(k, 1., (1, -.10, -.02), .02 * nz(t, 4, 14)); k.add_rot('head', y=.30); hooded(k, 1., False); bpy.context.view_layer.update(); hw = k.cur.arm.matrix_world @ k.cur.bone('hL').tail; h = H(k); lampkey(0, h, 1., 120); light(1, h + V3(-3, 3, 2), h, 520, '#7a6cff', 2); light(2, hw + V3(-1.2, -2.4, 1.0), hw, 60, '#ffd8a8', 1); light(3, h + V3(-1.5, -6, 1.5), h, 170, '#ffe6d0', 3); cam_at(cam, (hw + V3(-.5, -3.0, .35)).lerp(TP + V3(-1.4, -9.6, 2.3), u), hw.lerp(TP + V3(-1.0, 0, 2.2), u), lerp(38, 27, u), .04 - .04 * u, fstop=3)
def same_pose(lt, D, t):     # and behind him, as tall as the sky, the same pose
    night_city('gloom', 1.05); last(1., 16.); k = at_lamp(t, math.pi * .10); reach(k, 1., (1, -.1, .0)); hooded(k, 1., False); g = gkid(-26, -20, -22, .10, 66, 'Idle_Loop', t, 1., (.3, -.8), rim=.8); reach(g, 1., (1, -.1, .0)); g.add_rot('head', x=.28, y=.15); giantlight(.5, -20, 70); light(0, TP + V3(-3, -8, 5), H(k), 700, '#ffc070', 2); light(1, TP + V3(8, 10, 6), (-26, -20, 60), 30000, '#ff9a3c', 6); u = ease(lt / D); cam_at(cam, TP + V3(1.0, -26 - 5 * u, -2.5) + shake(t, .08, 6), TP + V3(-3.4, 0, 16), 16.5, .03)
def was_me(lt, D, t):        # it was me
    night_city('gloom', 1.0); last(1., 8.); k = at_lamp(t, .05, mood='terror' if lt > .35 else 'shock', mouth='small', look=(0, round(-.7 * (1 - ease((lt - .3) / .15)), 1))); [aim(k, 'ua' + s, (sx * .45, -.55, -.75)) or aim(k, 'fa' + s, (-sx * .15, -.75, .75)) for s, sx in (('L', 1), ('R', -1))]; k.add_rot('head', x=.20 * (1 - ease((lt - .3) / .2))); hooded(k, 1., False); h = H(k); lampkey(1, h, 1., 300); light(0, h + V3(-2, -5, 1), h, 260, '#ffe6d8', 2.5); light(2, h + V3(-3, 3, 2), h, 520, '#7a6cff', 2); cam_at(cam, h + V3(.1, -6.0 + 1.6 * ease(lt / D), -.05), h + V3(.05, 0, -.45), 38, .02, fstop=2.2)
def sleepwalk(lt, D, t):     # every night: asleep down the middle of the street, the lamps dying behind him
    city(); y = 1.6 - 1.5 * lt; lampwave(-50, 146 - y + 4 + int(lt / .22) * 8 - 10, (0, 150), 0, 0); look('night', 1.1); k = kid('milo'); k.place(0, y, 0, 0); k.pose('Walk_Loop', .3 + lt * .9); k.face(mood='calm', mouth='small', blink=1., look=(0, 0)); [aim(k, 'ua' + s, (sx * .34, -1, -.12 + .05 * math.sin(lt * 5 + sx))) or aim(k, 'fa' + s, (sx * .10, -1, .02)) for s, sx in (('L', 1), ('R', -1))]; k.add_rot('head', x=.12, z=.14 * math.sin(lt * 3)); k.no_shadow(); hooded(k, 1., False); g = gground(.0, y + .2, -.25, 3.0, 'Walk_Loop', .3 + lt * .9, 1.6); h = H(k); light(0, h + V3(-1.5, -5.5, 2.4), h, 420, '#ffc880', 2); light(1, h + V3(3, 3.5, 2), h, 620, '#7a6cff', 2); light(2, h + V3(-3, 3.5, 2), h, 520, '#5a8cff', 2); cam_at(cam, V3(.6 - .3 * lt, y - 8.6, 2.3) + shake(t, .06, 3), (0, y, 2.75), 27, .07 * math.sin(lt * 2), fstop=4)
def _mirror(lt, t, night):
    bigcity(); lampwave(-50 if night else 1e6); look('gloom' if night else 'gold', 1.1); wallw(); g = gkid(-4, 250, -6, 0, 118, 'Idle_Loop', t, 1., rim=.6 if night else .35); light(3, (-200, 60, 100), (0, 250, 120), 1700000, '#6a5cff' if night else '#ffb060', 40); light(4, (200, 160, 120), (0, 250, 130), 900000, '#ff9a3c' if night else '#a05cff', 40); k = stand(kid('milo'), .9, WY, 0, t=t, z=WZ); k.no_shadow(); return k, g
def copied_me(lt, D, t):     # it used to copy me
    k, g = _mirror(lt, t, False); k.face(mood='calm', mouth='grin', blink=0.); a = ease(lt / .22); waving(k, lt, a, 9, .8); waving(g, lt - .10, ease((lt - .10) / .22), 9, .8); h = H(k); trio(h, 420, 620, 620, '#ffe6c0', '#ff9a50', '#ffb060'); cam_at(cam, V3(.6, WY - 14.5 + .6 * lt, WZ + 1.0), V3(.25, WY, WZ + 4.9), 22, .02, fstop=12, focus=14)
def copied_it(lt, D, t):     # now I copied it: the giant first, then the sleeping boy
    k, g = _mirror(lt, t, True); k.face(mood='calm', mouth='closed', blink=1.); a, b = ease((lt - .05) / .4), ease((lt - .30) / .4); hooded(k, 1., False)
    for q, w in ((g, a), (k, b)): aim(q, 'uaL', (.75, -.45, .55), w); aim(q, 'faL', (.45, -.6, .75), w); q.add_rot('head', x=.10 * w, z=-.18 * w, y=.2 * w)
    h = H(k); trio(h, 300, 620, 620, '#c8ccff', '#ff9a40', '#7a6cff'); cam_at(cam, V3(.6, WY - 14.5 + .6 * lt, WZ + 1.0), V3(.25, WY, WZ + 4.9), 22, -.02, fstop=12, focus=14)
def what_want(lt, D, t):     # What do you want?!
    night_city('gloom', 1.1); last(1.); e = venv(t); k = at_lamp(t, -.15, mood='angry', mouth=talk(t, 'M', 'o'), look=(0, .6)); [aim(k, 'ua' + s, (sx * .8, .1, -.45 + .4 * e)) or aim(k, 'fa' + s, (sx * .6, -.7, -.05 + .4 * e)) for s, sx in (('L', 1), ('R', -1))]; k.add_rot('head', x=-.24 - .25 * e); k.add_rot('chest', x=-.10); hooded(k, 1., False); h = H(k); light(0, h + V3(-2.4, -5, 3.0), h, 420, '#ffe2bc', 3); lampkey(1, h, 1., 340); light(2, h + V3(-3, 3, 2), h, 720, '#7a6cff', 1.8); cam_at(cam, h + V3(.3, -6.8 + 1.3 * lt, -1.4) + shake(t, .04 + .35 * e, 11), h + V3(.15, 0, .05), 30, .05, fstop=3)
def _face(lt, t, tilt=0., op=1., lk=(0, -.4), sf=0., s=60, y=-70, dz=0., rim=.8, z0=14):
    g = gkid(0, y, PZ - 1.55 * s + z0 + dz, 0, s, 'Idle_Loop', t, op, lk, rim=rim); g.add_rot('head', x=.18, z=tilt); soft(g, sf); return g
def looks_down(lt, D, t):    # the huge head bends to him
    night_city('gloom', 1.0); last(1., 14.); u = ease(lt / (D * .9)); _face(lt, t, .10 * u, 1., (0, -.9), 0, 62, -84, 20 - 15 * u); k = at_lamp(t, math.pi); k.add_rot('head', x=-.4); light(0, TP + V3(0, -3, 5), H(k), 420, '#ffb050', 1.); light(1, TP + V3(-34, 6, 34), (0, -84, 30), 100000, '#6a5cff', 12); light(2, TP + V3(4, 18, 5), (0, -84, 28), 16000, '#ff9a3c', 5); cam_at(cam, TP + V3(-.7, -15.5, .2) + shake(t, .16, 7), TP + V3(-.6, 0, 6.6), 19.5, .02, fstop=12, focus=16)
def turn_it_off(lt, D, t):   # "Turn it off." The eyes; every window rattles
    e = venv(t); night_city('gloom', .95); u = lt / D; g = _face(lt, t, .04 * math.sin(lt), 1. - .15 * math.sin(lt * 2.2) ** 2, (0, -.3), .15 * u, 62, -84, 5, rim=1.0); h = H(g); light(1, h + V3(-50, -40, 30), h, 120000, '#6a5cff', 14); light(2, h + V3(40, -46, -26), h, 60000, '#ff9a3c', 10); cam_at(cam, h + V3(-3 + 3 * u, -74 + 12 * u, -7) + shake(t, .18 + 1.6 * e, 17), h + V3(0, 0, -.5), 33, .02)
def dont(lt, D, t):          # Don't! (he runs towards the tower: it is behind the camera)
    _street_tower(1.1, 11., 86, 96, -34, .30, -16); REG['last'][1].hide_render = True; w = kid('wick'); r = 1.2; y = 5.5 - lt * r * 3.4; w.place(.2, y, 0, .05); w.pose('Sprint_Loop', lt * r); w.face(mood='terror', mouth=talk(t, 'W', 'open'), look=(0, .3), blink=0.); aim(w, 'uaL', (.35, -.75, .9)); aim(w, 'faL', (.10, -.7, 1)); w.add_rot('head', x=-.25); h = H(w); light(0, h + V3(-2.2, -5, 3.4), h, 520, '#ffc880', 2.5); light(1, h + V3(3.4, 3, 2), h, 820, '#7a6cff', 2); light(2, h + V3(-3.4, 3, 3), h, 620, '#ffa040', 2); cam_at(cam, V3(-.3, y - 7.0, 1.4) + shake(t, .12, 10), V3(.15, y, 2.9), 27, -.05, fstop=5)
def nobody_asked(lt, D, t):  # nobody had ever asked it
    night_city('gloom', 1.0); last(1., 8.); a = ease((lt - .45) / .3); k = at_lamp(t, .22, mood='sad', mouth='closed', look=(round(.8 * (1 - a), 1), round(-.2 + .8 * a, 1))); reach(k, .85, (1, -.12, -.04)); k.add_rot('head', y=.26 * (1 - a), x=-.16 * a); hooded(k, 1., False); h = H(k); lampkey(0, h, 1., 330); light(1, h + V3(-3, 3, 2), h, 460, '#7a6cff', 2); light(2, h + V3(-2, -5, 1.6), h, 190, '#ffe0c0', 3); cu(k, 5.6 - .5 * lt, .45, -.05, 38, .30, 2.2)
def lonely(lt, D, t):        # the giant tilts its head like a dog that hears its name
    night_city('gloom', 1.0); a = ease((lt - .15) / .55); g = _face(lt, t, .30 * a, 1. - .12 * a, (0, -.5), .75 * a, 62, -84, 5, rim=1.0); h = H(g); light(1, h + V3(-50, -40, 30), h, 120000, '#6a5cff', 14); light(2, h + V3(40, -46, -26), h, 60000, '#ff9a3c', 10); cam_at(cam, h + V3(2, -84 + 5 * lt, -9), h + V3(0, 0, 0), 30)
def so_i_did(lt, D, t):      # so I did
    night_city('gloom', 1.0); last(1., 8.); k = at_lamp(t, .10, mood='calm', mouth='closed' if lt < .3 else 'grin', look=(0, .3)); reach(k, .9, (1, -.12, -.04)); k.add_rot('head', x=-.10, z=-.06); hooded(k, 1., False); h = H(k); lampkey(0, h, 1., 300); light(1, h + V3(-3, 3, 2), h, 460, '#7a6cff', 2); light(2, h + V3(-2, -5, 1.6), h, 230, '#ffe0c0', 3); cu(k, 4.7 - .4 * lt, .20, -.05, 42, .25, 2.)
def turned_off(lt, D, t):    # and I turned it off
    T0 = .78; f = 1 - ease((lt - T0) / .32); f *= 1 - .3 * max(0, nz(t, 2, 16)) * (lt > .5); night_city('gloom', .25 + .75 * f); last(max(0, f), 9.); k = at_lamp(t, .55, mood='calm', mouth='closed', look=(.8, -.1)); reach(k, 1., (1, -.10, -.02)); k.add_rot('head', y=.25, x=.05); hooded(k, 1., False); h = H(k); lampkey(0, h, f, 130); light(1, h + V3(-3, 3, 2), h, 60 + 360 * f, '#7a6cff', 2); light(2, h + V3(-1, -5, 1), h, 110 * f, '#ffe0c0', 3); cam_at(cam, TP + V3(-1.1 + .1 * lt, -7.9 + .5 * lt, 2.5), TP + V3(-1.0, 0, 2.5), 29, .0, fstop=3)
def first_star(lt, D, t):    # black. One second of nothing. Then one star
    look('dark', 0., 0.)
    if lt < .82: return
    look('star', .28 * ease((lt - .82) / .5), 0.); a = ease((lt - .82) / .12); stars(.012 * max(0, lt - 1.1) / .3, 7., True, a * (1 + .5 * math.exp(-(lt - .82) * 6))); cam_at(cam, TP + V3(0, -6, 3), TP + V3(-3, 100, 58), 24)
def all_stars(lt, D, t):     # it didn't eat the city: thousands, more than anyone alive has seen
    bigcity(); lampwave(-50); u = ease((lt + .10) / .95); look('star', .3 + .75 * u); stars(.02 + 1.1 * u ** 1.5, 7. + 5 * math.exp(-max(0, lt - .2) * 4)); last(0.); k = at_lamp(t, math.pi); k.add_rot('head', x=-.5); light(0, (0, -240, 160), (0, 0, 0), 900000 * u, '#7a9cff', 60); light(1, H(k) + V3(3, 4, 3), H(k), 260 * u, '#a8c4ff', 2); v = lt / D; cam_at(cam, TP + V3(-1.2, -13.5 - 1.5 * v, 1.2 - .8 * v), TP + V3(-1.2, 10, 12.5 + 1.5 * v), 17.5, .02)
def gaze(lt, D, t):          # they look up
    city(); DARK(); look('star', 1.1); stars(1.1); L = (('nora', -1.5, 0, .1), ('dax', .35, .9, 0), ('otto', 2.0, .2, -.15))
    for n, x, y, rz in L: k = stand(kid(n), x, y, rz, t=t + x, mood='shock', mouth='o' if n != 'otto' else 'grin', look=(0, .8)); k.add_rot('head', x=-.34)
    c = V3(.2, 0, 3); light(0, (-2, -6, 8), c, 620, '#b8ccff', 4); light(1, (5, 5, 7), c, 700, '#6a8cff', 3); light(2, (-5, 5, 7), c, 700, '#a08cff', 3); cam_at(cam, V3(.2, -10.5 + .8 * lt, 1.4), V3(.25, 0, 3.9), 23, -.02, fstop=5)
def _hill(t, s=190., y=520., z=40., op=1., hug=1., head=.05, sf=0., w=1.):
    bigcity(); lampwave(-50); look('star', 1.05); stars(1.1); g = gkid(0, y, 0, 0, s, 'Idle_Loop', t, op, (0, -.4), rim=1.1); knees_up(g, t, lerp(.90 * s - 34, z, w * w), hug, head, w); soft(g, sf); light(3, (-300, y - 330, 200), (0, y, 110), 4200000, '#6a8cff', 60); light(4, (320, y - 200, 160), (0, y, 110), 2600000, '#8a6cff', 60); return g
def sat_down(lt, D, t):      # it sat down
    T0 = .52; g = _hill(t, 180, 500, 42, 1., ease((lt - T0) / .4), .05 + .12 * math.exp(-max(0, lt - T0) * 5) * (lt > T0), 0, ease(lt / T0)); last(0.); burst('dust', '#5a6090', 60, plain=True, size=(3, 13)).set((0, 450, 40), lt - T0, 90, 60, floor=20); light(0, (0, -240, 160), (0, 0, 0), 900000, '#7a9cff', 60); cam_at(cam, V3(0, -150, 34) + hit(t, t - lt + T0, 2.2, 4), (0, 300, 96), 23.5)
def kept_away(lt, D, t):     # your lamps kept me away
    u = lt / D; g = _hill(t, 180, 500, 42, .8, 1., .16 + .03 * math.sin(lt * 2), .5); cam_at(cam, V3(-40 + 26 * u, 60, 66), (0, 500, 128), 33, .02)
def facing(lt, D, t):        # one boy on a lamp post, one giant on the hills
    u = lt / D; g = _hill(t, 190, 500, 42, .85, 1., .10, .6); last(0.); k = at_lamp(t, math.pi + .05); k.root.location.x += .2; k.add_rot('head', x=-.12); h = H(k); light(0, h + V3(-3, -4, 3), h, 420, '#8aa8ff', 3); light(1, h + V3(3.4, 4, 2), h, 520, '#c8d8ff', 2); cam_at(cam, TP + V3(-3.6 + .5 * u, -9.6 + .6 * u, 3.1), TP + V3(-.2, 20, 7.2), 24, .02, fstop=16)
def come_home(lt, D, t):     # I only wanted to come home
    u = ease(lt / D); g = _hill(t, 180, 500, 42, 1. - .30 * u, 1., .14 + .06 * u, .5 + .5 * u); h = H(g); g.add_rot('head', z=.10 * u); cam_at(cam, h + V3(6 - 6 * u, -250 + 34 * u, 8), h + V3(0, 0, -8), 34, .02)
def hand_out(lt, D, t):      # he holds out his hand
    bigcity(); lampwave(-50); look('star', 1.1); stars(1.1); last(0.); k = at_lamp(t, -.1, mood='calm', mouth='grin', look=(0, .3)); a = ease(lt / .28); aim(k, 'uaR', (-.35, -1, -.15), a); aim(k, 'faR', (-.15, -1, .30), a); hooded(k, 1., False); h = H(k); trio(h, 260, 420, 420, '#d8e2ff', '#8aa8ff', '#a08cff'); cam_at(cam, h + V3(-.5, -6.4 + .6 * lt, .2), h + V3(-.05, 0, -.45), 34, .02, fstop=3)
def _sparkle(key, c, spread, t, s): motes(key, 'amber').set(c, spread, t, s, .5)
def smaller(lt, D, t):       # it got smaller
    u = ease((lt - .08) / .95); g = _hill(t, lerp(185, 84, u), lerp(500, 300, u), lerp(42, 24, u), .9, 1., .10, .9); last(0.); _sparkle('sm', (0, lerp(500, 300, u) + 60, 60), (90, 20, 100), t, 1.3); light(0, (0, -240, 160), (0, 0, 0), 900000, '#7a9cff', 60); cam_at(cam, V3(0, -150, 34), (0, 300, 92 - 26 * u), 23.5 + 4 * u)
def and_smaller(lt, D, t):   # and smaller: between the houses, no taller than a chimney
    bigcity(); lampwave(-50); look('star', 1.1); stars(1.1); last(0.); u = ease(lt / (D * .95)); s = lerp(30, 6.5, u); g = gkid(lerp(12, 4.5, u), TW.y + lerp(26, 6, u), lerp(0, 9.2, u), -.12, s, 'Walk_Loop', .2 + lt * .8, .95, (0, -.2), rim=1.1); soft(g, 1.); k = at_lamp(t, math.pi - .5); k.add_rot('head', x=-.05); h = H(g); _sparkle('sm', h + V3(0, s * .8, -s * .5), (s * .8, s * .2, s), t, .2); light(0, TP + V3(-6, -10, 8), TP, 900, '#a8c4ff', 4); light(1, h + V3(-14, 4, 10), h, 9000, '#6a8cff', 5); light(2, h + V3(12, -6, 6), h, 7000, '#a08cff', 5); cam_at(cam, TP + V3(-3.0, -22, 1.5), TP + V3(1.5, 4, lerp(12, 4.2, u)), 20, .02, fstop=16)
def my_size(lt, D, t):       # until it was just my size: they sit side by side on the edge
    bigcity(); lampwave(-50); look('star', 1.15); stars(1.1); last(0.); u = ease(lt / .5); k = kid('milo'); k.place(TP.x - 1.05, TP.y - 2.55, PZ, .22); dangle(k, t, PZ + .42); k.face(mood='calm', mouth='grin' if lt > .5 else 'closed', look=(.8, 0), blink=0.); k.add_rot('head', y=.38); k.no_shadow(); g = gkid(TP.x + 1.05, TP.y - 2.55, PZ, -.22, lerp(3.0, 2.0, u), 'Idle_Loop', t, 1. - .15 * u, (-.5, 0), rim=1.2); dangle(g, t, PZ + .42, 1.4); g.add_rot('head', y=-.34); soft(g, 1.); h = H(k); _sparkle('sm', H(g) + V3(0, 1.6, -.6), (1.3, .5, 2.0), t, .05); trio(TP + V3(0, -2.5, 2.2), 420, 620, 620, '#cfdcff', '#8aa8ff', '#a08cff'); light(3, H(g) + V3(2.4, -2.4, 1.6), H(g), 260, '#ffb870', 1.5); cam_at(cam, TP + V3(.3 - .2 * lt, -12.4 + .6 * lt, .8), TP + V3(0, -2.4, 1.75), 27, .01, fstop=6)
def side_by_side(lt, D, t):  # two boys under all the stars there are
    bigcity(); lampwave(-50); look('star', 1.15); stars(1.1); last(0., lamp=False); k = kid('milo'); k.place(TP.x - 1.05, TP.y + 2.5, PZ, math.pi - .05); dangle(k, t, PZ + .42); k.add_rot('head', x=-.22, z=.10); k.no_shadow(); g = gkid(TP.x + 1.0, TP.y + 2.5, PZ, math.pi + .05, 2.0, 'Idle_Loop', t, 1., rim=1.4); dangle(g, t, PZ + .42, 1.4); g.add_rot('head', x=-.22, z=-.10); light(0, (0, 60, 160), (0, 0, 0), 900000, '#7a9cff', 60); light(1, TP + V3(-5, 6, 5), TP + V3(0, 2.5, 2), 520, '#a8c4ff', 2.5); light(2, TP + V3(5, 6, 5), TP + V3(0, 2.5, 2), 520, '#a08cff', 2.5); light(3, TP + V3(0, -8, 6), TP + V3(0, 2.5, 2), 260, '#cfdcff', 3); u = ease(lt / D); cam_at(cam, TP + V3(0, -8.4 - 2.8 * u, 2.5 + .6 * u), TP + V3(0, 12, 8.6 + 1.6 * u), 19.5, fstop=16)
def morning(lt, D, t):       # in the morning I had a shadow
    city(); lampwave(-50); look('dawn', 1.1); r = .2 + lt * .85; y = 2.4 - 2.0 * .85 * lt; k = kid('milo'); k.place(-.3, y, 0, .1); k.pose('Walk_Loop', r); k.face(mood='calm', mouth='grin' if lt > .5 else 'closed', look=(round(.5 * ease((lt - .5) / .3), 1), round(-.5 * ease((lt - .5) / .3), 1)), blink=0.); k.add_rot('head', x=.10 * ease((lt - .5) / .3), y=.22 * ease((lt - .5) / .3)); k.no_shadow(); gground(-.3, y, -.80, 2.0, 'Walk_Loop', r); h = H(k); light(0, h + V3(-3.4, -5, 1.6), h, 820, '#fff0d8', 3); light(1, h + V3(3, 4, 3), h, 520, '#ff9fb4', 2); cam_at(cam, V3(1.1 + .2 * lt, y - 9.4, 4.4), (.55, y + .6, 1.95), 27, .02, fstop=6)
def my_shadow(lt, D, t):     # he waves. So does it, at the very same moment
    city(); lampwave(-50); look('dawn', 1.1); k = stand(kid('milo'), -.9, 0, .1, t=t, mood='calm', mouth='grin', look=(.4, -.6)); a = ease(lt / .16); waving(k, lt, a, 11, .7); k.add_rot('head', x=.16, y=.2); k.no_shadow(); g = gground(-.9, 0, -.95, 2.0, 'Idle_Loop', t); waving(g, lt, a, 11, .7); h = H(k); light(0, h + V3(-3.4, -5, 1.6), h, 820, '#fff0d8', 3); light(1, h + V3(3, 4, 3), h, 520, '#ff9fb4', 2); cam_at(cam, V3(1.0, -8.6 + .5 * lt, 6.6), (.30, .75, 1.10), 26, -.03, fstop=7)
def thats_it(lt, D, t):      # That's it?
    city(); lampwave(-50); look('dawn', 1.1); a = ease((lt - .42) / .14); k = stand(kid('dax'), 0, 0, -.05, t=t, mood='shock' if lt < .5 else 'cocky', mouth=talk(t, 'D', 'closed'), look=(-.4 * 1., round(-.8 * (1 - .5 * a), 1))); k.add_rot('head', x=.20 * (1 - a), y=-.15); h = H(k); trio(h, 300, 520, 420, '#fff0d8', '#ff9fb4', '#c08aff'); cu(k, 5.2 - .5 * lt, -.2, .10, 38, .4, 2.2)
def tiny_laugh(lt, D, t):    # It's tiny! (and behind him...)
    city(); lampwave(-50); look('dawn', 1.1); q = math.sin(lt * 22); k = stand(kid('dax'), -.2, 0, -.12, t=t, mood='cocky', mouth='scream' if venv(t) > .05 else 'grin', look=(0, 0)); k.face(blink=.7); k.add_rot('chest', x=-.14 + .07 * q); k.add_rot('head', x=-.22 + .10 * q); aim(k, 'uaR', (-.35, -.5, -.8)); aim(k, 'faR', (.55, -.75, -.1)); aim(k, 'uaL', (.55, -.75, -.35)); aim(k, 'faL', (.3, -1, -.55 + .1 * q)); d = tinydrag(1.75, .7, 0, -.2, .30, t, fold=1., jaw=.25 + .25 * max(0, q), pitch=-.15); h = H(k); trio(h, 340, 560, 460, '#fff0d8', '#ff9fb4', '#c08aff'); cam_at(cam, V3(.1, -9.4 + .5 * lt, 2.0) + shake(t, .05, 9), (.3, 0, 2.55), 28, .04, fstop=4)
def wink(lt, D, t):          # the shadow winks
    city(); lampwave(-50); look('dawn', 1.1); w = 1 - math.exp(-((lt - .30) / .07) ** 2) if lt < .30 else (.0 if lt < .40 else ease((lt - .40) / .08)); k = stand(kid('milo'), -1.5, -1.6, .1, t=t); k.no_shadow(); g = gground(-1.5, -1.6, -.75, 2.0, 'Idle_Loop', t); ground_eyes(g, -.75, w, 1.); h = H(g); light(0, h + V3(-4, -5, 6), h, 420, '#fff0d8', 3); light(1, h + V3(3, 4, 5), h, 300, '#ff9fb4', 2); cam_at(cam, h + V3(-.6, -4.1 + .4 * lt, 4.6), h + V3(-.1, -.25, 0), 33, -.10, fstop=6)
def why_light(lt, D, t):     # so why do you still light the lamps? evening, a ladder
    city(); lampwave(20 + 0 * lt, 1e6, (0, 60), 0, 0); look('dusk', 1.1); g = ease((lt - .55) / .2); need('hlamp', lambda: s1._streetlamp()); bpy.data.materials['hl_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .05 + 13 * g; l = need('ladder', _ladder); l.location = (.35, .2, 0); l.rotation_euler = (0, .16, 0); w = stand(kid('wick'), .10, .2, math.pi / 2 + .1, 'Idle_Torch_Loop', t, 1.95, mood='calm', look=(0, .3)); w.add_rot('head', x=-.10); k = stand(kid('milo'), -2.0, -.9, 1.0, t=t, mood='calm', look=(.4, .7)); k.add_rot('head', x=-.30); k.no_shadow(); gground(-2.0, -.9, -.6, 2.0, 'Idle_Loop', t); light(0, (1.4, -1.6, 5.4), (0, 0, 3.6), 30 + 330 * g, '#ffc070', .9); light(1, (-5, -8, 6), (-1, 0, 3), 620, '#ffd0b0', 4); light(2, (3, 7, 7), (-.5, 0, 3.5), 900, '#ff8a6a', 3); u = lt / D; cam_at(cam, V3(-1.5 + .3 * u, -13.4 + .8 * u, 2.4), (-.35, 0, 3.55), 25, .01, fstop=6)
def asks(lt, D, t):          # his face, asking
    city(); lampwave(1e6); look('dusk', 1.1); k = stand(kid('milo'), 0, 0, .15, t=t, mood='calm', mouth=talk(t, 'M', 'closed'), look=(.2, .6)); k.add_rot('head', x=-.18); k.no_shadow(); h = H(k); trio(h, 300, 520, 460, '#ffe0c0', '#ffa050', '#a06cff'); cu(k, 4.9 - .4 * lt, .2, -.35, 40, .32, 2.)
def _quay(t, w='dusk', k=1.): E = need('sea', _sea); look(w, k); bpy.data.materials['seam'].node_tree.nodes['mv'].inputs['Location'].default_value = (t * .35, t * .9, 0); [setattr(o, 'hide_render', True) for r, _ in E for o in r.children_recursive]; return E
def _far(E, i, op, rise=1., t=0.):
    r, ey = E[i]
    for o in r.children_recursive: o.hide_render = rise <= 0
    r.location.z = -46 * (1 - rise) + .6 * math.sin(t * .9 + i); [setattr(j, 'scale', (1, 1, max(.02, op))) for j in ey]
    for j in ey:
        for o in j.children: o.hide_render = op < .04
def who_told(lt, D, t):      # Who told you yours was the only one?
    _quay(t, 'dusk', 1.0); a = ease((lt - .95) / .35); w = stand(kid('wick'), 0, -5.2, -.05, t=t, mood='calm' if lt < 1.0 else 'shock', mouth=talk(t, 'W'), look=(round(.7 * a, 1), 0)); w.add_rot('head', y=.40 * a, x=.03); h = H(w); trio(h, 300, 420, 120, '#ffe0c0', '#ffa050', '#7a8cff'); light(3, h + V3(4.2, -1.5, .6), h, 260 * ease((lt - 1.5) / .4), '#7fe0ff', 1.5); cu(w, 5.2 - .45 * lt, -.15, -.15, 42, .42, 2.)
def horizon(lt, D, t):       # far out on the sea, two ice-blue eyes open
    E = _quay(t, 'dusk', lerp(1., .72, ease(lt / D))); o = ease((lt - .75) / .5); _far(E, 0, o, .30 + .70 * ease(lt / 1.2), t); w = stand(kid('wick'), 2.35, -6.2, math.pi + .06, t=t); k = stand(kid('milo'), -1.35, -6.0, math.pi - .06, t=t); k.no_shadow(); w.add_rot('head', x=-.05); light(0, (0, -12, 6), (0, -6, 2), 260, '#ffc0a0', 4); light(1, (1, 2, 5), (0, -6, 2.5), 220 + 700 * o, '#7fe0ff', 3); light(2, (20, 300, 80), (20, 420, 0), 300000 * o, '#7fe0ff', 20); u = lt / D; cam_at(cam, V3(.2, -19.5 + 1.0 * u, 3.6), V3(.9, 30, 10.2), 24, .01, fstop=20)
def the_end(lt, D, t):       # and it is not alone
    E = _quay(t, 'dusk', .70 - .30 * ease(lt / D)); _far(E, 0, 1. - .98 * math.exp(-((lt - 1.75) / .06) ** 2), 1., t); [_far(E, i, ease((lt - s) / .28), .25 + .75 * ease(lt / .9), t) for i, s in ((1, .50), (2, .85), (3, 1.15))]; w = stand(kid('wick'), 2.35, -6.2, math.pi + .06, t=t); k = stand(kid('milo'), -1.35, -6.0, math.pi - .06, t=t); k.no_shadow(); light(0, (0, -12, 6), (0, -6, 2), 160, '#ffc0a0', 4); light(1, (1, 2, 5), (0, -6, 2.5), 900, '#7fe0ff', 3); light(2, (20, 300, 80), (20, 420, 0), 300000, '#7fe0ff', 20); u = ease(lt / D); cam_at(cam, V3(.1, -18.5 + 3.4 * u, 3.7 + .5 * u), V3(.6, 30, 10.4), 22 - 2.0 * u, 0, fstop=20)
def cover_shot(lt=0, D=1, t=1.):   # Part 3: his hand on the last lamp, its eyes above the title
    night_city('gloom', 1.25); last(1., 11.); k = at_lamp(t, .18, mood='shock', mouth='o', look=(0, .2)); reach(k, 1., (1, -.10, .0)); hooded(k, 1., False); g = gkid(2, -70, -31, 0, 60, 'Idle_Loop', t, 1., (0, -.6), rim=1.3); g.add_rot('head', x=.10); h = H(k); light(0, h + V3(-2.6, -6, 1.8), h, 640, '#fff0dc', 3); lampkey(1, h, 1., 260); light(2, h + V3(-3, 3, 2), h, 760, '#8a6cff', 2); light(3, TP + V3(-40, 10, 50), (2, -70, 66), 230000, '#6a5cff', 14); light(4, TP + V3(16, 20, 14), (2, -70, 62), 60000, '#ff9a3c', 6); cam_at(cam, TP + V3(-.55, -11, 1.6), TP + V3(-.65, 0, 5.38), 21, fstop=11, focus=11)
def cover2(lt=0, D=1, t=1.):       # Part 2: the same pose twice, one boy and one giant, both on one leg
    bigcity(); lampwave(1e6); look('gloom', 1.25); wallw(); k = stand(kid('milo'), .1, WY, .05, t=t, z=WZ, mood='terror', mouth='o', look=(0, .3)); balance(k, 1.3, 1, 1.); k.no_shadow(); g = gkid(3, 92, 42, .05, 80, 'Idle_Loop', t, 1., (0, -.6), rim=1.3); balance(g, 1.3, 1, 1.); h = H(k); light(0, h + V3(-2.6, -6, 1.8), h, 620, '#fff0dc', 3); light(1, h + V3(3.2, 3, 2.2), h, 860, '#ff9a40', 2); light(2, h + V3(-3.2, 3, 2.2), h, 760, '#8a6cff', 2); light(3, (-170, -60, 150), (3, 92, 150), 1300000, '#6a5cff', 30); light(4, (170, 0, 80), (3, 92, 140), 900000, '#ff9a3c', 26); cam_at(cam, V3(.2, WY - 11, WZ + 1.6), V3(.1, WY, WZ + 5.38), 21, fstop=11, focus=11)

W0 = lambda i: S_(i) - .05
SH = [(0, cold_lamp), (.85, cold_dax), (1.60, cold_turn), (2.05, three_nights), (W0(1), bigger), (W0(2), without_me), (S_(2) + 1.05, without_cu), (W0(3), lamps_street), (W0(4), one_street), (W0(5), wick_kneels), (W0(6), small_prints), (W0(7), hunters), (W0(8), wolf_roofs), (W0(9), bear_bridge), (W0(10), dax_snacks),
      (W0(11), night_one), (W0(13), night_two), (W0(15), soup_sleep), (S_(15) + 1.45, wet_boots), (W0(16), one_dot), (W0(17), last_left), (W0(18), wick_warns), (W0(19), nothing_holds), (W0(20), eyes_fall), (W0(21), lids_close), (W0(22), show_again), (S_(22) + .95, turns), (W0(23), woke), (W0(24), hand_on), (E_(24) + .02, same_pose), (W0(25), was_me),
      (W0(26), sleepwalk), (W0(27), copied_me), (W0(28), copied_it), (W0(29), what_want), (E_(29) + .05, looks_down), (W0(30), turn_it_off), (W0(31), dont), (W0(32), nobody_asked), (S_(32) + 1.32, lonely), (W0(33), so_i_did), (W0(34), turned_off), (E_(34) + .04, first_star), (W0(35), all_stars), (E_(35) + .06, gaze), (W0(36), sat_down),
      (W0(37), kept_away), (S_(37) + 1.25, facing), (W0(38), come_home), (E_(38) + .08, hand_out), (W0(39), smaller), (W0(40), and_smaller), (W0(41), my_size), (S_(41) + 1.20, side_by_side), (W0(42), morning), (S_(42) + 1.28, my_shadow), (W0(43), thats_it), (W0(44), tiny_laugh), (E_(44) + .06, wink), (W0(45), why_light), (S_(45) + 1.10, asks), (W0(46), who_told), (S_(46) + 1.95, horizon), (E_(46) + .20, the_end)]
SH = [(round(s * FPS) / FPS, f) for s, f in SH]; s1.SH = s2.SH = SH
def clear():
    s2.clear()
    if 'hood' in REG: [setattr(o, 'hide_render', False) for o in REG['hood'][0][0].children]
    if 'gkid' in REG:
        for (a, b), sx in REG['gkid'][0].eyes: a.hide_render = b.hide_render = False
def shot_at(t):
    k = max(i for i in range(len(SH)) if SH[i][0] <= t + 1e-6); return k, SH[k][0], SH[k + 1][0] if k + 1 < len(SH) else DUR
def frame(f):
    t = f / FPS; k, t0, t1 = shot_at(t); clear(); SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k
if __name__ == '__main__':
    import shrun; shrun.run(globals())
