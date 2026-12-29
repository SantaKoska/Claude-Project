# TEN TON BLADE Part 2, "The monastery in the clouds": Blender Cycles film.
# python3 tools/blender/blade02.py still <shot> <t> <out.jpg>      one frame (look dev)
# python3 tools/blender/blade02.py render <f0> <f1>                 frames into build/blade02/frames (skips existing)
import sys, os, math, json, time
sys.path.insert(0, os.path.dirname(__file__))
import bpy
from mathutils import Vector, Matrix, Euler, Quaternion
from bkit import *
from b2world import *

OUT = os.path.join(ROOT, 'build', 'blade02'); os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
W, H = int(os.environ.get('RW', 720)), int(os.environ.get('RH', 1280)); SPP = int(os.environ.get('SPP', 16))

sc = new_scene(24); film(sc, W, H, SPP)
sc.cycles.denoising_quality = 'FAST'
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 24; cam.data.clip_end = 3000

# ---------------------------------------------------------------- world + fog (compositor mist)
world = bpy.data.worlds.new('W'); sc.world = world; world.use_nodes = True; wn = world.node_tree
bg = wn.nodes['Background']; grad_tc = wn.nodes.new('ShaderNodeTexCoord'); sep = wn.nodes.new('ShaderNodeSeparateXYZ'); ramp = wn.nodes.new('ShaderNodeValToRGB')
wn.links.new(grad_tc.outputs['Generated'], sep.inputs[0]); wn.links.new(sep.outputs['Z'], ramp.inputs[0]); wn.links.new(ramp.outputs[0], bg.inputs[0])
ramp.color_ramp.elements[0].position = .45; ramp.color_ramp.elements[1].position = .75
ng = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = ng
ng.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
rl = ng.nodes.new('CompositorNodeRLayers'); go = ng.nodes.new('NodeGroupOutput')
fogmix = ng.nodes.new('ShaderNodeMix'); fogmix.data_type = 'RGBA'; fogpow = ng.nodes.new('ShaderNodeMath'); fogpow.operation = 'MULTIPLY'
glare = ng.nodes.new('CompositorNodeGlare')
glare.inputs['Type'].default_value = 'Bloom'; glare.inputs['Quality'].default_value = 'High'
ng.links.new(rl.outputs['Mist'], fogpow.inputs[0]); ng.links.new(fogpow.outputs[0], fogmix.inputs['Factor'])
ng.links.new(rl.outputs['Image'], fogmix.inputs['A']); ng.links.new(fogmix.outputs['Result'], glare.inputs['Image']); ng.links.new(glare.outputs['Image'], go.inputs['Image'])
def set_glare(threshold=1.0, size=.5, strength=.6):
    for k, v in (('Threshold', threshold), ('Strength', strength), ('Size', size)):
        if k in glare.inputs: glare.inputs[k].default_value = v
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(sun)

LOOK = {   # sky bottom, sky top, world strength, sun colour, sun energy, sun dir (elev, azim deg), fog colour, fog amount, mist start/depth
    'dawn':  dict(sb='#f2d6c4', st='#7f9cc8', ws=1.0, sc='#ffd2a8', se=3.2, sd=(14, -40), fog='#e8dcd6', fa=.85, ms=20, md=420),
    'day':   dict(sb='#dfe6ee', st='#8aa4c8', ws=1.1, sc='#fff1e0', se=3.0, sd=(32, -30), fog='#dfe5ee', fa=.8, ms=25, md=380),
    'gloom': dict(sb='#b9c2cc', st='#6e7c8e', ws=1.2, sc='#dfe6f0', se=1.0, sd=(40, -20), fog='#b8c2cc', fa=.9, ms=6, md=140),
    'storm': dict(sb='#2a3448', st='#121a28', ws=.9, sc='#9fb4d8', se=.5, sd=(35, 60), fog='#3a465c', fa=.95, ms=2, md=55),
    'gate':  dict(sb='#26324a', st='#0e1522', ws=.8, sc='#8ea6d0', se=.45, sd=(30, 140), fog='#2e3a52', fa=.9, ms=6, md=110),
}
def look(name, **o):
    L = dict(LOOK[name]); L.update(o)
    ramp.color_ramp.elements[0].color = (*hexrgb(L['sb']), 1); ramp.color_ramp.elements[1].color = (*hexrgb(L['st']), 1); bg.inputs[1].default_value = L['ws']
    sun.data.color = hexrgb(L['sc']); sun.data.energy = L['se']; sun.data.angle = math.radians(2.5)
    e, a = map(math.radians, L['sd']); sun.rotation_euler = Euler((math.pi / 2 - e, 0, a + math.pi / 2))
    fogmix.inputs['B'].default_value = (*hexrgb(L['fog']), 1); fogpow.inputs[1].default_value = L['fa']
    world.mist_settings.start = L['ms']; world.mist_settings.depth = L['md']; world.mist_settings.falloff = 'QUADRATIC'
    set_glare(L.get('gt', 1.2), .6, L.get('gs', .5))

# ---------------------------------------------------------------- zones
ZONES = {}
def zone(name):
    c = coll('Z_' + name); ZONES[name] = c; return c
def only(*names):
    for n, c in ZONES.items(): c.hide_render = n not in names

def build_slopes():
    c = zone('slopes'); sm = snow_mat(); rk = rock_mat('rock', '#3c3e46', '#62605e')
    ridge = lambda x, y: y * .32 + 14 * math.exp(-((x - 30) / 60) ** 2) * (y > 0) * min(1, y / 80)
    t = terrain('slope', 520, 260, height_fn(3, 5, .015, ridge), sm); move_to([t], c)
    for i in range(14):   # the White Teeth: jagged peaks behind (+y)
        a = -1.0 + i / 13 * 2.0; d = R.uniform(260, 520); x = math.sin(a) * d; y = 120 + math.cos(a) * d
        p = peak('peak', x, y, R.uniform(140, 260), R.uniform(55, 90), rock_mat('peakrock', '#2e3038', '#4a4a50'), i, 9); move_to([p], c)
    snowpeak = rock_mat('snowpeak', '#3a3c44', '#5a5a60', False); snowify(snowpeak, .05, .4)
    for i, (x, y, h, r) in enumerate(((-40, 230, 230, 70), (35, 260, 280, 80), (110, 300, 210, 70), (-120, 280, 190, 60))):
        p = peak('hpeak', x, y, h, r, snowpeak, 90 + i, 9); p.location.z = 60; move_to([p], c)
    for i in range(240):
        x, y = R.uniform(-160, 160), R.uniform(-60, 220)
        if abs(x) < 14 and -40 < y < 90: continue
        z = t.data.vertices[0].co.z * 0
        place('Pine_%d' % R.randint(1, 5), x, y, height_fn(3, 5, .015, ridge)(x, y) - .3, R.uniform(1.3, 2.6), R.uniform(0, 6.28), c)
    for i in range(70):
        x, y = R.uniform(-90, 90), R.uniform(-40, 150)
        if abs(x) < 16 and -40 < y < 90: continue
        place('Rock_Medium_%d' % R.randint(1, 3), x, y, height_fn(3, 5, .015, ridge)(x, y) - .5, R.uniform(1.5, 5), R.uniform(0, 6.28), c)
    return dict(c=c, h=height_fn(3, 5, .015, ridge))

def build_cliff():
    c = zone('cliff'); rk = rock_mat('cliffrock', '#34363e', '#5a5856', True, 1.3)
    cl = cliff(560, 640, 0, 0, rk); move_to(list(cl['c'].objects), c)
    far = terrain('valley', 900, 120, height_fn(9, 30, .006), snow_mat(), 600, -300); far.location.z = -160; move_to([far], c)
    for i in range(10):
        p = peak('vpeak', 600 + R.uniform(-500, 500), R.uniform(-600, -350), R.uniform(140, 240), R.uniform(60, 100), rock_mat('peakrock', '#2e3038', '#4a4a50'), 30 + i); p.location.z = -160; move_to([p], c)
    return cl

def build_gate():
    c = zone('gate'); g = monastery(-600, 0, 0); move_to(list(g['c'].objects), c)
    t = terrain('gateground', 200, 100, height_fn(5, 1.5, .03), snow_mat(), -600, -40); t.location.z = -5.4; move_to([t], c)
    for i in range(60):
        x, y = R.uniform(-680, -520), R.uniform(-90, 40)
        if abs(x + 600) < 30 and y > -30: continue
        place('Pine_%d' % R.randint(1, 5), x, y, -5.5, R.uniform(1.5, 2.6), R.uniform(0, 6.28), c)
    for i in range(6):
        p = peak('gpeak', -600 + R.uniform(-300, 300), R.uniform(150, 350), R.uniform(120, 220), R.uniform(50, 80), rock_mat('peakrock', '#2e3038', '#4a4a50'), 60 + i); p.location.z = -40; move_to([p], c)
    return g

# ---------------------------------------------------------------- cast
HERO = dict(name='hero', scale=2, shirt='#1d1d24', pants='#3a3d48', hair='#0e0c0c', belt='#2a1c12', scarf='#d8262c', cloak='#2a2238', mood='determined', long_sleeves=True, shoes='#2a2018')
MONK = dict(name='monk', scale=2.0, shirt='#8a8478', pants='#5a554c', robe='#8b8984', sash='#7a2a1e', hair='#e8e4dc', hair_style='bald', topknot=True, beard='#eeeae4', brow='#f2eee8', skin='#d6a47a', mood='stern', shoes='#2a2420')

def blade_on_back(ch, blade_src):
    """attach a copy of the blade on the hero's back on both rigs: handle over the right shoulder, tip toward the left calf"""
    keep = ch.root.matrix_world.copy(); ch.root.matrix_world = Matrix.Identity(4); bpy.context.view_layer.update()
    for kind, r in ch.rigs.items():
        neck = r.bind_world('neck'); mid = r.bind_world('mid'); hips = r.bind_world('hips')
        M = Matrix.Translation((-.04, mid.y + .24, mid.z + .2)) @ Euler((0, math.radians(152), 0)).to_matrix().to_4x4() @ Matrix.Scale(.8, 4)
        root = blade_src if kind == 'ual1' else dup_tree(blade_src, ch.col)
        r.attach(root, 'chest', M); ch.props.setdefault('blade', []).append(root)
    ch.root.matrix_world = keep
def dup_tree(src, col):
    n = src.copy(); col.objects.link(n)
    for c in src.children:
        k = dup_tree(c, col); k.parent = n; k.matrix_parent_inverse = c.matrix_parent_inverse.copy(); k.matrix_basis = c.matrix_basis.copy()
    return n


# ---------------------------------------------------------------- build everything
S = build_slopes(); CL = build_cliff(); G = build_gate()
hero = Character(HERO); monk = Character(MONK)
blade, glow = make_blade(); blade_on_back(hero, blade)
snow = Snow(16000, (34, 34, 22), size=.014)
lan, lanL = hand_lantern()
lan.scale = (2, 2, 2); hero.adopt(); monk.adopt(); move_to([lan] + list(lan.children_recursive), monk.col)
# footprints (pool) + pebbles + rune glow light + a fill/key light we move per shot
pm = mat('print', '#8fa2c2', .95)
PRINTS = [rbox('print', .26, .46, .05, .02, pm) for i in range(46)]
PEB = [rbox('pebble', .12, .1, .09, .03, rock_mat('cliffrock')) for i in range(8)]
key = bpy.data.objects.new('key', bpy.data.lights.new('key', 'AREA')); sc.collection.objects.link(key); key.data.size = 3; key.data.energy = 0
glowL = bpy.data.objects.new('runelight', bpy.data.lights.new('runelight', 'POINT')); sc.collection.objects.link(glowL); glowL.data.color = (.4, .75, 1); glowL.data.energy = 0; glowL.data.shadow_soft_size = .8
beacon = cyl('beacon', 2.5, .1, emit_mat('beaconm', '#ffb060', 30), 16); beacon.hide_render = True   # the warm glow above the storm
for o in PRINTS + PEB: o.hide_render = True

# ---------------------------------------------------------------- timing (voice) + helpers
TM = json.load(open(os.path.join(OUT, 'timing.json'))); LN = TM['lines']; DUR = TM['dur']; FR = int(math.ceil(DUR * FPS))
def ls(i): return LN[i][0]
def le(i): return LN[i][1]
import wave as _w, numpy as _np
_wv = _w.open(os.path.join(ROOT, 'build', 'blade02', 'voice_cut.wav')); _a = _np.frombuffer(_wv.readframes(_wv.getnframes()), _np.int16).astype(float) / 32768
ENV = _np.sqrt(_np.convolve(_a ** 2, _np.ones(1200) / 1200, 'same'))[::240]   # 100 Hz voice envelope
def venv(t): i = int(t * 100); return float(ENV[i]) if 0 <= i < len(ENV) else 0.
def mouth_for(t, lines):
    if not any(ls(i) - .05 <= t <= le(i) + .05 for i in lines): return 'closed'
    e = venv(t); return 'wide' if e > .16 else 'open' if e > .08 else 'small' if e > .03 else 'closed'
def blink(t, seed=0.):
    rs = random.Random(int(seed * 100)); tt = 0.6 + rs.random()
    while tt < t + 1:
        if tt <= t < tt + .16: u = (t - tt) / .16; return 1 - abs(u * 2 - 1)
        tt += 2.4 + rs.random() * 2.2
    return 0.
def nz(t, s=0., k=1.): return noise.noise(Vector((t * k, s, s * 2.3)))
def shake(t, a=.04, k=1.3): return Vector((nz(t, 1, k), nz(t, 2, k), nz(t, 3, k))) * a
def fwd(rz): return Vector((math.sin(rz), -math.cos(rz), 0))
def rgt(rz): return Vector((-math.cos(rz), -math.sin(rz), 0))
def rel(ch, x, y, z):   # offset in the character's frame: x right, y forward, z up
    rz = ch.root.rotation_euler.z; return ch.root.location + rgt(rz) * x + fwd(rz) * y + Vector((0, 0, z))
WS = 2.10   # world units per clip-second of Walk_Loop at scale 2 (stride-matched, no foot sliding)
def walk(ch, x0, y0, rz, t, rate, zf, clip='Walk_Loop', sink=.12):
    d = t * rate * WS; p = Vector((x0, y0, 0)) + fwd(rz) * d; p.z = zf(p.x, p.y) - sink
    ch.place(p.x, p.y, p.z, rz); ch.pose(clip, t * rate); return d
def prints(x0, y0, rz, dist, zf, on=True):
    k = 0
    if on:
        n = int(dist / .95)
        for i in range(max(0, n - len(PRINTS)), n):
            if k >= len(PRINTS): break
            s = i * .95 + .5; p = Vector((x0, y0, 0)) + fwd(rz) * s + rgt(rz) * (.24 if i % 2 else -.24)
            o = PRINTS[k]; o.location = (p.x, p.y, zf(p.x, p.y) - .02); o.rotation_euler = (0, 0, rz); o.hide_render = False; k += 1
    for o in PRINTS[k:]: o.hide_render = True
def cast(*chs):
    for c in (hero, monk): c.col.hide_render = c not in chs
def keylight(pos=None, look_at=None, e=0., col=(1, .95, .9), size=3.):
    key.data.energy = e; key.data.color = col; key.data.size = size
    if pos: key.location = pos; key.rotation_euler = (Vector(look_at) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
def runes(v):
    glow.outputs[0].default_value = v; glowL.data.energy = v * 60
    bpy.context.view_layer.update(); b = hero.props['blade'][0 if hero.cur.kind == 'ual1' else 1]; glowL.location = b.matrix_world.translation + b.matrix_world.to_3x3() @ Vector((0, -.3, 1.2))
hS = S['h']; gh = lambda x, y: height_fn(5, 1.5, .03)(x, y) - 5.4
GX, GY, GZ = G['gate']
STAIR_Y0, STAIR_Z0 = GY - 19.5, GZ - 13 * .38 - .38   # bottom step front edge

# ---------------------------------------------------------------- the shots: (start time, function(lt, D, t))
_cam_at = cam_at
def cam_at(c, pos, look_, lens=35, roll=0., focus=None, fstop=None):
    pos = Vector(pos)
    if not ZONES['slopes'].hide_render: pos.z = max(pos.z, hS(pos.x, pos.y) + .7)
    _cam_at(c, pos, look_, lens, roll, focus, fstop)
def s01(lt, D, t):   # HOOK: macro push along the blade on his back, snow settling on the steel, dawn
    only('slopes'); look('dawn', ms=4, md=300); cast(hero)
    d = walk(hero, 0, 8, math.radians(180), lt + 3, .42, hS); hero.wind(t, .7); hero.face(mood='determined', blink=blink(t))
    c = rel(hero, -1.9 + lt * .3, -3.6 + lt * .55, 3.9 - lt * .1); L = rel(hero, .1, -.2, 2.6 + lt * .1)
    cam_at(cam, c + shake(t, .02), L, 30 + lt * 3, fstop=2.4); runes(.4); snow.update(t, hero.root.location + Vector((0, 0, 4)), cam, wind=(1.2, 0, 0), fall=1, density=.35)
def s02(lt, D, t):   # drone: tiny hero trudging up the endless slope, footprints behind
    only('slopes'); look('dawn'); cast(hero)
    d = walk(hero, 0, 4, math.radians(180), lt + 6, .42, hS); hero.wind(t, .7); prints(0, 4, math.radians(180), d, hS)
    p = hero.root.location; cam_at(cam, (p.x - 9 + lt * 1.2, p.y - 6 - lt * .5, p.z + 15 - lt * 1.2), p + Vector((0, 2.5, 1)), 26); runes(.3)
    snow.update(t, p + Vector((0, 0, 14)), cam, wind=(1.2, 0, 0), fall=1, density=.25)
def s03(lt, D, t):   # side tracking, the weight in every step (lean), counter ticks 10.0 -> 9.6
    only('slopes'); look('day'); cast(hero)
    d = walk(hero, 0, 14, math.radians(180), lt, .4, hS); hero.add_rot('chest', x=.28); hero.add_rot('head', x=-.18); hero.wind(t, .8); hero.face(mood='determined', blink=blink(t, 1))
    prints(0, 14, math.radians(180), d, hS); c = rel(hero, -10, 1.6, 3.0); cam_at(cam, c + shake(t, .03), rel(hero, 0, .8, 2.3), 38, fstop=2.8); runes(.3)
    snow.update(t, hero.root.location + Vector((0, 0, 3)), cam, wind=(1.8, 0, 0), fall=1.2, density=.4)
def s04(lt, D, t):   # low front: his face, breath, he walks into the lens
    only('slopes'); look('day', sd=(20, -60)); cast(hero)
    d = walk(hero, 0, 22, math.radians(180), lt, .4, hS); hero.add_rot('chest', x=.22); hero.wind(t, .9); hero.face(mood='determined', blink=blink(t, 2), look=(0, -.15))
    c = rel(hero, .5, 4.6 - lt * .35, 1.1); cam_at(cam, c + shake(t, .02), rel(hero, 0, 0, 3.1), 35, fstop=2.4); runes(.3)
    snow.update(t, hero.root.location + Vector((0, 0, 3)), cam, wind=(2, 0, 0), fall=1.2, density=.45)
def s05(lt, D, t):   # behind his shoulder, climbing toward a crest
    only('slopes'); look('day'); cast(hero)
    d = walk(hero, 0, 28, math.radians(180), lt, .42, hS); hero.add_rot('chest', x=.25); hero.wind(t, .9); prints(0, 28, math.radians(180), d, hS)
    c = rel(hero, -2.6, -8.0, 6.6); cam_at(cam, c + shake(t, .03), rel(hero, .2, 9, 2.0), 28, fstop=4); runes(.3)
    snow.update(t, hero.root.location + Vector((0, 0, 4)), cam, wind=(2, 0, 0), fall=1.2, density=.45)
def s06(lt, D, t):   # REVEAL: crane up over the crest, the White Teeth, the hero tiny on the ridge
    only('slopes'); look('day', ms=30, md=520, fa=.8); cast(hero)
    d = walk(hero, 0, 46, math.radians(180), lt, .42, hS); hero.wind(t, 1); prints(0, 46, math.radians(180), d, hS); p = hero.root.location
    u = eio(lt / D); cam_at(cam, (p.x - 2 + u * 2, p.y - 15 - u * 6, p.z + 2.2 + u * 6), (p.x + 2, p.y + 220, p.z + 10 + u * 24), 24 + u * 3); runes(.3)
    snow.update(t, cam.location + Vector((0, 12, 0)), cam, wind=(2.5, 0, 0), fall=1.2, density=.35)
def s07(lt, D, t):   # macro: frozen hand on the rope
    only('cliff'); look('gloom', ms=3, md=60); cast(hero)
    hero.place(596.5, -.75, 0, math.pi); hero.pose('Idle_Rail_Loop', t); hero.wind(t, 1.3); hero.face(mood='sad', blink=blink(t, 3))
    hero.add_rot('faR', z=nz(t, 4, 9) * .06); hn = rel(hero, .42, .25, 2.05)
    cam_at(cam, hn + Vector((2.4 - lt * .2, -1.3, .45)), hn + Vector((-.2, 0, 0)), 42, fstop=1.8); runes(.2)
    snow.update(t, hn + Vector((0, -3, 1)), cam, wind=(5, 0, 0), fall=2, density=.55, streak=1.4)
def s08(lt, D, t):   # the ledge: legs shaking, pebbles falling into the cloud abyss
    only('cliff'); look('gloom', ms=6, md=120); cast(hero)
    x0 = 586; d = walk(hero, x0, -1.25, math.radians(90), lt, .25, lambda x, y: 0., sink=0.)
    for k, s in (('thL', 1), ('thR', -1), ('shL', 2), ('shR', 3)): hero.add_rot(k, x=nz(t, s, 14) * .09)
    hero.add_rot('chest', y=-.12); hero.wind(t, 1.4); hero.face(mood='sad', blink=blink(t, 4), look=(-.4, .5))
    p = hero.root.location
    for i, o in enumerate(PEB):   # pebbles kicked off the edge at the steps
        t0 = .35 + i * .45; a = lt - t0; o.hide_render = not (0 <= a < 3)
        if 0 <= a: o.location = (x0 + (t0 * .25 * WS) + .3, -2.1 - a * .8, -a * a * 4.9 * .6); o.rotation_euler = (a * 5, a * 3, i)
    c = Vector((p.x - 5.5 + lt * .6, -10.5, -2.8)); cam_at(cam, c + shake(t, .05), p + Vector((.6, 0, 1.2)), 24); runes(.15)
    snow.update(t, p + Vector((0, -4, 2)), cam, wind=(6, 0, 0), fall=2, density=.6, streak=1.6)
def s09(lt, D, t):   # "thought of quitting": the blade crushes him to one knee, counter climbs red
    only('slopes'); look('gloom', ms=4, md=110); cast(hero)
    x, y = 2, 62; hero.place(x, y, hS(x, y) - .1, math.radians(110))
    u = min(1, lt / .9); hero.pose('Idle_Loop', t, 'Fixing_Kneeling', min(lt + .5, 1.6), ease(u)); hero.add_rot('chest', x=-.1 * ease(u)); hero.add_rot('head', x=-.5 * ease(u))
    hero.wind(t, .45); hero.face(mood='sad', blink=blink(t, 5), look=(0, -.3))
    c = rel(hero, -4.4 + lt * .3, 2.8, 2.0); cam_at(cam, c + shake(t, .03 + .05 * max(0, 1 - abs(lt - .9) * 3)), rel(hero, 0, .4, 1.6), 30, fstop=2.8); runes(.05)
    snow.update(t, hero.root.location + Vector((0, 0, 3)), cam, wind=(3, 0, 0), fall=1.6, density=.6, streak=1.2)
def s10(lt, D, t):   # one more step: he rises, the runes wake, the blade grows lighter
    only('slopes'); look('gloom', ms=4, md=130, se=1.6); cast(hero)
    x, y = 2, 62; rz = math.radians(110)
    if lt < 2.6:
        u = ease((lt - .3) / 1.6); hero.place(x, y, hS(x, y) - .1, rz); hero.pose('Fixing_Kneeling', 1.6, 'Idle_Loop', t, u); hero.add_rot('chest', x=-.12 * (1 - u)); hero.add_rot('head', x=-.38 * (1 - u) - .12 * u)
    else:
        a = lt - 2.6; d = a * .45 * WS; p = Vector((x, y, 0)) + fwd(rz) * d; hero.place(p.x, p.y, hS(p.x, p.y) - .12, rz)
        hero.pose('Idle_Loop', t, 'Walk_Loop', a * .45, ease(a / .5)); hero.add_rot('head', x=-.1)
    hero.wind(t, 1); hero.face(mood='determined', blink=blink(t, 6), look=(0, -.2))
    g = ease((lt - 1.2) / 2.0); runes(.05 + g * 7)
    u2 = eio(lt / D); c = rel(hero, -3.4 + u2 * 1.2, 4.2 + u2 * .6, 1.0 + u2 * 2.6); cam_at(cam, c, rel(hero, 0, 0, 2.3 + u2 * .6), 30, fstop=2.6)
    keylight(tuple(rel(hero, 2.5, -2.5, 4)), tuple(rel(hero, 0, 0, 2.5)), 400 * g, (.5, .75, 1), 2)
    snow.update(t, hero.root.location + Vector((0, 0, 3)), cam, wind=(3, 0, 0), fall=1.6, density=.6, streak=1.2)
def s11(lt, D, t):   # night 4: the storm swallows the path
    only('slopes'); look('storm', ms=1, md=40 - lt * 4); cast(hero)
    x0, y0, rz = 0, 80, math.radians(185); d = lt * .3 * WS; p = Vector((x0, y0, 0)) + fwd(rz) * d; hero.place(p.x, p.y, hS(p.x, p.y) - .15, rz); p = hero.root.location.copy()
    hero.pose('Push_Loop', t * .8); hero.wind(t, 2.2); hero.face(mood='sad', blink=blink(t, 7)); prints(x0, y0, rz, d, hS)
    cam_at(cam, Vector((p.x + 5 - lt * .3, p.y - 8.5, p.z + 3.4)) + shake(t, .09, 2), p + Vector((0, 2, 2.2)), 28); runes(.15)
    keylight((p.x - 6, p.y - 6, p.z + 8), tuple(p + Vector((0, 0, 2))), 600, (.55, .65, .9), 6)
    snow.update(t, p + Vector((0, -4, 3)), cam, wind=(10, 2, 0), fall=3, density=.7, streak=1.3)
def s12(lt, D, t):   # he lifts his hand in front of his face; it vanishes in the white
    only('slopes'); look('storm', ms=.4, md=max(3.2, 9 - lt * 2.2), fa=.98, fog='#55627a'); cast(hero)
    x, y, rz = 0, 84, math.radians(185); hero.place(x, y, hS(x, y) - .15, rz); hero.pose('Spell_Simple_Idle_Loop', t); hero.wind(t, .9); [setattr(o, 'hide_render', True) for o in hero.cur.parts if o.name.startswith('scarf_tail')]; hero.face(mood='shock', blink=blink(t, 8), look=(.3, -.2))
    c = rel(hero, -1.7, -1.1, 3.3); cam_at(cam, c + shake(t, .05, 2), rel(hero, -.35, 1.5, 2.9), 30, fstop=2.0); runes(.15)
    keylight(tuple(rel(hero, -2, 3, 4)), tuple(rel(hero, 0, 0, 3)), 300, (.55, .65, .9), 4)
    snow.update(t, c + Vector((0, 4, 0)), cam, wind=(10, 2, 0), fall=3, density=.7, streak=1.3)
def s13(lt, D, t):   # silence... he looks up: somewhere above, a warm glow (the bell)
    only('slopes'); look('storm', ms=1, md=30, fa=.94); cast(hero)
    x, y, rz = 0, 84, math.radians(185); hero.place(x, y, hS(x, y) - .15, rz); hero.pose('Idle_Loop', t)
    u = ease((lt - 1.6) / 1.4); hero.add_rot('head', x=-.55 * u); hero.add_rot('chest', x=-.12 * u); hero.wind(t, 1.8); hero.face(mood='shock' if u > .5 else 'sad', blink=blink(t, 9), look=(0, -.9 * u))
    p = hero.root.location; beacon.hide_render = False; beacon.location = (p.x + 4, p.y + 20, p.z + 17); beacon.rotation_euler = (math.radians(80), 0, 0)
    beacon.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 30 * ease((lt - 2.4) / 1.2)
    c = rel(hero, -1.4, -4.2, 1.4 + u * .3); cam_at(cam, c + shake(t, .03, 1.5), p + Vector((0, 0, 3.0)) + (beacon.location - p) * (.05 + .3 * u), 26); runes(.15)
    keylight(tuple(rel(hero, -2, -3, 3)), tuple(rel(hero, 0, 0, 3)), 250, (.55, .65, .9), 4)
    snow.update(t, c + Vector((0, 4, 2)), cam, wind=(8, 1, 0), fall=2.6, density=.9, streak=2.0)
RING = (ls(10) + .05, ls(10) + 1.55); BELL0 = le(9) - .35
def bell_swing(t):
    a = 0.
    for r in (BELL0,) + RING:
        d = t - r + .25
        if d > 0: a += math.sin(d * 3.2) * math.exp(-d * .9) * .12
    return a
def s14(lt, D, t):   # the bell, rung in the clouds: one ring, then another
    only('gate'); look('gate', ms=3, md=60); cast()
    G['bell'].rotation_euler = (bell_swing(t), 0, 0); bp = G['bell'].location
    hit = max([math.exp(-max(0, t - r) * 6) if t >= r else 0 for r in RING])
    cam_at(cam, Vector((bp.x - 5.2 + lt * .25, bp.y - 1.6, bp.z - 3.6)) + shake(t, .02 + .1 * hit, 3), bp + Vector((0, 0, -1.3)), 30)
    keylight((bp.x - 3.5, bp.y - 3, bp.z - 4.5), tuple(bp + Vector((0, 0, -1.2))), 900, (1, .7, .4), 2.5)
    snow.update(t, bp + Vector((0, -4, -2)), cam, wind=(4, 0, 0), fall=1.8, density=.8, streak=1.2)
def s15(lt, D, t):   # following the sound: a wall of stone rises out of the clouds
    only('gate'); u = eio(lt / D); look('gate', ms=2 + u * 4, md=18 + u * 80); cast(hero)
    x0, y0, rz = GX + 1.2, STAIR_Y0 - 16, 0. + math.pi; rz = math.radians(180)
    d = walk(hero, x0, y0, rz, lt, .36, gh, sink=.15); hero.add_rot('chest', x=.15); hero.wind(t, 1.4); hero.face(mood='determined', blink=blink(t, 10)); p = hero.root.location
    cam_at(cam, (p.x - 2.5, p.y - 7 + u * 2, p.z + 1.6 + u * 7), p + Vector((0, 14, 3 + u * 9)), 26); runes(.2)
    snow.update(t, p + Vector((0, 2, 4)), cam, wind=(4, 0, 0), fall=1.8, density=.8, streak=1.3)
def gate_doors(t): return 1.25
def monk_idle(t, look=(0, .45), mood='stern', speak=(15, 16, 18)):
    monk.place(GX, GY + .15, GZ, 0); monk.pose('Idle_Lantern_Loop', t); monk.face(mood=mood, blink=blink(t, 20), look=look, mouth=mouth_for(t, speak))
    lanL.data.energy = 90 * (1 + .08 * nz(t, 7, 6)); bpy.context.view_layer.update()
    hw = monk.cur.arm.matrix_world @ monk.cur.bone('hR').head; lan.location = hw + Vector((0, -.05, -1.05)); lan.rotation_euler = (nz(t, 8, 1.2) * .06, nz(t, 9, 1.1) * .06, .3)
def hero_bottom(t, mood='determined', look=(0, -.6)):
    x, y = GX + 1.4, STAIR_Y0 - 1.6; hero.place(x, y, gh(x, y) - .15, math.radians(180)); hero.pose('Idle_Loop', t); hero.add_rot('head', x=-.3); hero.wind(t, 1.2)
    hero.face(mood=mood, blink=blink(t, 11), look=look)
def s16(lt, D, t):   # A monastery. Its gate, wide open. (symmetric wide, slow push)
    only('gate'); look('gate', ms=8, md=140); cast(hero, monk); monk_idle(t); hero_bottom(t)
    u = eio(lt / D); cam_at(cam, (GX, STAIR_Y0 - 22 + u * 5, GZ - 3.2 + u * 1.2), (GX, GY, GZ + 5.5 - u * .8), 26); runes(.2)
    snow.update(t, (GX, STAIR_Y0 - 10, GZ + 2), cam, wind=(3, 0, 0), fall=1.6, density=.75, streak=1.1)
def s17(lt, D, t):   # the old man in the doorway, as if he had been waiting (push-in, low angle)
    only('gate'); look('gate', ms=6, md=120); cast(hero, monk); monk_idle(t); hero_bottom(t)
    u = eio(lt / D); cam_at(cam, (GX - 1.2 + u * .5, GY - 12 + u * 4.0, GZ - .1 + u * .9), (GX, GY, GZ + 2.9), 32 + u * 8, fstop=2.8); runes(.2)
    keylight((GX - 3, GY - 5, GZ + 4.5), (GX, GY, GZ + 3), 160, (1, .72, .45), 2)
    snow.update(t, (GX, GY - 6, GZ + 3), cam, wind=(3, 0, 0), fall=1.6, density=.7, streak=1.1)
def monk_cu(lt, t, look, lens=70, dist=3.4, side=.6, rise=0., speak=(15, 16, 18), mood='stern'):
    only('gate'); look_ = 'gate'; globals()['look'](look_, ms=8, md=120); cast(hero, monk); monk_idle(t, look, mood, speak); hero_bottom(t)
    bpy.context.view_layer.update(); hp = monk.head_world()
    cam_at(cam, hp + Vector((side, -dist, -.35 + rise)), hp + Vector((0, 0, -.05)), lens, fstop=2.0)
    keylight((hp.x - 2.2, hp.y - 1.6, hp.z - .4), tuple(hp), 160, (1, .7, .42), 1.0)
    snow.update(t, hp + Vector((0, -2.5, 0)), cam, wind=(2.5, 0, 0), fall=1.4, density=.6, streak=.45)
def s18(lt, D, t): monk_cu(lt, t, (.45, .75), 34, 4.2 - lt * .25, 1.2); runes(.2)                  # he did not look at you...
def s19(lt, D, t):   # ...he looked at the blade (monk POV down the stairs onto the blade)
    only('gate'); look('gate', ms=6, md=120); cast(hero, monk); monk_idle(t); hero_bottom(t, look=(0, -.8))
    bpy.context.view_layer.update(); bl = hero.props['blade'][0 if hero.cur.kind == 'ual1' else 1].matrix_world.translation
    u = eio(lt / D); cam_at(cam, (GX + .3, GY - 1.2 - u * 1.5, GZ + 3.0), bl + Vector((0, 0, .8)), 55 + u * 25, fstop=2.4); runes(.3 + .6 * math.sin(min(1, lt / 1.2) * math.pi))
    snow.update(t, (GX, GY - 8, GZ - 1), cam, wind=(3, 0, 0), fall=1.6, density=.7, streak=1.1)
def s20(lt, D, t): monk_cu(lt, t, (.35, .7), 40, 3.4 - lt * .1, .6); runes(.2)                   # "That sword left this mountain thirty years ago."
def s21(lt, D, t): monk_cu(lt, t, (.3, .65), 44, 3.2, -1.1, .1); runes(.2)                         # "And it has never come back..."
def s22(lt, D, t):   # the hero: shock (reaction close-up)
    only('gate'); look('gate', ms=6, md=120); cast(hero, monk); monk_idle(t); hero_bottom(t, mood='shock', look=(0, -.75))
    bpy.context.view_layer.update(); hp = hero.head_world()
    cam_at(cam, hp + Vector((-.9, 3.4 - lt * .15, .8)), hp + Vector((.1, 0, -.25)), 38, fstop=2.0); runes(.2)
    keylight((hp.x + 2, hp.y + 3, hp.z + 3), tuple(hp), 140, (1, .7, .42), 2)
    snow.update(t, hp + Vector((0, -2.5, 0)), cam, wind=(3, 0, 0), fall=1.6, density=.6, streak=.45)
def s23(lt, D, t):   # then he looked at you: eyes move from the blade up to you, push in
    u = ease((lt - .3) / .8); monk_cu(lt, t, (.35 * (1 - u), .7 * (1 - u) + .35 * u), 38 + lt * 5, 3.2 - lt * .25, .35); runes(.2)
def s24(lt, D, t):   # "So where is he?" extreme close-up, hold
    monk_cu(lt, t, (0, .35), 62 + lt * 2.5, 2.8, .12, -.05); runes(.2)

def cut(i): return ls(i) - .25
SH = [(0, s01), (2.35, s02), (cut(1), s03), (cut(2), s04), (ls(2) + 2.0, s05), (cut(3), s06), (cut(4), s07), (ls(4) + 2.7, s08), (cut(5), s09), (le(5) - .1, s10),
      (cut(7), s11), (cut(8), s12), (ls(9) - .55, s13), (ls(10) - .4, s14), (cut(11), s15), (cut(12), s16), (cut(13), s17), (cut(14), s18), (ls(14) + 1.35, s19),
      (cut(15), s20), (cut(16), s21), (ls(16) + 2.0, s22), (cut(17), s23), (cut(18), s24)]
def shot_at(t):
    k = len(SH) - 1
    for i in range(len(SH) - 1):
        if t < SH[i + 1][0]: k = i; break
    t0 = SH[k][0]; t1 = SH[k + 1][0] if k + 1 < len(SH) else DUR
    return k, t0, t1
def frame(f):
    t = f / FPS; k, t0, t1 = shot_at(t)
    beacon.hide_render = True; keylight(e=0); runes(.2); prints(0, 0, 0, 0, hS, False)
    for o in PEB: o.hide_render = True
    SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k

if __name__ == '__main__':
    if sys.argv[1] == 'still':   # still <time> <out.jpg>
        t0 = time.time(); k = frame(round(float(sys.argv[2]) * FPS)); sc.render.filepath = sys.argv[3]; bpy.ops.render.render(write_still=True); print('STILL', k, round(time.time() - t0, 1), 's')
    if sys.argv[1] == 'render':   # render <f0> <f1> [stride]
        f0, f1 = int(sys.argv[2]), min(int(sys.argv[3]), FR); st = int(sys.argv[4]) if len(sys.argv) > 4 else 1; fd = os.environ.get('FDIR', os.path.join(OUT, 'frames')); os.makedirs(fd, exist_ok=True)
        for f in range(f0, f1, st):
            fn = os.path.join(fd, 'f%05d.jpg' % f)
            if os.path.exists(fn): continue
            t0 = time.time(); k = frame(f); sc.render.filepath = fn; bpy.ops.render.render(write_still=True); print('FRAME', f, 'shot', k + 1, round(time.time() - t0, 1), 's', flush=True)
    if sys.argv[1] == 'sfx':
        E = []; add = lambda t, k, **o: E.append(dict(t=round(t, 3), type=k, **o))
        WALKS = {'s01': (.42, 3), 's02': (.42, 6), 's03': (.4, 0), 's04': (.4, 0), 's05': (.42, 0), 's06': (.42, 0), 's08': (.25, 0), 's11': (.8 * .55, 0), 's15': (.36, 0)}
        for i, (t0, fn) in enumerate(SH):
            t1 = SH[i + 1][0] if i + 1 < len(SH) else DUR
            if fn.__name__ in WALKS:
                rate, off = WALKS[fn.__name__]; per = .665 / rate; ph = (off * rate) % .665 / rate
                tt_ = t0 + (per - ph) % per
                while tt_ < t1: add(tt_, 'crunch', size=(tt_ * 7.31) % 1, gain=.8 if fn.__name__ in ('s02', 's06', 's11') else 1.2); tt_ += per
            if i: add(t0 - .05, 'whoosh', gain=.35)
        s10 = [x for x in SH if x[1].__name__ == 's10'][0][0]
        for k in range(3): add(s10 + 2.6 + .1 + k * .665 / .45, 'crunch', size=k * .3, gain=1.3)
        add(0.0, 'wind', gain=1.1); add(.25, 'metal', gain=.55); add(5.5, 'wind'); add(11.2, 'boom', gain=.5); add(11.4, 'wind', gain=1.3); add(16.5, 'wind', gain=1.2)
        for k in range(5): add(4.1 + k * .2, 'tick', gain=.8)
        add(19.5, 'wind', gain=1.4); add(22.0, 'wind', gain=1.2)
        for k in range(8): add([x for x in SH if x[1].__name__ == 's08'][0][0] + .35 + k * .45 + .5, 'click', gain=.25)
        s09 = [x for x in SH if x[1].__name__ == 's09'][0][0]; add(s09 + .1, 'groan', gain=1.1); add(s09 + .85, 'thud', gain=1.0); add(s09 + 2.2, 'heartbeat', gain=.8)
        for k in range(7): add(s09 + 1.3 + k * .35, 'tick', gain=.6)
        add(s10 + 1.2, 'shimmer', gain=1.4); add(s10 + 2.0, 'metal', gain=.6); add(s10 + 2.4, 'shimmer', gain=1.0)
        for k in range(10): add(s10 + 1.4 + k * .3, 'tick', gain=.6)
        add(cut(7) - .3, 'blizzard', gain=1.3); add(cut(7) + 5.0, 'blizzard', gain=1.2); add(cut(7) + 1, 'wind', gain=1.5); add(cut(8) + .5, 'wind', gain=1.5)
        add(ls(9) - .6, 'dip', dur=BELL0 - ls(9) + 1.2)
        for r in (BELL0,) + RING: add(r, 'bell', gain=1.0)
        add(cut(11) + .5, 'wind', gain=1.0); add(cut(12) - .1, 'boom', gain=.45); add(cut(13) + .2, 'fire', gain=.6); add(cut(14) + 1.3, 'shimmer', gain=.9)
        add(ls(16) + 2.0, 'sting', gain=.7); add(cut(18) - .2, 'dip', dur=3.6); add(le(18) + .3, 'heartbeat', gain=.9); add(DUR - 1.3, 'hit', gain=.8)
        json.dump(dict(duration=DUR, sfx=sorted(E, key=lambda e: e['t']), music=dict(style='dark', key='D', level=.3, bpm=60, fadeOut=2)), open(os.path.join(OUT, 'sfx.json'), 'w'), indent=0)
        print('sfx', len(E))
    if sys.argv[1] == 'shots':
        for i, (t0, fn) in enumerate(SH): print(i + 1, round(t0, 2), fn.__name__)
        print('frames', FR, 'dur', DUR)
