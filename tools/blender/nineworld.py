# nineworld: sets, cast and paint look of NINE PEOPLE (Parts 1 to 3). Framework (lazy sets, lights, cameras, mocap kids) from shadow01.py and shadowkit.py.
# The painted world is real 3D standing behind its frame (y > 0); an oil-paint filter in the compositor touches only what lies behind the wall, or people marked as painted.
import sys, os, math, json, random, wave; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bpy
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import shadowkit as sk, bkit, shadow01 as s1
globals().update({k: v for k, v in vars(s1).items() if not k.startswith('__')})
from shadowkit import T
FONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; TEXD = os.path.join(ROOT, 'build', 'nine_tex'); os.makedirs(TEXD, exist_ok=True)

def load_part(n):
    """timing, words and loudness of one part; returns the names a part file needs"""
    out = os.path.join(ROOT, 'build', 'nine%d' % n); tm = json.load(open(os.path.join(out, 'timing.json'))); w = wave.open(os.path.join(out, 'voice_cut.wav')); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    s1.TM, s1.LN, s1.DUR = tm, tm['lines'], tm['dur']; s1.FR = int(math.ceil(tm['dur'] * FPS)); s1.ENV = np.sqrt(np.convolve(a ** 2, np.ones(2400) / 2400, 'same'))[::480]
    return dict(OUT=out, TM=tm, LN=tm['lines'], DUR=tm['dur'], FR=s1.FR, S_=lambda i: tm['lines'][i]['s'], E_=lambda i: tm['lines'][i]['e'], W0=lambda i: max(0, tm['lines'][i]['s'] - .05))
def talk(t, who, rest='closed', only=None):
    L = next((l for l in s1.LN if l['who'] == who and (only is None or l['i'] in only) and l['s'] - .03 <= t <= l['e'] + .03), None)
    if not L: return rest
    e = venv(t); return 'wide' if e > .2 else 'open' if e > .1 else 'small' if e > .035 else 'closed'

# ---------------------------------------------------------------- acting helpers (as in Parts 2 and 3 of the shadow story)
def aim(k, key, d, w=1.):
    bpy.context.view_layer.update(); pb = k.cur.bone(key); M = pb.matrix.copy(); h = M.translation.copy(); a = (M.to_3x3() @ Vector((0, 1, 0))).normalized(); b = Vector(d).normalized()
    if w < 1: b = a.lerp(b, w).normalized()
    pb.matrix = T(h) @ a.rotation_difference(b).to_matrix().to_4x4() @ T(-h) @ M
def crouch(k, t, lean=.42, look=.06): k.pose('Crouch_Idle_Loop', t); aim(k, 'chest', (0, -lean, 1)); aim(k, 'head', (0, -look, 1))   # hiding low, face up
def seat(k, z): bpy.context.view_layer.update(); k.root.location.z += z - (k.cur.arm.matrix_world @ k.cur.bone('hips').head).z
def hand(k, s='R'): bpy.context.view_layer.update(); return k.cur.arm.matrix_world @ k.cur.bone('h' + s).tail
def arm(k, s, up, fo, w=1.): c = lambda d: V3(d[0], -d[1], d[2]); aim(k, 'ua' + s, c(up), w); aim(k, 'fa' + s, c(fo), w)   # directions in the kid's own frame, whichever way it is turned: x to its left (screen right when it faces us), y forward, z up
def trio(h, a, b, c, ca='#fff0dc', cb='#7a9cff', cc='#ffc070', s=1.): light(0, h + V3(-2.6, -5, 1.8) * s, h, a, ca, 3 * s); light(1, h + V3(3.2, 3, 2.2) * s, h, b, cb, 1.8 * s); light(2, h + V3(-3.2, 3, 2.0) * s, h, c, cc, 1.8 * s)
def P(o, r, c, rot=(0, 0, 0)): o.parent = r; o.location = c; o.rotation_euler = rot; return o
def visible(o, v):
    for q in [o, *o.children_recursive]: q.hide_render = not v

# ---------------------------------------------------------------- compositor: bloom + oil paint
MASK = {}
PT = float(os.environ.get('PT', 3.2)) * sc.render.resolution_x / 648
def _paintcomp():
    ng = sc.compositing_node_group; rl = next(n for n in ng.nodes if n.bl_idname == 'CompositorNodeRLayers'); vl = sc.view_layers[0]; vl.use_pass_position = True; vl.use_pass_object_index = True; N = ng.nodes.new; L = ng.links.new
    ku = N('CompositorNodeKuwahara'); s = ku.inputs
    for k, v in (('Type', 'Anisotropic'), ('Size', PT), ('Uniformity', 3), ('Sharpness', .8), ('Eccentricity', 1.4), ('High Precision', False)):
        if k in s:
            try: s[k].default_value = v
            except Exception as e: print('kuwahara', k, e)
    if hasattr(ku, 'variation'): ku.variation = 'ANISOTROPIC'
    L(rl.outputs['Image'], s['Image']); sp = N('ShaderNodeSeparateXYZ'); L(rl.outputs['Position'], sp.inputs[0])
    M = lambda op, a, b: _m(ng, op, a, b); y = M('GREATER_THAN', sp.outputs[1], .03); ye = M('MULTIPLY', y, 1.); idx = M('GREATER_THAN', rl.outputs['Object Index'], .5); f = M('MAXIMUM', ye, idx); al = M('MAXIMUM', f, 0.); MASK['y'] = ye.node.inputs[1]; MASK['all'] = al.node.inputs[1]; MASK['size'] = s['Size']
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(al, mx.inputs['Factor']); L(rl.outputs['Image'], mx.inputs['A']); L(ku.outputs[0], mx.inputs['B']); L(mx.outputs['Result'], GL.inputs['Image'])
def _m(ng, op, a, b):
    n = ng.nodes.new('ShaderNodeMath'); n.operation = op
    for i, v in enumerate((a, b)):
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: ng.links.new(v, n.inputs[i])
    return n.outputs[0]
def paint(behind=1., full=0., size=1.):
    if not MASK: return      # stories without the oil paint (NOPAINT=1)
    MASK['y'].default_value = behind; MASK['all'].default_value = full; MASK['size'].default_value = PT * size
def painted(k, v=True):   # a person made of paint, also outside the frame
    if getattr(k, '_pt', None) != v:
        for o in k.root.children_recursive: o.pass_index = int(v)
        k._pt = v
    return k

# ---------------------------------------------------------------- materials
def text(s, size, mtl, depth=.012, align='CENTER'):
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.size = size; c.extrude = depth; c.align_x = align; c.align_y = 'CENTER'; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.materials.append(mtl); o = bpy.data.objects.new('txt', c); sc.collection.objects.link(o); return o
def checker(name, a, b2, scale=.5, rough=.16):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; g = nt.nodes.new('ShaderNodeNewGeometry'); c = nt.nodes.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value = scale; mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.pi / 4); mp.inputs['Location'].default_value = (0, 0, .25); nt.links.new(g.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], c.inputs['Vector']); c.inputs['Color1'].default_value = (*hexrgb(a), 1); c.inputs['Color2'].default_value = (*hexrgb(b2), 1)
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .8; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = 2.; nt.links.new(g.outputs['Position'], n.inputs['Vector']); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = .4; r.inputs[2].default_value = .62; r.inputs[3].default_value = .72; r.inputs[4].default_value = 1.08; nt.links.new(n.outputs['Fac'], r.inputs[0]); h = nt.nodes.new('ShaderNodeHueSaturation'); nt.links.new(r.outputs[0], h.inputs['Value']); nt.links.new(c.outputs['Color'], h.inputs['Color']); nt.links.new(h.outputs[0], b.inputs['Base Color']); return m
def glassy(name='glassm', tint=.05, refl=.16):   # clean, shiny glass: mostly see-through, a little mirror
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); a = nt.nodes.new('ShaderNodeBsdfTransparent'); a.inputs[0].default_value = (1 - tint, 1 - tint * .5, 1, 1); g = nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .02; x = nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = refl; nt.links.new(a.outputs[0], x.inputs[1]); nt.links.new(g.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0]); return m
def imgmat(name, im, emit=.9):
    """a painted picture (PIL image) as a softly glowing surface"""
    fn = os.path.join(TEXD, name + '.png'); im.save(fn); m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(fn, check_existing=False); nt.links.new(t.outputs[0], b.inputs['Base Color']); nt.links.new(t.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit; b.inputs['Roughness'].default_value = .9; m.cycles.emission_sampling = 'NONE'; return m
def card(name, m, w, h):   # upright picture, face to -y, centred
    me = bpy.data.meshes.new(name); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name='u'); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
gold = lambda: mat('goldm', '#e0a63c', .3, 1.); gold2 = lambda: mat('goldm2', '#b87a22', .38, 1.); cream = lambda: mat('creamm', '#efe2c8', .6); wallm = lambda: mat('wallm', '#2c6078', .82); wall2 = lambda: mat('wallm2', '#1f4256', .7); wood = lambda: mat('woodm', '#7a4a2c', .5); wood2 = lambda: mat('woodm2', '#54301e', .55); badgem = lambda: mat('badgem', '#ffc93c', .32, .25, '#ffb020', .22); steel = lambda: mat('steelm', '#c2cad8', .26, 1.); steel2 = lambda: mat('steelm2', '#8d97aa', .34, 1.); bone = lambda: mat('bonem', '#f3e9d2', .6); blackm = lambda: mat('blackm', '#17151f', .4); redm = lambda: mat('redm', '#b3202c', .75)
def curve(pts, r, mtl, name='cv', closed=False):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; c.resolution_u = 2; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for q, p in zip(s.points, pts): q.co = (*p[:3], 1); q.radius = p[3] if len(p) > 3 else 1
    s.use_cyclic_u = closed; c.use_fill_caps = True; c.materials.append(mtl); o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); return o
def torus(R, r, mtl, n=40, m=10): bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=n, minor_segments=m); o = bpy.context.object; o.data.materials.append(mtl); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o

# ---------------------------------------------------------------- the cast
_hl = sk.hair_locks
def hair_locks(style, w, h, seed=3, wind=.25):
    r = random.Random(seed); L = []; x2, z2 = w / 2, h / 2; add = lambda x, y, z, d, l, dr, sp=.03, cu=0.: L.append(((x, y, z), d, l, dr, sp, cu + r.uniform(-.12, .12)))
    if style == 'cap':        # short tousled hair pushed out from under a cap
        for i in range(8): u = i / 7 * 2 - 1; add(u * x2 * .9, -x2 * .87, z2 - .055, (u * .35 + .15, -.55, -.55), r.uniform(.075, .11), .5, .034, .25)
        for s in (-1, 1):
            for row, zz in enumerate((z2 - .08, z2 - .15)):
                for i in range(6): add(s * (x2 + .004), (-.62 + i * .27) * x2, zz, (s * .5, .1, -.45 - row * .2), r.uniform(.12, .17), .4, .034, .2 * s)
        for row, zz in enumerate((z2 - .08, z2 - .17, z2 - .25)):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .93, zz, (u * .25, .5, -.35 - row * .2), r.uniform(.13, .19), .5, .038)
    elif style == 'caplong':  # chin-length hair out of a cap, longer at the back
        for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .9, -x2 * .87, z2 - .05, (.35 * u + .2, -.5, -.6), r.uniform(.08, .12), .6, .034, .2)
        for s in (-1, 1):
            for row in range(3):
                for i in range(6): add(s * (x2 + .006), (-.6 + i * .29) * x2, z2 * (.7 - row * .36), (s * .22, .02, -1.), r.uniform(.22, .30), .1, .036, -.3 * s)
        for row in range(4):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .93, z2 * (.7 - row * .36), (u * .12, .25, -1.), r.uniform(.24, .32), .1, .038, .1)
    elif style == 'afro':
        for i in range(150): a = r.uniform(0, math.tau); b = r.uniform(-.25, 1.45); d = (math.cos(a) * math.cos(b), math.sin(a) * math.cos(b) * .95 + .12, math.sin(b)); add(d[0] * x2 * .95, max(-x2 * .7, d[1] * x2 * .95), z2 * .55 + d[2] * z2 * .5, d, r.uniform(.16, .2), .0, .05, r.uniform(-.8, .8))
    elif style == 'mutton':   # sideburns and back only
        for s in (-1, 1):
            for row in range(4):
                for i in range(4): add(s * x2 * .99, (-.7 + i * .2) * x2, z2 * (.5 - row * .34), (s * .5, -.25, -.7), r.uniform(.09, .13), .3, .032, .4 * s)
        for row in range(3):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .93, z2 * (.6 - row * .4), (u * .2, .4, -.5), r.uniform(.1, .15), .4, .036)
    elif style == 'wild':     # the painter: white hair standing out under a beret
        for s in (-1, 1):
            for row in range(4):
                for i in range(6): add(s * x2 * .99, (-.55 + i * .26) * x2, z2 * (.66 - row * .32), (s * .85, .15, .25 - row * .25), r.uniform(.16, .25), .3, .034, .6 * s)
        for row in range(4):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .9, z2 * (.66 - row * .32), (u * .5, .7, .2 - row * .25), r.uniform(.16, .24), .4, .036, .5)
    elif style == 'neat':     # a tidy side parting, combed flat to both sides
        px = -.34
        for row in range(7):
            y = (-.86 + row * .27) * x2
            for i in range(6): u = px + (i + .3) / 6 * (1 - px); q = max(0, (u - .30) / .7); add(u * x2 * .96, y, z2 + .002, (1. - .80 * q, -.10 - .25 * (row == 0), .30 - .34 * q), r.uniform(.14, .18) * (1 - .30 * q), .85, .034, .05)
            for i in range(3): u = px - (i + .3) / 3 * (1 + px); q = i / 2; add(u * x2 * .96, y, z2 + .002, (-1. + .78 * q, -.06, .28 - .34 * q), r.uniform(.11, .14) * (1 - .25 * q), .85, .032, -.05)
        for i in range(6): u = px + .06 + i / 5 * (.60 - px); add(u * x2, -x2 * .87, z2 - .002, (.80, -.55, .12), r.uniform(.13, .17) * (1 - .3 * i / 5), .9, .030, .18)
        for s in (-1, 1):
            for row in range(2):
                for i in range(6): add(s * (x2 + .004), (-.58 + i * .27) * x2, z2 * (.92 - row * .24), (s * .18, .12, -1.), r.uniform(.07, .10), .15, .032, .05 * s)
        for row in range(3):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .93, z2 * (.86 - row * .32), (u * .12, .18, -1.), r.uniform(.13, .17), .15, .036)
    else: return _hl(style, w, h, seed, wind)
    return L
sk.hair_locks = hair_locks

class Person(Kid):
    """a Kid with a hat, glasses, tie, moustache, a numbered badge, a radio and wet painted fingertips. o['hat'], ['hat_c'], ['glasses'], ['badge'], ['tie'], ['stache'], ['radio'], ['wet']"""
    def _build(self, r):
        super()._build(r); o = self.o; n = self.name; B = lambda k, w='head': r.bind_world(k, w); hc = r.head_c; hw, hh = self.HW, self.HH; mid, neck, hips = B('mid'), B('neck'), B('hips'); fy = mid.y - .145; cz = (mid.z + neck.z) / 2; self.extra = getattr(self, 'extra', {})
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        hd = lambda ob, c, rot=(0, 0, 0), key=None: on(ob, 'head', hc + Vector(c), rot, key)
        h = o.get('hat'); m = fabric(n + '_hat', o.get('hat_c', '#f2b81e'), .7, 150, .2); d = fabric(n + '_hat2', o.get('hat_c2', '#1d2a4a'), .6, 150, .2); g = mat(n + '_metal', '#c9963a', .28, 1.); q = o.get('hat_k', 1.); z = hh / 2
        if h == 'cap':        # a peaked guard's cap; hat_k = how far too big (or too small)
            hd(rbox('cb', .53 * q, .50 * q, .085, .03, d), (0, .0, z - .015), key='hat'); hd(rbox('cc', .57 * q, .54 * q, .16, .075, m), (0, .012, z + .085), (-.06, 0, 0), 'hat'); hd(rbox('ct', .63 * q, .59 * q, .10, .05, m), (0, .02, z + .145), (-.10, 0, 0), 'hat'); hd(rbox('cv', .44 * q, .19 * q, .028, .012, blackm()), (0, -.315 * q, z - .045), (.30, 0, 0), 'hat'); hd(rbox('ce', .10, .02, .11, .012, g), (0, -.292 * q, z + .058), key='hat')
        elif h == 'custodian':  # tall Victorian helmet
            hd(cyl('h1', .285, .05, m, 24), (0, 0, z)); hd(cyl('h2', .255, .24, m, 24, .20), (0, 0, z + .13)); hd(cyl('h3', .20, .09, m, 24, .09), (0, 0, z + .29)); hd(cyl('h4', .03, .07, g, 12), (0, 0, z + .36)); hd(rbox('h5', .13, .03, .15, .012, g), (0, -.235, z + .12), (.12, 0, 0))
        elif h == 'kepi': hd(cyl('k1', .25, .17, m, 24, .215), (0, .0, z + .06)); hd(cyl('k2', .216, .03, d, 24), (0, .0, z + .155)); hd(cyl('k3', .254, .05, d, 24), (0, 0, z - .005)); hd(rbox('k4', .34, .16, .026, .012, blackm()), (0, -.28, z - .02), (.35, 0, 0))
        elif h == 'cloche': hd(cyl('c1', .272, .20, m, 24, .21), (0, .01, z + .02)); hd(cyl('c2', .21, .06, m, 24, .10), (0, .01, z + .15)); hd(cyl('c3', .33, .03, m, 24), (0, -.01, z - .075)); hd(cyl('c4', .277, .06, d, 24), (0, .01, z - .03)); hd(rbox('c5', .10, .05, .10, .03, g), (.25, -.08, z - .02), (0, .3, .6))
        elif h == 'tricorn':
            hd(cyl('t1', .21, .16, m, 20, .18), (0, .02, z + .06))
            for a in (0, 1, 2): w = a * math.tau / 3 + math.pi / 2; hd(rbox('t2', .52, .05, .17, .024, m), (math.cos(w) * .19, .02 + math.sin(w) * .19, z + .045), (0, 0, w + math.pi / 2)); hd(rbox('t3', .53, .055, .025, .01, g), (math.cos(w) * .19, .02 + math.sin(w) * .19, z + .135), (0, 0, w + math.pi / 2))
        elif h == 'visor': hd(rbox('v1', .50, .46, .06, .02, m), (0, 0, z - .06)); hd(rbox('v2', .42, .19, .025, .01, m), (0, -.30, z - .07), (.25, 0, 0))
        elif h == 'beret': hd(cyl('b1', .30, .07, m, 24, .27), (.05, .02, z + .025), (0, .16, 0)); hd(cyl('b2', .245, .04, d, 24), (0, 0, z - .01)); hd(cyl('b3', .015, .05, m, 8), (.06, .02, z + .08), (0, .16, 0))
        if o.get('phones'): hd(curve([(math.cos(a) * .275, 0, math.sin(a) * .26) for a in np.linspace(0, math.pi, 13)], .014, blackm()), (0, .03, .03)); [hd(cyl('hp', .075, .05, mat('foam', '#ff7a2a', .9), 20), (s * .262, .03, .0), (0, math.pi / 2, 0)) for s in (-1, 1)]
        if o.get('glasses'):
            fm = mat('specs', '#2a1c14', .3)
            for s in (-1, 1): t = torus(.074, .0095, fm, 28, 8); hd(t, (s * .09, -.232, -.004), (math.pi / 2, 0, 0)); hd(rbox('gt', .012, .20, .014, .004, fm), (s * .20, -.135, .01), (0, 0, s * -.35))
            hd(rbox('gb', .05, .012, .014, .004, fm), (0, -.236, .012))
        if o.get('stache'):
            sm = fabric(n + '_st', o['stache'], .95, 60, .9); k = o.get('stache_k', 1.)
            for s in (-1, 1): hd(rbox('mu', .125 * k, .055, .052 * k, .022, sm), (s * .056 * k, -.228, -.088), (0, s * .22, 0)); hd(rbox('mu2', .06 * k, .045, .04 * k, .018, sm), (s * .128 * k, -.222, -.088 + .008 * k), (0, s * -.55, 0))
        if o.get('brush'): hd(cyl('br1', .011, .34, mat('brw', '#d8a060', .5), 8), (.262, -.05, .07), (math.pi / 2 - .15, 0, 0)); hd(cyl('br2', .017, .05, g, 8), (.262, -.23, .044), (math.pi / 2 - .15, 0, 0)); hd(cyl('br3', .022, .08, mat('brp', '#1f6fe0', .4), 8, .006), (.262, -.29, .034), (math.pi / 2 + .15, 0, 0))
        if o.get('tie'): tm = fabric(n + '_tie', o['tie'], .6, 120, .2); on(rbox('t', .062, .02, .24, .008, tm), 'chest', (0, fy - .022, cz + .0)); on(rbox('t', .075, .03, .05, .012, tm), 'chest', (0, fy - .022, neck.z - .03)); [on(rbox('tc', .13, .03, .07, .012, fabric(n + '_inner', '#e9e2d4', .9, 210, .5)), 'chest', (s * .075, fy - .014, neck.z - .012), (.2, 0, s * -.4)) for s in (-1, 1)]
        if o.get('epaul'): em = fabric(n + '_ep', o['epaul'], .6, 120, .2); [on(rbox('ep', .16, .22, .035, .014, em), 'chest', (s * .19, mid.y, neck.z + .008)) for s in (-1, 1)]
        if o.get('badge'):
            kk, bc = ('head', (hc.x, hc.y - .415, hc.z + z + .06)) if o.get('badge_hat') else ('chest', (.152, fy - .034, cz + .045)); on(rbox('bd', .165, .024, .175, .02, badgem()), kk, bc, key='badge'); t = text(str(o['badge']), .185, mat('bnum', '#120c20', .6), .006); on(t, kk, (bc[0], bc[1] - .016, bc[2]), (math.pi / 2, 0, 0), 'badge')
        if o.get('badge_back'): on(rbox('bd', .165, .024, .175, .02, badgem()), 'chest', (.152, fy - .012, cz + .045), key='badge'); on(rbox('pin', .10, .02, .018, .006, steel()), 'chest', (.152, fy - .03, cz + .045), (0, .5, 0), 'badge')
        if o.get('radio'):
            on(rbox('ra', .105, .075, .20, .018, blackm()), 'hips', (-.175, fy - .055, mid.z - .05), key='radio'); on(cyl('ra2', .010, .19, blackm(), 8), 'hips', (-.212, fy - .055, mid.z + .13), key='radio'); on(rbox('ra3', .07, .012, .07, .004, mat('grille', '#4a4a5a', .5)), 'hips', (-.175, fy - .096, mid.z - .085), key='radio'); on(cyl('ra4', .017, .02, glow('radio_red', '#ff2a1a', 14.), 12), 'hips', (-.145, fy - .096, mid.z + .015), (math.pi / 2, 0, 0), 'radio')
        if o.get('wet'):
            pm = mat('wetblue', '#1f6fe0', .12)
            for s in 'LR':
                f = B('fi' + s); a = B('h' + s); v = (f - a).normalized(); e = r.head_obj; on(rbox('wt', .132, .122, .062, .025, pm), 'h' + s, f - v * .012 + Vector((0, 0, 0)), key='wet'); on(rbox('wt2', .03, .126, .075, .012, pm), 'h' + s, f - v * .065 + Vector((.03, 0, 0)), key='wet')
        if o.get('splat'):
            R = random.Random(5)
            for i in range(34):
                c = R.choice(('#1f6fe0', '#e23a2a', '#f2b81e', '#2fa86a', '#f4efe0', '#8a4ad0')); s = R.uniform(.03, .085); kk = R.choice(('chest', 'chest', 'hips')); z0 = R.uniform(cz - .13, cz + .16) if kk == 'chest' else R.uniform(hips.z - .2, hips.z + .1); on(rbox('sp', s, .012, s * R.uniform(.7, 1.6), .005, mat('sp' + c, c, .35)), kk, (R.uniform(-.22, .22), fy - .012 - (.012 if kk == 'hips' else 0), z0))
    def extra_on(self, key, v): [setattr(q, 'hide_render', q.hide_render or not v) for q in self.extra.get(key, [])]

_G = dict(coat='#2b58c8', trim='#1b2547', inner='#f2ecdc', pants='#26345e', shoes='#241c1c', jacket='plain', coat_rough=.7, weave=130, weave_k=.2, tie='#1b2547', epaul='#f2b81e', per=54)
CAST = dict(
    sam=dict(_G, name='sam', scale=2., hair2=('#3a1f12', '#a8622c'), hair_kind='cap', eye='#2f8a5a', brow='#5a321c', skin='#f2c4a0', hat='cap', hat_k=1.13, glasses=1, radio=1, mood='calm', seed=3, badge_back=1),
    sam9=dict(_G, name='sam9', scale=2., hair2=('#3a1f12', '#a8622c'), hair_kind='cap', eye='#2f8a5a', brow='#5a321c', skin='#f2c4a0', hat='cap', hat_k=1.13, glasses=1, radio=1, mood='calm', seed=3, badge=9),
    sam8=dict(_G, name='sam8', scale=2., hair2=('#3a1f12', '#a8622c'), hair_kind='cap', eye='#2f8a5a', brow='#5a321c', skin='#f2c4a0', hat='cap', hat_k=1.13, glasses=1, radio=0, mood='calm', seed=3, badge=8),
    ghost=dict(_G, name='ghost', scale=2., coat='#7d9be0', trim='#5a6a96', inner='#f6f2ea', pants='#6a7aa8', epaul='#f0d890', tie='#5a6a96', hair2=('#8a705e', '#cfa680'), hair_kind='cap', eye='#7ab898', brow='#94785e', skin='#f3dccb', hat='cap', hat_c='#f3d984', hat_c2='#5a6a96', hat_k=1.13, glasses=1, mood='calm', seed=3, badge_back=1),
    eight=dict(_G, name='eight', scale=1.98, hair2=('#1a0f1e', '#6a2a4a'), hair_kind='caplong', eye='#2f86c8', brow='#2a1626', skin='#d9a072', hat='cap', hat_k=1.08, mood='calm', seed=8, badge=8, wet=1),
    guard=dict(_G, name='guard', scale=2.2, hair2=('#2a1a10', '#6a4428'), hair_kind='mutton', eye='#6a4a2a', brow='#3a2416', skin='#eab08c', hat='cap', hat_k=.80, stache='#4a2c18', stache_k=1.25, radio=1, mood='calm', seed=5, badge=9, freckles=False),
    gghost=dict(_G, name='gghost', scale=2.2, coat='#7d9be0', trim='#5a6a96', inner='#f6f2ea', pants='#6a7aa8', epaul='#f0d890', tie='#5a6a96', hair2=('#7a6656', '#b09880'), hair_kind='mutton', eye='#a08a70', brow='#8a7464', skin='#f0d0bc', hat='cap', hat_c='#f3d984', hat_c2='#5a6a96', hat_k=.80, stache='#94786a', stache_k=1.25, mood='calm', seed=5, freckles=False),
    boss=dict(name='boss', scale=2.12, coat='#e8dfca', trim='#7a2230', inner='#f2ecdc', pants='#4a4038', shoes='#2c211c', hair2=('#b8b0a8', '#ffffff'), beard2=('#a8a098', '#ffffff'), hair_kind='wild', eye='#5a7a8a', brow='#d8d0c8', skin='#dba884', jacket='keeper', hat='beret', hat_c='#8a1f2e', hat_c2='#5a1420', mood='angry', freckles=False, old=True, seed=4, per=70, hrad=.0016, splat=1, brush=1),
    bghost=dict(name='bghost', scale=2.12, coat='#f3eee2', trim='#b88088', inner='#f6f2ea', pants='#9a9088', shoes='#8c817c', hair2=('#d8d2cc', '#ffffff'), beard2=('#d8d2cc', '#ffffff'), hair_kind='wild', eye='#9ab0ba', brow='#e8e4e0', skin='#ecd2c0', jacket='keeper', hat='beret', hat_c='#c08088', hat_c2='#a87078', mood='angry', freckles=False, old=True, seed=4, per=60, hrad=.0016),
    one=dict(name='one', scale=1.92, coat='#6a4630', trim='#c9a24a', inner='#efe6d2', pants='#5a4a3a', shoes='#2c211c', hair2=('#a8a098', '#f4eee4'), beard2=('#b8b0a4', '#fffaf0'), hair_kind='old', eye='#4a7a9a', brow='#efe8dc', skin='#e2b08c', jacket='keeper', hat='tricorn', hat_c='#33241c', mood='sad', freckles=False, old=True, seed=4, badge=1, badge_hat=1, per=60, hrad=.0016),
    two=dict(name='two', scale=2.14, coat='#1d2c50', trim='#10182c', inner='#e9e2d4', pants='#1d2c50', shoes='#15121c', hair2=('#2a140c', '#7a3a1c'), hair_kind='mutton', eye='#4a6a3a', brow='#4a2414', skin='#f0b898', jacket='uniform', hat='custodian', hat_c='#1a2644', stache='#8a3f1c', stache_k=1.4, mood='shock', freckles=False, seed=6, badge=2, per=44),
    three=dict(name='three', scale=2.0, coat='#2a4a9a', trim='#c8283a', inner='#efe6d2', pants='#c8283a', shoes='#1c1614', hair2=('#120c0a', '#3a2820'), hair_kind='mutton', eye='#3a2a1a', brow='#1a100c', skin='#e0a87c', jacket='uniform', hat='kepi', hat_c='#c8283a', hat_c2='#1d2c50', stache='#1c1210', stache_k=.9, mood='shock', freckles=False, seed=2, badge=3, per=44),
    four=dict(name='four', scale=1.96, coat='#8a3a7a', trim='#e8b84a', inner='#f4ead6', pants='#4a2a4a', shoes='#2a1626', hair2=('#1a0e0a', '#4a2414'), hair_kind='caplong', eye='#7a4aa8', brow='#2a1610', skin='#f4d0b4', jacket='keeper', hat='cloche', hat_c='#e0a030', hat_c2='#8a3a7a', mood='sad', freckles=False, seed=9, badge=4, per=44),
    five=dict(name='five', scale=2.18, coat='#66713a', trim='#3a4022', inner='#d8d0a8', pants='#4a5230', shoes='#3a2418', hair2=('#6a4a20', '#d0a050'), hair_kind='mutton', eye='#4a8ac0', brow='#8a6430', skin='#f0c0a0', jacket='plain', hat='cap', hat_c='#66713a', hat_c2='#3a4022', hat_k=.98, tie='#3a4022', mood='shock', seed=7, badge=5, per=44),
    six=dict(name='six', scale=2.06, coat='#e8742a', trim='#6a2f14', inner='#f7d98a', pants='#7a4a2a', shoes='#f0e6d0', hair2=('#120a08', '#3a241a'), hair_kind='afro', eye='#5a3214', brow='#1a0e0a', skin='#8a5432', jacket='plain', mood='sad', freckles=False, seed=11, badge=6, per=40, hrad=.0028),
    seven=dict(name='seven', scale=2.0, coat='#18b8b0', trim='#f0489a', inner='#fff2d8', pants='#3a3a8a', shoes='#f4f0ff', hair2=('#e8b84a', '#fff0b0'), hair_kind='flame', eye='#2a9ad0', brow='#b08a3a', skin='#f2c8a8', jacket='rain', hat='visor', hat_c='#f0489a', phones=1, mood='shock', seed=12, badge=7, per=44))
def who(n):
    k = need('p_' + n, lambda: Person(CAST[n]))
    if n in ('guard', 'gghost'): k.root.scale = (2.62, 2.45, 2.2)
    return k
NAMES = ('one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight')

# ---------------------------------------------------------------- worlds and lights
WORLDS['mus'] = (('#7a9ae0', '#4668c0', '#1c3078', '#a8c0f4', .5), 1.0, (1.5, '#b4ccff', 58, 205, 3)); WORLDS['musdark'] = (('#4a62a8', '#2a3f86', '#101c50', '#6a84c8', .5), .8, (.8, '#a8c0ff', 58, 205, 3)); WORLDS['mdawn'] = (('#ffd8a0', '#ffb08a', '#6a9ae8', '#fff0dc', .8), 1.1, (3.2, '#ffd8a0', 32, 158, 2)); WORLDS['mday'] = (('#ffe6b8', '#8ed0f6', '#2f86e0', '#ffffff', .9), 1.15, (3.4, '#fff0cc', 48, 150, 2))
def lamp3(loc, e, col='#ffd8a0', r=.6, r_=None):   # a point light that belongs to a set (hidden with it)
    l = bpy.data.lights.new('pl', 'POINT'); l.energy = e; l.color = hexrgb(col); l.shadow_soft_size = r; o = bpy.data.objects.new('pl', l); sc.collection.objects.link(o); o.location = loc; o.visible_camera = False; o.visible_glossy = False
    if r_: o.parent = r_
    return o
def torch(p, d, e=900., beam=True, ang=.55):
    """Sam's torch: a yellow handlamp at p shining along d, with a visible cone"""
    def mk():
        r = joint('torch', None, (0, 0, 0)); y = mat('tor_y', '#f2b81e', .35); P(cyl('t1', .075, .5, y, 16), r, (0, 0, -.1)); P(cyl('t2', .10, .16, blackm(), 16, .15), r, (0, 0, .22)); P(cyl('t3', .135, .02, glow('tor_g', '#fff0b8', 12.), 20), r, (0, 0, .305)); s = bpy.data.lights.new('spot', 'SPOT'); s.spot_blend = .5; s.color = hexrgb('#ffe9b0'); s.shadow_soft_size = .08; so = bpy.data.objects.new('spot', s); sc.collection.objects.link(so); P(so, r, (0, 0, .36), (math.pi, 0, 0))
        m = bpy.data.materials.new('beam'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); a = nt.nodes.new('ShaderNodeBsdfTransparent'); e_ = nt.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value = (*hexrgb('#ffe6a0'), 1); tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .22; mr.inputs[4].default_value = 0.; nt.links.new(sp.outputs['Z'], mr.inputs[0]); nt.links.new(mr.outputs[0], e_.inputs[1]); ad = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(a.outputs[0], ad.inputs[0]); nt.links.new(e_.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; b = cyl('beam', .13, 9, m, 24, 2.3); b.visible_shadow = False; P(b, r, (0, 0, 4.8)); return r, so, b
    r, so, b = need('torch', mk); r.location = p; r.rotation_euler = Vector(d).to_track_quat('Z', 'Y').to_euler(); so.data.energy = e * 10; so.data.spot_size = ang * 2; b.hide_render = not beam; return r
def hold_torch(k, d, s='R', e=900., beam=True): return torch(hand(k, s) + Vector(d).normalized() * .1, d, e, beam)

# ---------------------------------------------------------------- set 1: the great hall with the painting (wall front at y = -.5, the painted room behind it)
OX, OZ0, OZ1 = 3.9, 1.4, 11.4; STAR = V3(0, -9, 0); HX = 10.5; HY = -28.
def _wallbox(x0, x1, y0, y1, z0, z1, m, bev=.02): o = rbox('wl', x1 - x0, y1 - y0, z1 - z0, bev, m, 1); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); return o
def pframe(cx, z0, z1, hw, y=-.62, w=.75, m=None):
    """a carved gold picture frame around an opening"""
    g, g2 = gold(), gold2()
    for s in (-1, 1): o = rbox('fr', w, .62, z1 - z0 + 2 * w, .14, g); o.location = (cx + s * (hw + w / 2), y, (z0 + z1) / 2); o = rbox('fr', w * .36, .78, z1 - z0 + w * .7, .08, g2); o.location = (cx + s * (hw + w * .45), y, (z0 + z1) / 2)
    for z, s in ((z0 - w / 2, 0), (z1 + w / 2, 1)): o = rbox('fr', 2 * hw + 2 * w, .62, w, .14, g); o.location = (cx, y, z); o = rbox('fr', 2 * hw + w * .7, .78, w * .36, .08, g2); o.location = (cx, y, z)
    for sx in (-1, 1):
        for z in (z0 - w / 2, z1 + w / 2): o = rbox('frc', w * 1.45, .86, w * 1.45, .2, g); o.location = (cx + sx * (hw + w / 2), y, z); o = rbox('frd', w * .7, 1.0, w * .7, .12, g2); o.location = (cx + sx * (hw + w / 2), y, z); o.rotation_euler = (0, math.pi / 4, 0)
def _star():
    vs = [(0, 0, .05)]; n = 8
    for i in range(n * 2): a = i * math.pi / n + math.pi / 2; r = 1.25 if i % 4 == 0 else .95 if i % 2 == 0 else .42; vs.append((math.cos(a) * r, math.sin(a) * r, .012))
    me = bpy.data.meshes.new('star'); me.from_pydata(vs, [], [(0, i + 1, (i + 1) % (2 * n) + 1) for i in range(2 * n)]); me.materials.append(mat('starm', '#f0b848', .22, 1.)); o = bpy.data.objects.new('star', me); sc.collection.objects.link(o); o.location = STAR; r = torus(1.42, .045, mat('starm', '#f0b848', .22, 1.), 64, 8); r.location = STAR + V3(0, 0, .02); r2 = torus(1.62, .02, mat('starm', '#f0b848', .22, 1.), 64, 8); r2.location = STAR + V3(0, 0, .02)
def _hall():
    w, w2, g, c = wallm(), wall2(), gold(), cream(); f = rbox('floor', 60, 60, .2, .01, checker('floorm', '#f0e6d2', '#2f6f78', .42), 1); f.location = (0, -20, -.1); H1 = 20.
    for a in ((-HX - 1, -OX, 0, H1), (OX, HX + 1, 0, H1), (-OX, OX, 0, OZ0), (-OX, OX, OZ1, H1)): _wallbox(a[0], a[1], -.5, 0, a[2], a[3], w)
    for s in (-1, 1):
        x0 = s * HX; _wallbox(min(x0, x0 + s), max(x0, x0 + s), HY, 0, 0, H1, w); _wallbox(min(x0, x0 - s * .14), max(x0, x0 - s * .14), HY, -.5, 0, 2.6, w2)
        for z in (2.66, 15.4): _wallbox(min(x0, x0 - s * .26), max(x0, x0 - s * .26), HY, -.5, z - .09, z + .09, g)
        for y in (-4.5, -11.5, -18.5, -25.5): _wallbox(min(x0, x0 - s * .7), max(x0, x0 - s * .7), y - .7, y + .7, 0, 15.2, c, .06); _wallbox(min(x0, x0 - s * .95), max(x0, x0 - s * .95), y - .95, y + .95, 14.6, 15.4, g, .05); _wallbox(min(x0, x0 - s * .95), max(x0, x0 - s * .95), y - .95, y + .95, 0, .9, c, .05)
        for i, (y, hh, ww) in enumerate(((-8, 3.4, 4.4), (-15, 4.6, 3.6), (-22, 3.4, 4.4))):   # small pictures on the side walls
            im = Image.new('RGB', (160, 120)); d = ImageDraw.Draw(im); R = random.Random(i * 2 + (s > 0)); pal = [R.choice(('#e8a050', '#4a90c8', '#c85a4a', '#5aa878', '#e8d8a8', '#5a4a90')) for _ in range(6)]; d.rectangle((0, 0, 160, 120), fill=pal[0]); d.rectangle((0, 70, 160, 120), fill=pal[1]); [d.ellipse((x, y_, x + q, y_ + q), fill=R.choice(pal)) for x, y_, q in [(R.uniform(-10, 130), R.uniform(10, 90), R.uniform(12, 50)) for _ in range(12)]]; o = card('pic', imgmat('pic%d%d' % (i, s), im.filter(ImageFilter.GaussianBlur(2)).resize((640, 480)), .25), ww, hh); o.location = (x0 - s * .2, y, 7.2); o.rotation_euler = (0, 0, -s * math.pi / 2 if s > 0 else math.pi / 2)
            for q in (-1, 1): _wallbox(min(x0, x0 - s * .34), max(x0, x0 - s * .34), y + q * (ww / 2 + .16) - .18, y + q * (ww / 2 + .16) + .18, 7.2 - hh / 2 - .34, 7.2 + hh / 2 + .34, g, .05); _wallbox(min(x0, x0 - s * .34), max(x0, x0 - s * .34), y - ww / 2 - .34, y + ww / 2 + .34, 7.2 + q * (hh / 2 + .16) - .18, 7.2 + q * (hh / 2 + .16) + .18, g, .05)
        _wallbox(s * 7.6 - .75, s * 7.6 + .75, -1.0, -.4, 0, 15.2, c, .07); _wallbox(s * 7.6 - 1.0, s * 7.6 + 1.0, -1.25, -.4, 14.6, 15.4, g, .05); _wallbox(s * 7.6 - 1.0, s * 7.6 + 1.0, -1.25, -.4, 0, .9, c, .05)
        for j, (px, py) in enumerate(((s * 5.4, -4.2), (s * 2.9, -4.2))): o = cyl('po', .07, 1.7, g, 14); o.location = (px, py, .85); o = cyl('po', .32, .1, g, 20); o.location = (px, py, .05); o = rbox('po', .2, .2, .2, .09, g); o.location = (px, py, 1.75)
        curve([(s * (2.9 + 2.5 * u), -4.2, 1.6 - .5 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 11)], .065, redm())
    _wallbox(-HX, HX, -.66, -.5, 15.31, 15.49, g); _wallbox(-HX, HX, HY - 1, HY, 0, H1, w)      # the wall behind us
    for z in (2.66, 15.4): _wallbox(-HX, HX, HY, HY + .22, z - .09, z + .09, g)
    pframe(0, OZ0, OZ1, OX); pl = rbox('plate', 3.0, .1, .62, .04, mat('plm', '#e8b850', .3, 1.)); pl.location = (0, -1.02, .28 + .32); t = text('NINE PEOPLE', .34, mat('pltx', '#2a1a10', .6)); t.location = (0, -1.09, .60); t.rotation_euler = (math.pi / 2, 0, 0)
    o = rbox('pl', 5.2, .34, .3, .1, g); o.location = (0, -2.0, 14.1); o = cyl('pa', .05, 1.6, g, 8); o.location = (0, -1.3, 14.1); o.rotation_euler = (math.pi / 2, 0, 0); _star()
    for i in range(12): a = i * math.tau / 12; curve([(math.cos(a) * 8.6 * math.cos(b), -13 + math.sin(a) * 8.6 * math.cos(b), 20 + 6.5 * math.sin(b)) for b in np.linspace(0, math.pi / 2, 9)], .11, steel2())
    for q in (0, .5, 1.0): b = q; o = torus(8.6 * math.cos(b), .13, steel2(), 48, 6); o.location = (0, -13, 20 + 6.5 * math.sin(b))
    sp = bpy.data.lights.new('pics', 'AREA'); sp.energy = 420; sp.color = hexrgb('#ffd8a0'); sp.size = 4.5; so = bpy.data.objects.new('pics', sp); sc.collection.objects.link(so); so.visible_glossy = False; so.location = (0, -2.7, 13.6); so.rotation_euler = (V3(0, .5, 5) - V3(0, -2.7, 13.6)).to_track_quat('-Z', 'Y').to_euler()
SILL = []
def sill(v):   # the wall under the big painting, with its frame and name plate: hidden when a real door stands there instead
    if 'hall' in REG and not SILL: bpy.context.view_layer.update(); SILL.extend(o for o in REG['hall'][1].objects if o.type != 'LIGHT' and abs(o.matrix_world.translation.x) < .2 and -1.2 < o.matrix_world.translation.y < .1 and o.matrix_world.translation.z < OZ0)
    for o in SILL: o.hide_render = not v
def hall(k=1., w='mus', door=False): need('hall', _hall); look(w, k); need('bench', _bench); return door and need('doors', _doors)
def _bench():
    for s in (-1, 1): o = rbox('be', 1.3, 4.2, .28, .1, redm()); o.location = (s * 7.9, -14.5, 1.15); [setattr(q, 'location', (s * 7.9 + a * .45, -14.5 + b * 1.7, .5)) for a in (-1, 1) for b in (-1, 1) for q in [cyl('bl', .09, 1.0, gold(), 10)]]
def _doors():   # the front doors in the wall behind us
    r = joint('fd', None, (0, HY + .12, 0)); L = []
    dc = card('dawnc', imgmat('dawnc', pic_dawn(), 1.6), 7.9, 10.8); dc.location = (0, HY + .30, 5.4); dc.rotation_euler = (0, 0, math.pi)   # what is outside: only seen when the doors open
    P(rbox('df', 9.4, .5, 12.0, .1, cream()), r, (0, -.1, 5.6)); P(rbox('df', 9.8, .7, .5, .1, gold()), r, (0, 0, 11.6))
    for s in (-1, 1):
        j = joint('leaf', r, (s * 4.0, .25, 0)); P(rbox('dl', 3.96, .28, 10.6, .08, mat('doorm', '#1f7a72', .5)), j, (-s * 1.98, 0, 5.4))
        for z in (2.4, 5.6, 8.8): P(rbox('dp', 2.9, .16, 2.5, .1, mat('doorm2', '#2a978c', .5)), j, (-s * 1.98, .12, z))
        P(cyl('dh', .09, 1.5, gold(), 12), j, (-s * 3.6, .35, 5.0)); L.append(j)
    return r, L
def glasspane(on=True, refl=.16):
    o = need('pane', lambda: _wallbox(-OX, OX, -.36, -.33, OZ0, OZ1, glassy(), .0)); o.hide_render = not on; on and [setattr(a, 'visible_glossy', False) for a in AR]; bpy.data.materials['glassm'].node_tree.nodes['Mix Shader'].inputs[0].default_value = refl; return o

# ---------------------------------------------------------------- set 2: the painted room (table narrowing towards the ninth chair, an arch, a small sunny street)
SEAT = [(-3.35, 2.0), (-2.95, 4.2), (-2.55, 6.4), (-2.15, 8.6), (3.35, 2.0), (2.95, 4.2), (2.55, 6.4), (2.15, 8.6)]; NINE = (0, 10.9); FZ = OZ0; SL = .30
fz = lambda y: FZ + SL * max(0., y)   # the painted floor climbs, as old paintings cheat, so nobody hides behind anybody
def chair(x, y, rz, tall=0., m=None):
    r = joint('chair', None, (x, y, fz(y))); r.rotation_euler = (0, 0, rz); w = m or wood2(); c = redm(); P(rbox('cs', 1.25, 1.15, .2, .05, w), r, (0, .05, 1.12)); P(rbox('cs', 1.05, .95, .14, .06, c), r, (0, .03, 1.26)); [P(rbox('cl', .15, .15, 1.05, .03, w, 1), r, (a * .52, b * .46 + .05, .52)) for a in (-1, 1) for b in (-1, 1)]; [P(rbox('cp', .15, .15, 2.0 + tall, .03, w, 1), r, (a * .52, .56, 2.1 + tall / 2)) for a in (-1, 1)]; P(rbox('cb', 1.0, .1, 1.1 + tall * .7, .05, c), r, (0, .56, 2.3 + tall * .55)); P(rbox('ct', 1.3, .2, .26, .07, w), r, (0, .56, 3.15 + tall)); return r
def _inroom():
    F, H1 = FZ, 14.; m = mat('pwall', '#e2a65a', .9); m2 = mat('pwall2', '#a8482e', .9); fl = mat('pfloor', '#c07a44', .55); fl2 = mat('pfloor2', '#a86632', .55)
    for i in range(15): o = rbox('fb', .92, 13 * math.hypot(1, SL), .3, .02, fl if i % 2 else fl2, 1); o.location = (-6.6 + i * .94, 6.5, F + SL * 6.5 - .15); o.rotation_euler = (math.atan(SL), 0, 0)
    _wallbox(-7.3, -7, 0, 13.3, F, H1, m); _wallbox(7, 7.3, 0, 13.3, F, H1, m); _wallbox(-7, 7, 0, 13.3, H1, H1 + .3, mat('pceil', '#7a4a34', .9)); AW, AZ = 2.3, 9.0
    _wallbox(-7, -AW, 13, 13.6, F, H1, m); _wallbox(AW, 7, 13, 13.6, F, H1, m); _wallbox(-AW, AW, 13, 13.6, AZ + 2.3, H1, m); _wallbox(-AW, AW, 13, 13.6, F, F + 4.0, m)
    for s in (-1, 1): _wallbox(s * (AW + .2) - .3, s * (AW + .2) + .3, 12.75, 13.7, F, AZ + .9, cream(), .06)
    curve([(math.cos(a) * (AW + .2), 13.1, AZ + .5 + math.sin(a) * 1.9) for a in np.linspace(0, math.pi, 17)], .34, cream())
    for s in (-1, 1): _wallbox(min(s * 7, s * 6.86), max(s * 7, s * 6.86), 0, 13, F, F + 5.0, m2, .02)
    vs = []; n = 18; top = lambda y: fz(y) + 2.02      # the table: a long wedge with a cloth to the floor
    cl = fabric('cloth', '#f6ead0', .9, 60, .4); red = fabric('runner', '#c22a3a', .85, 60, .4); ya, yb = 1.5, 9.7; hw = lambda y: 2.2 - (y - ya) / (yb - ya) * 1.15
    for i in range(n + 1):
        y = ya + (yb - ya) * i / n; w_ = hw(y); q = .07 * math.cos(i * math.pi); vs += [(-w_ - q, y, fz(y) + .05), (-w_, y, top(y)), (w_, y, top(y)), (w_ + q, y, fz(y) + .05)]
    fs = [(4 * i + j, 4 * i + j + 1, 4 * i + j + 5, 4 * i + j + 4) for i in range(n) for j in range(3)] + [(0, 1, 2, 3), (4 * n + 3, 4 * n + 2, 4 * n + 1, 4 * n)]; me = bpy.data.meshes.new('table'); me.from_pydata(vs, [], fs); me.materials.append(cl); o = bpy.data.objects.new('table', me); sc.collection.objects.link(o)
    me = bpy.data.meshes.new('run'); me.from_pydata([(-hw(ya) * .3, ya - .03, fz(ya) + .5), (hw(ya) * .3, ya - .03, fz(ya) + .5), (hw(ya) * .3, ya - .03, top(ya) + .02), (-hw(ya) * .3, ya - .03, top(ya) + .02), (hw(yb) * .3, yb, top(yb) + .02), (-hw(yb) * .3, yb, top(yb) + .02)], [], [(0, 1, 2, 3), (3, 2, 4, 5)]); me.materials.append(red); o = bpy.data.objects.new('run', me); sc.collection.objects.link(o)
    br = mat('bread', '#d8954a', .7); R = random.Random(4)
    for (x, y, k) in ((-1.4, 2.6, 'b'), (1.2, 3.4, 'j'), (-1.0, 4.4, 'c'), (-.9, 5.9, 'f'), (.95, 5.6, 'b'), (.75, 7.4, 'c'), (-.65, 8.4, 'j')):
        z = top(y)
        if k == 'b': o = rbox('br', .9, .5, .42, .18, br); o.location = (x, y, z + .2); o.rotation_euler = (0, 0, R.uniform(-.5, .5))
        if k == 'j': o = cyl('jg', .26, .7, mat('jug', '#2f7fa8', .3), 16, .18); o.location = (x, y, z + .35)
        if k == 'f': [setattr(q, 'location', (x + math.cos(a) * .24, y + math.sin(a) * .24, z + .2)) for a in (0, 2, 4) for q in [rbox('ap', .32, .32, .32, .14, mat('apple', '#d8302a', .35))]]
        if k == 'c': o = cyl('ca', .2, .1, gold(), 16); o.location = (x, y, z + .05); o = cyl('ca', .07, .8, cream(), 10); o.location = (x, y, z + .5); o = rbox('fl', .09, .09, .22, .04, nosamp(glow('flame', '#ffc860', 20.)), 2); o.location = (x, y, z + 1.02)
    for i, (x, y) in enumerate(SEAT): chair(x, y, (math.pi / 2 - .62) * (1 if x < 0 else -1))
    lamp3((0, 5.0, 12.4), 700, '#ffdca8', 1.2); lamp3((0, 10.6, 9.6), 110, '#ffe8c0', .8); l = bpy.data.lights.new('rf', 'AREA'); l.energy = 900; l.color = hexrgb('#fff0d8'); l.size = 5; o = bpy.data.objects.new('rf', l); sc.collection.objects.link(o); o.visible_glossy = False; o.location = (0, .5, 11.6); o.rotation_euler = (V3(0, 6.5, 4.6) - V3(0, .5, 11.6)).to_track_quat('-Z', 'Y').to_euler()
    # the street through the arch, painted small
    im = _street_card(); o = card('pst', imgmat('pstreet', im, 1.05), 9.5, 9.5); o.location = (0, 17.5, 8.4)
def _street_card():
    S = 900; im = Image.new('RGB', (S, S), '#6ec0f2'); d = ImageDraw.Draw(im); R = random.Random(2)
    for y in range(S * 6 // 10): u = y / (S * .6); d.line((0, y, S, y), fill=tuple(int(a + (b - a) * u) for a, b in zip((62, 150, 226), (196, 232, 246))))
    for x, y, w in ((180, 150, 200), (620, 90, 240), (430, 240, 150)): [d.ellipse((x + dx * w * .28, y + abs(dx) * w * .08, x + dx * w * .28 + w * .42, y + abs(dx) * w * .08 + w * .3), fill='#fffaf0') for dx in (-1, 0, 1)]
    C = ('#ef8a5c', '#f4bb5c', '#57b3a8', '#e06a80', '#f6e2b4', '#6f9ae0')
    for s in (-1, 1):
        for j in range(4, -1, -1):
            f = lambda q: 450 + s * (60 + 390 * q ** 1.4); a, b = (4 - j) / 5, (5 - j) / 5; xa, xb = f(a), f(b); ha, hb = 560 - 80 - 380 * a, 560 - 80 - 380 * b; ga, gb = 575 + 20 + 330 * a ** 1.4, 575 + 20 + 330 * b ** 1.4; c = C[(j + (s > 0) * 2) % 6]; d.polygon([(xa, ga), (xa, ha), (xb, hb), (xb, gb)], fill=c); d.polygon([(xa, ha), (xb, hb), (xb, hb - 40 - 40 * b), (xa, ha - 26 - 30 * a)], fill='#8a3a4e')
            for v in (.3, .6): xm = (xa + xb) / 2; w = abs(xb - xa) * .24; hm = (ha + hb) / 2; gm = (ga + gb) / 2; y0 = hm + (gm - hm) * v * .8; d.rectangle((xm - w, y0, xm + w, y0 + (gm - hm) * .17), fill='#3a4a6a')
    d.polygon([(390, 595), (510, 595), (1150, 900), (-250, 900)], fill='#e0c090'); [d.line((450 + (x - 450) * .12, 595, 450 + (x - 450) * 1.2, 900), fill='#c8a070', width=4) for x in range(-300, 1300, 160)]
    pigeon2d(d, 560, 360, 60); return im
def pigeon2d(d, x, y, s): d.ellipse((x - s, y - s * .38, x + s * .7, y + s * .42), fill='#8088a0'); d.ellipse((x + s * .42, y - s * .62, x + s * 1.0, y - s * .02), fill='#6a7290'); d.polygon([(x - s * .5, y - s * .1), (x + s * .3, y - s * .1), (x - s * .3, y - s * 1.3)], fill='#a4acc4'); d.polygon([(x - s * .9, y), (x - s * 1.6, y + s * .3), (x - s * .9, y + s * .3)], fill='#5a6280'); d.polygon([(x + s * .98, y - s * .36), (x + s * 1.24, y - s * .28), (x + s * .98, y - s * .2)], fill='#f0a030'); d.ellipse((x + s * .7, y - s * .46, x + s * .84, y - s * .32), fill='#201828')
def inroom(ninth=True): need('inroom', _inroom); r = need('chair9', lambda: chair(NINE[0], NINE[1], 0, .5)); r.location = (NINE[0], NINE[1], fz(NINE[1])); return r
def sit(n, x, y, rz, t=0., s=None, z=None, clip='Sitting_Idle_Loop', **f):
    k = who(n); k.place(x, y, 0, rz); k.pose(clip, t); k.face(**({'blink': blink(t, len(n) + x), 'look': (0, 0), 'mouth': 'closed'} | f)); seat(k, fz(y) + 1.5 if z is None else z); return k
def table_guards(t=0., names=NAMES, turn=0., still=False, **f):
    """the painted guards at their places. turn: 0 = as painted, 1 = every head turned to the viewer"""
    L = []
    for i, n in enumerate(NAMES):
        if n not in names: continue
        x, y = SEAT[i]; s = 1 if x < 0 else -1; k = sit(n, x, y, (math.pi / 2 - .62) * s, .6 + i * .37 if still else t + i * .37, **({'blink': 0.} if still else {}), **f); a = lerp((.25, -.2, .12, .3, -.1, .3, .15, -.2)[i], .62, turn); k.add_rot('head', y=-s * a); L.append(k)
    return L

# ---------------------------------------------------------------- set 3: the hall of armour
KX, KN = 3.1, 6
def _knight(parent=None, helm=True):
    a, b = steel(), steel2(); r = joint('kn', parent, (0, 0, 0)); g = gold2()
    for s in (-1, 1): P(rbox('k', .42, .70, .22, .08, b), r, (s * .30, -.08, .12)); P(rbox('k', .36, .38, .85, .08, a), r, (s * .29, 0, .66)); P(rbox('k', .42, .44, .20, .07, b), r, (s * .29, -.03, 1.12)); P(rbox('k', .40, .42, .62, .08, a), r, (s * .28, 0, 1.52)); P(rbox('k', .46, .50, .34, .13, b), r, (s * .66, 0, 2.82)); P(rbox('k', .30, .32, .62, .08, a), r, (s * .72, -.02, 2.36)); P(rbox('k', .28, .30, .55, .07, a), r, (s * .74, -.18, 1.86), (.45, 0, 0)); P(rbox('k', .30, .30, .26, .07, b), r, (s * .74, -.34, 1.58))
    P(rbox('k', 1.02, .62, .95, .16, a), r, (0, 0, 2.42)); P(rbox('k', .92, .58, .30, .08, b), r, (0, 0, 1.86)); P(rbox('k', .12, .06, .7, .02, g), r, (0, -.33, 2.45)); P(cyl('k', .045, 5.0, wood2(), 10), r, (-.80, -.42, 2.3)); P(rbox('k', .5, .05, .52, .02, a), r, (-.94, -.42, 4.45)); P(cone('k', .10, .7, a, 4), r, (-.80, -.42, 5.05)); P(rbox('kp', 1.9, 1.9, .5, .06, wood2()), r, (0, 0, -.25)); h = joint('khelm', r, (0, 0, 3.02)); v = _helmet(h); visible(h, helm); return r, h, v
def _helmet(h):
    a, b = steel(), steel2(); P(rbox('hm', .66, .66, .72, .20, a), h, (0, .02, .38)); P(rbox('hm', .12, .70, .22, .05, gold2()), h, (0, .04, .74)); P(rbox('hm', .60, .10, .50, .03, mat('hdark', '#0a0a12', 1.)), h, (0, -.285, .36)); v = joint('visor', h, (0, .05, .46)); P(rbox('hv', .70, .14, .48, .06, b), v, (0, -.42, -.10)); [P(rbox('hs', .22, .03, .035, .01, mat('hdark', '#0a0a12', 1.), 1), v, (s * .16, -.49, .02)) for s in (-1, 1)]; [P(rbox('hb', .035, .03, .14, .01, mat('hdark', '#0a0a12', 1.), 1), v, (x * .09, -.49, -.17)) for x in (-1, 0, 1)]; P(cone('pl', .16, .75, redm(), 5), h, (0, .22, 1.02), (-.5, 0, 0)); return v
def _armour():
    w = mat('wall_ar', '#c2525a', .85); w2 = mat('wall_ar2', '#8a2f3e', .8); f = rbox('fl', 40, 90, .2, .01, checker('floor_ar', '#e8d8bc', '#7a3a34', .42), 1); f.location = (0, 20, -.1); g = gold(); L = []
    for s in (-1, 1):
        _wallbox(min(s * 5.6, s * 6.4), max(s * 5.6, s * 6.4), -20, 50, 0, 15, w); _wallbox(min(s * 5.6, s * 5.46), max(s * 5.6, s * 5.46), -20, 50, 0, 2.4, w2); _wallbox(min(s * 5.6, s * 5.4), max(s * 5.6, s * 5.4), -20, 50, 2.36, 2.54, g)
        for i in range(8): y = -8 + i * 7; _wallbox(min(s * 5.6, s * 5.1), max(s * 5.6, s * 5.1), y - .5, y + .5, 0, 13, cream(), .05)
    c = rbox('carpet', 3.4, 90, .06, .02, fabric('carpet', '#2a4a8a', .95, 40, .5), 1); c.location = (0, 20, .03); [setattr(rbox('ce', .16, 90, .07, .02, gold(), 1), 'location', (s * 1.62, 20, .035)) for s in (-1, 1)]
    for i in range(10): s = -1 if i % 2 else 1; r, h, v = _knight(); r.location = (s * KX * 1.18, -1 + (i // 2) * 4.6, .5); r.rotation_euler = (0, 0, -s * math.pi / 2); L.append((r, h, v))
    _wallbox(-6, 6, 42, 42.6, 0, 15, w); o = card('awin', nosamp(glow('awin', '#9ec4ff', 2.6)), 5.0, 8.6); o.location = (0, 41.9, 6.4); [_wallbox(x - .12, x + .12, 41.6, 41.9, 2, 10.8, cream()) for x in (-2.6, -.85, .85, 2.6)]; [_wallbox(-2.7, 2.7, 41.6, 41.9, z - .12, z + .12, cream()) for z in (2, 4.9, 7.8, 10.8)]
    for y in (1.2, 10.4, 19.6, 31): lamp3((0, y, 10.5), 1500, '#ffdca4', 1.0); curve([(0, y, 11), (0, y, 16)], .05, gold()); o = torus(.9, .09, gold(), 32, 8); o.location = (0, y, 11); [setattr(q, 'location', (math.cos(a) * .9, y + math.sin(a) * .9, 11.25)) for a in np.linspace(0, math.tau, 9)[:-1] for q in [rbox('cd', .12, .12, .34, .05, nosamp(glow('candle', '#ffd890', 14.)), 1)]]
    return L
def armour(k=1.): L = need('armour', _armour); look('mus', k); [visible(h, True) for r, h, v in L]; [setattr(v, 'rotation_euler', (0, 0, 0)) for r, h, v in L]; [(setattr(r, 'rotation_euler', (0, 0, -(1 if i % 2 == 0 else -1) * math.pi / 2)), setattr(r, 'location', ((1 if i % 2 == 0 else -1) * KX * 1.18, -1 + (i // 2) * 4.6, .5))) for i, (r, h, v) in enumerate(L)]; return L
def helm(p=None, rot=(0, 0, 0), s=1.):   # the loose helmet: football
    def mk(): h = joint('fhelm', None, (0, 0, 0)); c = joint('fh2', h, (0, 0, -.38)); _helmet(c); return h
    h = need('fhelm', mk); h.location = p or (0, 0, -50); h.rotation_euler = rot; h.scale = (s,) * 3; return h

# ---------------------------------------------------------------- set 4: the whale
RIBS = []
def _whale():
    b = bone(); f = rbox('fl', 70, 70, .2, .01, checker('floor_wh', '#dfe6ee', '#3a5a88', .42), 1); f.location = (0, 0, -.1); w = mat('wall_wh', '#2c4a86', .85); [_wallbox(-26, 26, 14, 15, 0, 26, w), _wallbox(-17, -16, -30, 15, 0, 26, w), _wallbox(16, 17, -30, 15, 0, 26, w)]; r = joint('whale', None, (0, 0, 0))
    spine = lambda u: V3(-11 + 23 * u, 1.2 * math.sin(u * 3), 7.6 + 1.6 * math.sin(u * math.pi) - 1.2 * u)
    for i in range(24): p = spine(i / 23); q = 1 - .6 * max(0, i / 23 - .4); P(rbox('ve', .62 * q, .75 * q, .75 * q, .14, b), r, p); P(rbox('vp', .22 * q, .16, 1.0 * q, .05, b), r, p + V3(0, 0, .75 * q))
    RIBS.clear()
    for i in range(9):
        p = spine(.20 + i * .062); R = 3.2 * math.sin(.55 + i * .26)
        for s in (-1, 1): q = P(curve([(p.x + .5 * v ** 2, p.y + s * R * .82 * math.sin(v * 2.5), p.z - R * 1.02 * (1 - math.cos(v * 2.5)), 1.1 - .55 * v) for v in np.linspace(0, 1, 13)], .19, b), r, (0, 0, 0)); RIBS.append((s, q))
    P(rbox('sk', 5.6, 2.6, 1.3, .5, b), r, (-14.2, 0, 7.4), (0, -.10, 0)); P(rbox('sk', 2.6, 3.4, 2.4, .8, b), r, (-11.4, 0, 7.8)); [P(rbox('ey', .5, .2, .6, .1, mat('hdark', '#0a0a12', 1.)), r, (-11.6, s * 1.72, 7.9)) for s in (-1, 1)]; [P(curve([(-10.6 - 6.8 * v, s * (1.7 - 1.0 * v ** 2), 6.2 - .9 * math.sin(v * 2.4)) for v in np.linspace(0, 1, 9)], .24, b), r, (0, 0, 0)) for s in (-1, 1)]; [P(rbox('tl', 2.6, .5, .3, .12, b), r, (12.6, s * 1.3, 6.4), (0, 0, s * .7)) for s in (-1, 1)]
    for u in (.12, .5, .85): p = spine(u); P(cyl('wi', .03, 20, steel2(), 6), r, p + V3(0, 0, 10.4))
    r.location = (0, 0, -3.0); lamp3((0, -4, 18), 2600, '#b8d0ff', 3); [lamp3((x, 3.5, .8), 420, '#5ad0ff', .8) for x in (-12, -4, 4, 11)]; [lamp3((x, -5, 9), 500, '#ffd8a0', 1.) for x in (-9, 5)]; return r
def whale(k=1., front=True):   # front=False: the ribs between us and the faces are not drawn, but still throw their shadows
    r = need('whale', _whale); look('mus', k)
    if not front: [(setattr(o, 'visible_camera', False), CAMH.append(o)) for s, o in RIBS if s < 0 or front is None]   # None: no ribs at all
    return r

# ---------------------------------------------------------------- set 5: the corridor and the mirror
def _corridor():
    w = mat('wall_co', '#3a7a6a', .85); w2 = mat('wall_co2', '#24524a', .8); f = rbox('fl', 12, 60, .2, .01, checker('floor_co', '#efe2c4', '#3a6a5a', .55), 1); f.location = (0, -20, -.1)
    for s in (-1, 1):
        _wallbox(min(s * 3.4, s * 4), max(s * 3.4, s * 4), -50, .1, 0, 12, w); _wallbox(min(s * 3.4, s * 3.28), max(s * 3.4, s * 3.28), -50, 0, 0, 2.3, w2); _wallbox(min(s * 3.4, s * 3.2), max(s * 3.4, s * 3.2), -50, 0, 2.26, 2.42, gold())
        for i in range(6): y = -3 - i * 6; o = rbox('fr', .2, 2.6, 3.2, .07, gold()); o.location = (s * 3.36, y, 5.2); o = rbox('fi', .22, 2.1, 2.7, .02, mat('fi%d' % (i % 3), ('#c85a4a', '#4a80b8', '#e0b060')[i % 3], .8)); o.location = (s * 3.33, y, 5.2)
    _wallbox(-4, 4, -.1, .4, 0, 12, w); _wallbox(-4, 4, -40.6, -40, 0, 12, w); _wallbox(-4, 4, -40, .1, 12, 12.4, w2); [lamp3((s * 2.6, y, 7.6), 160, '#ffc880', .4) for y in (-4, -16, -28) for s in (-1, 1)]; [setattr(rbox('sc', .3, .3, .5, .08, nosamp(glow('sconce', '#ffd080', 7.)), 2), 'location', (s * 3.2, y, 7.4)) for y in (-10, -22, -34) for s in (-1, 1)]; m = bpy.data.materials.new('mirror'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .015; b.inputs['Base Color'].default_value = (.86, .92, .95, 1); o = rbox('mir', 3.5, .04, 6.6, .005, m, 1); o.location = (0, -.14, 3.9)
    for s in (-1, 1): o = rbox('mf', .42, .4, 7.4, .12, gold()); o.location = (s * 1.95, -.2, 3.9); o = rbox('mf', 4.3, .4, .42, .12, gold()); o.location = (0, -.2, 3.9 + s * 3.5)
    o = rbox('mt', 1.5, .5, .9, .2, gold2()); o.location = (0, -.22, 7.7)
CAMH = []
def camhide(k): [(setattr(o, 'visible_camera', False), CAMH.append(o)) for o in k.root.children_recursive]   # only his reflection stays visible
def corridor(k=1.): need('corridor', _corridor); look('musdark', k); [setattr(o, 'visible_glossy', False) for o in AR]

# ---------------------------------------------------------------- set 6: outside at midnight
def _outside():
    R = random.Random(3); c, c2, w = '#efe2c8', '#d8c6a4', '#3a4a7a'; B = [(0, 6, 6, 34, 12, 12, 0, c), (0, -1.6, .5, 26, 4, 1.0, 0, c2), (0, -2.6, .25, 28, 4, .5, 0, c2), (0, -.6, 12.4, 22, 2.6, 1.0, 0, c2), (0, 6, 12.5, 35, 13, .6, 0, c2)] + [(x, -.8, 6.4, 1.1, 1.1, 11, 0, '#fff4de') for x in (-9.6, -6.4, -3.2, 3.2, 6.4, 9.6)] + [(x, -.8, 11.7, 1.6, 1.6, .5, 0, c2) for x in (-9.6, -6.4, -3.2, 3.2, 6.4, 9.6)] + [(0, .1, 4.2, 4.2, .4, 7.4, 0, '#1f7a72')]; B += [(x, -.05, 6, 1.9, .2, 4.4, 0, w) for x in (-14, -12, 12, 14)]
    box_cloud('museum', B, color_attr_mat('housem', .7)); me = bpy.data.meshes.new('ped'); me.from_pydata([(-11.4, -1.9, 12.9), (11.4, -1.9, 12.9), (0, -1.9, 16.4), (-11.4, 1, 12.9), (11.4, 1, 12.9), (0, 1, 16.4)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]); me.materials.append(mat('pedm', '#f6ead0', .7)); o = bpy.data.objects.new('ped', me); sc.collection.objects.link(o); t = text('MUSEUM', 1.15, gold(), .08); t.location = (0, -2.0, 13.75); t.rotation_euler = (math.pi / 2, 0, 0)
    d = bpy.ops.mesh.primitive_uv_sphere_add(radius=6.2, segments=32, ring_count=16, location=(0, 8, 17.2)); d = bpy.context.object; d.data.materials.append(nosamp(glow('domeg', '#ffd48a', 1.7))); dr = cyl('drum', 6.6, 6, mat('drumm', '#efe2c8', .7), 48); dr.location = (0, 8, 14.6); [curve([(math.cos(a) * 6.35 * math.cos(b), 8 + math.sin(a) * 6.35 * math.cos(b), 17.2 + 6.35 * math.sin(b)) for b in np.linspace(0, math.pi / 2, 9)], .15, steel2()) for a in np.linspace(0, math.tau, 13)[:-1]]
    g = rbox('ground', 200, 200, .2, .01, floor_mat('pla', '#7a88b0', '#66749c', '#4a5680'), 1); g.location.z = -.1; m = bpy.ops.mesh.primitive_uv_sphere_add(radius=8, segments=40, ring_count=20, location=(22, 120, 60)); bpy.context.object.name = 'themoon'; bpy.context.object.data.materials.append(nosamp(glow('moon', '#fff4d0', 3.2)))
    [setattr(card('win', nosamp(glow('wing', '#ffc870', 3.2)), 1.7, 4.2), 'location', (x, -.18, 6)) for x in (-14, -12, 12, 14, -8, -4.8, 4.8, 8)]; [lamp3((x, -2.4, 1.6), 700, '#ffc070', .6) for x in (-8, -4.8, 0, 4.8, 8)]
    for s in (-1, 1): [(setattr(cyl('lp', .12, 5, blackm(), 10), 'location', (s * 8, y, 2.5)), setattr(rbox('lg', .7, .7, .9, .15, nosamp(glow('lampg', '#ffd070', 9.))), 'location', (s * 8, y, 5.3))) for y in (-8, -18)]
def outside(k=1., w='mus'): need('outside', _outside); look(w, k); bpy.data.objects['themoon'].hide_render = w != 'mus'

# ---------------------------------------------------------------- small props
def _sandwich():
    r = joint('sw', None, (0, 0, 0)); b = mat('bun_t', '#f4dcae', .8); c = mat('crust', '#b87a3a', .7); P(rbox('s', .5, .44, .10, .04, b), r, (0, 0, .09)); P(rbox('s', .5, .44, .10, .04, b), r, (0, 0, -.09)); P(rbox('s', .53, .47, .07, .03, c), r, (0, 0, .125)); P(rbox('s', .55, .48, .04, .015, mat('salad', '#5ab83a', .6)), r, (0, 0, .025)); P(rbox('s', .50, .45, .05, .015, mat('cheese', '#ffc83a', .5)), r, (.02, 0, -.02)); return r
def sandwich(p, s=1., rot=(0, 0, 0), i=0): r = need('sw%d' % i, _sandwich); r.location = p; r.scale = (s,) * 3; r.rotation_euler = rot; return r
def _shards(n=70):
    m = mat('shard', '#cfeaff', .05); m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (.6, .85, 1, 1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .25; R = random.Random(9); L = []
    for i in range(n):
        k = R.uniform(.18, .75); a0 = R.uniform(0, 6); pts = [(math.cos(a0 + j * 2.1 + R.uniform(-.3, .3)) * k * R.uniform(.5, 1), 0, math.sin(a0 + j * 2.1 + R.uniform(-.3, .3)) * k * R.uniform(.5, 1)) for j in range(3)]; me = bpy.data.meshes.new('sh'); me.from_pydata([(x, y - .015, z) for x, y, z in pts] + [(x, y + .015, z) for x, y, z in pts], [], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]); me.materials.append(m); o = bpy.data.objects.new('sh', me); sc.collection.objects.link(o); L.append((o, V3(R.uniform(-OX, OX), -.35, R.uniform(OZ0, OZ1)), V3(R.gauss(0, 1.6), R.uniform(-7, -2), R.uniform(-1, 3.5)), V3(R.uniform(-7, 7), R.uniform(-7, 7), R.uniform(-7, 7)), R.uniform(0, 6)))
    return L
def shards(a, hitp=V3(.6, 0, 6.5)):   # a = seconds since the glass broke; a < 0 hides them; big a = lying on the floor
    L = need('shards', _shards)
    for o, p, v, w, z in L:
        o.hide_render = a < 0
        if a < 0: continue
        d = (p - hitp); vv = v + V3(d.x * .7, 0, d.z * .25); q = p + vv * a + V3(0, 0, -7 * a * a); g = .03 + .02 * (z % 1)
        if q.z <= g:
            tz = (vv.z + math.sqrt(max(0, vv.z ** 2 + 28 * (p.z - g)))) / 14; q = p + vv * tz; q.z = g; o.rotation_euler = (math.pi / 2, 0, z)
        else: o.rotation_euler = w * a
        o.location = q
def _bird3():
    r = joint('pig', None, (0, 0, 0)); a, b = mat('pg1', '#8a92ac', .7), mat('pg2', '#5c6484', .6); P(rbox('b', .42, .80, .42, .17, a), r, (0, 0, 0)); P(rbox('b', .30, .32, .34, .12, b), r, (0, -.42, .26)); P(cone('b', .05, .18, mat('beak', '#f0a030', .5), 4), r, (0, -.62, .24), (math.pi / 2, 0, 0)); P(rbox('b', .26, .5, .07, .03, b), r, (0, .58, .02)); [P(rbox('b', .02, .06, .07, .01, blackm(), 1), r, (s * .155, -.48, .30)) for s in (-1, 1)]; W = []
    for s in (-1, 1): j = joint('wg', r, (s * .17, -.02, .12)); P(rbox('w', .85, .46, .06, .03, a), j, (s * .42, 0, 0)); P(rbox('w', .55, .34, .05, .02, b), j, (s * 1.0, .06, 0)); W.append((j, s))
    return r, W
def pigeon(p, rz=0., flap=.5, s=1.3, pitch=0.): r, W = need('pig', _bird3); r.location = p; r.rotation_euler = (pitch, 0, rz); r.scale = (s,) * 3; [setattr(j, 'rotation_euler', (0, -q * flap, 0)) for j, q in W]; return r

def _radio():
    r = joint('hradio', None, (0, 0, 0)); b, y, d = blackm(), mat('tor_y', '#f2b81e', .35), mat('grille', '#4a4a5a', .5); P(rbox('rb', .62, .34, 1.12, .09, b), r, (0, 0, 0)); P(rbox('rb', .66, .38, .10, .04, y), r, (0, 0, .36)); P(rbox('rb', .66, .38, .06, .03, y), r, (0, 0, -.50))
    [P(rbox('rg', .44, .03, .035, .012, d), r, (0, -.175, -.06 - i * .075)) for i in range(6)]; P(cyl('ra', .045, .85, b, 14, .035), r, (-.20, .02, .95)); P(cyl('rk', .07, .14, d, 14), r, (.18, .02, .60)); P(cyl('rl0', .085, .05, gold(), 24), r, (.16, -.185, .20), (math.pi / 2, 0, 0)); l = P(cyl('rl', .062, .08, glow('radio_big', '#ff2a1a', 18.), 24), r, (.16, -.19, .20), (math.pi / 2, 0, 0)); P(rbox('rs', .20, .03, .12, .02, mat('scr', '#7ad0b0', .3)), r, (-.14, -.175, .20)); return r
def radio(p, rot=(0, 0, 0), on=1., s=.42):
    r = need('hradio', _radio); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; bpy.data.materials['radio_big'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .4 + 26 * on; return r
def _num(n, col):
    t = text(str(n), 1., nosamp(glow('num_' + col, col, 2.0)), .10); t.data.bevel_depth = .015; b = text(str(n), 1., mat('numb', '#141020', .6), .06); b.data.offset = .10; b.parent = t; b.location = (0, 0, -.06); return t
def numpop(n, head, u, k=1.25, col='#ffdf3a', up=1.05, y=-1.15):
    """a number that pops over a painted head; it floats in front of the frame, on the line from the camera to the head"""
    if u <= 0: return
    t = need('num%d%s' % (n, col), lambda: _num(n, col)); c = cam.location; h = Vector(head) + UP * up; f = (y - c.y) / (h.y - c.y); q = c + (h - c) * f; g = max(.01, back(u, 2.4)); t.location = q; t.scale = (k * f * g,) * 3; t.rotation_euler = cam.rotation_euler
def _badge2():
    r = joint('b2', None, (0, 0, 0)); g = mat('sam_metal', '#c9963a', .28, 1.); P(rbox('bd', .165, .024, .175, .02, badgem()), r, (0, 0, 0)); P(rbox('pin', .10, .02, .018, .006, steel()), r, (0, -.018, 0), (0, .5, 0)); P(text('9', .185, mat('bnum', '#120c20', .6), .006), r, (0, .016, 0), (math.pi / 2, 0, math.pi)); return r
def badge2(k, a, lift=0.):   # Sam's badge turning over on his chest; a = 0 back, 1 = the nine
    k.extra_on('badge', False); bpy.context.view_layer.update(); M = k.extra['badge'][0].matrix_world.copy(); r = need('b2', _badge2); f = fwd(k.root.rotation_euler.z); r.matrix_world = T(M.translation + f * (.05 + .16 * math.sin(math.pi * a) + lift)) @ (Euler((0, 0, k.root.rotation_euler.z + math.pi * a)).to_matrix().to_4x4()) @ Matrix.Diagonal((*k.root.scale, 1)); return r
GCOL = ('#1f7a72', '#a8362e', '#3a4ea0', '#7a4a9a', '#d8a840')
def _gate(i):
    r = joint('gate', None, (0, 0, 0)); c = GCOL[i]; m = mat('gm%d' % i, c, .5); m2 = mat('gn%d' % i, sk._rgb and '#%02x%02x%02x' % tuple(min(255, int(v * 1.28 + 14)) for v in sk._rgb(c)), .5); w = mat('gw%d' % i, ('#2c6078', '#c2525a', '#3a7a6a', '#8a6a4a', '#2c6078')[i], .85); [P(rbox('gw', 9, .8, 16, .02, w, 1), r, (s * 8.2, 0, 8)) for s in (-1, 1)]; P(rbox('gw', 8, .8, 6, .02, w, 1), r, (0, 0, 13)); [P(rbox('gp', .8, 1.2, 10.4, .1, cream() if i < 4 else gold()), r, (s * 4.0, -.1, 5.2)) for s in (-1, 1)]; P(rbox('gp', 9.2, 1.3, .9, .12, gold()), r, (0, -.1, 10.5)); f = P(rbox('gf', 26, 40, .2, .01, checker('floorm', '#f0e6d2', '#2f6f78', .42), 1), r, (0, -16, -.1)); L = []
    for s in (-1, 1):
        j = joint('gl', r, (s * 3.6, 0, 0)); P(rbox('gd', 3.58, .34, 10, .06, m), j, (-s * 1.79, 0, 5)); [P(rbox('gd', 2.6, .2, 2.4, .1, m2), j, (-s * 1.79, -.16, z)) for z in (2.0, 5.0, 8.0)]; P(torus(.34, .06, gold(), 24, 8), j, (-s * 3.1, -.32, 4.6), (math.pi / 2, 0, 0)); L.append(j)
    b = P(rbox('bolt', 5.4, .3, .6, .1, steel()), r, (0, -.45, 3.2)); [P(rbox('bk', .5, .5, .95, .08, gold2()), r, (x, -.38, 3.2)) for x in (-2.2, 2.2)]; return r, L, b, f
def gate(i, op, bolt=0., p=(0, 0, 0)):   # op 1 = wide open, 0 = shut; bolt 0..1 slides home
    r, L, b, f = need('gate%d' % i, lambda: _gate(i)); f.hide_render = 'hall' in REG and not REG['hall'][1].hide_render; f.hide_render and sill(False); r.location = p;   # two floors in the same place would render black
    [setattr(j, 'rotation_euler', (0, 0, s * op * 1.35)) for j, s in zip(L, (1, -1))]; b.location.x = lerp(6.2, 0, bolt); b.hide_render = bolt <= 0; return r
def _broom(): r = joint('broom', None, (0, 0, 0)); P(cyl('bs', .05, 3.4, mat('brw', '#d8a060', .5), 12), r, (0, 0, 2.1)); P(rbox('bh', 1.1, .26, .22, .05, mat('bh', '#c8302a', .5)), r, (0, 0, .42)); P(rbox('bb', 1.05, .22, .36, .03, fabric('bbr', '#e8c878', .95, 40, .9)), r, (0, 0, .18)); return r
def _rug():
    n, m = 40, 20; vs = []; fs = []; W, L = 5.2, 3.2
    for j in range(m + 1):
        for i in range(n + 1): x = (i / n - .5) * W; y = (j / m - .5) * L; vs.append((x, y, .05 + .42 * math.exp(-((x - .3) / .8) ** 2 - ((y + .3) / .6) ** 2) + .02 * math.sin(x * 9 + y * 5) * math.exp(-((x - .3) / 1.1) ** 2 - ((y + .3) / .8) ** 2)))
    fs = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]; me = bpy.data.meshes.new('rug'); me.from_pydata(vs, [], fs); me.materials.append(fabric('rugm', '#c22a3a', .95, 40, .6)); me.materials.append(fabric('rugm2', '#f2c04a', .95, 40, .6))
    for q in me.polygons: c = q.center; q.use_smooth = True; q.material_index = int(abs(c.x) > W / 2 - .34 or abs(c.y) > L / 2 - .34)
    o = bpy.data.objects.new('rug', me); sc.collection.objects.link(o); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .05; return o
def _mouse():
    r = joint('mouse', None, (0, 0, 0)); a = mat('mou', '#a8a0b0', .8); k = mat('mou2', '#f0a0a8', .6); P(rbox('m', .30, .26, .26, .11, a), r, (0, 0, 0)); [P(cyl('me', .10, .035, a, 18), r, (s * .15, .02, .17), (math.pi / 2, 0, 0)) for s in (-1, 1)]; [P(cyl('me', .065, .04, k, 18), r, (s * .15, .015, .17), (math.pi / 2, 0, 0)) for s in (-1, 1)]; [P(rbox('me', .05, .03, .07, .015, blackm()), r, (s * .07, -.13, .04)) for s in (-1, 1)]; P(rbox('mn', .06, .06, .045, .02, k), r, (0, -.15, -.03)); return r
def _loosecap():
    r = joint('lcap', None, (0, 0, 0)); q = 1.13; m = fabric('sam_hat', '#f2b81e', .7, 150, .2); d = fabric('sam_hat2', '#1d2a4a', .6, 150, .2); P(rbox('cb', .53 * q, .50 * q, .085, .03, d), r, (0, 0, -.015)); P(rbox('cc', .57 * q, .54 * q, .16, .075, m), r, (0, .012, .085), (-.06, 0, 0)); P(rbox('ct', .63 * q, .59 * q, .10, .05, m), r, (0, .02, .145), (-.10, 0, 0)); P(rbox('cv', .44 * q, .19 * q, .028, .012, blackm()), r, (0, -.315 * q, -.045), (.30, 0, 0)); P(rbox('ce', .10, .02, .11, .012, mat('sam_metal', '#c9963a', .28, 1.)), r, (0, -.292 * q, .058)); r.scale = (2, 2, 2); return r

# ================================================================ Parts 2 and 3
def P2(im): return ImageDraw.Draw(im)
def _grad(S, H_, a, b, H0=0): im = Image.new('RGB', (S, H_), a); d = P2(im); A, B_ = sk._rgb(a), sk._rgb(b); [d.line((0, y, S, y), fill=tuple(int(p + (q - p) * min(1, y / max(1, H_ * .62))) for p, q in zip(A, B_))) for y in range(H_)]; return im
def pic_dawn(S=800, H_=1090):
    im = Image.new('RGB', (S, H_)); d = P2(im); C = [np.array(sk._rgb(c), float) for c in ('#4a6ac0', '#e88aa0', '#ffb868', '#ffe6a0')]
    for y in range(H_): u = min(.9999, y / (H_ * .80)) * 3; a = int(u); d.line((0, y, S, y), fill=tuple(int(v) for v in C[a] + (C[a + 1] - C[a]) * (u - a)))
    g = Image.new('L', (S, H_), 0); P2(g).ellipse((150, 480, 650, 980), fill=150); im.paste(Image.new('RGB', (S, H_), '#fff4c8'), (0, 0), g.filter(ImageFilter.GaussianBlur(70))); d = P2(im); d.ellipse((270, 600, 530, 860), fill='#fffbe0'); R = random.Random(9); [d.ellipse((x, y, x + w, y + w * .16), fill='#ffd8c0') for x, y, w in ((60, 170, 260), (470, 260, 300), (120, 390, 200))]; x = -20
    while x < S: w = R.uniform(80, 150); h = R.uniform(60, 220) * (.45 + 1.1 * abs(x + w / 2 - S / 2) / S * 2); d.rectangle((x, 830 - h, x + w, H_), fill=R.choice(('#7a4a80', '#8a5488', '#6a4478'))); d.polygon([(x - 8, 830 - h), (x + w / 2, 830 - h - 46), (x + w + 8, 830 - h)], fill='#5a3868'); [d.rectangle((x + 16 + q * 34, 852 - h, x + 32 + q * 34, 880 - h), fill='#ffd070') for q in range(int((w - 20) // 34))]; x += w
    d.polygon([(0, H_), (0, 900), (S, 900), (S, H_)], fill='#c88a6a'); d.polygon([(330, 900), (470, 900), (640, H_), (160, H_)], fill='#ffd8a0'); return im
def pic_desert(S=900, H_=700):
    im = _grad(S, H_, '#3aa0e0', '#ffe0a8'); d = P2(im); d.ellipse((640, 60, 780, 200), fill='#fff2b0'); d.polygon([(90, 440), (270, 210), (450, 440)], fill='#e8a050'); d.polygon([(270, 210), (330, 440), (450, 440)], fill='#b86a34'); d.polygon([(380, 440), (500, 290), (620, 440)], fill='#e0964a'); d.polygon([(500, 290), (540, 440), (620, 440)], fill='#a85e30')
    for k, c in enumerate(('#f0b860', '#e8a44c', '#dc923e')): d.polygon([(0, H_)] + [(x, 440 + k * 70 + 34 * math.sin(x / 130 + k * 2)) for x in range(0, S + 20, 20)] + [(S, H_)], fill=c)
    return im
def pic_wheat(S=900, H_=700):
    im = _grad(S, H_, '#2f8ae0', '#d8f0f4'); d = P2(im); R = random.Random(3); [d.ellipse((x, y, x + w, y + w * .42), fill='#fffaf0') for x, y, w in ((80, 90, 220), (180, 60, 200), (560, 130, 240))]; d.rectangle((0, 420, S, 470), fill='#4a9a4a'); d.rectangle((0, 460, S, H_), fill='#f2c23a')
    for i in range(1500): x, y = R.uniform(0, S), R.uniform(460, H_); h = 16 + (y - 460) * .16; d.line((x, y, x + R.uniform(-6, 9), y - h), fill=R.choice(('#ffdc5a', '#e0a020', '#c88a18', '#ffe88a')), width=4)
    d.rectangle((640, 330, 760, 430), fill='#c8402e'); d.polygon([(620, 335), (700, 270), (780, 335)], fill='#5a2a24'); return im
def pic_night(S=900, H_=700):
    im = _grad(S, H_, '#141a52', '#6a4ab0'); d = P2(im); R = random.Random(8); [d.ellipse((x, y, x + q, y + q), fill='#ffe98a') for x, y, q in [(R.uniform(0, S), R.uniform(0, 330), R.uniform(4, 12)) for _ in range(50)]]; d.ellipse((90, 60, 230, 200), fill='#ffe06a'); d.ellipse((130, 50, 260, 180), fill='#1c2260'); x = -10
    while x < S:
        w = R.uniform(70, 130); h = R.uniform(170, 380); d.rectangle((x, 560 - h, x + w, 600), fill=R.choice(('#1a1f4a', '#26206a', '#17305a'))); [d.rectangle((x + 14 + a * 26, 560 - h + 20 + b * 34, x + 28 + a * 26, 560 - h + 40 + b * 34), fill='#ffc84a') for a in range(int((w - 20) // 26)) for b in range(int((h - 30) // 34)) if R.random() < .6]; x += w + 6
    d.rectangle((0, 590, S, H_), fill='#3a2f7a'); return im
def pic_snow(S=900, H_=900):
    im = _grad(S, H_, '#5a7ab8', '#dfeaf8'); d = P2(im); R = random.Random(5); d.polygon([(0, 560), (190, 280), (400, 560)], fill='#a8bcd8'); d.polygon([(190, 280), (130, 370), (190, 350), (250, 380)], fill='#ffffff'); d.polygon([(300, 560), (600, 210), (900, 560)], fill='#8ea6cc'); d.polygon([(600, 210), (510, 320), (600, 295), (700, 330)], fill='#ffffff'); d.rectangle((0, 550, S, H_), fill='#f4f8ff')
    for x, s in ((90, 1.), (260, .7), (700, .9), (830, 1.2)): [d.polygon([(x - 60 * s * k, 660 - 70 * s * (3 - i)), (x, 560 - 70 * s * (3 - i)), (x + 60 * s * k, 660 - 70 * s * (3 - i))], fill='#2f6a5a') for i, k in enumerate((.6, .8, 1.))]
    [d.ellipse((x, y, x + q, y + q), fill='#ffffff') for x, y, q in [(R.uniform(0, S), R.uniform(0, H_), R.uniform(5, 16)) for _ in range(260)]]; return im
def pic_sea(S=900, H_=900):
    im = _grad(S, H_, '#3a5a90', '#f0b088'); d = P2(im)
    for k, c in enumerate(('#2a7a9a', '#1f6688', '#175474', '#0f4262')): d.polygon([(0, H_)] + [(x, 470 + k * 90 + 40 * math.sin(x / 90 + k * 1.7)) for x in range(0, S + 15, 15)] + [(S, H_)], fill=c); d.line([(x, 470 + k * 90 + 40 * math.sin(x / 90 + k * 1.7)) for x in range(0, S + 15, 15)], fill='#d8f4ff', width=9)
    d.polygon([(330, 430), (620, 400), (570, 520), (380, 530)], fill='#7a3a22'); d.rectangle((455, 150, 470, 420), fill='#4a2a1c'); d.polygon([(470, 160), (470, 390), (610, 370)], fill='#fff4dc'); d.polygon([(452, 190), (452, 400), (350, 390)], fill='#f0e0c0'); return im
def pic_fruit(S=900, H_=900): im = _grad(S, H_, '#5a3a4a', '#9a5a48'); d = P2(im); d.ellipse((120, 60, 780, 720), fill='#a8684e'); d.rectangle((0, 640, S, H_), fill='#6a3a2a'); return im
GX = (-15.4, -5.2, 5.0, 15.2, 25.4); GP2 = (pic_desert, pic_wheat, pic_night, pic_desert, pic_wheat)
def _gallery():   # the long gallery: five huge pictures in a row, each one deep enough to run through
    w = mat('wall_ga', '#7a3a68', .85); w2 = mat('wall_ga2', '#542448', .8); f = rbox('fl', 90, 40, .2, .01, checker('floor_ga', '#f0e2c8', '#8a4a6a', .42), 1); f.location = (5, -18, -.1); HW, Z0, Z1 = 4.3, 1.0, 7.6; xs = [-40] + [v for x in GX for v in (x - HW, x + HW)] + [50]
    for a, b in zip(xs[::2], xs[1::2]): _wallbox(a, b, -.5, 0, 0, 14, w)
    for i, x in enumerate(GX):
        _wallbox(x - HW, x + HW, -.5, 0, 0, Z0, w); _wallbox(x - HW, x + HW, -.5, 0, Z1, 14, w); pframe(x, Z0, Z1, HW, w=.42); o = card('gp', imgmat('gal%d' % i, GP2[i](), .85), 10.2, 7.9); o.location = (x, 5.2, 4.4); c = ('#e8a44c', '#f2c23a', '#3a2f7a', '#e8a44c', '#f2c23a')[i]; _wallbox(x - 5.08, x + 5.08, 0, 5.2, Z0 - .3, Z0, mat('gf%d' % i, c, .8)); lamp3((x, 1.0, 7.4), 330, ('#ffe0a0', '#fff0b8', '#b0a0ff', '#ffe0a0', '#fff0b8')[i], .8); o = rbox('gl', 2.6, .3, .2, .08, gold()); o.location = (x, -1.3, 9.0)
        if i in (1, 4): R = random.Random(i); box_cloud('wh%d' % i, [(x + R.uniform(-4.9, 4.9), R.uniform(.25, 1.0) if R.random() < .5 else R.uniform(3, 4.6), Z0 + .5, .07, .07, R.uniform(.8, 1.5), R.uniform(0, 3), R.choice(('#ffdc5a', '#e0a020', '#ffe88a', '#c88a18'))) for _ in range(300)], color_attr_mat('housem', .7))
    _wallbox(-40, 50, -.64, -.5, 0, .7, w2); [_wallbox(-40, 50, -.7, -.5, z - .08, z + .08, gold()) for z in (.72, 10.2)]; [lamp3((x, -5.5, 10), 900, '#ffe2b8', 1.5) for x in (-20, -10, 0, 10, 20, 30)]
def gallery(k=1.): need('gallery', _gallery); look('mus', k)
def _bigpic(name, im, wallc, floorc, y1=4.):
    def mk():
        w = mat('wb_' + name, wallc, .85); f = rbox('fl', 60, 60, .2, .01, checker('fb_' + name, '#f0e2c8', floorc, .42), 1); f.location = (0, -28, -.1); HW, Z0, Z1 = 3.6, 1.2, 8.6; [_wallbox(s * HW if s > 0 else -26, 26 if s > 0 else -HW, -.5, 0, 0, 16, w) for s in (-1, 1)]; _wallbox(-HW, HW, -.5, 0, 0, Z0, w); _wallbox(-HW, HW, -.5, 0, Z1, 16, w); pframe(0, Z0, Z1, HW, w=.6); o = card('bp', imgmat('bp_' + name, im(), .95), 10.5, 10.5); o.location = (0, y1, 5.6); _wallbox(-5, 5, 0, y1, Z0 - .3, Z0, mat('bf_' + name, {'snow': '#f4f8ff', 'sea': '#1f6688', 'fruit': '#7a4430', 'school': '#6ab84a'}[name], .7)); lamp3((0, 1.2, 8.2), 420, '#fff4e0', .8)
    return need('bp_' + name, mk)
def _wave():   # a wave that jumps out of its frame
    b = []; R = random.Random(4)
    for i in range(420):
        a = R.uniform(-1.15, 1.15); r = R.uniform(.2, 1.) ** .6; q = R.uniform(.25, .8); b.append((a * 2.9, -r * 2.6, 1.0 + 3.0 * (1 - r) * math.cos(a) + R.uniform(-.2, .4), q, q, q * .8, R.uniform(0, 3), R.choice(('#2a9ac8', '#1f7eb0', '#4ac0e0', '#e8fbff', '#bff0ff', '#1a6a9c'))))
    return box_cloud('wave', b, color_attr_mat('wavem', .12))
def _snowbits():
    m = mat('snowb', '#ffffff', .8); R = random.Random(6); L = []
    for i in range(70): s = R.uniform(.05, .16); b = rbox('sb', s, s, s, s * .3, m, 1); L.append((b, V3(R.uniform(-4, 4), R.uniform(-6, .5), R.uniform(0, 8)), R.uniform(1, 2.4), R.uniform(0, 6)))
    return L
def snowfall(t): [setattr(b, 'location', (p.x + .3 * math.sin(t * 2 + q), p.y, (p.z - v * t) % 8)) for b, p, v, q in need('snowb', _snowbits)]
def snowcap(k, i):   # snow on hat and shoulders
    m = mat('snowb', '#ffffff', .8); r = need('snc%d' % i, lambda: (lambda r: [P(rbox('s', .92, .86, .26, .12, m), r, (0, 0, 0)), P(rbox('s', .5, .5, .24, .1, m), r, (.1, .05, .15)), r][-1])(joint('snc', None, (0, 0, 0)))); bpy.context.view_layer.update(); r.location = H(k) + UP * {'two': 1.02, 'three': .78, 'five': .72, 'seven': .85}.get(k.name, .75); r.rotation_euler = (0, 0, k.root.rotation_euler.z); return r
def _fruit():
    def ap(c, x, y, z, s, st=True): o = rbox('fr', s, s, s * .94, s * .42, mat('fru' + c, c, .3), 5); o.location = (x, y, z + s * .47); st and setattr(cyl('st', .06, .5, wood2(), 8), 'location', (x, y, z + s * 1.02)); return o
    ap('#d8302a', -2.4, 1.6, 1.2, 2.0); ap('#e8a020', 2.5, 1.3, 1.2, 1.7); ap('#58a838', 2.0, 2.6, 1.2, 2.4)
    R = random.Random(2)
    for i in range(16): o = rbox('gr', .62, .62, .62, .28, mat('grape', '#6a3aa8', .2), 4); o.location = (-1.2 + R.uniform(-.8, .8), 2.6 + R.uniform(-.4, .4), 1.5 + (i // 5) * .5)
def posy(p, s=1., rot=(0, 0, 0)):   # a small bunch of flowers
    def mk():
        r = joint('posy', None, (0, 0, 0)); R = random.Random(4); g = mat('stem', '#3a8a3a', .7); C = ('#e2483d', '#f7d23e', '#e86fa6', '#ffffff', '#f28a3a')
        for i in range(9): x, y = R.uniform(-.24, .24), R.uniform(-.16, .16); z = R.uniform(.30, .52); P(cyl('ps', .022, z + .35, g, 6), r, (x * .6, y * .6, (z - .35) / 2)); [P(rbox('pf', .15, .11, .10, .04, mat('pet%d' % (i % 5), C[i % 5], .6), 1), r, (x + .085 * math.cos(a), y - .02, z + .085 * math.sin(a))) for a in (0, 1.57, 3.14, 4.71)]; P(rbox('pc', .09, .15, .09, .03, gold2(), 1), r, (x, y - .02, z))
        P(rbox('pw', .26, .22, .30, .06, mat('wrap', '#fff4dc', .8)), r, (0, 0, -.18)); return r
    r = need('posy', mk); r.location = p; r.scale = (s,) * 3; r.rotation_euler = rot; return r
def pear(p, s=1., rot=(0, 0, 0)):
    def mk(): r = joint('pear', None, (0, 0, 0)); m = mat('pearm', '#b8d048', .35); P(rbox('p', .42, .42, .40, .19, m, 4), r, (0, 0, 0)); P(rbox('p', .27, .27, .34, .12, m, 4), r, (0, 0, .24)); P(cyl('p', .022, .16, wood2(), 8), r, (0, 0, .46)); return r
    r = need('pear', mk); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def prints(spots):   # wet, colourful footprints on the floor: (x, y, rz, colour, 0..1)
    C = ('#e23a2a', '#1f6fe0', '#f2b81e', '#2fa86a', '#8a4ad0', '#f07ab0')
    def mk():
        L = []
        for i in range(48): r = joint('fp', None, (0, 0, 0)); m = mat('fpm%d' % (i % 6), C[i % 6], .08); P(rbox('f', .34, .40, .012, .005, m), r, (0, -.12, 0)); P(rbox('f', .30, .20, .012, .005, m), r, (0, .26, 0)); L.append(r)
        return L
    L = need('prints', mk)
    for i, r in enumerate(L):
        v = i < len(spots) and spots[i][3] > 0; visible(r, v)
        if v: x, y, z, a = spots[i]; r.location = (x, y, .008); r.rotation_euler = (0, 0, z); r.scale = (a, a, 1)
def clockface(p, hh, mm, s=1., rot=0.):
    def mk():
        r = joint('clock', None, (0, 0, 0)); P(cyl('c', 1.0, .16, gold(), 40), r, (0, 0, 0), (math.pi / 2, 0, 0)); P(cyl('c', .86, .18, mat('clockw', '#fff8e4', .5, 0, '#fff0d0', .35), 40), r, (0, -.02, 0), (math.pi / 2, 0, 0)); [P(rbox('ct', .06, .03, .16 if i % 3 == 0 else .09, .01, blackm(), 1), r, (math.sin(i * math.tau / 12) * .72, -.12, math.cos(i * math.tau / 12) * .72), (0, i * math.tau / 12, 0)) for i in range(12)]; a, b = joint('hh', r, (0, -.14, 0)), joint('mh', r, (0, -.17, 0)); P(rbox('h', .10, .03, .46, .02, blackm(), 1), a, (0, 0, .20)); P(rbox('h', .07, .03, .68, .02, redm(), 1), b, (0, 0, .30)); P(cyl('hc', .07, .1, gold(), 14), r, (0, -.17, 0), (math.pi / 2, 0, 0)); return r, a, b
    r, a, b = need('clock', mk); r.location = p; r.scale = (s,) * 3; r.rotation_euler = (0, 0, rot); a.rotation_euler = (0, (hh + mm / 60) * math.tau / 12, 0); b.rotation_euler = (0, mm * math.tau / 60, 0); return r
def _fifth():
    c = card('sunst', nosamp(imgmat('sunst', _street_card(), 1.5)), 8.4, 8.4); c.location = (0, 3.0, 4.6); g = card('sung', nosamp(glow('sunglow', '#ffe0a0', .9)), 12, 12); g.location = (0, 3.4, 5); w = card('mwin', nosamp(glow('nightw', '#2a4aa8', 1.2)), 1.7, 2.5); w.location = (-4.7, -.62, 5.2); m = cyl('mw', .36, .02, nosamp(glow('moonw', '#fff6d8', 5.)), 28); m.location = (-4.5, -.66, 5.7); m.rotation_euler = (math.pi / 2, 0, 0)
    for x in (-5.6, -4.7, -3.8): _wallbox(x - .08, x + .08, -.8, -.6, 3.9, 6.5, cream())
    for z in (3.9, 5.2, 6.5): _wallbox(-5.7, -3.7, -.8, -.6, z - .08, z + .08, cream())
def _backwall():   # the far wall of the room with the fifth door
    w = mat('wall_ga', '#7a3a68', .85); y = -24; _wallbox(-30, 30, y - .5, y, 0, 16, wallm()); _wallbox(-30, 30, y, y + .14, 0, 2.6, wall2()); [_wallbox(-30, 30, y, y + .26, z - .09, z + .09, gold()) for z in (2.66, 13.4)]
    for i, x in enumerate((-13.5, -4.6, 4.6, 13.5)): o = card('bwp', imgmat('bwp%d' % i, (pic_wheat, pic_night, pic_desert, pic_wheat)[i](), .35), 5.4, 4.3); o.location = (x, y + .12, 7.4); o.rotation_euler = (0, 0, math.pi); [_wallbox(x + a - .2, x + a + .2, y, y + .4, 5.0, 9.8, gold(), .05) for a in (-2.8, 2.8)]; [_wallbox(x - 3.0, x + 3.0, y, y + .4, z - .2, z + .2, gold(), .05) for z in (5.1, 9.7)]; lamp3((x, y + 3.2, 10.6), 230, '#ffd8a0', .8)
def fifth(op, k=1.):   # the door that is not a door: gold frame, sunrise inside, night in the window
    look('mus', k); r = gate(4, op); r.scale = (.78, 1, .78); need('fifth', _fifth); need('backwall', _backwall); clockface((4.75, -.62, 5.5), 4, 2, .85); return r
def _street3():
    R = random.Random(12); C = ('#ef8a5c', '#f4bb5c', '#57b3a8', '#e06a80', '#f6e2b4', '#6f9ae0'); b = []; g = rbox('sg', 60, 80, .2, .01, floor_mat('stp', '#e8caa0', '#d8b488', '#b89468'), 1); g.location = (0, 10, -.1)
    for s in (-1, 1):
        for i in range(6):
            y = -9 + i * 6.2; h = 7.5 + R.uniform(0, 3.5); c = C[(i + (s > 0) * 2) % 6]; x = s * 8.2; b += [(x, y, h / 2, 5, 5.9, h, 0, c), (x, y, h + .2, 5.8, 6.1, .4, 0, '#fff4dc'), (x, y, h + .9, 4.4, 5.8, 1.0, 0, '#a8443a'), (x, y, h + 1.8, 2.6, 5.4, 1.0, 0, '#8a3630'), (x - s * 2.55, y, 1.6, .2, 1.6, 3.2, 0, '#fff4dc'), (x - s * 2.6, y, 1.5, .2, 1.2, 2.9, 0, R.choice(('#2f5a6a', '#7a3a2a', '#5a3a6a')))]
            for z in (4.6, 7.0):
                if z < h - 1.2:
                    for q in (-1.6, 1.6): b += [(x - s * 2.52, y + q, z, .2, 1.4, 1.7, 0, '#fff4dc'), (x - s * 2.6, y + q, z, .2, 1.0, 1.3, 0, '#4a78a8'), (x - s * 2.8, y + q, z - 1.0, .5, 1.5, .28, 0, '#8a5a3a')] + [(x - s * 2.85, y + q + v, z - .72, .34, .3, .34, 0, R.choice(('#e2483d', '#f7d23e', '#e86fa6', '#ffffff'))) for v in (-.5, 0, .5)]
            b += [(x - s * 3.2, y + 1.9, .35, .9, .9, .7, 0, '#c8683a')] + [(x - s * 3.2 + R.uniform(-.3, .3), y + 1.9 + R.uniform(-.3, .3), .95 + R.uniform(0, .3), .3, .3, .3, 0, R.choice(('#e2483d', '#f7d23e', '#e86fa6', '#58a838'))) for _ in range(7)]
    box_cloud('street3', b, color_attr_mat('housem', .7))
    im = _grad(1100, 1100, '#2f8ae4', '#bfe6f8'); d = P2(im); R = random.Random(3)
    for i in range(1500): x, y = R.uniform(-60, 1100), R.uniform(0, 1100); q = tuple(max(0, min(255, int(v + R.uniform(-15, 15)))) for v in im.getpixel((min(1099, max(0, int(x))), min(1099, int(y))))); a = R.uniform(-.35, .35); L_ = R.uniform(60, 170); d.line((x, y, x + L_ * math.cos(a), y + L_ * math.sin(a)), fill=q, width=R.randint(9, 20))
    for x, y, w in ((160, 260, 260), (720, 170, 300), (470, 420, 200)): [d.ellipse((x + v * w * .28, y + abs(v) * w * .08, x + v * w * .28 + w * .42, y + abs(v) * w * .08 + w * .3), fill='#fffaf0') for v in (-1, 0, 1)]
    o = card('skyw', imgmat('skywall', im, .9), 34, 34); o.location = (0, 27, 13)
def _dog():
    r = joint('dog', None, (0, 0, 0)); a = mat('dg', '#c8803a', .8); w = mat('dg2', '#fff0d8', .8); P(rbox('d', .62, 1.25, .62, .2, a), r, (0, 0, 0)); P(rbox('d', .62, .60, .60, .18, a), r, (0, -.85, .42)); P(rbox('d', .34, .34, .28, .1, w), r, (0, -1.20, .32)); P(rbox('d', .12, .08, .09, .03, blackm()), r, (0, -1.38, .40)); [P(rbox('d', .14, .3, .40, .06, mat('dg3', '#8a4a20', .8)), r, (s * .34, -.80, .46), (0, s * .3, 0)) for s in (-1, 1)]; [P(rbox('d', .08, .04, .11, .02, blackm()), r, (s * .16, -1.16, .56)) for s in (-1, 1)]; [P(rbox('d', .19, .62, .19, .07, a if y > 0 else w), r, (s * .22, y, -.30), (q, 0, 0)) for s in (-1, 1) for y, q in ((-.72, .35), (.76, -.35))]; P(rbox('d', .13, .13, .62, .05, w), r, (0, .72, .42), (-.6, 0, 0)); return r
def dog(p, rz=0., pitch=0.): r = need('dog', _dog); r.location = p; r.rotation_euler = (pitch, 0, rz); r.scale = (1.15,) * 3; return r
CAST['baker'] = dict(name='baker', scale=2.1, coat='#fff8ec', trim='#d8d0c0', inner='#fff8ec', pants='#6a8ab0', shoes='#5a3a28', hair2=('#4a2a18', '#a8683a'), hair_kind='mutton', eye='#4a7a3a', brow='#5a3420', skin='#f2bc9a', jacket='plain', hat='beret', hat_c='#ffffff', hat_c2='#f0e8dc', stache='#6a3a20', stache_k=1.2, mood='calm', seed=5, per=40)
def street(k=1., full=1., size=.7): need('street3', _street3); look('mday', k); paint(1., full, size)
def _digit(tail=True):   # a painted badge number whose tail can curl shut: 9 becomes 8
    m = mat('paintnum', '#120c20', .25); top = curve([(math.cos(a) * .27, 0, .24 + math.sin(a) * .25) for a in np.linspace(0, math.tau, 33)[:-1]], .075, m, closed=True); th = np.linspace(.42 * math.pi, .42 * math.pi - math.tau, 49); bot = curve([(math.cos(a) * .31, 0, -.27 + math.sin(a) * .29) for a in th], .075, m); r = joint('dg', None, (0, 0, 0)); P(top, r, (0, 0, 0)); P(bot, r, (0, 0, 0)); g = P(rbox('bp', 1.65, .24, 1.75, .18, badgem()), r, (0, .16, 0)); return r, bot
def bigbadge(p, u, s=1., rot=(0, 0, 0)): r, b = need('digit', _digit); b.data.bevel_factor_end = lerp(.60, 1., u); r.location = p; r.scale = (s,) * 3; r.rotation_euler = rot; return r
def drips(k, a, s='R', n=5):   # blue paint running down from the fingertips
    def mk(): m = mat('wetblue', '#1f6fe0', .12); return [rbox('dr', .05 + .02 * (i % 3), .05, 1., .02, m) for i in range(8)]
    L = need('drips', mk); bpy.context.view_layer.update(); A = k.cur.arm.matrix_world; b = k.cur.bone('h' + s); w, f = A @ b.head, A @ b.tail; R = random.Random(3)
    for i, o in enumerate(L): l = .75 * a * R.uniform(.35, 1.); o.hide_render = l < .03; o.scale = (1, 1, max(.01, l)); o.location = f + V3(-.10 + i * .03, -.13 - .012 * (i % 3), -.02 - l / 2)
def wetgone(k, u): L = k.extra.get('wet', []); [setattr(q, 'hide_render', q.hide_render or u > (i + .5) / len(L)) for i, q in enumerate(L)]

# ================================================================ Part 3
def _book():
    r = joint('book', None, (0, 0, 0)); c = mat('bookc', '#c8302a', .5); p_ = mat('bookp', '#fff6e0', .8)
    for s in (-1, 1): j = joint('bj', r, (0, 0, 0)); j.rotation_euler = (0, -s * .22, 0); P(rbox('b', .52, .72, .035, .012, c), j, (s * .27, 0, 0)); P(rbox('b', .48, .66, .05, .012, p_), j, (s * .26, 0, .035)); P(rbox('b', .34, .30, .012, .004, mat('bookq%d' % s, ('#5ab0e0', '#f2a83a')[s > 0], .7)), j, (s * .26, .10, .064)); [P(rbox('b', .34, .025, .01, .003, blackm(), 1), j, (s * .26, -.14 - i * .07, .064)) for i in range(3)]
    return r
def book(p, rot=(0, 0, 0), s=1.6): r = need('book', _book); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _under():   # under the long table: a low, warm cave of white cloth
    fl, fl2 = mat('pfloor', '#c07a44', .55), mat('pfloor2', '#a86632', .55); [_wallbox(-7 + i * .94, -7 + i * .94 + .92, -8, 8, -.3, 0, fl if i % 2 else fl2, .02) for i in range(15)]; c = fabric('cloth', '#f6ead0', .9, 60, .4); g = mat('clothg', '#f2dcb0', .95, 0, '#ffd890', .30); vs = []; n = 60
    for i in range(n + 1): u = i / n; a = PI_ * u; x = -4.2 * math.cos(a); y = 2.6 * math.sin(a) ** .6; q = .10 * math.sin(i * 1.9); vs += [(x + q * .3, y + q, 0), (x, y, 4.3)]
    me = bpy.data.meshes.new('uc'); me.from_pydata(vs, [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]); [setattr(q, 'use_smooth', True) for q in me.polygons]; me.materials.append(g); o = bpy.data.objects.new('uc', me); sc.collection.objects.link(o); _wallbox(-4.6, 4.6, -3.4, 3.0, 4.2, 4.5, wood2()); [_wallbox(x - .16, x + .16, 1.9, 2.2, 0, 4.2, wood()) for x in (-3.2, 3.2)]
PI_ = math.pi
def _boot2(): r = joint('boot2', None, (0, 0, 0)); m = mat('one_shoe', '#2c211c', .45); P(rbox('b', .42, .74, .30, .10, m), r, (0, -.30, .16)); P(rbox('b', .40, .42, .55, .09, m), r, (0, .0, .42), (.35, 0, 0)); P(rbox('b', .16, .06, .14, .02, gold()), r, (0, -.52, .33)); P(rbox('b', .36, 1.0, .36, .1, fabric('one_pants', '#5a4a3a', .9, 190, .4)), r, (0, .55, .62), (.35, 0, 0)); return r
def _hlamps():   # hanging globe lamps down both sides of the great hall, pair after pair
    L = []
    for k in range(5):
        y = -25.4 + 3.6 * k; m = nosamp(glow('hlg%d' % k, '#ffd890', 1.)); ls = [lamp3((s * 3.1, y, 6.6), 1., '#ffd8a0', .5) for s in (-1, 1)]
        for s in (-1, 1): o = bpy.ops.mesh.primitive_uv_sphere_add(radius=.46, segments=24, ring_count=12, location=(s * 3.1, y, 7.3)); o = bpy.context.object; o.data.materials.append(m); [setattr(q, 'use_smooth', True) for q in o.data.polygons]; curve([(s * 3.1, y, 7.7), (s * 3.1, y, 20)], .05, gold()); q = cyl('hlc', .24, .16, gold(), 20); q.location = (s * 3.1, y, 7.78)
        L.append((m, ls))
    return L
def nightdoor(on):   # night outside the front doors instead of the sunrise
    c = need('nightc', lambda: card('nightc', nosamp(glow('nightcm', '#31509c', .55)), 7.9, 10.8)); c.location = (0, HY + .315, 5.4); c.rotation_euler = (0, 0, math.pi); c.hide_render = not on
def hlamps(on):
    for (m, ls), v in zip(need('hlamps', _hlamps), on): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .05 + 9 * v; [setattr(l.data, 'energy', 420 * v + .01) for l in ls]
def tumble(k, c, a, rz=0.):   # rolling through the air around the belly
    M = Euler((a, 0, rz)).to_matrix(); k.root.rotation_euler = M.to_euler(); k.root.location = Vector(c) - M @ V3(0, 0, 2.0)
def _shaft():   # first sunlight through the dome
    m = bpy.data.materials.new('shaft'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); a = nt.nodes.new('ShaderNodeBsdfTransparent'); e_ = nt.nodes.new('ShaderNodeEmission'); e_.name = 'em'; e_.inputs[0].default_value = (*hexrgb('#ffc466'), 1); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .0; mr.inputs[2].default_value = .85; mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0; mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.name = 'amt'; nt.links.new(lw.outputs['Facing'], mr.inputs[0]); nt.links.new(mr.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], e_.inputs[1]); ad = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(a.outputs[0], ad.inputs[0]); nt.links.new(e_.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; b = cyl('shaftc', 1.75, 26, m, 40, 1.1); b.visible_shadow = False; b.location = STAR + V3(0, -5.5, 12.2); b.rotation_euler = (-.42, 0, 0); s = bpy.data.lights.new('shs', 'SPOT'); s.spot_size = .30; s.spot_blend = .35; s.color = hexrgb('#ffdf9a'); s.shadow_soft_size = .3; so = bpy.data.objects.new('shs', s); sc.collection.objects.link(so); so.location = STAR + V3(0, -10.7, 23.9); so.rotation_euler = (STAR - so.location).to_track_quat('-Z', 'Y').to_euler(); return m, s
def shaft(u): m, s = need('shaft', _shaft); m.node_tree.nodes['amt'].inputs[1].default_value = .11 * u; s.energy = 60000 * u + .1
def pic_school(S=900, H_=900):
    im = _grad(S, H_, '#3a9ae8', '#d8f2ff'); d = P2(im); [d.ellipse((x + v * w * .28, y + abs(v) * w * .08, x + v * w * .28 + w * .42, y + abs(v) * w * .08 + w * .3), fill='#fffaf0') for x, y, w in ((120, 120, 220), (620, 90, 240)) for v in (-1, 0, 1)]; d.ellipse((-200, 380, 520, 900), fill='#7ac85a'); d.ellipse((380, 420, 1150, 950), fill='#5ab048'); d.rectangle((0, 600, S, H_), fill='#6ab84a'); d.rounded_rectangle((250, 330, 660, 560), 40, fill='#f7b92a'); [d.rounded_rectangle((280 + i * 92, 365, 355 + i * 92, 440), 10, fill='#bfe8fa') for i in range(4)]; [d.ellipse((x, 520, x + 74, 594), fill='#2a2a3a') for x in (310, 530)]; return im
def _pupils():
    R = random.Random(21); b = []; k = 0
    for row in range(3):
        for i in range(10):
            x = -3.05 + i * .68 + (row % 2) * .10; y = .75 + row * .85; z = 1.2 + row * .92; c = R.choice(CROWD); sk_ = R.choice(SKINS); h = R.choice(HAIRS); k += 1
            if row == 1 and i == 6: continue
            b += [(x, y, z + .72, .42, .28, .62, 0, c), (x, y, z + 1.26, .48, .42, .46, 0, sk_), (x, y + .03, z + 1.50, .52, .46, .16, 0, h), (x, y + .20, z + 1.32, .52, .10, .36, 0, h), (x - .11, y, z + .22, .17, .2, .44, 0, '#3a3a5a'), (x + .11, y, z + .22, .17, .2, .44, 0, '#3a3a5a'), (x - .28, y, z + .74, .13, .18, .5, 0, c), (x + .28, y, z + .74, .13, .18, .5, 0, c)] + [(x + s * .11, y - .215, z + 1.29, .07, .02, .10, 0, '#201828') for s in (-1, 1)] + [(x, y - .215, z + 1.13, .16, .02, .035, 0, '#a03a3a')]
    return box_cloud('pupils', b, color_attr_mat('housem', .7))
CAST['pupil'] = dict(name='pupil', scale=1.1, coat='#f2b81e', trim='#c8283a', inner='#fff2d8', pants='#3a4a8a', shoes='#c8283a', hair2=('#5a2a14', '#d8863a'), hair_kind='messy', eye='#2f8a5a', brow='#6a3a1c', skin='#f2c8a8', jacket='rain', mood='calm', seed=14, per=40)
def school(t, wave=True):
    _bigpic('school', pic_school, '#3a4f8a', '#4a5f9a'); need('pupils', _pupils); look('mus', 1.15); pl = need('plate2', lambda: [rbox('plate', 3.9, .1, .56, .04, mat('plm', '#e8b850', .3, 1.)), text('THE SCHOOL TRIP', .33, mat('pltx', '#2a1a10', .6))]); pl[0].location = (0, -1.02, .33); pl[1].location = (0, -1.09, .32); pl[1].rotation_euler = (math.pi / 2, 0, 0); gl = need('pane2', lambda: _wallbox(-3.6, 3.6, -.36, -.33, 1.2, 8.6, glassy(), .0)); bpy.data.materials['glassm'].node_tree.nodes['Mix Shader'].inputs[0].default_value = .07; [setattr(a, 'visible_glossy', False) for a in AR]
    paint(1., 0., .45); k = who('pupil'); k.place(-3.05 + 6 * .68 + .10, 1.52, 1.2 + .92 + .16, 0); k.pose('Idle_Loop', t); k.face(blink=blink(t, 6), mouth='grin', look=(0, 0), mood='calm')
    if wave: q = math.sin(t * 9); arm(k, 'R', (-.72, .25, .70), (-.10 + .50 * q, .15, 1))
    return k

# ---------------------------------------------------------------- frame bookkeeping
def clear9():
    for r, c in REG.values(): c.hide_render = True
    for o in AR: o.hide_render = True; o.visible_glossy = True
    while CAMH: CAMH.pop().visible_camera = True
    if SILL: sill(True)
    if 'pane' in REG: REG['pane'][0].location = (0, 0, 0)
    if 'chair9' in REG: REG['chair9'][0].rotation_euler = (0, 0, 0)
    if 'armour' in REG: [setattr(q, 'location', (((1 if i % 2 == 0 else -1) * KX * 1.18, -1 + (i // 2) * 4.6, .5))) for i, (q, _, _) in enumerate(REG['armour'][0])]
    paint(); GL.inputs['Strength'].default_value = .30
    if 'radio_red' in bpy.data.materials: bpy.data.materials['radio_red'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 14.
def red(on, e=30.): bpy.data.materials['radio_red'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = e if on else .6
if not os.environ.get('NOPAINT'): _paintcomp()
