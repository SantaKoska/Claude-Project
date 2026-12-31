# THE BOY WHO BROKE THE NIGHT, Part 2 ("Don't move"). Same world, cast and helpers as shadow01.py; everything timed to build/shadow2/timing.json.
#   python3 tools/blender/shadow02.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> [stride] | cover <out>
import sys, os, math, json, random, time, wave; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bpy
import numpy as np
import shadow01 as s1
globals().update({k: v for k, v in vars(s1).items() if not k.startswith('__')})
OUT = os.path.join(ROOT, 'build', 'shadow2'); TM = json.load(open(os.path.join(OUT, 'timing.json'))); LN = TM['lines']; DUR = TM['dur']; FR = int(math.ceil(DUR * FPS))
_w = wave.open(os.path.join(OUT, 'voice_cut.wav')); _a = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float) / 32768; s1.ENV = ENV = np.sqrt(np.convolve(_a ** 2, np.ones(2400) / 2400, 'same'))[::480]
s1.TM, s1.LN, s1.DUR, s1.FR = TM, LN, DUR, FR
S_ = lambda i: LN[i]['s']; E_ = lambda i: LN[i]['e']
SPOKEN = {'M': (15, 20, 25, 26, 35), 'W': range(99), 'D': range(99)}; LOUD = (0, 13, 25, 26, 34, 39)
def talk(t, who, rest='closed'):
    L = next((l for l in LN if l['who'] == who and l['i'] in SPOKEN[who] and l['s'] - .03 <= t <= l['e'] + .03), None)
    if not L: return rest
    e = venv(t)
    if L['i'] in LOUD: return 'scream' if e > .09 else 'wide' if e > .05 else 'o'
    return 'wide' if e > .2 else 'open' if e > .1 else 'small' if e > .035 else 'closed'
s1.talk = talk
# night skies with a lighter horizon, so a black giant reads against them
WORLDS['gloom'] = (('#b0608a', '#3a2c86', '#0d1046', '#8a5aa8', .7), .8, (.7, '#8fa0ff', 45, 200, 2)); WORLDS['deep'] = (('#4a3f9a', '#1d1d62', '#080a2c', '#4a3f8a', .6), .75, (.35, '#8fa0ff', 45, 200, 2)); WORLDS['gold'] = (('#ffb060', '#8a4a9a', '#1a1c5e', '#ffc090', .8), .95, (.9, '#ffc890', 25, 200, 2))
WORLDS['noon'] = (('#fff0c8', '#8fd8ff', '#2f8ff0', '#ffffff', .9), 1.05, (3.4, '#fff2cc', 55, 200, 2)); WORLDS['room'] = (('#ffb070', '#6a4a6a', '#2a2448', '#6a4a6a', .1), .28, (0, '#ffffff', 45, 200, 2))

# ---------------------------------------------------------------- acting: point a bone in a direction (character space: -y forward, +z up, +x the character's left)
def aim(k, key, d, w=1.):
    bpy.context.view_layer.update(); pb = k.cur.bone(key); M = pb.matrix.copy(); h = M.translation.copy(); a = (M.to_3x3() @ Vector((0, 1, 0))).normalized(); b = Vector(d).normalized()
    if w < 1: b = a.lerp(b, w).normalized()
    pb.matrix = T(h) @ a.rotation_difference(b).to_matrix().to_4x4() @ T(-h) @ M
def balance(k, t, a=1., wob=1., tip=0.):
    """one leg up in front, arms out, wobbling; a 0..1 = how far the knee is up; tip = falling forward"""
    w = lambda s, f: wob * nz(t, s, f); k.add_rot('hips', x=.05 * w(1, 3) + tip * .5, z=.10 * w(2, 2.6)); k.add_rot('chest', x=-.06 + .10 * w(3, 3) + tip * .3, z=.16 * w(4, 2.6)); k.add_rot('head', x=.05 + .1 * w(5, 3) - tip * .3, z=-.12 * w(4, 2.6))
    aim(k, 'thR', (-.18 + .08 * w(6, 5), -.95, -.18 + .10 * w(7, 5)), a); aim(k, 'shR', (-.05, .12 + .10 * w(8, 6), -1), a); aim(k, 'ftR', (-.05, -1, -.12 + .1 * w(9, 6)), a); aim(k, 'thL', (.05, -.04, -1), a); aim(k, 'shL', (0, .10, -1), a); aim(k, 'ftL', (.05, -1, -.35), a)
    for s, sx in (('L', 1), ('R', -1)): q = w(10 + sx, 3.2) * .55 + sx * .22 * w(2, 2.6); aim(k, 'ua' + s, (sx, -.10, .10 + q), a); aim(k, 'fa' + s, (sx, -.22, .35 + q * 1.2), a)
def waving(k, t, a=1., f=9., out=0.):
    """out = 1: arm wide of the head, for silhouettes"""
    s = math.sin(t * f); aim(k, 'uaR', (-.62 - .5 * out, -.25, .45 - .15 * out), a); aim(k, 'faR', (-.10 - .42 * out + .42 * s, -.22, 1), a); k.add_rot('head', z=-.08 * a)

# ---------------------------------------------------------------- lamps that go out and come back in a wave: one node group used by every lamp, window and street
MK = {}
def _mask():
    g = bpy.data.node_groups.get('lampmask')
    if g: return g
    g = bpy.data.node_groups.new('lampmask', 'ShaderNodeTree'); g.interface.new_socket('Fac', in_out='OUTPUT', socket_type='NodeSocketFloat'); N = g.nodes.new; L = g.links.new; out = N('NodeGroupOutput')
    def val(k, v): n = N('ShaderNodeValue'); n.outputs[0].default_value = v; MK[k] = n.outputs[0]; return n.outputs[0]
    def m(op, a, b=None, clamp=False):
        n = N('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: L(x, n.inputs[i])
        return n.outputs[0]
    gm = N('ShaderNodeNewGeometry'); sp = N('ShaderNodeSeparateXYZ'); L(gm.outputs['Position'], sp.inputs[0]); dx = m('SUBTRACT', sp.outputs[0], val('cx', 0.)); dy = m('SUBTRACT', sp.outputs[1], val('cy', 0.)); d = m('SQRT', m('ADD', m('MULTIPLY', dx, dx), m('MULTIPLY', dy, dy)))
    no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .11; L(gm.outputs['Position'], no.inputs['Vector']); d = m('ADD', d, m('MULTIPLY', m('SUBTRACT', no.outputs[0], .5), val('rough', 14.)))
    on = m('MULTIPLY', m('SUBTRACT', val('ron', 1e6), d), .5, True); off = m('MULTIPLY', m('SUBTRACT', d, val('roff', 1e6)), .5, True); f = m('MAXIMUM', on, off); q = m('MULTIPLY', m('SUBTRACT', val('ron2', 1e6), d), .09); fr = m('MULTIPLY', m('EXPONENT', m('MULTIPLY', m('MULTIPLY', q, q), -1.)), val('front', 0.)); L(m('ADD', f, m('MULTIPLY', fr, on)), out.inputs[0]); return g
def maskify(name):
    m = bpy.data.materials.get(name)
    if not m or m.get('masked'): return
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; g = nt.nodes.new('ShaderNodeGroup'); g.node_tree = _mask(); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = b.inputs['Emission Strength'].default_value; nt.links.new(g.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], b.inputs['Emission Strength']); m['masked'] = 1
LAMPS = ('lampm', 'win1', 'win2', 'sl0', 'sl1', 'sl2', 'lan0', 'lan1', 'lan2')
def lampwave(ron=1e6, roff=1e6, c=(0, 0), front=0., rough=14.):
    """lamps are lit inside ron and outside roff (so ron=0, roff=r is a wave of darkness; ron=r, roff=1e6 a wave of light)"""
    _mask(); [maskify(n) for n in LAMPS]; MK['cx'].default_value, MK['cy'].default_value = c; MK['ron'].default_value = MK['ron2'].default_value = ron; MK['roff'].default_value = roff; MK['front'].default_value = front; MK['rough'].default_value = rough
DARK = lambda: lampwave(-50, 1e6)

def _cityglow(name, base_attr, warm, k, zf):
    """house/ground material lit from the street by the lamps (cheap glow that follows the wave)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .8; N = nt.nodes.new; L = nt.links.new
    if base_attr: a = N('ShaderNodeVertexColor'); a.layer_name = 'col'; L(a.outputs[0], b.inputs['Base Color']); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1; L(a.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = (*hexrgb(warm), 1); L(mx.outputs['Result'], b.inputs['Emission Color'])
    else: b.inputs['Base Color'].default_value = (*hexrgb('#4a3f66'), 1); b.inputs['Emission Color'].default_value = (*hexrgb(warm), 1)
    g = N('ShaderNodeGroup'); g.node_tree = _mask(); gm = N('ShaderNodeNewGeometry'); sp = N('ShaderNodeSeparateXYZ'); L(gm.outputs['Position'], sp.inputs[0]); e = N('ShaderNodeMath'); e.operation = 'MULTIPLY'; e.inputs[1].default_value = -1 / zf; L(sp.outputs[2], e.inputs[0]); x = N('ShaderNodeMath'); x.operation = 'EXPONENT'; L(e.outputs[0], x.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = k; L(x.outputs[0], q.inputs[0]); r = N('ShaderNodeMath'); r.operation = 'MULTIPLY'; L(q.outputs[0], r.inputs[0]); L(g.outputs[0], r.inputs[1]); L(r.outputs[0], b.inputs['Emission Strength']); return m
def _bigcity():
    """Lantern City from the air: ring roads round the arena, eight avenues, about ten thousand lamps"""
    R = random.Random(31); hs, lm, wn = [], [], []; AV = [i * math.tau / 8 + .39 for i in range(8)]
    ang = lambda a, r: min(abs((a - v + math.pi) % math.tau - math.pi) * r for v in AV)
    for i in range(28):
        r0 = 33 + i * 14.5
        for r in (r0 + 3.2, r0 + 9.2):
            n = int(math.tau * r / 6.4)
            for j in range(n):
                a = (j + R.uniform(-.1, .1)) / n * math.tau
                if ang(a, r) < 5.2 or R.random() < .03: continue
                x, y = r * math.cos(a), r * math.sin(a); w, d = R.uniform(5.0, 6.2), R.uniform(4.6, 5.6); h = R.uniform(4, 9.5) * (1 + .5 * (R.random() < .06)); c = R.choice(HOUSE); rf = R.choice(ROOF); hs += [(x, y, h / 2, d, w, h, a, c), (x, y, h + .6, d * .84, w * .9, 1.2, a, rf), (x, y, h + 1.6, d * .46, w * .8, 1.1, a, rf)]
                for q in (-1, 1):
                    if R.random() < .55: wn.append((x + math.cos(a) * d * .51 * q, y + math.sin(a) * d * .51 * q, R.uniform(1.6, h - .8), .25, 1.0, 1.2, a, '#ffffff'))
        r = r0 - 1.4; n = int(math.tau * r / 5.2); lm += [((r + (1.3 if j % 2 else -1.3)) * math.cos(j / n * math.tau), (r + (1.3 if j % 2 else -1.3)) * math.sin(j / n * math.tau), 3.4, .85, .85, 1.2, j / n * math.tau, '#ffffff') for j in range(n)]
        for v in AV: lm += [((r0 + q) * math.cos(v) - s * 3.4 * math.sin(v), (r0 + q) * math.sin(v) + s * 3.4 * math.cos(v), 3.4, .85, .85, 1.2, v, '#ffffff') for q in (3, 9) for s in (-1, 1)]
    box_cloud('bc_h', hs, _cityglow('cityglow', True, '#ffa040', 2.6, 3.0)); box_cloud('bc_l', lm, nosamp(glow('bc_lamp', '#ffc25a', 11.))); box_cloud('bc_w', wn, nosamp(glow('bc_win', '#ffb44a', 4.))); maskify('bc_lamp'); maskify('bc_win')
    g = rbox('bc_g', 1400, 1400, .2, .01, _cityglow('groundglow', False, '#ff9a3c', .55, 50.)); g.location.z = -.1; hl = mat('bc_hill', '#2c2858', .95)
    for i in range(46): a = i / 46 * math.tau; r = R.uniform(470, 560); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; o.scale = (R.uniform(60, 110), R.uniform(60, 110), R.uniform(28, 75)); o.location = (r * math.cos(a), r * math.sin(a), -4); o.data.materials.append(hl)
    return len(lm)
bigcity = lambda: need('bigcity', _bigcity)

# ---------------------------------------------------------------- the giant, whole: Milo's own body in black, so it copies any pose exactly
def _gmat():
    """black with a thin amber edge; can dissolve from the feet up (zcut) and turn into a flat wall shadow"""
    m = bpy.data.materials.new('giantk'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.004, .003, .010, 1); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0.; N = nt.nodes.new; L = nt.links.new
    lw = N('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .22; p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 3.; L(lw.outputs['Facing'], p.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.name = 'rim'; mu.inputs[1].default_value = .35; L(p.outputs[0], mu.inputs[0]); b.inputs['Emission Color'].default_value = (*hexrgb('#ff9a3c'), 1)
    gm = N('ShaderNodeNewGeometry'); sp = N('ShaderNodeSeparateXYZ'); L(gm.outputs['Position'], sp.inputs[0]); no = N('ShaderNodeTexNoise'); no.name = 'gn'; no.inputs['Scale'].default_value = .12; L(gm.outputs['Position'], no.inputs['Vector']); nn = N('ShaderNodeMath'); nn.operation = 'MULTIPLY'; nn.name = 'namp'; nn.inputs[1].default_value = 30.; L(no.outputs[0], nn.inputs[0]); a = N('ShaderNodeMath'); a.operation = 'ADD'; L(sp.outputs[2], a.inputs[0]); L(nn.outputs[0], a.inputs[1])
    s = N('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.name = 'zcut'; s.inputs[1].default_value = -1e5; L(a.outputs[0], s.inputs[0]); k = N('ShaderNodeMath'); k.operation = 'GREATER_THAN'; k.inputs[1].default_value = 0.; L(s.outputs[0], k.inputs[0])
    ed = N('ShaderNodeMapRange'); ed.inputs[1].default_value = 0.; ed.inputs[2].default_value = 9.; ed.inputs[3].default_value = 5.; ed.inputs[4].default_value = 0.; L(s.outputs[0], ed.inputs[0]); ad = N('ShaderNodeMath'); ad.operation = 'ADD'; L(mu.outputs[0], ad.inputs[0]); L(ed.outputs[0], ad.inputs[1]); L(ad.outputs[0], b.inputs['Emission Strength'])
    tr = N('ShaderNodeBsdfTransparent'); mx = N('ShaderNodeMixShader'); L(k.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(b.outputs[0], mx.inputs[2]); L(mx.outputs[0], nt.nodes['Material Output'].inputs[0]); return m
def _gkid():
    k = Kid({**MILO, 'name': 'gm', 'per': 40, 'hrad': .006}); dk = _gmat(); k.eyes = []
    for o in k.root.children_recursive:
        if getattr(o.data, 'materials', None) is not None and o.type in ('MESH', 'CURVES'):
            for i in range(len(o.data.materials)): o.data.materials[i] = dk
    ey = nosamp(glow('gk_eye', '#ffae1c', 6.)); sl = mat('gk_slit', '#000000', .9)
    for r in k.rigs.values():
        for sx in (-1, 1):
            j = bpy.data.objects.new('gkeye', None); sc.collection.objects.link(j); r.attach(j, 'head', T(r.head_c + Vector((sx * .098, -.2165, -.004)))); pr = []
            for (kx, kz, y, mm) in ((.062, .030, 0, ey), (.009, .024, -.004, sl)):
                vs = [(math.cos(a) * kx, 0, (math.sin(a) * kz * (1 - .5 * math.cos(a) ** 2) + math.cos(a) * sx * .018) if mm is ey else math.sin(a) * kz) for a in [i / 40 * math.tau for i in range(40)]]; me = bpy.data.meshes.new('gke'); me.from_pydata(vs, [], [list(range(40))]); me.materials.append(mm); o = bpy.data.objects.new('gke', me); sc.collection.objects.link(o); o.parent = j; o.location = (0, y, 0); pr.append(o)
            k.eyes.append((pr, sx))
    return k
def gkid(x, y, z, rz, s, clip='Idle_Loop', t=0., open_=1., look=(0, 0), rim=.35, zcut=-1e5, namp=30., nsc=.12, flat=None):
    k = need('gkid', _gkid); pr = need('gflat', lambda: joint('gflat', None, (0, 0, 0)))      # a wall shadow is turned first, then flattened (by the parent), so no part of it swings into the wall
    if k.root.parent is not pr: k.root.parent = pr
    if flat is None: pr.location = (0, 0, 0); pr.scale = (1, 1, 1); k.place(x, y, z, rz); k.root.scale = (s,) * 3
    else: pr.location = (x, y, z); pr.scale = (1, flat, 1); k.place(0, 0, 0, rz); k.root.scale = (s,) * 3
    k.pose(clip, t); n = bpy.data.materials['giantk'].node_tree.nodes; n['rim'].inputs[1].default_value = rim; n['zcut'].inputs[1].default_value = zcut; n['namp'].inputs[1].default_value = namp; n['gn'].inputs['Scale'].default_value = nsc
    for (a, b), sx in k.eyes: a.scale = (1, 1, max(.02, open_)); b.location = (look[0] * .02, -.004, look[1] * .01); b.scale = (1, 1, max(.02, open_))
    return k
_BK = dict(sole='#241f45', dark='#0b0918')
def _gfoot():
    """the giant's boot (Milo's boot, black): built to be seen from below and from the side"""
    r = joint('gfoot', None, (0, 0, 0)); m = shadow_mat('gf_b', '#ff9a3c', .16, _BK['dark']); m2 = shadow_mat('gf_s', '#ff9a3c', .12, _BK['sole']); m3 = mat('gf_t', '#4a4488', .7); lc = mat('gf_l', '#2a2550', .6)
    for x in (m, m2): x.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .7
    def bx(sz, c, mt, b, sg=3, rot=(0, 0, 0)): o = rbox('gf', *sz, b, mt, sg); o.parent = r; o.location = c; o.rotation_euler = rot; return o
    bx((21, 37, 3.6), (0, 0, 2.4), m2, 1.5); bx((19.4, 20, 10.5), (0, -7.6, 8.4), m, 4.6); bx((19.8, 19, 15), (0, 7.6, 11), m, 4.); bx((19, 17.5, 26), (0, 8.4, 24), m, 4.); bx((21, 20, 5), (0, 8.2, 36), m2, 1.6); bx((17.5, 17.5, 90), (0, 8.6, 80), m, 3.5)
    for i in range(4): bx((13, 1.6, 1.5), (0, -1.2 + i * 1.6, 15.6 + i * 3.6), lc, .5, 2, (.5, 0, 0))
    for i in range(8):                                                       # tread: chevrons across the sole, a groove down the middle
        y = -14.8 + i * 4.2; w = 8.2 - (1.8 if i in (0, 7) else 0)
        for q in (-1, 1): bx((w, 2.3, 1.9), (q * 4.9, y, .1), m3, .35, 2, (0, 0, q * .25))
    for q in (-1, 1): bx((1.3, 34, 1.5), (q * 9.6, 0, .3), m3, .4, 2)
    return r
def gfoot(x, y, z, rz=0., rx=0., ry=0., s=1.): r = need('gfoot', _gfoot); r.location = (x, y, z); r.rotation_euler = (rx, ry, rz); r.scale = (s,) * 3; return r
def _milohair():
    """Part 1 gave the big head spikes; from Part 2 on it wears Milo's own hair, so every view of the giant matches"""
    col = REG['giant'][1]
    for o in col.objects:
        if o.name.startswith('hornc'): o.hide_render = True
    hw, hh = Kid.HW, Kid.HH; m = bpy.data.materials['giant']; h = strands('ghair', hair_locks('messy', hw, hh, 3), m, 60, rad=.006, seed=3); h.scale = (50 / hw, 14 / hw, 44 / hh); h.location = (0, 50, 30)
    for c in list(h.users_collection): c.objects.unlink(h)
    col.objects.link(h)
def ghead(open_=1., lx=0., lz=0., tilt=0., nod=0., loc=(0, 0, 0), s=1., rz=0., hands=False):
    """the giant's head from Part 1, now on a pivot"""
    new = 'giant' not in REG; giant(open_, lx, lz)
    if new: _milohair()
    if hands: need('ghands', _hands)
    for q in ('giant', 'ghands'):
        if q in REG and q + '_c' not in REG:
            c = joint(q + '_c', None, (0, 50, 4)); bpy.context.view_layer.update(); REG[q + '_c'] = (c, REG[q][1])
            for o in list(REG[q][1].objects):
                if o.parent is None and o is not c: M = o.matrix_world.copy(); o.parent = c; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = c.matrix_world.inverted() @ M
    c = REG['giant_c'][0]; c.location = V3(0, 50, 4) + V3(*loc); c.rotation_euler = (nod, tilt, rz); c.scale = (s,) * 3
    if hands: h = REG['ghands_c'][0]; h.location = V3(0, 50, 4) + V3(*loc); h.scale = (s,) * 3; h.rotation_euler = (0, 0, 0)

# ---------------------------------------------------------------- every shadow in the city: baked beasts sharing a few meshes, one colour each
HUES = ['#1fd6c4', '#ff8a1c', '#a45cff', '#ff4f6a', '#4fd05a', '#ffd23c', '#4aa0ff', '#ff6fc0', '#8cf0ff', '#c8ff4a', '#ff5a2a', '#7a7cff']
def _manymat():
    m = bpy.data.materials.new('many'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.01, .008, .02, 1); b.inputs['Roughness'].default_value = .4; N = nt.nodes.new; L = nt.links.new
    lw = N('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .30; p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 3.0; L(lw.outputs['Facing'], p.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = 3.0; mu.inputs[2].default_value = .035; L(p.outputs[0], mu.inputs[0]); oi = N('ShaderNodeObjectInfo'); L(oi.outputs['Color'], b.inputs['Emission Color']); L(mu.outputs[0], b.inputs['Emission Strength']); return m
def _bake(root, mb, me_):
    """one mesh from everything under root (in root space): glowing parts keep the eye material"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); inv = root.matrix_world.inverted(); V, F, I = [], [], []; n = 0
    for o in root.children_recursive:
        if o.type != 'MESH': continue
        ev = o.evaluated_get(dg); me = ev.to_mesh(); M = inv @ o.matrix_world; nm = o.data.materials[0].name if o.data.materials else ''; e = 1 if 'eye' in nm or nm.endswith('_mouth') else 0
        V += [M @ v.co for v in me.vertices]; F += [[n + i for i in p.vertices] for p in me.polygons]; I += [e] * len(me.polygons); n += len(me.vertices); ev.to_mesh_clear()
    me = bpy.data.meshes.new('many'); me.from_pydata([tuple(v) for v in V], [], F); me.materials.append(mb); me.materials.append(me_); me.polygons.foreach_set('material_index', I); me.update(); return me
def _bird():
    r = joint('bird', None, (0, 0, 0)); m = mat('bird_b', '#000000'); e = mat('bird_eye', '#ffffff'); r['wings'] = 1
    def bx(sz, c, mt=m, rot=(0, 0, 0), p=r): o = rbox('bd', *sz, .1, mt, 1); o.parent = p; o.location = c; o.rotation_euler = rot; return o
    bx((.9, 2.2, .9), (0, 0, 0)); bx((.8, .8, .8), (0, -1.35, .35)); bx((.35, .6, .25), (0, -1.95, .3)); bx((.9, 1.2, .2), (0, 1.5, .1), m, (.2, 0, 0)); [bx((.12, .3, .14), (s * .38, -1.55, .5), e) for s in (-1, 1)]; W = []
    for s in (-1, 1): j = joint('w', r, (s * .4, -.1, .3)); bx((2.0, 1.4, .18), (s * 1.0, 0, 0), m, (0, 0, 0), j); k = joint('w2', j, (s * 2.0, 0, 0)); bx((1.9, 1.0, .14), (s * .9, .15, 0), m, (0, 0, s * .15), k); W.append((j, k, s))
    return r, W
class Swarm:
    def __init__(self, n=230):
        mb = _manymat(); me_ = nosamp(glow('many_eye', '#ffffff', 9.)); R = random.Random(12); w = Beast('wolf', '#1fd6c4', '#c8fff6'); b = Beast('bear', '#ff8a1c', '#ffe9b0'); self.M = {}
        def snap(key, B, fns):
            L = []
            for f in fns: f(); L.append(_bake(B, mb, me_))
            self.M[key] = L
        snap('wrun', w.root, [lambda i=i: w.run(i / 6 / 2.3) for i in range(6)]); snap('wleap', w.root, [lambda u=u: w.leap(u, .7) for u in (.1, .5, .9)]); snap('wpush', w.root, [lambda: (w.stand(0, .3), w.rot(body=-.95, neck=.1, head=.3, FL=(-1.5, 0, 0), FR=(-1.35, 0, 0), BL=1.0, BR=.8))])
        snap('brun', b.root, [lambda i=i: b.run(i / 6 / 2.3) for i in range(6)]); snap('bpush', b.root, [lambda: b.upright(0, -2.9, -.1, -1.4, .5)]); snap('bleap', b.root, [lambda u=u: b.leap(u, .7) for u in (.1, .5, .9)])
        br, W = _bird()
        def flap(q): [(setattr(j, 'rotation_euler', (0, -s * q, 0)), setattr(k, 'rotation_euler', (0, -s * q * .7, 0))) for j, k, s in W]
        snap('fly', br, [lambda q=q: flap(q) for q in (-.6, -.2, .35, .8, .35, -.2)])
        for r in (w.root, b.root, br): [bpy.data.objects.remove(o) for o in list(r.children_recursive) + [r]]
        self.o = []
        for i in range(n):
            k = R.choices(('w', 'b', 'f'), (6, 3, 3))[0]; o = bpy.data.objects.new('many', self.M['fly' if k == 'f' else k + 'run'][0]); sc.collection.objects.link(o); c = hexrgb(R.choice(HUES)); o.color = (*c, 1); self.o.append((o, k, R.random(), R.random(), R.random(), {'w': R.uniform(.55, 1.05), 'b': R.uniform(.6, .95), 'f': R.uniform(.6, 1.2)}[k]))
    def hide(self): [setattr(o, 'hide_render', True) for o, *_ in self.o]
    def put(self, i, mode, ph, p, rz, s=1., rx=0., ry=0.):
        o, k, a, b, c, z = self.o[i]; L = self.M['fly' if k == 'f' else k + mode]; o.data = L[int(ph * len(L)) % len(L)]; o.location = p; o.rotation_euler = (rx, ry, rz); o.scale = (z * s,) * 3; o.hide_render = False
def swarm(): S = need('swarm', Swarm); S.hide(); return S

# ---------------------------------------------------------------- people, bedroom, props
def _folk(n=26):
    """box people as separate objects, so they can run and jump"""
    R = random.Random(17); L = []
    for i in range(n):
        c = R.choice(CROWD); L.append(box_cloud('folk', [(0, 0, 1.55, .95, .55, 1.25, 0, c), (0, 0, 2.62, .86, .8, .82, 0, R.choice(SKINS)), (0, .06, 3.0, .94, .9, .32, 0, R.choice(HAIRS)), (0, .36, 2.75, .94, .16, .6, 0, R.choice(HAIRS)), (-.24, 0, .5, .4, .42, 1.0, 0, '#3a3a5a'), (.24, 0, .5, .4, .42, 1.0, 0, '#3a3a5a'), (-.66, 0, 1.75, .3, .34, 1.05, 0, c), (.66, 0, 1.75, .3, .34, 1.05, 0, c)], color_attr_mat('crowdm')))
    return L
def folk(): L = need('folk', _folk); [setattr(o, 'hide_render', True) for o in L]; return L
def run_folk(o, x, y, t, i, rz=0., s=1.25): h = abs(math.sin(t * 11 + i * 1.3)); o.hide_render = False; o.location = (x, y, .35 * h); o.rotation_euler = (.14, .16 * math.sin(t * 11 + i * 1.3), rz); o.scale = (s,) * 3
def _tower():
    """the empty score tower on the rim of the arena"""
    R = random.Random(2); r = joint('tower', None, (0, 0, 0)); a, b, g, w = mat('tw_a', '#c98a4a', .7), mat('tw_b', '#8a4a34', .7), mat('tw_g', '#e0a63c', .3, 1.), mat('tw_w', '#fff0d0', .6); P = []
    def bx(sz, c, m): o = rbox('tw', *sz, .12, m, 2); o.parent = r; o.location = c; P.append((o, V3(*c), V3(R.uniform(-1, 1), R.uniform(-1, .3), R.uniform(.2, 1)), V3(R.uniform(-5, 5), R.uniform(-5, 5), 0)))
    for z in range(5):
        for x in (-1.6, 1.6):
            for y in (-1.6, 1.6): bx((.6, .6, 2.6), (x, y, 1.3 + z * 2.6), b)
        bx((4.4, 4.4, .4), (0, 0, 2.6 + z * 2.6), a)
    bx((7, 1.2, 4.6), (0, -1.2, 15.6), a); [bx((1.5, .3, 2.6), (x, -1.9, 15.6), w) for x in (-2.3, 0, 2.3)]; bx((7.6, 1.6, .5), (0, -1.2, 18.1), g); bx((3, 3, 1.4), (0, 0, 19), b); return r, P
def _room():
    wl = mat('rm_wall', '#e9b98c', .9); wn = mat('rm_wood', '#8a5a3c', .7); w2 = mat('rm_wood2', '#6f4530', .75); b = rbox('rw', 16, .2, 11, .01, wl); b.location = (0, 3.0, 5.2)
    for i in range(16): p = rbox('fl', 1.0, 9, .2, .03, wn if i % 2 else w2, 1); p.location = (-7.5 + i * 1.02, -1.4, -.1)
    s = rbox('sk', 16, .16, .5, .04, w2, 1); s.location = (0, 2.86, .25); p = rbox('sh', 16, .12, .22, .03, w2, 1); p.location = (0, 2.86, 2.2) if False else (0, 2.88, 9.4)
    # bed on the left, blanket and pillow
    for sz, c, m in (((3.2, 5.0, .7), (-3.55, .3, .75), w2), ((3.0, 4.8, .55), (-3.55, .3, 1.3), mat('rm_sheet', '#fff2dc', .9)), ((3.1, 3.3, .62), (-3.55, -.5, 1.36), fabric('rm_blanket', '#1f8f96', .9, 40, .5)), ((3.14, .5, .66), (-3.55, .95, 1.38), mat('rm_fold', '#ffd98a', .9)), ((2.2, 1.0, .6), (-3.55, 2.2, 1.8), mat('rm_pillow', '#fff7ea', .9)), ((3.3, .35, 2.4), (-3.55, 2.8, 1.2), w2)): o = rbox('bed', *sz, .14, m); o.location = c
    # round window with the lit city
    fr = mat('rm_frame', '#6f4530', .6); bpy.ops.mesh.primitive_torus_add(major_radius=1.25, minor_radius=.14, major_segments=48); o = bpy.context.object; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (-3.3, 2.88, 5.9); o.data.materials.append(fr); d = cyl('rmw', 1.24, .06, nosamp(glow('rm_night', '#241f66', 1.)), 48); d.rotation_euler = (math.pi / 2, 0, 0); d.location = (-3.3, 2.87, 5.9); R = random.Random(4)
    for i in range(26): a = R.uniform(-1, 1); q = rbox('wl', .09, .03, .12, .01, nosamp(glow('rm_lights', '#ffc05a', 6.)), 1); q.location = (-3.3 + a, 2.82, 5.05 + R.uniform(0, .75) * (1 - a * a) ** .5)
    for r_ in (0, math.pi / 2): q = rbox('wb', .09, .1, 2.4, .02, fr, 1); q.location = (-3.3, 2.82, 5.9); q.rotation_euler = (0, r_, 0)
    tb = rbox('tb', 1.5, 1.4, .18, .05, w2); tb.location = (-1.15, 1.7, 1.7); [setattr(rbox('tl', .16, .16, 1.6, .03, w2, 1), 'location', (-1.15 + x * .6, 1.7 + y * .5, .8)) for x in (-1, 1) for y in (-1, 1)]
    rg = cyl('rug', 2.3, .05, fabric('rm_rug', '#c2553f', .95, 60, .6), 64); rg.location = (.9, -.9, .03); r2 = cyl('rug2', 1.7, .05, fabric('rm_rug2', '#f0b45c', .95, 60, .6), 64); r2.location = (.9, -.9, .045)
    hk = [rbox('coat', .9, .3, 1.7, .14, mat('milo_coat2', '#ffc21f', .5)), rbox('peg', .1, .4, .1, .03, w2)]; hk[0].location = (5.0, 2.7, 5.4); hk[1].location = (5.0, 2.75, 6.3)
room = lambda: need('room', _room)
YWICK = dict(name='ywick', scale=2.1, coat='#7a4a2c', trim='#2c4a4a', inner='#e8dcc0', pants='#4a4038', shoes='#2c211c', hair2=('#3a2416', '#8a5a34'), beard2=('#3a2416', '#9a6a40'), hair_kind='old', eye='#3c8fa8', brow='#4a3020', skin='#dfa57c', jacket='keeper', mood='calm', freckles=False, old=False, seed=4, per=80, hrad=.0015); s1.YWICK = YWICK
def _bundle():
    """baby Milo, wrapped in yellow"""
    r = joint('bundle', None, (0, 0, 0)); y = fabric('bb_wrap', '#ffc21f', .85, 90, .3); y2 = fabric('bb_wrap2', '#ffdc7a', .85, 90, .3); sk = mat('bb_skin', '#f3c7a4', .5); hr_ = mat('bb_hair', '#e8ecf8', .6)
    def bx(sz, c, m, b=.1, rot=(0, 0, 0)): o = rbox('bb', *sz, b, m); o.parent = r; o.location = c; o.rotation_euler = rot; return o
    bx((1.5, .95, 1.05), (.35, 0, 0), y, .38); bx((.95, 1.0, 1.02), (-.72, .04, .06), y2, .34); bx((.74, .5, .74), (-.74, -.33, .08), sk, .16); bx((.16, 1.0, 1.0), (.55, -.02, .02), y2, .05, (0, .25, 0)); bx((.16, 1.0, 1.0), (.05, -.02, .02), y2, .05, (0, -.25, 0))
    for i in range(6): c = cone('bh', .09, .34, hr_, 5); c.parent = r; c.location = (-.74 + (i - 2.5) * .1, -.42, .48); c.rotation_euler = (.5, (i - 2.5) * .22, 0)
    im = bpy.data.images.load(s1.face2('babymilo', '#f3c7a4', '#f08a12', '#cfd3e4', 'calm', 0., (0, 0), 'small', False, False), check_existing=True) if False else None; e = mat('bb_eye', '#2a1408', .15); am = mat('bb_iris', '#f08a12', .2, emit='#f08a12', ei=.35); wt = mat('bb_wt', '#ffffff', .2)
    for s in (-1, 1): bx((.17, .04, .2), (-.74 + s * .17, -.585, .07), wt, .05); bx((.135, .04, .17), (-.74 + s * .165, -.60, .06), am, .045); bx((.07, .04, .1), (-.74 + s * .165, -.615, .06), e, .03); bx((.035, .04, .035), (-.74 + s * .165 + .035, -.63, .1), wt, .01)
    bx((.1, .04, .035), (-.74, -.585, -.13), mat('bb_mouth', '#b0584a', .5), .015); [bx((.12, .03, .06), (-.74 + s * .27, -.582, -.05), mat('bb_blush', '#f29a86', .6), .02) for s in (-1, 1)]; return r
def _sun():
    d = cyl('sun', 1, .02, nosamp(glow('sun_disc', '#fff3c0', 14.)), 72); d.rotation_euler = (math.pi / 2, 0, 0); g = cyl('sun2', 1.28, .02, nosamp(glow('sun_halo', '#ffe08a', 2.6)), 72); g.rotation_euler = (math.pi / 2, 0, 0); g.location = (0, .3, 0); r = joint('sunr', None, (0, 0, 0)); d.parent = r; g.parent = r; return r
def _barrels():
    w = mat('bar_w', '#8a5a34', .7); m = mat('bar_m', '#4a4658', .4, .7)
    for (x, y, s) in ((0, 0, 1.), (1.9, .7, .92), (-2.0, .9, .85)):
        for z, r0, r1 in ((.55, .78, .95), (1.65, .95, .78)): b = cyl('bar', r0 * s, 1.1 * s, w, 14, r1 * s); b.location = (x, y, z * s)
        for z, r0 in ((.35, .9), (1.1, .985), (1.85, .9)): b = cyl('barr', r0 * s, .14 * s, m, 14); b.location = (x, y, z * s)
        t_ = cyl('bart', .74 * s, .06, mat('bar_t', '#6f4530', .8), 14); t_.location = (x, y, 2.2 * s)
barrels = lambda: need('barrels', _barrels)
def tinydrag(x, y, z, rz, s, t, eyes=1., flap=.4, fold=0., pose=TINY, jaw=.1, pitch=.05, yaw=0.):
    d = drag(); d.root.scale = (s,) * 3; d.root.location = (x, y, z); d.root.rotation_euler = (0, 0, rz); d.pose(pose, pitch, yaw, jaw, flap, 0, fold); return d
def dragon_eyes(d, k):
    """k 1 = open, 0 = squeezed shut"""
    for o in d.root.children:
        if o.name.startswith('eye'): o.matrix_basis = o.matrix_basis @ Matrix.Diagonal((1, 1, max(.12, k), 1))
def _skyfill(e=1500, col='#5a4cff'): light(3, (0, 6, 9), (0, 18, 4), e, col, 6)
def night_arena(t, w='deep', k=1., no=(1,)): arena(t, 0, (0,) * 6, no); look(w, k)
MP = dict(mood='shock', look=(0, 0))

# ================================================================ the shots: f(lt, D, t)
def one_leg(lt, D, t):       # DON'T MOVE: a boy on one leg, shaking
    night_arena(t, 'gloom', 1.2); k = stand(kid('milo'), 0, 0, .12, t=t, mood='terror', mouth='o', look=(round(.4 * nz(t, 4, 6), 1), -.6)); balance(k, t, 1, 2.2); k.no_shadow(); h = H(k); light(0, h + V3(-2.6, -5.5, 2.0), h, 330, '#ffe2bc', 3); light(1, h + V3(3.4, 3, 2.2), h, 620, '#8a5cff', 1.8); light(2, h + V3(-3.4, 3, 2.0), h, 460, '#5a8cff', 1.8); u = lt / max(.1, D); cam_at(cam, V3(.35, -9.4 + 1.5 * u, 1.3) + shake(t, .12, 9), (0, 0, 2.35), 31, .05 - .06 * u, fstop=3)
def foot_over(lt, D, t):     # up: a boot over the whole city
    city(); DARK(); look('gloom', 1.15); u = ease(lt / max(.1, D)); gfoot(1.5, 26 + .5 * nz(t, 1, 5), 27 + .3 * nz(t, 2, 7), .62, .30, .02 * nz(t, 3, 5), .92); light(0, (-22, 4, 14), (1, 24, 32), 26000, '#ffa850', 7); light(1, (26, 34, 26), (2, 26, 36), 30000, '#7a6cff', 7); light(2, (2, 2, 3), (1, 24, 28), 7000, '#a8b8ff', 9); light(4, (-3, -16, 6), (0, 0, 5), 900, '#ffb468', 3); cam_at(cam, V3(.4, -23, 1.5) + shake(t, .16, 9), V3(0, 0, 3).lerp(V3(0, 13, 21.0), u), 16.5, -.04)
def eyes_again(lt, D, t):    # TEN MINUTES EARLIER: the last picture of Part 1
    night_arena(t, 'gloom', .8, (1, 4)); need('ringcity', _ringcity); u = lt / D; bl = 1 - math.exp(-((lt - .5) / .07) ** 2); ghead(max(.03, bl), .3, -.45, hands=True); k = stand(kid('milo'), 0, 0, 0, t=t); light(0, (-9, 36, 30), (0, -10, 0), 30000, '#ff9a2a', 8); light(1, (9, 36, 30), (0, -10, 0), 30000, '#ff9a2a', 8); light(2, (0, -60, 60), (0, -30, 0), 26000, '#6a6cff', 20); cam_at(cam, (0, -70 + 10 * u, 34 - 4 * u), (0, 22, 17.5), 22)
def recap(lt, D, t):         # the only kid without a shadow
    arena(t, .8); look('day'); spot(); u = ease(lt / D); k = stand(kid('milo'), 0, 0, 0, t=t, mood='sad', look=(0, .2)); k.no_shadow(); n = stand(kid('nora'), -2.9, 2.6, .25, t=t + 1, mood='cocky', look=(.5, 0)); o = stand(kid('otto'), 2.9, 2.9, -.25, 'Idle_FoldArms_Loop', t, mood='cocky', look=(-.5, 0)); w = wolf(); w.stand(t, .2); w.place(-4.3, 6.6, 0, .3, 1.2); b = bear(); b.upright(t, -1.2, -.7, -1.35, .3); b.place(4.3, 7.4, 0, -.3, 1.05); pool('n', 'teal').set([(-3.5, 2.5, .3), (-4, 3.8, .9), (-4.7, 5.8, 1.9), (-5.4, 8.6, .5)], seed=t); pool('o', 'orange').set([(3.6, 2.7, .4), (4, 4, 1.1), (4.7, 6.2, 2.1), (5.2, 9, .5)], seed=t)
    keyrim(k, 230, 420); light(2, (-8, -4, 9), (-3, 4, 3), 1300, '#d8fff4', 4); light(3, (8, 11, 9), (3, 5, 4), 1700, '#ffc880', 3); light(4, (-8, 11, 9), (-4, 5, 4), 1700, '#5affe0', 3); cam_at(cam, (.4 - .6 * u, -13.6 + 2.2 * u, 2.6), (0, 1.2, 3.7), 21, .03 - .03 * u, fstop=7, focus=12)
def lights_out(lt, D, t):    # then the lights went out
    on = [1 if lt < .12 + .13 * q else 0 for q in (0, 3, 1, 4, 2, 5)]; s = sum(on) / 6; arena(t, .4 * s, on); look('violet', .12 + .7 * s, .1 + .7 * s); k = stand(kid('milo'), 0, 0, 0, t=t, mood='shock', look=(round(.7 * math.sin(lt * 5), 1), -.5)); k.add_rot('head', x=-.12); h = H(k); light(0, h + V3(-2.6, -5, 1.6), h, 60 + 260 * s, '#ffe9cc' if s > .3 else '#9fb0ff', 3); light(1, h + V3(3, 3, 2.2), h, 460, '#8a5cff', 1.8); light(2, h + V3(-3, 3, 2), h, 300, '#5a7cff', 1.8); cam_at(cam, V3(0, -8.4 + lt * 1.2, 2.1) + hit(t, t - lt + .12, .1), (0, 0, 3.0), 30, fstop=3)
def stands_up(lt, D, t):     # and mine stood up
    night_arena(t, 'gloom', 1.0); need('ringcity', _ringcity); lampwave(1e6); u = ease(lt / (D * .86)) ; k = stand(kid('milo'), 0, -4.4, .1, t=t, mood='calm' if lt < .5 else 'shock', look=(0, -.1)); k.no_shadow(); z = -128 + 118 * u; g = gkid(0, 66, z, 0, 62, 'Idle_Loop', t, .05 + .95 * ease((lt - .55) / .35), rim=.5); g.add_rot('head', x=.30 * (1 - u) + .12); g.add_rot('chest', x=.35 * (1 - u)); h = H(k); light(0, h + V3(-2.6, -5, 1.4), h, 260, '#c8ccff', 3); light(1, h + V3(3, 3, 2.2), h, 420 + 500 * u, '#ff9a30', 2); light(2, (0, 24, 40), (0, 70, 60), 60000 * u, '#ff9a3c', 14); light(3, (-60, 30, 30), (0, 80, 40), 90000, '#6a5cff', 20); cam_at(cam, V3(.3, -13.4, .8) + shake(t, .05 + .12 * (1 - abs(2 * u - 1)), 9), V3(0, 0, 4.4).lerp(V3(0, 8, 13.4), u), 15.5)
def dax_runs(lt, D, t):      # everyone ran, Dax fastest of all
    arena(t, 1.2, (0,) * 6); look('gloom', 1.3); k = kid('dax'); r = 1.35; y = 3.2 - lt * r * 3.6; k.place(.3, y, 0, 0); k.pose('Sprint_Loop', lt * r); k.face(mood='terror', mouth='scream', look=(0, 0), blink=0.); k.add_rot('head', x=-.22, z=.1 * math.sin(lt * 20)); [aim(k, 'ua' + s, (sx * .7, -.2 + .3 * math.sin(lt * 22 + sx), .9)) or aim(k, 'fa' + s, (sx * .25, -.2, 1)) for s, sx in (('L', 1), ('R', -1))]; h = H(k); L = folk()
    for i, o in enumerate(L): run_folk(o, -7.6 + (i * 2.63) % 15.2 + .3 * math.sin(i), 8.5 + (i * 3.7) % 11 - lt * 7.2, t, i)
    d = tinydrag(h.x, h.y + .1, h.z + .72, .1 * math.sin(t * 9), .15, t, flap=.8 * math.sin(t * 40), jaw=.8, pose=((0, 0, -.3), (.3, .8, 1.2), (-.2, 1.0, 2.2), (0, .3, 3.0), (0, -1.1, 3.1)), yaw=.4 * math.sin(t * 16)); light(0, h + V3(-2, -5, 2), h, 360, '#ffe2c0', 3); light(1, h + V3(3.2, 3, 2.4), h, 760, '#a070ff', 2); light(2, (0, 4, 9), (0, 9, 1), 1500, '#7a6cff', 5); light(4, (-6, 0, 6), (0, 9, 2), 900, '#ffb070', 4); cam_at(cam, V3(.0, y - 7.4, 1.6) + shake(t, .14, 10), (.1, y, 3.0), 25, .05, fstop=4)
def alone(lt, D, t):         # I didn't know what to do: tiny in an empty ring
    night_arena(t, 'gloom', .9); u = lt / D; k = stand(kid('milo'), 0, 0, math.pi, t=t); g = gkid(0, 66, -10, 0, 62, 'Idle_Loop', t, 1., rim=.5); g.add_rot('head', x=.30); light(0, (-5, -8, 6), (0, 0, 2), 700, '#b8c0ff', 3); light(1, (4, 6, 7), (0, 0, 2), 1200, '#ff9a30', 3); light(2, (0, 24, 40), (0, 70, 60), 60000, '#ff9a3c', 14); light(3, (-60, 30, 30), (0, 80, 40), 90000, '#6a5cff', 20); cam_at(cam, V3(1.0 - .6 * u, -13.6 + .8 * u, 3.6), (0, 8, 15.2), 15)
def wave_cu(lt, D, t):       # so I waved
    night_arena(t, 'gloom', 1.1, (1,)); a = ease(lt / .3); k = stand(kid('milo'), 0, 0, -.08, t=t, mood='shock' if lt < .35 else 'calm', mouth='small' if lt > .3 else 'closed', look=(.0, -.5)); waving(k, lt, a, 10); k.no_shadow(); h = H(k); light(0, h + V3(-2.8, -5, 1.8), h, 330, '#ffe9d0', 3); light(1, h + V3(3, 3, 2.2), h, 560, '#ff9a30', 2); light(2, h + V3(-3, 3, 2.2), h, 460, '#7a6cff', 2); _skyfill(1600); cam_at(cam, h + V3(-.35, -6.3 + .5 * lt, .15), h + V3(-.28, 0, -.25), 36, .02, fstop=2.4)
def giant_waves(lt, D, t):   # so did it: a hand as big as a street sweeps the sky
    bigcity(); lampwave(1e6); look('gloom', 1.0); g = gkid(0, 74, -8, 0, 82, 'Idle_Loop', t, 1., rim=.6); waving(g, lt + .1, 1., 8., 1.); g.add_rot('head', x=.12); light(2, (0, 0, 40), (0, 74, 90), 160000, '#ff9a3c', 20); light(3, (-120, 20, 60), (0, 74, 90), 420000, '#6a5cff', 30); u = lt / D; cam_at(cam, V3(8 - 8 * u, -104, 24) + shake(t, .5, 7), (-14, 74, 84), 17.5, .03)
def wind_street(lt, D, t):   # the wind of it: lamps blow out down the street
    city(); u = lt / D; r = lerp(120, -6, ease(u) * .9 + .1 * u); lampwave(r, 1e6, (0, -14), 0, 6); look('gloom', 1.25 - .5 * u); need('mt_wind', lambda: Motes(mat('leafm', '#ffd08a', .7), 160, 9)).set((0, 16 - lt * 60 % 30, 0), (6, 30, 10), t * 3, .22, .4); n = stand(kid('nora'), -1.5, -5.5, math.pi + .1, 'Idle_Shield_Loop', t); aim(n, 'uaL', (.5, -.9, .4)); aim(n, 'faL', (-.5, -.3, .8)); n.add_rot('chest', x=-.25); light(0, (-4, -12, 6), (0, -4, 3), 900 - 500 * u, '#ffc890', 3); light(1, (3, 14, 8), (0, 0, 3), 2600 * (1 - u) + 500, '#ffa860' if u < .5 else '#7a7cff', 4); cam_at(cam, V3(.8, -14.5 + lt, 2.2) + shake(t, .22, 10), (0, 10, 5.6), 20, .05)
def lamps_top(lt, D, t):     # from above: darkness rolls out from the arena
    bigcity(); a = need('arena', _arena); a.cheer(0, 0); a.lamps((0,) * 6); u = lt / D; r = 24 + 330 * ease(u * .95 + .02) ** 1.15; lampwave(-50, r, (0, 0), 0, 26); look('gloom', .75); light(0, (0, -40, 90), (0, 20, 0), 160000, '#7a6cff', 40); cam_at(cam, V3(0, -150 - 14 * u, 205 + 16 * u), (0, 18, 0), 24, .06 - .05 * u)
def boot_back(lt, D, t):     # I stepped back
    night_arena(t, 'gloom', 1.2); k = kid('milo'); u = ease((lt - .08) / .34); k.place(0, .75 * u, 0, 0); k.pose('Idle_Loop', t); st = math.sin(math.pi * u); aim(k, 'thR', (-.05, .25 * st + .35 * u, -1)); aim(k, 'shR', (0, .65 * st + .2 * u, -1)); aim(k, 'ftR', (0, -1, -.45 + .3 * st)); aim(k, 'thL', (.05, -.35 * u, -1)); aim(k, 'shL', (0, -.1 * u, -1)); aim(k, 'ftL', (0, -1, -.35)); k.no_shadow(); light(0, (-3, -5, 4), (0, 0, .8), 240, '#ffe2c0', 3); light(1, (3, 3.5, 3.5), (0, 0, 1), 420, '#8a6cff', 2); light(2, (-3, 3, 2), (0, 0, 1), 260, '#ff9a40', 2); cam_at(cam, V3(1.9 - .3 * lt, -4.4, .62) + hit(t, t - lt + .4, .08), (0, .35, .62), 42, .03, fstop=2.6)
def tower_crush(lt, D, t):   # so did it
    T0 = .26; night_arena(t, 'gloom', 1.3, (1,)); a = lt - T0; r, P = need('tower', _tower); r.location = (-1.5, 24, 7.0); s = 0 if a < 0 else min(1, a / .12)
    for o, p, v, w in P: q = max(0, a); o.location = V3(p.x * (1 + .5 * s), p.y * (1 + .5 * s), max(.3, p.z * (1 - .92 * s))) + v * q * 14 * V3(1, 1, .8 if q < .5 else .4).length * .5; o.rotation_euler = w * min(q, .6)
    z = 5.4 + (46 * (1 - lt / T0) ** 1.4 if a < 0 else 0); gfoot(1.0, 34, z, .72, .12 if a < 0 else 0, 0, .8); burst('tw', '#c98a4a', 60, plain=True, size=(.3, 1.3)).set((-1, 21, 9), a, 17, 18, floor=.3); burst('twd', '#8a7a9a', 46, plain=True, size=(.4, 1.5)).set((0, 21, 7), a, 21, 9, floor=.3); shockring('tw', '#ffb060', (0, 28, 7.5), a / .5, 26); light(0, (-24, 14, 20), (1, 34, 20), 26000, '#ffa850', 7); light(1, (28, 30, 34), (1, 34, 26), 30000, '#7a6cff', 7); light(2, (0, 2, 5), (0, 20, 5), 1800, '#ffc890', 6); cam_at(cam, V3(-.5, -11, 3.0) + hit(t, t - lt + T0, 1.3, 4.5), (1.0, 20, 12.6), 17.5, -.05)
def turn_run(lt, D, t):      # I turned to run
    night_arena(t, 'gloom', 1.2); u = ease(lt / .34); r = lt * 1.15; k = kid('milo'); k.place(-.2 + 1.2 * max(0, lt - .25), -2.8 * max(0, lt - .25), 0, math.pi * (1 - u) + .35); k.pose('Idle_Loop' if lt < .2 else 'Jog_Fwd_Loop', t if lt < .2 else r); k.face(mood='terror', mouth='o', look=(0, 0), blink=0.); k.no_shadow(); h = H(k); g = gkid(0, 66, -10, math.pi * (1 - u) * .999 + .0, 62, 'Idle_Loop', t, 1., rim=.5); light(0, h + V3(-2.6, -5, 1.8), h, 330, '#ffe4c4', 3); light(1, h + V3(3, 3.4, 2.2), h, 620, '#8a5cff', 2); light(2, h + V3(-3, 3, 2), h, 460, '#ff9a40', 2); light(3, (-60, 30, 30), (0, 80, 40), 90000, '#6a5cff', 20); cam_at(cam, V3(.2, -9.6, 1.5) + shake(t, .1, 8), (.1, 0, 3.0), 26, .04, fstop=5)
def foot_lifts(lt, D, t):    # so did...
    city(); DARK(); look('gloom', 1.1); u = ease(lt / D); gfoot(1.5, 40 - 14 * u, 9 + 18 * u, .62, -.15 + .45 * u, 0, .92); light(0, (-22, 4, 14), (1, 24, 32), 26000, '#ffa850', 7); light(1, (26, 34, 26), (2, 26, 36), 30000, '#7a6cff', 7); light(2, (2, 2, 3), (1, 24, 28), 7000, '#a8b8ff', 9); light(4, (-3, -16, 6), (0, 0, 5), 900, '#ffb468', 3); cam_at(cam, V3(.4, -23, 1.7) + shake(t, .22, 8), V3(0, 13, 15.0).lerp(V3(0, 13, 21.0), u), 16.5, .04 - .06 * u)
def wick_comes(lt, D, t):    # Boy! Don't move!
    night_arena(t, 'gloom', 1.2); w = kid('wick'); r = 1.25; y = 5.6 - lt * r * 3.6; w.place(.5, y, 0, 0); w.pose('Sprint_Loop', lt * r); w.face(mood='shock', mouth=talk(t, 'W', 'open'), look=(0, 0)); aim(w, 'uaL', (.5, -.9, .55)); aim(w, 'faL', (.15, -.8, .8)); w.add_rot('head', x=-.12); h = H(w); light(0, h + V3(-2.5, -5, 2.4), h, 460, '#ffdcb0', 3); light(1, h + V3(3.4, 3, 2.4), h, 820, '#8a6cff', 2); light(2, h + V3(-3.4, 3, 2), h, 460, '#ff9a40', 2); cam_at(cam, V3(-.4, y - 6.9, 1.6) + shake(t, .11, 9), (.35, y, 2.9), 27, -.04, fstop=3.2)
def freeze_leg(lt, D, t):    # he stops dead, one knee in the air
    night_arena(t, 'gloom', 1.2); a = ease(lt / .12); k = stand(kid('milo'), 0, 0, -.15, t=t, mood='shock', mouth='o', look=(.3, .1)); balance(k, t, a, 1.8 if lt > .2 else .5); k.no_shadow(); h = H(k); light(0, h + V3(-2.6, -5.5, 2), h, 330, '#ffe2bc', 3); light(1, h + V3(3.4, 3, 2.2), h, 620, '#8a5cff', 1.8); light(2, h + V3(-3.4, 3, 2), h, 460, '#5a8cff', 1.8); cam_at(cam, V3(-.5, -9.6 + lt, 2.2) + hit(t, t - lt + .1, .14), (0, 0, 2.5), 30, -.03, fstop=3)
def sole_sky(lt, D, t):      # people in the street look up
    city(); DARK(); look('gloom', 1.25); u = lt / D; gfoot(.6, 15 + .4 * nz(t, 1, 4), 25 - 2.4 * u + .25 * nz(t, 2, 7), .34, .12, .02 * nz(t, 3, 5), .86); n = stand(kid('nora'), -1.7, -4.4, math.pi - .1, t=t); n.add_rot('head', x=-.5); o = stand(kid('otto'), 1.5, -3.4, math.pi + .1, t=t + 1); o.add_rot('head', x=-.45); L = folk()
    for i in range(12): f = L[i]; f.hide_render = False; f.location = (-3.3 + (i * 2.3) % 6.6, 0 + (i * 1.7) % 9, 0); f.rotation_euler = (-.12, 0, math.pi + .3 * math.sin(i)); f.scale = (1.25,) * 3
    light(0, (-3.5, -11, 5), (0, -3, 3), 700, '#ffc48a', 3); light(1, (22, 26, 24), (0, 15, 30), 26000, '#7a6cff', 6); light(2, (-1, -4, 7.5), (0, 14, 26), 9000, '#ffb468', 6); light(4, (-20, 2, 16), (0, 15, 28), 16000, '#9fb4ff', 6); cam_at(cam, V3(.2, -11.6 + .5 * u, .9) + shake(t, .06, 6), (0, 3.5, 9.4), 15.5, .03)
def wick_low(lt, D, t):      # ...and the city is gone
    night_arena(t, 'gloom', 1.2); w = stand(kid('wick'), 0, 0, .1, t=t, mood='shock', mouth=talk(t, 'W'), look=(-.1, .1)); aim(w, 'uaL', (.55, -.8, .1)); aim(w, 'faL', (-.1, -1, .75)); w.add_rot('head', x=.05); keyrim(w, 240, 520, '#ffe6c8', '#8a6cff', 1); light(2, H(w) + V3(-3.4, 2.4, 1), H(w), 420, '#ff9a40', 2); cu(w, 5.3 - lt * .6, .2, -.2, 41, .5, 2., .03, shake(t, .03, 5))
def tilt_head(lt, D, t):     # it does whatever I do?
    night_arena(t, 'gloom', 1.2); a = ease((lt - .30) / .30); k = stand(kid('milo'), 0, 0, .05, t=t, mood='shock', mouth=talk(t, 'M'), look=(0, round(.1 - .7 * a, 1))); balance(k, t, 1, .7); k.add_rot('head', y=-.0, z=-.42 * a, x=-.10 * a); k.no_shadow(); h = H(k); light(0, h + V3(-2.6, -5, 1.8), h, 320, '#ffe6c8', 3); light(1, h + V3(3, 3, 2), h, 560, '#8a5cff', 1.8); light(2, h + V3(-3, 3, 2), h, 460, '#ff9a40', 1.8); cu(k, 5.0 - lt * .4, .1, -.1, 40, .35, 2.)
def giant_tilt(lt, D, t):    # far above, the giant head tilts too. Its eyes stay on Wick
    look('gloom', .95); need('ringcity', _ringcity); a = ease((lt - .02) / .34); ghead(1., .62, -.75, tilt=.34 * a, nod=.04); light(0, (-9, 20, 46), (0, 45, 30), 60000, '#ff9a3c', 10); light(1, (40, 10, 50), (0, 50, 40), 90000, '#6a5cff', 16); light(2, (-44, 20, 30), (0, 50, 30), 60000, '#8a5cff', 16); cam_at(cam, V3(2, -56 + 5 * lt, 34) + shake(t, .25, 5), (0, 44, 32), 20, 0)
def wick_tells(lt, D, t):    # it's your shadow, boy
    night_arena(t, 'gloom', 1.1); w = stand(kid('wick'), 0, 0, -.1, t=t, mood='calm', mouth=talk(t, 'W'), look=(-.2, -.1)); w.add_rot('head', x=.03, z=.05); keyrim(w, 220, 460, '#ffe6c8', '#ff9a50', -1); light(2, H(w) + V3(3.4, 2.4, 1), H(w), 420, '#7a7cff', 2); cu(w, 4.9 - lt * .4, -.3, -.15, 44, .45, 1.8, -.02)
def baby(lt, D, t):          # the day you were born: noon, a yellow bundle
    city(); lampwave(1e6); look('noon'); w = stand(kid('ywick'), 0, 0, .0, 'Walk_Carry_Loop', .35, mood='calm', mouth='closed', look=(0, .7)); w.add_rot('head', x=.30, z=.06 * math.sin(t * 2)); [aim(w, 'ua' + s, (sx * .55, -.5, -.75)) or aim(w, 'fa' + s, (-sx * .55, -.8, .12)) for s, sx in (('L', 1), ('R', -1))]; b = need('bundle', _bundle); b.location = (.12, -.92, 2.36 + .03 * math.sin(t * 2.4)); b.scale = (.62,) * 3; b.rotation_euler = (-.42, .10, 0); h = H(w); light(0, (-3, -7, 6), (0, -.6, 2.8), 420, '#fff2d8', 3); light(1, (4, 3, 7), h, 700, '#ffe0a0', 2); u = lt / D; cam_at(cam, V3(.4 - .4 * u, -7.0 + 1.1 * u, 3.5), (-.1, -.3, 2.95), 33, .02, fstop=2.8, focus=6.0)
def sun_gone(lt, D, t):      # it swallowed the sun
    a = ease((lt - .15) / .8); city(); lampwave(-50); look('noon', lerp(1., .10, a), lerp(1., .02, a)); s = need('sunr', _sun); s.location = (0, 190, 92); s.scale = (21,) * 3; bpy.data.materials['sun_halo'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 2.6; g = gkid(0, 128, lerp(-128, -76, a), 0, 74, 'Idle_Loop', t, ease((lt - .95) / .3), rim=1.2); g.add_rot('head', x=.05); w = stand(kid('ywick'), 0, -5, math.pi, 'Walk_Carry_Loop', .35, mood='shock'); w.add_rot('head', x=-.4); light(0, (-5, -13, 6), (0, -5, 3), 900 * (1 - .8 * a), '#fff0d0', 3); light(1, (0, 30, 40), (0, -5, 3), 16000, '#ffd080', 8); cam_at(cam, V3(.6, -15.5, 1.5) + shake(t, .05 + .1 * a, 7), (0, 10, 11.6), 17.5)
def first_lamp(lt, D, t):    # so I lit ten thousand lamps
    city(); lampwave(-50); look('deep', .8); k = stand(kid('ywick'), -.75, 0, .55, 'Idle_Torch_Loop', t, mood='determined', look=(.5, -.6)); k.add_rot('head', x=-.12); g = ease((lt - .28) / .2); need('hlamp', lambda: s1._streetlamp()); bpy.data.materials['hl_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .05 + 14 * g; light(0, (1.55, -1.0, 5.2), (-.75, 0, 2.5), 10 + 380 * g, '#ffc070', .8); light(1, (-5, -6, 6), H(k), 160, '#a8b0ff', 3); light(2, (2, 6, 7), H(k), 420, '#8a7cff', 3); u = lt / D; cam_at(cam, (.8 - u * .6, -10.0 + u * .7, 1.7), (.15, 0, 3.2), 28, fstop=3.2)
def lamps_spread(lt, D, t):  # ...the light rolls out over the whole city
    bigcity(); a = need('arena', _arena); a.cheer(0, 0); a.lamps((0,) * 6); u = lt / D; lampwave(10 + 330 * ease(u * .95 + .03) ** 1.2, 1e6, (30, -40), 1.5, 26); look('gloom', .7); light(0, (0, -40, 90), (0, 20, 0), 90000, '#7a6cff', 40); cam_at(cam, V3(0, -150 + 16 * u, 200 - 12 * u), (0, 18, 0), 24, -.05 + .04 * u)
def giant_sleeps(lt, D, t):  # and it fell asleep behind the houses
    bigcity(); lampwave(1e6); look('gold', .85); a = ease((lt - .15) / .7); ghead(max(.02, 1 - a), 0, -.3 - .5 * a, tilt=.22 * a, nod=.10 * a, loc=(0, 105, -4 - 16 * a), s=1.45); light(0, (-30, 70, 50), (0, 150, 40), 160000, '#ffa84a', 16); light(1, (90, 90, 90), (0, 160, 60), 260000, '#8a5cff', 24); light(2, (-90, 90, 60), (0, 160, 50), 160000, '#ff7a9a', 24); cam_at(cam, V3(0, 28 + 5 * lt, 25), (0, 120, 40), 19)
def milo_hurt(lt, D, t):     # why didn't you tell me?
    night_arena(t, 'gloom', 1.1); k = stand(kid('milo'), 0, 0, -.1, t=t, mood='sad', mouth=talk(t, 'M'), look=(.3, .1)); balance(k, t, 1, .8); k.add_rot('head', x=.05, y=.12); k.no_shadow(); h = H(k); light(0, h + V3(-2.6, -5, 1.6), h, 300, '#ffe6c8', 3); light(1, h + V3(3, 3, 2), h, 560, '#8a5cff', 1.8); light(2, h + V3(-3, 3, 2), h, 380, '#ff9a40', 1.8); cu(k, 4.7 - lt * .35, .1, 0, 42, .36, 1.8)
def wick_quiet(lt, D, t):    # would you have slept?
    night_arena(t, 'gloom', 1.0); a = ease((lt - 1.35) / .4); w = stand(kid('wick'), 0, 0, .1, t=t, mood='sad', mouth=talk(t, 'W'), look=(0, round(.6 * a, 1))); w.add_rot('head', x=.04 + .16 * a); keyrim(w, 200, 420, '#ffe6c8', '#ff9a50', 1); light(2, H(w) + V3(-3.4, 2.4, 1), H(w), 420, '#7a7cff', 2); cu(w, 4.9 - lt * .35, .25, -.1, 45, .45, 1.8)
def knee(lt, D, t):          # my leg was shaking
    night_arena(t, 'gloom', 1.2); k = stand(kid('milo'), 0, 0, .5, t=t); balance(k, t * 2.2, 1, 1.6); k.no_shadow(); light(0, (-3, -5, 4), (0, 0, 1.4), 260, '#ffe2c0', 3); light(1, (3, 3.5, 3.5), (0, 0, 1.4), 520, '#8a6cff', 2); light(2, (-3, 3, 2), (0, 0, 1.4), 300, '#ff9a40', 2); cam_at(cam, V3(-.8, -5.2, 1.5) + shake(t, .035, 16), (.0, -.3, 1.35), 46, .02, fstop=2.6)
def roofs_rattle(lt, D, t):  # the tiles rattle all over the city
    city(); DARK(); look('gloom', 1.1); gfoot(1, 27 + .5 * nz(t, 1, 14), 21.0 + .5 * nz(t, 2, 16), .55 + .01 * nz(t, 5, 16), .10, .03 * nz(t, 3, 14), .92); burst('tile', '#8a3a4e', 44, plain=True, size=(.25, .7)).set((0, 4, 13.2), lt + .12, 6, 16, floor=.1); light(0, (-22, 4, 20), (1, 24, 28), 22000, '#ffa850', 7); light(1, (24, 34, 28), (2, 26, 32), 26000, '#7a6cff', 7); light(2, (0, -12, 15), (0, 6, 10), 2600, '#b0b8ff', 7); cam_at(cam, V3(1.5, -17, 13.5) + shake(t, .28, 14), (0, 8, 18.6), 17, .05)
def idea(lt, D, t):          # then I remembered the rule
    night_arena(t, 'gloom', 1.1); a = ease((lt - .55) / .2); k = stand(kid('milo'), 0, 0, 0, t=t, mood='sad' if lt < .5 else 'shock', mouth='closed' if lt < .55 else 'small', look=(0, round(.5 - .5 * a, 1))); balance(k, t, 1, .9); k.add_rot('head', x=.22 * (1 - a)); k.no_shadow(); h = H(k); light(0, h + V3(-2.4, -5, 1.6), h, 280 + 80 * a, '#ffe6c8', 3); light(1, h + V3(3, 3, 2), h, 560, '#8a5cff', 1.8); light(2, h + V3(-3, 3, 2), h, 460, '#1fd6c4', 1.8); cu(k, 4.9 - 1.1 * ease(lt / D), .05, -.05, 43, .32, 1.8)
def rule_flash(lt, D, t):    # if a shadow grabs yours, you can't move (the frozen girl from Part 1)
    s1.frozen(lt + .15, max(D, 1.3), t)
def eyes_wide_idea(lt, D, t):# he looks at his friends
    night_arena(t, 'gloom', 1.1); a = ease((lt - .25) / .22); k = stand(kid('milo'), 0, 0, 0, t=t, mood='determined', mouth='closed' if lt < .5 else 'grin', look=(round(.8 * a, 1), 0)); balance(k, t, 1, .9); k.add_rot('head', y=.28 * a); k.no_shadow(); h = H(k); light(0, h + V3(-2.4, -5, 1.6), h, 360, '#ffe6c8', 3); light(1, h + V3(3, 3, 2), h, 620, '#1fd6c4', 1.8); light(2, h + V3(-3, 3, 2), h, 560, '#ff9a40', 1.8); cu(k, 4.2 - .3 * lt, .0, .0, 43, .3, 1.8)
def shout(lt, D, t):         # Grab it! Everyone!
    night_arena(t, 'gloom', 1.2); e = venv(t); k = stand(kid('milo'), 0, 0, .06, t=t, mood='angry', mouth=talk(t, 'M', 'open'), look=(0, 0)); balance(k, t, 1, 1.4); k.add_rot('head', x=-.18 - .3 * e); k.no_shadow(); h = H(k); light(0, h + V3(-2.4, -5, .8), h, 400, '#ffe2bc', 3); light(1, h + V3(3, 3, 2), h, 760, '#1fd6c4', 1.8); light(2, h + V3(-3, 3, 2), h, 700, '#ff9a40', 1.8); cam_at(cam, V3(.2, -7.4 + lt * 1.4, 1.7) + shake(t, .04 + .3 * e, 11), (0, 0, 3.0), 30, .04, fstop=3)
def turn_around(lt, D, t):   # Nora and Otto turn round
    city(); DARK(); look('gloom', 1.25); u = ease((lt - .1) / .4); n = stand(kid('nora'), -1.05, 0, math.pi * (1 - u) + .12, t=t, mood='determined', look=(0, -.1)); o = stand(kid('otto'), 1.1, .9, -math.pi * (1 - u) - .1, t=t + 1, mood='determined', look=(0, -.1)); light(0, (-4, -6, 5), (0, 0, 3), 700, '#ffe2bc', 3); light(1, (5, 5, 7), (0, 0, 3), 1100, '#ff9a40', 2.5); light(2, (-5, 5, 6), (0, 0, 3), 1100, '#1fd6c4', 2.5); pool('n', 'teal').set([(-1, .2, .3), (-1.4, 1.5, .9 * u), (-1.8, 3.4, 1.8 * u), (-2, 6, .4)], seed=t * 2); pool('o', 'orange').set([(1.1, 1.1, .4), (1.5, 2.5, 1.1 * u), (2, 4.4, 1.9 * u), (2.2, 7, .4)], seed=t * 2); cam_at(cam, V3(0, -9.4 + lt * 1.6, 2.0), (0, 0, 2.95), 28, -.03, fstop=4)
def _under(t, sink=0., z0=13.8): city(); DARK(); look('gloom', 1.15); return gfoot(.4 * nz(t, 1, 5), 22, z0 - sink + .2 * nz(t, 2, 9), .05, .05, .02 * nz(t, 3, 8), 1.0)
def wolf_roof(lt, D, t):     # Nora's wolf runs up the roofs
    _under(t, 0, 16); w = wolf(); u = lt / D; w.run(t, 2.6); w.place(5.6 - 1.2 * u, -7 + 17 * u, 12.6 + 1.6 * abs(math.sin(u * 7)), math.pi + .12, 1.35); w.rot(body=.18); motes('t', 'teal').set((5.4, -7 + 17 * u, 13), (2, 4, 4), t * 2, .22, .5); light(0, (-6, -14, 20), (4, 0, 14), 5200, '#d8fff4', 4); light(1, (14, 14, 20), (4, 6, 14), 7000, '#1fd6c4', 4); light(2, (0, 0, 9), (0, 20, 16), 3000, '#9fb4ff', 6); cam_at(cam, V3(2.2, -19 + 7 * u, 16.4) + shake(t, .16, 10), (4.4, 6 + 3 * u, 14.8), 23, .07)
def wolf_bite(lt, D, t):     # ...and bites the ankle. The foot still sinks
    f = _under(t, .5 * lt, 14.2); w = wolf(); w.stand(t, .1); w.rot(body=-.5, neck=.2, head=.25, jaw=.12, FL=-1.3, FR=-1.1, BL=.9, BR=.6); w.place(3.4 + .2 * nz(t, 6, 14), 3.0, 14.6 - .5 * lt, math.pi - .2, 1.5); shockring('wb', COL['teal'], (3.0, 5.4, 18), lt / .4, 7); burst('wb', COL['teal'], 40, 7.).set((3.0, 5, 18.2), lt, 9, 10, floor=-9); light(0, (-8, -12, 20), (2, 4, 17), 5200, '#d8fff4', 4); light(1, (14, 2, 22), (3, 5, 17), 7000, '#1fd6c4', 4); light(2, (-4, -4, 9), (0, 16, 16), 3200, '#ffb468', 6); cam_at(cam, V3(-3.6, -13, 14.2) + hit(t, t - lt, .5) + shake(t, .06, 9), (1.0, 6, 16.6), 23, -.05)
def bear_heel(lt, D, t):     # Otto's bear catches it on its back
    T0 = .24; sink = .9 * min(1, lt / T0); _under(t, sink, 10.4); b = bear(); b.upright(t, -2.95 + .05 * math.sin(t * 24), -.1, -1.4, .85, .02); b.place(0, 9.5, -.6 + .25 * max(0, 1 - lt / T0), 0, 1.16); shockring('bh', COL['orange'], (0, 9.4, 8.8), (lt - T0) / .4, 12); burst('bh', COL['orange'], 44, 6.).set((0, 8, 9), lt - T0, 10, 13, floor=.1); light(0, (-6, -4, 7), (0, 8, 5), 3400, '#ffe8c0', 4); light(1, (7, 16, 6), (0, 9, 6), 4200, '#ff8a1c', 3); light(2, (0, -3, 1), (0, 10, 9), 1500, '#9fb4ff', 5); cam_at(cam, V3(-1.0 + lt, -9, 2.0) + hit(t, t - lt + T0, .7, 5), (0, 9, 6.6), 21, .04)
def bear_knees(lt, D, t):    # its knees buckle
    _under(t, 1.4 + 1.4 * lt, 10.4); b = bear(); b.upright(t, -2.95 + .06 * math.sin(t * 30), -.1, -1.25, 1., .03); b.place(.05 * nz(t, 4, 20), 9.5, -1.3 - 1.4 * lt, 0, 1.16); b.rot(head=(.2, 0, .15 * math.sin(t * 20))); burst('bk', '#b0a0b0', 40, plain=True, size=(.15, .6)).set((0, 8, .4), lt + .1, 8, 10, floor=.1); light(0, (-5, -2, 5), (0, 8, 5), 2600, '#ffe8c0', 4); light(1, (7, 14, 6), (0, 9, 6), 4200, '#ff8a1c', 3); light(2, (0, 1, 1), (0, 10, 8), 900, '#ffb468', 5); cam_at(cam, V3(1.5, -2.8, 3.3) + shake(t, .14, 13), (0, 9, 4.8), 23, -.06)
def street_leap(lt, D, t):   # every shadow in the city
    _under(t, 0, 19); S = swarm(); u = lt / D
    for i in range(120):
        o, k, a, b, c, z = S.o[i]; v = 15 + 7 * b; p = (a * 1.6 + lt * .9) % 1.6; q = p / 1.6; x = (b - .5) * 7; y = -16 + p * v * 1.6
        if k == 'f': S.put(i, 'run', t * 3 + a, ((b - .5) * 9, y, 7 + 5 * c + 6 * q), math.pi, 1.1, -.2); continue
        jump = max(0, q - .45) / .55; S.put(i, 'leap' if jump > 0 else 'run', q * 1.5 if jump > 0 else t * 2.3 + a, (x, y, (1.55 if False else 0) + 13.5 * jump * (1.25 - .3 * jump)), math.pi, .92, -.55 * jump)
    light(0, (-5, -16, 9), (0, 0, 5), 3400, '#ffe2c0', 5); light(1, (6, 14, 12), (0, 4, 8), 5200, '#8a7cff', 5); light(2, (0, 0, 9), (0, 20, 18), 5200, '#9fb4ff', 6); cam_at(cam, V3(-.4, -21 + 2.4 * u, 2.4) + shake(t, .16, 9), (0, 6, 8.6), 19, .04)
def swarm_wide(lt, D, t):    # the big shot: every colour in the city jumps at the giant
    bigcity(); DARK(); look('gloom', 1.0); u = lt / D; g = gkid(0, 84, -4, 0, 80, 'Idle_Loop', t, 1., rim=.6); balance(g, t, 1, .7); g.add_rot('head', x=.1); foot = g.cur.arm.matrix_world @ g.cur.bone('ftR').head; S = swarm()
    for i in range(len(S.o)):
        o, k, a, b, c, z = S.o[i]; an = a * math.tau; r0 = 60 + 90 * b; q = min(1, max(0, u * 1.35 - .35 * c)); st = V3(foot.x + math.cos(an) * r0, foot.y + math.sin(an) * r0 * .8, 6); en = V3(foot.x + math.cos(an) * (13 + 8 * c), foot.y - 8 + math.sin(an) * 22, foot.z - 10 + 52 * b); p = st.lerp(en, q) + UP * 52 * 4 * q * (1 - q) * (.45 + .4 * c); d = en - st; S.put(i, 'run' if k == 'f' else 'leap', t * 3 + a if k == 'f' else q, p, math.atan2(d.x, -d.y), 4.6, -.5 + q)
    light(2, (0, -10, 50), (0, 80, 90), 200000, '#ff9a3c', 20); light(3, (-130, 20, 60), (0, 84, 90), 460000, '#6a5cff', 30); light(0, (40, -40, 20), (0, 30, 50), 90000, '#8ad8ff', 14); cam_at(cam, V3(-14 + 10 * u, -118 + 10 * u, 24) + shake(t, .3, 6), (0, 70, 82), 17, -.03)
def still_not(lt, D, t):     # still not enough: all of them pushing, and it comes down
    f = _under(t, 1.7 * ease(lt / D), 15.6); S = swarm()
    for i in range(130):
        o, k, a, b, c, z = S.o[i]; an = a * math.tau; tr = .12 * nz(t + i, 5, 14)
        if k == 'f': S.put(i, 'run', t * 3.4 + a, (math.cos(an) * (12 + 5 * b), 20 + math.sin(an) * 20, 13 - 1.7 * ease(lt / D) + 8 * c), an + math.pi / 2, 1.2)
        else: s = -1 if i % 2 else 1; S.put(i, 'push', 0, (s * (4.6 + 5.0 * b) + tr, 3 + 34 * c, 9.8 + 2.6 * a - 1.2 * ease(lt / D)), math.pi if c < .5 else 0, 1.15)
    burst('sn', '#8a3a4e', 40, plain=True, size=(.2, .8)).set((0, 6, 13), lt, 7, 14, floor=.1); light(0, (-10, -16, 12), (0, 8, 14), 7000, '#ffe2c0', 5); light(1, (14, 18, 12), (0, 14, 14), 9000, '#8a7cff', 5); light(2, (0, -4, 4), (0, 16, 15), 4200, '#ffb468', 6); cam_at(cam, V3(1.0 - lt * .8, -23, 6.2) + shake(t, .24, 12), (0, 10, 14.6), 17.5, .05)
def dax_barrel(lt, D, t):    # only one was left
    city(); DARK(); look('gloom', 1.15); barrels(); u = ease(lt / D); k = stand(kid('dax'), .30, 1.75, -.05, 'Crouch_Idle_Loop', t, .72, mood='terror', mouth='small', look=(round(.8 * math.sin(lt * 4.5), 1), -.2)); k.add_rot('head', x=-.12, z=.04 * nz(t, 1, 18)); h = H(k); d = tinydrag(h.x + 1.15, h.y + .8, -.1 + .04 * nz(t, 2, 22), .1, .30, t, fold=1., yaw=.4 * math.sin(lt * 3), flap=0, jaw=.05); light(0, (-3, -6, 5), (0, 1, 2.2), 420, '#ffe2bc', 3); light(1, (4, 6, 5), (0, 2, 2.4), 760, '#a45cff', 2); light(2, (-4, 6, 5), (0, 2, 2.4), 460, '#5a8cff', 2); cam_at(cam, V3(-.6 + .5 * u, -7.4 + 1.8 * u, 3.0), (.35, 1, 2.35), 31, .03, fstop=3.4, focus=8.4 - 1.8 * u)
def dax_me(lt, D, t):        # Me?
    city(); DARK(); look('gloom', 1.15); k = stand(kid('dax'), 0, 0, .05, t=t, mood='terror', mouth=talk(t, 'D', 'o'), look=(0, 0)); aim(k, 'uaR', (-.4, -.3, -.8)); aim(k, 'faR', (.55, -.7, .55)); k.add_rot('head', x=-.06, z=.06 * nz(t, 1, 14)); keyrim(k, 280, 640, '#ffe6d0', '#a45cff', 1); light(2, H(k) + V3(-3.2, 2.4, 1), H(k), 420, '#5a8cff', 2); cu(k, 4.9 - lt * .8, .1, -.1, 42, .4, 1.8, .03, shake(t, .04, 8))
def dax_points(lt, D, t):    # have you seen the size of it?
    f = _under(t, 0, 17); k = stand(kid('dax'), -.4, -3.4, .22, t=t, mood='shock', mouth=talk(t, 'D', 'open'), look=(0, round(-.4 * (math.sin(lt * 6) > 0), 1))); s = .08 * math.sin(lt * 15); aim(k, 'uaL', (.55, .2 + s, 1)); aim(k, 'faL', (.25, .3, 1)); aim(k, 'uaR', (-.8, -.3, -.25 + s)); aim(k, 'faR', (-.6, -.9, .5)); d = tinydrag(-1.75, -2.6, 0, .3, .30, t, fold=1., yaw=-.3, pitch=-.5, jaw=.4); h = H(k); light(0, h + V3(-2.6, -5, 1.8), h, 420, '#ffe6d0', 3); light(1, h + V3(3.2, 3, 2), h, 720, '#a45cff', 2); light(4, (-14, -12, 6), (0, 16, 17), 8000, '#ffb468', 6); light(3, (14, 34, 10), (0, 22, 17), 8000, '#8a7cff', 6); light(2, (0, -4, 6), (0, 12, 16), 1600, '#9fb4ff', 6); cam_at(cam, V3(-.2, -12.4 + lt * .5, 1.2) + shake(t, .05, 7), (0, 2, 6.6), 19.5, -.03)
def please(lt, D, t):        # Dax. Please. The leg gives way
    night_arena(t, 'gloom', 1.15); a = ease((lt - .75) / .75); k = stand(kid('milo'), 0, 0, 0, t=t, mood='sad', mouth=talk(t, 'M', 'small'), look=(.2, 0)); balance(k, t, 1, 1.6, tip=.35 * a); k.no_shadow(); h = H(k); light(0, h + V3(-2.4, -5, 1.6), h, 330, '#ffe6c8', 3); light(1, h + V3(3, 3, 2), h, 620, '#a45cff', 1.8); light(2, h + V3(-3, 3, 2), h, 460, '#ff9a40', 1.8); cu(k, 5.6 - lt * .9, .1, -.1, 40, .4, 2., .16 * a, shake(t, .03 + .05 * a, 9))
def tiny_up(lt, D, t):       # the smallest shadow in the city flies up to the toe
    f = _under(t, 1.0 + .6 * lt, 15.6); u = ease(lt / D); x, y, z = lerp(-3.4, -1.1, u), lerp(-9.5, -1.7, u), lerp(8.2, 14.9, u) + .5 * math.sin(lt * 9); d = tinydrag(x, y, z, math.pi - .5, .34, t, flap=.75 * math.sin(t * 34), pose=((0, 0, 0), (.2, .8, .9), (-.2, .9, 1.9), (0, .2, 2.7), (0, -1.2, 2.9)), yaw=.2 * math.sin(lt * 8), pitch=-.2); motes('v', 'violet').set((x, y, z - 1.5), (.9, .9, 2), t * 2, .13, .5); light(0, (-6, -14, 12), (0, 0, 14), 3200, '#ffe6d0', 4); light(1, (8, 6, 12), (x, y, z), 2600, '#a45cff', 3); light(2, (0, -6, 6), (0, 10, 16), 3200, '#ffb468', 6); cam_at(cam, V3(-4.6 + 1.2 * u, -17.5 + 3.0 * u, 11.6), (-1.0, 0, 14.6), 23, .05)
def tiny_eyes(lt, D, t):     # it closed its eyes
    f = _under(t, 1.6, 15.6); a = 1 - ease((lt - .30) / .22); tr = .02 * nz(t, 1, 24); d = tinydrag(0 + tr, -5.2, 12.6 + .12 * math.sin(lt * 9), .25, .5, t, flap=.6 * math.sin(t * 34), pose=((0, 0, 0), (.2, .8, .9), (-.2, .9, 1.9), (0, .2, 2.7), (0, -1.2, 2.9)), pitch=.12, jaw=.06); dragon_eyes(d, a); light(0, (-2.4, -11, 16), (0, -5.6, 14), 420, '#ffe6f0', 2.5); light(1, (3.4, -3, 16), (0, -5.4, 14), 900, '#a45cff', 2); light(2, (-3.4, -3, 14), (0, -5.4, 14), 700, '#ff9a40', 2); light(3, (0, -8, 5), (0, 8, 15), 3200, '#8a7cff', 6); cam_at(cam, V3(1.2 - .4 * lt, -10.6 + lt * .7, 13.5), (.05, -5.5, 13.75), 33, -.03, fstop=2.6, focus=4.8)
def bite(lt, D, t):          # and bit one toe
    f = _under(t, 1.9, 15.6); T0 = .30; u = ease(lt / T0); a = lt - T0; y = lerp(-6.4, -1.5, u); d = tinydrag(-.5, y, 11.7, math.pi - .35, .5, t, flap=.6 * math.sin(t * 34) if a < 0 else .1, pose=((0, 0, 0), (.2, .8, .9), (-.2, .9, 1.9), (0, .2, 2.7), (0, -1.2, 2.9)), pitch=-.05, jaw=.9 if a < 0 else .12); dragon_eyes(d, 0); shockring('bt', '#c890ff', (-.4, -.6, 13.4), a / .45, 9); burst('bt', COL['violet'], 44, 8., (.06, .22)).set((-.4, -.9, 13.4), a, 7, 8, floor=-9); light(0, (-6, -12, 16), (0, -1, 13), 2400, '#ffe6f0', 3); light(1, (6, -4, 16), (0, -1, 13), 2600, '#a45cff', 3); light(2, (0, -8, 6), (0, 8, 15), 3600, '#ffb468', 6); cam_at(cam, V3(4.2 - .4 * lt, -11.0, 13.0) + hit(t, t - lt + T0, .45), (-.1, .4, 14.0), 26, .06, fstop=5, focus=10)
def bite_wide(lt, D, t):     # the smallest beast against the biggest: light runs up the leg
    bigcity(); DARK(); look('gloom', 1.0); g = gkid(0, 84, -4, 0, 80, 'Idle_Loop', 1., 1., rim=.6 + 3.2 * math.exp(-lt * 2.6)); balance(g, t, 1, .7 * math.exp(-lt * 6)); foot = g.cur.arm.matrix_world @ g.cur.bone('ftR').head; S = swarm()
    for i in range(len(S.o)):
        o, k, a, b, c, z = S.o[i]; an = a * math.tau; en = V3(foot.x + math.cos(an) * (13 + 8 * c), foot.y - 8 + math.sin(an) * 22, foot.z - 10 + 52 * b); S.put(i, 'run' if k == 'f' else 'leap', .4, en, an, 4.6, .4)
    shockring('bw', '#c890ff', (foot.x, foot.y - 6, foot.z), lt / .7, 120); bpy.data.materials['giantk'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (*hexrgb('#b070ff' if lt < .5 else '#ff9a3c'), 1); light(2, (0, -10, 50), (0, 80, 90), 200000, '#ff9a3c', 20); light(3, (-130, 20, 60), (0, 84, 90), 460000, '#6a5cff', 30); light(0, foot + V3(0, -30, 0), foot, 90000 * math.exp(-lt * 2), '#c890ff', 10); cam_at(cam, V3(4 - 5 * lt, -114, 22) + hit(t, t - lt, 1.6, 5), (0, 70, 82), 17, .02)
def froze_milo(lt, D, t):    # and I froze: mid-fall, everything still
    night_arena(t, 'gloom', 1.05); k = stand(kid('milo'), 0, 0, 0, t=1.0, mood='shock', mouth='o', look=(0, 0)); k.face(blink=0.); balance(k, 1.0, 1, 1.4, tip=.42); k.no_shadow(); motes('fz', 'violet').set((0, 0, .4), (2.6, 2, 4.6), 3.3, .085, 0.); h = H(k); light(0, h + V3(-2.4, -5, 1.6), h, 330, '#e8e0ff', 3); light(1, h + V3(3, 3, 2), h, 900, '#a45cff', 1.8); light(2, h + V3(-3, 3, 2), h, 700, '#1fd6c4', 1.8); an = -.35 + .7 * lt / D; cam_at(cam, (math.sin(an) * 8.2, -math.cos(an) * 8.2, 1.7), (0, -.1, 2.35), 30, -.05)
def froze_gap(lt, D, t):     # a boot's width above the roofs
    _under(1., 2.3, 15.6); S = swarm()
    for i in range(110):
        o, k, a, b, c, z = S.o[i]; an = a * math.tau
        if k == 'f': S.put(i, 'run', a, (math.cos(an) * (12 + 5 * b), 20 + math.sin(an) * 20, 12 + 8 * c), an + math.pi / 2, 1.2)
        else: s = -1 if i % 2 else 1; S.put(i, 'push', 0, (s * (4.6 + 5.0 * b), 3 + 34 * c, 8.4 + 2.6 * a), math.pi if c < .5 else 0, 1.15)
    motes('fz', 'violet').set((0, 4, 6), (9, 10, 9), 3.3, .16, 0.); light(0, (-10, -16, 12), (0, 8, 14), 6000, '#ffe2c0', 5); light(1, (14, 18, 12), (0, 14, 14), 9000, '#a45cff', 5); light(2, (0, -4, 4), (0, 16, 15), 3600, '#1fd6c4', 6); u = lt / D; cam_at(cam, (-5 + 2.4 * u, -17.5, 11.4), (0, 8, 12.8), 22, .03)
def _flame(n, r, h, c, e):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1); o = bpy.context.object; o.name = n
    for v in o.data.vertices: z = v.co.z; k = 1 - .62 * max(0, z) ** 1.2; v.co = (v.co.x * r * k, v.co.y * r * k, z * h * (1.5 if z > 0 else .7))
    [setattr(p, 'use_smooth', True) for p in o.data.polygons]; o.data.materials.append(nosamp(glow(n, c, e))); return o
def match_(lt, D, t):        # now!
    night_arena(t, 'deep', .5); a = ease((lt - .1) / .1); w = stand(kid('wick'), 0, 0, 0, t=t, mood='angry', mouth=talk(t, 'W', 'open'), look=(0, 0)); aim(w, 'uaR', (-.5, -.8, .15)); aim(w, 'faR', (.3, -.45, .85)); bpy.context.view_layer.update(); hw = w.cur.arm.matrix_world @ w.cur.bone('hR').tail; need('match', lambda: (setattr(rbox('mst', .05, .05, .5, .01, mat('mst', '#e8c890', .8), 1), 'location', (0, 0, .25)), _flame('mfl', .105, .30, '#ff9a20', 7.), _flame('mf2', .06, .17, '#fff0b0', 16.))); [setattr(o, 'scale', (1, 1, 1)) for o in ()]
    for o in REG['match'][1].objects: z = {'mst': .25, 'mfl': .62, 'mf2': .57}[o.name.split('.')[0]]; o.location = hw + V3(0, -.05, z); o.hide_render = o.name.startswith('mf') and a <= 0; o.scale = (1 + .15 * nz(t, 3, 14), 1, 1 + .3 * nz(t, 4, 12)) if o.name.startswith('mf') else (1, 1, 1)
    h = H(w); f = a * (1 + .12 * nz(t, 6, 14)); light(0, hw + V3(.1, -.9, 1.3), h, 95 * f, '#ffb050', .6); light(1, h + V3(3.2, 3, 2), h, 360, '#7a6cff', 2); light(2, h + V3(-3, -5, 1), h, 60 + 90 * f, '#ffc070', 3); cu(w, 5.6 - lt * .6, .0, .05, 36, .0, 2., .02, shake(t, .04, 8))
def wick_light(lt, D, t):    # light everything!
    night_arena(t, 'gloom', .9); w = stand(kid('wick'), 0, 0, .1, 'Idle_Rail_Call', t, mood='angry', mouth=talk(t, 'W', 'open')); aim(w, 'uaR', (-.45, -.2, 1)); aim(w, 'faR', (-.1, -.25, 1)); h = H(w); light(0, h + V3(-1.6, -2.4, 2.4), h, 200, '#ffb050', 1); light(1, h + V3(3.2, 3, 2), h, 620, '#7a6cff', 2); light(2, h + V3(-3, 3, 1.4), h, 620, '#ff9a40', 2); cam_at(cam, V3(.3, -8.0 + lt * 1.5, 1.4) + shake(t, .07, 9), (0, 0, 3.0), 30, .05, fstop=3)
def one_lamp(lt, D, t):      # one lamp
    city(); lampwave(-50); look('deep', .65); g = ease((lt - .1) / .12); need('hlamp', lambda: s1._streetlamp()); bpy.data.materials['hl_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .05 + 15 * g; light(0, (1.6, -.4, 5.4), (0, 3, 0), 700 * g, '#ffb850', .7); light(1, (1.7, -3.2, 5.8), (1.7, .2, 5), 160 * g, '#ffc870', 1); light(2, (-5, 9, 9), (0, 0, 2), 700, '#6a6cff', 4); cam_at(cam, (.3 + .3 * lt, -7.6 + .9 * lt, 3.2), (1.3, .2, 4.7), 27, .03, fstop=3)
def hundred(lt, D, t):       # a hundred
    city(); u = lt / D; lampwave(4 + 150 * ease(u) , 1e6, (0, -16), .9, 5); look('deep', .7 + .3 * u); light(0, (0, -14, 7), (0, 0, 2), 1500 * u + 200, '#ffb85a', 3); light(1, (0, 14, 9), (0, 26, 2), 3200 * ease(u * 1.4 - .3), '#ffa84a', 5); light(3, (3.9, 0, 6), (0, 4, 2.4), 420 * u, '#ffc890', 1.2); cam_at(cam, V3(.4, -20 + 2 * u, 5.0), (0, 14, 5.4), 20, -.03)
def tenk(lt, D, t):          # ten thousand
    bigcity(); a = need('arena', _arena); a.cheer(0, 0); a.lamps((0,) * 6); u = lt / D; lampwave(12 + 460 * ease(u * .9 + .04) ** 1.25, 1e6, (0, -30), 1.6, 30); look('gloom', .8); light(0, (0, -40, 90), (0, 20, 0), 90000, '#7a6cff', 40); cam_at(cam, V3(0, -210 + 34 * u, 130 + 26 * u), (0, 40, 0), 21, .05 - .07 * u)
def giant_fades(lt, D, t):   # my shadow fell asleep: it fades from the feet up, the eyes last
    bigcity(); lampwave(1e6); look('gold', .95); u = ease(lt / (D * .92)); g = gkid(0, 84, -4, 0, 80, 'Idle_Loop', 1., 1 - ease((lt - .75) / .45), rim=.6, zcut=lerp(-6, 196, u), namp=60, nsc=.05); balance(g, 1., 1 - .8 * ease(lt / 1.2), .4); g.add_rot('head', x=.2 * u); motes('gf', 'amber').set((0, 78, lerp(0, 150, u)), (40, 22, 50), t * 2, 1.7, .5); light(2, (0, -10, 50), (0, 80, 90), 220000, '#ffb050', 20); light(3, (-130, 20, 60), (0, 84, 90), 300000, '#8a6cff', 30); cam_at(cam, V3(0, -114 + 5 * lt, 24), (0, 70, 82), 17)
def milo_falls(lt, D, t):    # Milo finally falls on his backside
    arena(t, 0); lans(); lampwave(1e6); look('gold', 1.05); T0 = .30; u = min(1, lt / T0); a = max(0, lt - T0); k = kid('milo'); k.place(0, .2 * u, 0, .15); k.pose('Sitting_Idle_Loop', t); k.face(mood='shock' if a < .25 else 'calm', mouth='o' if a < .3 else 'grin', look=(0, 0), blink=blink(t)); z = -.86 + 1.5 * (1 - u * u) + .12 * math.exp(-a * 9) * abs(math.sin(a * 22)); k.root.location.z = z
    for s, sx in (('L', 1), ('R', -1)): aim(k, 'th' + s, (sx * .28, -1, .12 + .5 * (1 - u))); aim(k, 'sh' + s, (sx * .12, -1, -.12 + .4 * (1 - u))); aim(k, 'ft' + s, (sx * .2, -.35, .95)); aim(k, 'ua' + s, (sx * .6, .5, -.9 + 1.4 * (1 - u))); aim(k, 'fa' + s, (sx * .35, .25, -1 + 1.6 * (1 - u)))
    burst('mf', '#f3e6cf', 26, plain=True, size=(.06, .22)).set((0, .3, .1), a, 3.4, 8, .04); keyrim(k, 300, 520, '#ffe9cc', '#ff9a50', 1); cam_at(cam, V3(.7, -7.4 + lt * .4, 1.5) + hit(t, t - lt + T0, .12), (0, -.3, 1.35), 32, .02, fstop=3)
def _bed(t, k=1., warm=1.):
    room(); lampwave(1e6); look('room', 1.); L = lant(); L.location = (-1.15, 1.6, 1.98); L.scale = (1.15,) * 3; L.rotation_euler = (0, 0, .3); f = k * (1 + .04 * nz(t, 7, 6)); bpy.data.materials['ln_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 8 * f + .01; light(0, (-2.6, -3.4, 4.8), (1.4, 1.5, 2.8), 420 * f, '#ffb866', 1.6); light(1, (-1.1, .5, 3.4), (.6, 0, 2.6), 130 * f, '#ffa848', .7); light(2, (4.5, -5, 6), (.5, 0, 2.6), 90 * f + 14, '#8a8cff', 3)
def _wall(t, a, x=2.35, s=2.55, open_=0., f=9., mood_dark=1.):
    """Milo's shadow on the bedroom wall: his own body, flat and brown"""
    g = gkid(x, 2.84, -.35, .35, s, 'Idle_Loop', t, 0., rim=0., flat=.012); b = bpy.data.materials['giantk'].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.115, .052, .036, 1) if mood_dark >= 1 else (.02, .012, .02, 1)
    for (p, q), sx in g.eyes: p.hide_render = q.hide_render = True
    return g
def _walleyes(g, o, look_=(0, 0)):
    E = need('weyes', lambda: [(lambda j: (j, [setattr(q, 'parent', j) or q for q in (_eyem(.42, sx, 'gk_eye'), _eyem(.42, sx, 'slit2', .06))], sx))(joint('wej', None, (0, 0, 0))) for sx in (-1, 1)]); h = H(g)
    for j, (a, b), sx in E: j.location = (h.x + sx * .26 * 1.0, 2.70, h.z - .02); j.scale = (1, 1, max(.01, o)); b.location = (look_[0], -.02, 0)
def _eyem(w, sx, mt, wd=None):
    m = nosamp(glow('gk_eye', '#ffae1c', 6.)) if mt == 'gk_eye' else mat('gk_slit', '#000000', .9); kx = w * .42 if wd is None else wd * .5; kz = .085 if wd is None else .07; vs = [(math.cos(a) * kx, 0, (math.sin(a) * kz * (1 - .5 * math.cos(a) ** 2) + math.cos(a) * sx * .05) if wd is None else math.sin(a) * kz) for a in [i / 40 * math.tau for i in range(40)]]; me = bpy.data.meshes.new('we'); me.from_pydata(vs, [], [list(range(40))]); me.materials.append(m); o = bpy.data.objects.new('we', me); sc.collection.objects.link(o); return o
def _mroom(t, **f): k = stand(kid('milo'), .1, .2, .62, t=t, **f); k.no_shadow(); return k
def room_wide(lt, D, t):     # that night
    _bed(t); k = _mroom(t, mood='calm', look=(.2, .1)); _wall(t, 0); u = ease(lt / D); cam_at(cam, (.2 - .3 * u, -13.2 + 2.0 * u, 3.6), (.2, 1, 3.7), 26, fstop=6, focus=12)
def room_shadow(lt, D, t):   # I had a normal shadow
    _bed(t); a = ease((lt - .25) / .4); k = _mroom(t, mood='shock' if lt < .8 else 'calm', mouth='closed' if lt < .8 else 'grin', look=(round(.8 * a, 1), 0)); k.add_rot('head', y=.38 * a); g = _wall(t, 0); g.add_rot('head', y=.38 * a); u = lt / D; cam_at(cam, (.9, -8.6 + .7 * u, 3.3), (1.15, 1, 3.25), 29, fstop=4.5, focus=8.6)
def room_wave(lt, D, t):     # I waved
    _bed(t); a = ease(lt / .25); k = _mroom(t, mood='calm', mouth='grin', look=(.7, 0)); k.add_rot('head', y=.3); waving(k, lt, a, 9); g = _wall(t, 0); g.add_rot('head', y=.3); waving(g, lt - .07, a, 9, .7); h = H(k); cam_at(cam, h + V3(-.35, -7.6 + .3 * lt, .25), h + V3(.55, 0, .30), 27, .02, fstop=4)
def wall_wave(lt, D, t):     # so did it
    _bed(t); k = _mroom(t, mood='calm', look=(.7, 0)); waving(k, lt + .9, 1, 9); g = _wall(t, 0); g.add_rot('head', y=.3); waving(g, lt + .83, 1, 9, .7); u = lt / D; cam_at(cam, (1.9, -7.2 + .8 * u, 3.4), (2.0, 2, 3.75), 27, -.02, fstop=5, focus=9.4)
def room_stop(lt, D, t):     # I stopped
    _bed(t); a = 1 - ease((lt - .12) / .35); q = ease((lt - .95) / .3); k = _mroom(t, mood='calm' if lt < .95 else 'shock', mouth='grin' if lt < .9 else 'closed', look=(round(.4 + .5 * q, 1), 0)); k.add_rot('head', y=.2 + .25 * q); waving(k, lt + 2.1, a, 9 * a + .01); g = _wall(t, 0); g.add_rot('head', y=.3); waving(g, lt + 2.03, 1, 9, .7); h = H(k); cam_at(cam, h + V3(.6 + .1 * lt, -5.6, .1), h + V3(.4 + .25 * q, 0, -.15), 34, .02, fstop=2.2 if lt < 1 else 3.6)
def wall_still(lt, D, t):    # it didn't
    f = 1 - .5 * ease(lt / D); _bed(t, f); k = _mroom(t, mood='shock', look=(.9, 0)); k.add_rot('head', y=.5); g = _wall(t, 0); g.add_rot('head', y=.3); waving(g, lt + 3.6, 1, 9 - 3 * lt / D, .7); u = ease(lt / D); cam_at(cam, (1.7, -7.0 + 2.2 * u, 3.4), (2.0, 2, 3.8), 27 + 3 * u, -.02 - .03 * u, fstop=5, focus=9.2 - 2.0 * u)
def wall_eyes(lt, D, t):     # don't move
    o = ease((lt - .02) / .3); f = .42 - .2 * o; _bed(t, f if lt < 1.0 else f * math.exp(-(lt - 1.0) * 12)); k = _mroom(t, mood='terror', look=(.9, 0)); k.add_rot('head', y=.5); g = _wall(t, 0, mood_dark=0); aim(g, 'uaR', (-.62, -.25, .45), 1 - ease(lt / .5)); aim(g, 'faR', (-.2, -.22, 1), 1 - ease(lt / .5)); _walleyes(g, o); u = ease(lt / D); cam_at(cam, (1.9, -4.6 + 2.0 * u, 3.7), (2.2, 2, 4.35), 30 + 5 * u, -.05, fstop=5, focus=7)
    if lt > 1.35: look('dark', 0., 0.); [setattr(a, 'hide_render', True) for a in AR]
def black_(lt, D, t): look('dark', 0., 0.)

def cover_shot(lt=0, D=1, t=1.):
    city(); DARK(); look('gloom', 1.35); gfoot(0, 13, 11.2, .06, .16, 0, .82); k = stand(kid('milo'), 0, -8.5, .1, t=t, mood='terror', mouth='o', look=(0, -.6)); balance(k, 1.3, 1, 1.2); k.add_rot('head', x=-.05); h = H(k); light(0, h + V3(-2.6, -5.5, 1.6), h, 520, '#fff0dc', 3); light(1, h + V3(3.2, 3, 2.2), h, 760, '#ff9a40', 2); light(2, h + V3(-3.2, 3, 2.2), h, 620, '#8a6cff', 2); light(3, (-12, -12, 5), (0, 8, 12), 9000, '#ffb468', 6); light(4, (13, 26, 8), (0, 14, 12), 9000, '#8a7cff', 6); cam_at(cam, (.3, -18.2, 1.3), (0, 0, 5.2), 21)

W0 = lambda i: S_(i) - .05
SH = [(0, one_leg), (.56, foot_over), (1.25, eyes_again), (W0(1), recap), (W0(2), lights_out), (W0(3), stands_up), (W0(4), dax_runs), (W0(5), alone), (W0(6), wave_cu), (W0(7), giant_waves), (W0(8), wind_street), (S_(8) + .82, lamps_top),
      (W0(9), boot_back), (W0(10), tower_crush), (W0(11), turn_run), (W0(12), foot_lifts), (W0(13), wick_comes), (S_(13) + .72, freeze_leg), (W0(14), sole_sky), (S_(14) + 1.2, wick_low), (W0(15), tilt_head), (S_(15) + .92, giant_tilt), (W0(16), wick_tells), (W0(17), baby), (S_(17) + 1.22, sun_gone),
      (W0(18), first_lamp), (S_(18) + .92, lamps_spread), (W0(19), giant_sleeps), (W0(20), milo_hurt), (W0(21), wick_quiet), (W0(22), knee), (S_(22) + .62, roofs_rattle), (W0(23), idea), (W0(24), rule_flash), (S_(24) + 1.42, eyes_wide_idea), (W0(25), shout), (W0(26), turn_around),
      (W0(27), wolf_roof), (W0(28), wolf_bite), (W0(29), bear_heel), (W0(30), bear_knees), (W0(31), street_leap), (S_(31) + .82, swarm_wide), (W0(32), still_not), (W0(33), dax_barrel), (W0(34), dax_me), (S_(34) + 1.0, dax_points), (W0(35), please), (W0(36), tiny_up), (S_(36) + 1.05, tiny_eyes), (W0(37), bite), (S_(37) + .98, bite_wide),
      (W0(38), froze_milo), (S_(38) + 1.12, froze_gap), (W0(39), match_), (S_(39) + .62, wick_light), (W0(40), one_lamp), (W0(41), hundred), (W0(42), tenk), (W0(43), giant_fades), (E_(43) + .02, milo_falls), (W0(44), room_wide), (W0(45), room_shadow), (W0(46), room_wave), (W0(47), wall_wave), (W0(48), room_stop), (W0(49), wall_still), (W0(50) - .1, wall_eyes)]
SH = [(round(s * FPS) / FPS, f) for s, f in SH]; s1.SH = SH; _clear = s1.clear
def clear():
    _clear(); s1.kid; lampwave(1e6)
    if 'gkid' in REG: b = bpy.data.materials['giantk'].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.004, .003, .010, 1); b.inputs['Emission Color'].default_value = (*hexrgb('#ff9a3c'), 1)
    if 'ywick' in REG and not getattr(REG['ywick'][0], '_sh', True): REG['ywick'][0]._sh = True
def shot_at(t):
    k = max(i for i in range(len(SH)) if SH[i][0] <= t + 1e-6); return k, SH[k][0], SH[k + 1][0] if k + 1 < len(SH) else DUR
def frame(f):
    t = f / FPS; k, t0, t1 = shot_at(t); clear(); SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k
if __name__ == '__main__':
    c = sys.argv[1]; end = lambda i: SH[i + 1][0] if i + 1 < len(SH) else DUR
    if c == 'shots':
        for i, (s, f) in enumerate(SH): print(i, round(s, 2), round(end(i) - s, 2), f.__name__)
        d = sorted(end(i) - s for i, (s, f) in enumerate(SH)); print('shots', len(SH), 'median', round(d[len(d) // 2], 2), 'longest', round(d[-1], 2), 'frames', FR, 'dur', DUR)
    if c == 'cover': clear(); cover_shot(); sc.render.filepath = os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True)
    if c == 'still': frame(round(float(sys.argv[2]) * FPS)); sc.render.filepath = os.path.abspath(sys.argv[3]); bpy.ops.render.render(write_still=True)
    if c == 'sheet':
        os.makedirs(sys.argv[3], exist_ok=True)
        for i in parse(sys.argv[2]):
            for u in [float(x) for x in sys.argv[4].split(',')]:
                a = time.time()
                try: frame(min(FR - 1, round((SH[i][0] + (end(i) - SH[i][0] - .05) * u) * FPS)))
                except Exception as e: import traceback; print('ERR', i, SH[i][1].__name__, traceback.format_exc()[-500:], flush=True); break
                b = time.time(); sc.render.filepath = os.path.join(os.path.abspath(sys.argv[3]), 's%02d_%02d.jpg' % (i, u * 100)); bpy.ops.render.render(write_still=True); print('SHEET', i, SH[i][1].__name__, u, 'set', round(b - a, 1), 'render', round(time.time() - b, 1), flush=True)
    if c == 'render':
        st = int(sys.argv[3]) if len(sys.argv) > 3 else 1; fd = os.environ.get('FDIR', os.path.join(OUT, 'frames')); os.makedirs(fd, exist_ok=True)
        for i in parse(sys.argv[2]):
            for f in range(round(SH[i][0] * FPS), min(round(end(i) * FPS), FR), st):
                fn = os.path.join(fd, 'f%05d.jpg' % f)
                if os.path.exists(fn): continue
                try: os.close(os.open(fn + '.lock', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
                b = time.time(); frame(f); sc.render.filepath = fn + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fn + '.tmp.jpg', fn); os.remove(fn + '.lock'); print('FRAME', f, 'shot', i, round(time.time() - b, 1), 's', flush=True)
