# THE BOY WITH NO SHADOW, Episode 1. Fast cut (about 1.4 s a shot), everything timed to build/shadow/timing.json.
#   python3 tools/blender/shadow01.py shots | still <t> <out> | render <shot,shot-shot> [stride] | sheet <n> <out_dir>
import sys, os, math, json, random, time, wave; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bpy
import numpy as np
from shadowkit import *
OUT = os.path.join(ROOT, 'build', 'shadow'); FPS = 24
TM = json.load(open(os.path.join(OUT, 'timing.json'))); LN = TM['lines']; DUR = TM['dur']; FR = int(math.ceil(DUR * FPS))
S_ = lambda i: LN[i]['s']; E_ = lambda i: LN[i]['e']; WD = lambda i, k: LN[i]['words'][k][1]
_w = wave.open(os.path.join(OUT, 'voice_cut.wav')); _a = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float) / 32768; ENV = np.sqrt(np.convolve(_a ** 2, np.ones(2400) / 2400, 'same'))[::480]
def venv(t): i = int(t * 100); return float(ENV[i]) if 0 <= i < len(ENV) else 0.
def talk(t, who, rest='closed'):
    if not any(l['who'] == who and l['s'] - .03 <= t <= l['e'] + .03 for l in LN): return rest
    e = venv(t)
    if who == 'D' and (t > S_(43) or t < 2): return 'scream' if e > .06 else 'o'
    return 'wide' if e > .2 else 'open' if e > .1 else 'small' if e > .035 else 'closed'
def blink(t, seed=0.):
    rs = random.Random(int(seed * 100)); x = .7 + rs.random()
    while x < t + 1:
        if x <= t < x + .15: return round(1 - abs((t - x) / .15 * 2 - 1), 1)
        x += 1.8 + rs.random() * 2.2
    return 0.
nz = lambda t, s=0., k=1.: noise.noise(Vector((t * k, s, s * 2.3)))
def shake(t, a=.04, k=1.3): return Vector((nz(t, 1, k), nz(t, 2, k), nz(t, 3, k))) * a
def hit(t, t0, a=.5, d=7.): return shake(t, a * math.exp(-(t - t0) * d), 14) if t >= t0 else Vector((0, 0, 0))
fwd = lambda rz: Vector((math.sin(rz), -math.cos(rz), 0)); rgt = lambda rz: Vector((-math.cos(rz), -math.sin(rz), 0)); V3 = lambda *a: Vector(a); UP = Vector((0, 0, 1))
def back(u, k=1.7): u = max(0., min(1., u)) - 1; return u * u * ((k + 1) * u + k) + 1   # overshoot ease

# ---------------------------------------------------------------- scene, lights, worlds
sc = new_scene(FPS); film(sc, int(os.environ.get('RW', 648)), int(os.environ.get('RH', 1152)), int(os.environ.get('SPP', 8))); sc.cycles.max_bounces = 3; sc.view_settings.look = 'None'; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.cycles.use_light_tree = False      # few lights: same picture, 10-20% faster
if os.environ.get('NT'): sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ['NT'])
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 24; cam.data.clip_end = 900; GL = compositor(sc, 1.2, .38, .55); load_rigs()
sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(sun); AR = []
for i in range(5): o = bpy.data.objects.new('area', bpy.data.lights.new('area', 'AREA')); sc.collection.objects.link(o); AR.append(o)
def light(i, loc, tgt, e, col='#fff3e2', size=3.): o = AR[i]; o.hide_render = e <= 0; o.data.energy = e; o.data.color = hexrgb(col); o.data.size = size; o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
WORLDS = dict(day=(('#ffd9a0', '#7cc4f2', '#1f6fd0', '#fff4e6', .85), 1., (2.8, '#ffd9a0', 34, 208, 2)), violet=(('#ff9f8a', '#9a5ae0', '#2c1a78', '#ffc4d8', .7), .85, (2.6, '#ffc9a0', 30, 35, 1)),
    city=(('#ffc07a', '#f0809a', '#4a4ac0', '#ffe0c0', .75), 1., (2.6, '#ffb870', 22, 60, 2)), teal=(('#d8fff0', '#35c2c8', '#0f5a9a', '#f0fffa', .8), 1., (2.6, '#e8fff4', 36, 205, 2)), orange=(('#ffe6a8', '#ff9c4a', '#c2452a', '#fff0d0', .8), 1., (2.8, '#ffd090', 30, 150, 2)),
    night=(('#5a4a9a', '#2c3488', '#10164c', '#6a62b0', .6), .75, (.7, '#8fa0ff', 45, 200, 2)), dark=(('#1c1648', '#0e0a2c', '#04030c', '#2a2060', .6), .42, (.25, '#8fa0ff', 40, 200, 2)))
_WC = {}
def look(n, k=1., sk=1.):
    c, st, (e, col, el, az, ang) = WORLDS[n]
    if n not in _WC: _WC[n] = sky(sc, *c, st, .52)
    sc.world = _WC[n]; sc.world.node_tree.nodes['Background'].inputs[1].default_value = st * k; sun.data.energy = e * sk; sun.hide_render = e * sk <= 0; sun.data.color = hexrgb(col); sun.data.angle = math.radians(ang); sun.rotation_euler = Euler((math.pi / 2 - math.radians(el), 0, math.radians(az)))

# ---------------------------------------------------------------- lazy sets and cast: everything is hidden at the start of a frame and switched on by the shot
REG = {}
def need(name, fn):
    if name not in REG:
        b = set(bpy.data.objects); r = fn()
        if isinstance(r, Kid): r.adopt(); REG[name] = (r, r.col)
        else: c = coll('Z_' + name); move_to([o for o in bpy.data.objects if o not in b], c); REG[name] = (r, c)
    r, c = REG[name]; c.hide_render = False; return r
MILO = dict(name='milo', scale=2, coat='#ffc21f', coat_rough=.5, weave=90, weave_k=.12, trim='#1f7f8c', inner='#f4ead6', pants='#3b4a6b', shoes='#b5432e', hair2=('#8d93a8', '#f6f8ff'), hair_kind='messy', eye='#f08a12', brow='#8f94aa', jacket='rain', mood='calm', seed=3, per=60)
DAX = dict(name='dax', scale=2.08, coat='#3a2a6e', trim='#15101f', inner='#e9e2f4', pants='#1d1830', shoes='#15121c', hair2=('#120d1c', '#3a2c58'), streak=('#6a2cff', '#c58bff'), hair_kind='flame', eye='#9a4dff', brow='#1a1226', skin='#f3cdb0', jacket='uniform', mood='cocky', freckles=False, gloves='#14101e', seed=6, per=60)
WICK = dict(name='wick', scale=2.1, coat='#7a4a2c', trim='#2c4a4a', inner='#e8dcc0', pants='#4a4038', shoes='#2c211c', hair2=('#8a8078', '#e8e0d4'), beard2=('#a08a78', '#fff6ea'), hair_kind='old', eye='#3c8fa8', brow='#e6ded2', skin='#d79c74', jacket='keeper', mood='shock', freckles=False, old=True, seed=4, per=80, hrad=.0015)
NORA = dict(name='nora', scale=2, coat='#17b8a6', trim='#f3efe2', inner='#f4ead6', pants='#2b3a5c', shoes='#e9e4da', hair2=('#4a1c14', '#c4623a'), hair_kind='bob', eye='#12a594', brow='#5a2a1c', skin='#e9b48c', jacket='rain', mood='calm', seed=8, per=60)
OTTO = dict(name='otto', scale=2.3, coat='#f07c1c', trim='#5a2c12', inner='#ffe9c8', pants='#4a4a3a', shoes='#3a2418', hair2=('#1c100c', '#5a3420'), hair_kind='buzz', eye='#b8621c', brow='#1c100c', skin='#a8683f', jacket='keeper', mood='cocky', freckles=False, seed=2, per=60)
def kid(n):
    k = need(n, lambda: Kid(globals()[n.upper()]))
    if n == 'otto': k.root.scale = (2.75, 2.6, 2.45)
    return k
wolf = lambda: need('wolf', lambda: Beast('wolf', '#1fd6c4', '#c8fff6')); bear = lambda: need('bear', lambda: Beast('bear', '#ff8a1c', '#ffe9b0')); drag = lambda: need('drag', lambda: Dragon())
COL = dict(teal='#1fd6c4', orange='#ff8a1c', violet='#a45cff', amber='#ffa21c')
black = lambda: mat('poolm', '#050308', .25)
def pool(key, col): return need('pool_' + key, lambda: Pool(black(), glow('rim_' + col, COL[col], 5.)))
def motes(key, col, dark=False): return need('mt_' + key, lambda: Motes(shadow_mat('md_' + col, COL[col], 2.4) if dark else glow('mg_' + col, COL[col], 3.), 110, len(key)))
def burst(key, col, n=40, e=8., size=(.08, .3), plain=False): return need('bs_' + key, lambda: Burst(mat('bm_' + key, col, .7) if plain else glow('bm_' + key, col, e), n, len(key), size))
OUTL = dict(wolf=[(.22, 0), (.55, .9), (1.0, 1.9), (1.2, 3.0), (.8, 3.6), (1.25, 4.1), (1.05, 4.6), (1.3, 6.1), (.5, 5.35), (0, 5.2)], bear=[(.3, 0), (.9, .8), (1.7, 1.7), (1.85, 3.0), (1.2, 3.6), (1.5, 4.5), (1.75, 5.2), (1.6, 5.8), (1.05, 5.9), (.75, 5.5), (0, 5.55)], dragon=[(.25, 0), (.6, .9), (.7, 1.8), (2.2, 2.2), (2.7, 4.7), (2.0, 3.8), (1.7, 4.5), (1.1, 3.4), (.55, 3.5), (.95, 4.4), (.8, 5.1), (1.5, 7.2), (.4, 5.7), (0, 5.6)])
class Flat:
    '''a beast-shaped shadow lying on the floor, with glowing rim and eyes'''
    def __init__(self, k, col):
        h = OUTL[k]; self.p = np.array(h + [(-x, y) for x, y in h[-2:0:-1]]); n = len(self.p); self.o = []
        for m in (glow('rim_' + col, COL[col], 5.), black()): me = bpy.data.meshes.new('flat'); me.from_pydata([(x, y, 0) for x, y in self.p], [], [list(range(n))]); me.materials.append(m); o = bpy.data.objects.new('flat', me); sc.collection.objects.link(o); self.o.append(o)
        for q in (-1, 1): e = rbox('fle', .42, .17, .03, .01, glow('fle_' + col, '#ffffff', 7.)); e.parent = self.o[1]; e.location = (q * .42, 4.6 if k != 'dragon' else 4.65, .03); e.rotation_euler = (0, 0, q * .42)
    def set(self, x, y, rz, s, t):
        p = self.p; q = np.roll(p, -1, 0) - np.roll(p, 1, 0); nn = np.stack([q[:, 1], -q[:, 0]], 1) / np.linalg.norm(q, axis=1)[:, None]; w = np.array([noise.noise(Vector((i * .9, t * 1.6, 2))) for i in range(len(p))])[:, None] * .22 * np.minimum(1, p[:, 1:2] / 2)
        for j, o in enumerate(self.o): v = np.zeros((len(p), 3), np.float32); v[:, :2] = p + nn * (w + (.085 if j == 0 else 0)); o.data.vertices.foreach_set('co', v.ravel()); o.data.update(); o.location = (x, y, .02 + j * .012); o.rotation_euler = (0, 0, rz); o.scale = (s, s, 1)
def flat(k, col): return need('fl_' + k, lambda: Flat(k, col))
def shockring(key, col, c, u, r=9.):
    o = need('sr_' + key, lambda: (bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.035, major_segments=64, minor_segments=8), bpy.context.object.data.materials.append(glow('srm_' + key, col, 9.)), bpy.context.object)[-1]); o.hide_render = not 0 < u < 1; o.location = c; o.scale = (max(.01, r * ease(u) ** .6),) * 2 + (max(.01, 3 * (1 - u)),); return o

def _arena():
    a = Arena(); a.t0 = [(h.location.copy(), h.rotation_euler.copy()) for h in a.towers]; return a
def arena(t=0., cheer=0., on=(1,) * 6, no=()):
    a = need('arena', _arena); a.cheer(t, cheer); a.lamps(on)
    for h, (l, r) in zip(a.towers, a.t0): h.location = l; h.rotation_euler = r
    for i, q in enumerate(a.poles): q.location.z = -60 if i in no else 8.5
    for i in no: a.towers[i].location.z -= 80
    return a
def lans(e=3.2): return need('lans', lambda: lanterns(40, e=e))
def nosamp(m):
    m.cycles.emission_sampling = 'NONE'; return m
HOUSE = ['#ef8a5c', '#f4bb5c', '#57b3a8', '#9a7ad6', '#e06a80', '#f6e2b4', '#6f9ae0', '#f29a7a']; ROOF = ['#8a3a4e', '#3f4f8e', '#6a3f7e', '#2f6a74']
def houses(spots, name):
    """spots: (x, y, facing sx, depth, width, height)"""
    R = random.Random(11); bx, w1, w2 = [], [], []
    for (x, y, s, d, w, h) in spots:
        c = R.choice(HOUSE); rf = R.choice(ROOF); bx += [(x, y, h / 2, d, w * .95, h, 0, c), (x, y, .45, d + .3, w, .9, 0, '#7a6a78'), (x, y, h + .22, d + 1.0, w + .1, .45, 0, '#fbeed4'), (x, y, h + .8, d * .86, w * .94, .8, 0, rf), (x, y, h + 1.55, d * .56, w * .84, .8, 0, rf), (x, y, h + 2.25, d * .26, w * .74, .7, 0, rf)]
        f = x + s * d / 2; z = 4.2
        while z < h - 1:
            for q in (-.25, .25):
                bx.append((f, y + q * w, z, .22, 1.45, 1.9, 0, '#fbeed4')); (w1 if R.random() < .6 else w2 if R.random() < .7 else bx).append((f + s * .1, y + q * w, z, .1, 1.1, 1.5, 0, '#3a3a5a'))
                if R.random() < .35: bx.append((f + s * .35, y + q * w, z - 1.05, .5, 1.5, .3, 0, '#7a4a30')); bx.append((f + s * .35, y + q * w, z - .8, .4, 1.3, .3, 0, R.choice(['#e2483d', '#f7d23e', '#e86fa6', '#36b37e'])))
            z += 2.7
        bx += [(f, y, 1.5, .24, 1.7, 3.0, 0, '#fbeed4'), (f + s * .08, y, 1.4, .2, 1.3, 2.7, 0, R.choice(['#7a3a2a', '#2f5a6a', '#5a3a6a'])), (f + s * .8, y, 3.35, 1.6, w * .7, .18, 0, R.choice(['#e2483d', '#1f8f96', '#f0a22e'])), (f + s * 1.5, y, 3.1, .1, w * .7, .45, 0, '#fbeed4')]
    box_cloud(name, bx, color_attr_mat('housem', .7)); box_cloud(name + 'w1', w1, nosamp(glow('win1', '#ffc05a', 2.6))); box_cloud(name + 'w2', w2, nosamp(glow('win2', '#ffdf9a', 1.6)))
def _city():
    R = random.Random(3); sp = []; poles = []; lam = []
    for k in range(-6, 7):
        for s in (-1, 1):
            y = -120.
            while y < 220:
                w = R.uniform(5.2, 7.2)
                if (y + w / 2 + 900) % 50 > 7: d = 5.8; sp.append((k * 17.5 + s * (4.9 + d / 2), y + w / 2, -s, d, w, R.uniform(7.5, 13.5)))
                y += w
            for j in range(34): yy = -120 + j * 10 + 2.5; poles.append((k * 17.5 + s * 3.9, yy, 2.4, .22, .22, 4.8, 0, '#3a3550')); poles.append((k * 17.5 + s * 3.9, yy, 5.75, .8, .8, .16, 0, '#3a3550')); lam.append((k * 17.5 + s * 3.9, yy, 5.2, .55, .55, .9, 0, '#ffffff'))
    houses(sp, 'houses'); box_cloud('poles', poles, color_attr_mat('housem', .7)); box_cloud('lamps', lam, nosamp(glow('lampm', '#ffc25a', 9.)))
    g = rbox('ground', 420, 420, .2, .01, floor_mat('cobble', '#d8b89a', '#b8958a', '#6e5468')); g.location.z = -.1; pm = [nosamp(glow('sl0', '#ffb14a', 5.)), nosamp(glow('sl1', '#ff6f4a', 4.5)), nosamp(glow('sl2', '#ffe08a', 5.))]; wire = mat('wire', '#2a2438', .8)
    for j in range(-6, 14):   # lantern strings over the main street
        y = j * 11 + 5
        for q in range(-2, 3): z = 9.2 - .9 * math.cos(q / 2.6 * math.pi / 2); o = cyl('sl', .34, .72, pm[(j + q) % 3], 12, .42); o.location = (q * 1.9, y, z - .4)
        for q in range(-3, 3): a, b = [V3(p * 1.65, y, 9.2 - .9 * math.cos(p / 3 * math.pi / 2)) for p in (q, q + 1)]; o = rbox('w', .04, .04, (b - a).length, .005, wire, 1); o.location = (a + b) / 2; o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
def city(): need('city', _city); lans()
def _train():
    R = random.Random(5); P = 60; sp = [(13 + R.uniform(0, 2), y * 6.6, -1, 6, 6.2, R.uniform(8, 15)) for y in range(-9, 36)]; b0 = set(bpy.data.objects); houses(sp, 'bg'); bg = [o for o in bpy.data.objects if o not in b0]
    pol = box_cloud('tp', [(7.4, y * 12, 3.4, .3, .3, 6.8, 0, '#3a3550') for y in range(-6, 22)] + [(6.4, y * 12, 6.6, 2.4, .2, .2, 0, '#3a3550') for y in range(-6, 22)], color_attr_mat('housem', .7)); slp = box_cloud('sl', [(3.2, y * 1.5, .08, 4.4, .6, .22, 0, '#7a5a44') for y in range(-50, 130)], color_attr_mat('housem', .7)); tuft = box_cloud('tf', [(R.uniform(-14, 0) if R.random() < .7 else R.uniform(6, 11), R.uniform(-60, 180), .12, R.uniform(.1, .5), R.uniform(.1, .5), R.uniform(.1, .4), R.uniform(0, 3), R.choice(['#4a9a6a', '#6ab86a', '#e8d8a0', '#8a7a6a'])) for _ in range(1500)], color_attr_mat('housem', .7))
    g = rbox('tg', 300, 500, .2, .01, mat('grass', '#7cc07a', .9)); g.location.z = -.1; steel = mat('steel', '#c8ccd8', .25, 1.); tr = joint('train', None, (0, 0, 0)); red = mat('tr_red', '#d8343c', .3); cream = mat('tr_cream', '#fff0d0', .4); dk = mat('tr_dark', '#2a2438', .5); wn = nosamp(glow('tr_win', '#ffd98a', 3.2)); gold = mat('tr_gold', '#f0b040', .25, 1.)
    for sx in (2.2, 4.2): r = rbox('rail', .16, 400, .2, .02, steel, 1); r.location = (sx, 60, .3)
    def bx(sz, c, m, b=.1): o = rbox('t', *sz, b, m); o.parent = tr; o.location = c; return o
    for c in range(5):
        y = c * 10.6; bx((3.3, 10, 3.6), (3.2, y, 2.7), red, .35); bx((3.36, 10.04, .5), (3.2, y, 1.5), cream, .1); bx((2.9, 9.6, .5), (3.2, y, 4.65), cream, .2); bx((2.6, 9.4, .6), (3.2, y, .7), dk, .1)
        for q in range(5): bx((3.42, 1.25, 1.25), (3.2, y - 3.6 + q * 1.8, 3.15), wn, .1)
    bx((2.9, 1.6, 2.6), (3.2, -5.6, 2.2), red, .4); bx((2.4, .3, 1.1), (3.2, -6.1, 3.6), wn, .1); bx((3.0, .4, .4), (3.2, -6.4, 1.0), gold, .1); hl = nosamp(glow('tr_hl', '#fff4d0', 16.)); [bx((.55, .2, .55), (3.2 + s, -6.45, 1.9), hl, .1) for s in (-.95, .95)]
    return dict(bg=bg, pol=pol, slp=slp, tuft=tuft, tr=tr)
def _bridge():
    R = random.Random(9); st = rock = mat('br_stone', '#d9b48c', .8); st2 = mat('br_stone2', '#b98a68', .85); w = rbox('water', 260, 260, .1, .01, mat('water', '#1f8fb8', .08)); w.location.z = -.05; H = joint('halves', None, (0, 0, 0)); L = []
    for s in (-1, 1):
        j = joint('half', H, (s * 11.15, 0, 14.2)); L.append(j)
        for i in range(6): b = rbox('deck', 1.9, 6, 1.5, .16, st if i % 2 else st2); b.parent = j; b.location = (-s * (1 + i * 1.8), 0, 0)
        for i in range(6):
            for yy in (-2.8, 2.8): hh = 1.1 if yy > 0 else .4; b = rbox('par', 1.5, .5, hh, .1, st2 if i % 2 else st); b.parent = j; b.location = (-s * (1 + i * 1.8), yy, .7 + hh / 2)
        for i in range(5): p = rbox('pier', 6 - i * .3, 9 - i * .5, 3.1, .25, st2 if i % 2 else st); p.location = (s * (14 + i * .1), 0, 1.4 + i * 3)
        for i in range(26): c = rbox('cliff', R.uniform(5, 11), R.uniform(6, 14), R.uniform(8, 26), .5, mat('cl' + str(i % 3), ['#e8a86a', '#d88a5a', '#f2c088'][i % 3], .9), 2); c.location = (s * R.uniform(20, 46), R.uniform(-10, 70), R.uniform(0, 8))
    bx = []; r = random.Random(2)
    for i in range(15): x = r.uniform(-7.5, 7.5); y = -2.1 + r.uniform(-.3, .2); c = r.choice(CROWD); bx += [(x, y, .45, .42, .6, .9, 1.57, c), (x, y, 1.15, .46, .46, .46, 1.57, r.choice(SKINS)), (x, y, 1.4, .5, .5, .16, 1.57, r.choice(HAIRS)), (x - .38, y, 1.25, .16, .16, .66, 1.57, c), (x + .38, y, 1.25, .16, .16, .66, 1.57, c)]
    pp = box_cloud('people', bx, color_attr_mat('crowdm')); return dict(L=L, pp=pp)
def _lantern():
    r = joint('lan', None, (0, 0, 0)); m = mat('ln_metal', '#c9963a', .3, 1.); g = nosamp(glow('ln_glass', '#ffb44a', 7.)); P = lambda o, z: (setattr(o, 'parent', r), setattr(o, 'location', (0, 0, z)))
    P(cyl('lb', .3, .1, m, 8), 0); P(cyl('lg', .23, .52, g, 8), .32); P(cyl('lc', .32, .16, m, 8, .12), .67); [P(rbox('lr', .035, .035, .56, .01, m), .32) or setattr(r.children[-1], 'location', (.25 * math.cos(a), .25 * math.sin(a), .32)) for a in [i * math.tau / 4 + .4 for i in range(4)]]
    bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.022); o = bpy.context.object; o.data.materials.append(m); o.parent = r; o.location = (0, 0, .9); o.rotation_euler = (math.pi / 2, 0, 0); return r
lant = lambda: need('lant', _lantern)
def hold(k, s='R'):
    bpy.context.view_layer.update(); o = lant(); hw = k.cur.arm.matrix_world @ k.cur.bone('h' + s).tail; o.location = hw + V3(0, 0, -1.12 * 1.3); o.scale = (1.3,) * 3; o.rotation_euler = (0, 0, .3); return o
def _giant():
    dk = shadow_mat('giant', '#ff9a1c', .3, '#020103'); m = bpy.data.materials.new('iris'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (0, 0, 0, 1); tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeVectorMath'); gr.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], gr.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value = 6.4; nt.links.new(gr.outputs['Value'], mr.inputs[0]); cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (*hexrgb('#fff0a0'), 1); e[1].color = (*hexrgb('#ff5a00'), 1); x = e.new(.42); x.color = (*hexrgb('#ffb000'), 1); nt.links.new(mr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 1.7; sl = mat('slit', '#000000', .9); eyes = []
    hd = rbox('giant', 50, 14, 44, 7., dk); hd.location = (0, 50, 30)
    for sx in (-1, 1):
        j = joint('eye', None, (sx * 10.4, 42.6, 29.5)); pr = []
        for (kx, kz, y, mm) in ((6.6, 2.9, 0, m), (.95, 2.45, -.3, sl)):
            vs = [(math.cos(a) * kx, 0, (math.sin(a) * kz * (1 - .5 * math.cos(a) ** 2) + math.cos(a) * sx * 1.9) if mm is m else math.sin(a) * kz * (1 - .75 * math.cos(a) ** 2)) for a in [i / 48 * math.tau for i in range(48)]]; me = bpy.data.meshes.new('ge'); me.from_pydata(vs, [], [list(range(48))]); me.materials.append(mm); o = bpy.data.objects.new('ge', me); sc.collection.objects.link(o); o.parent = j; o.location = (0, y, 0); pr.append(o)
        eyes.append((j, pr[1], sx))
    b = dk.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0.
    R_ = random.Random(8)
    def tuft(x, y, z, r, h, rx, ry): c = cone('hornc', r, h, dk, 5); c.rotation_euler = (rx, ry, R_.uniform(0, 1)); c.location = V3(x, y, z) + c.rotation_euler.to_matrix() @ V3(0, 0, h * .36)
    for i in range(9): q = (i - 4) / 4; tuft(q * 22, 50 + R_.uniform(-3, 3), 50, 6.2, 15 + 7 * (i % 2) + R_.uniform(-2, 3), R_.uniform(-.2, .2), q * .75 + R_.uniform(-.2, .2))      # his messy crown
    for i in range(8): q = (i - 3.5) / 3.5; tuft(q * 21, 43.6 - 3.2 * (i % 2), 52, 4.3, 13 + 5 * ((i * 5) % 3) / 2, math.pi - .06, q * .2 + R_.uniform(-.16, .16))                              # the fringe
    for sx in (-1, 1): [tuft(sx * 24.5, 46 + 3 * i, 47 - 6 * i, 4.4, 14, math.pi, -sx * (.42 + .1 * i)) for i in range(3)]
    bd = rbox('gbody', 74, 20, 40, 7., dk); bd.location = (0, 56, -9)
    return eyes
def _hands():
    dk = bpy.data.materials['giant']
    for sx in (-1, 1):
        a = rbox('garm', 11, 34, 9, 3., dk); a.location = (sx * 29, 39, 9); a.rotation_euler = (-.12, 0, sx * -.3)
        h = rbox('ghand', 11, 9, 5.5, 2., dk); h.location = (sx * 22.5, 22.5, 11.8); h.rotation_euler = (-.1, 0, sx * -.45)
        for i in range(4): f = rbox('gfin', 2.4, 7.5, 2.6, 1., dk); f.location = V3(sx * 22.5, 22.5, 11.4) + Euler((0, 0, sx * -.45)).to_matrix() @ V3((i - 1.5) * 2.75, -6.2 + .5 * abs(i - 1.5), -.7); f.rotation_euler = (.42, 0, sx * -.45)
def giant(open_=1., lx=0., lz=0.):
    for j, sl, sx in need('giant', _giant): j.scale = (1, 1, max(.015, open_)); sl.location = (lx, -.3, lz); sl.hide_render = open_ < .12
def _ringcity():
    R = random.Random(21); bx, wn = [], []
    for i in range(900):
        a = R.uniform(0, math.tau); r = 38 + 120 * math.sqrt(R.random()); x, y = r * math.cos(a), r * math.sin(a); w, h = R.uniform(4, 7), R.uniform(4, 10); c = R.choice(HOUSE); rz = R.uniform(0, 1.5); bx += [(x, y, h / 2, w, w, h, rz, c), (x, y, h + .7, w * .8, w * .8, 1.4, rz, R.choice(ROOF))]
        for q in range(5): wn.append((x + R.uniform(-3, 3), y - w * .74, R.uniform(1, h), .9, .5, 1.1, rz, '#ffffff'))
    box_cloud('rc', bx, color_attr_mat('housem', .7)); box_cloud('rcw', wn, nosamp(glow('rcw', '#ffb44a', 5.))); g = rbox('rcg', 700, 700, .2, .01, mat('rcg', '#3a3560', .9)); g.location.z = -.2

# ---------------------------------------------------------------- shot helpers
def H(k): return k.head_world()
def keyrim(k, a=190, b=420, ac='#fff3e2', bc='#ffc46a', s=1, i=0): h = H(k); z = k.root.rotation_euler.z; light(i, h + rgt(z) * 3.2 * s + fwd(z) * 4.6 + UP * 2.2, h, a, ac, 3.2); light(i + 1, h - rgt(z) * 3.4 * s - fwd(z) * 2.6 + UP * 1.9, h, b, bc, 1.6)
def cu(k, d=4.8, side=.4, up=-.1, lens=44, drop=.42, f=1.8, roll=0., off=(0, 0, 0)): h = H(k); z = k.root.rotation_euler.z; cam_at(cam, h + rgt(z) * side + fwd(z) * d + UP * up + Vector(off), h - UP * drop, lens, roll, focus=d - .7, fstop=f)
def stand(k, x, y, rz, clip='Idle_Loop', t=0., z=0., **f): k.place(x, y, z, rz); k.pose(clip, t); k.face(**({'blink': blink(t, len(k.name) + x), 'look': (0, 0), 'mouth': 'closed', 'mood': 'calm'} | f)); return k
def spot(col='#fff0c8', e=1.6):
    r = _spot(col); r.location = (0, 0, .012); return r
def _spot(col):
    """the disc of light in the middle of the ring"""
    return need('spot', lambda: (cyl('spot', 2.7, .012, None, 64), bpy.context.object.data.materials.append(mat('spotm', '#fff4d8', .6, emit=col, ei=.22)), None)[0])

# ================================================================ the shots: f(lt, D, t)
def cold_a(lt, D, t):      # Dax screams; amber light grows on him (seen again at the end)
    arena(t, on=(0,) * 6); look('dark', 1.6); k = stand(kid('dax'), 0, 0, 0, 'Idle_Loop', t, mood='terror', mouth='scream' if lt < .1 else talk(t, 'D', 'o'), look=(0, -.4)); k.add_rot('head', x=-.12 + .04 * nz(t, 1, 16), z=.05 * nz(t, 2, 14)); k.add_rot('chest', x=-.1)
    h = H(k); g = .55 + .45 * ease(lt / 1.2); light(0, h + V3(.8, -4.5, 1.2), h, 250 * g, '#ffd9a4', 3.5); light(4, h + V3(-1.5, -2.5, -2.2), h, 90 * g, '#ff8a1c', 2); light(1, h + V3(-3.2, 2.2, 1.6), h, 520, '#8a5cff', 1.8); light(2, h + V3(3.2, 2.4, 1.2), h, 420, '#5a7cff', 1.8); light(3, (0, 6, 9), (0, 18, 4), 2600, '#6a4cff', 6); u = lt / max(.1, D); cu(k, 4.5 - 1.0 * u, .25, -.35, 40, .3, 1.8, .05 - .1 * u, shake(t, .1, 9))
def cold_b(lt, D, t):      # behind him: something enormous begins to open its eyes. Cut to black.
    arena(t, on=(0,) * 6, no=(1,)); look('dark'); giant(.04 + .3 * ease(lt / .75)); k = stand(kid('dax'), 0, -1, math.pi, 'Idle_Loop', t, mood='shock'); k.add_rot('head', x=-.4); d = drag(); d.root.scale = (.2,) * 3; d.root.location = (.9, -1.9, 0); d.root.rotation_euler = (0, 0, 2.6); d.pose(((0, 0, -.3), (.3, .8, 1.2), (-.4, 1.1, 2.2), (-.2, .4, 3.2), (.2, -.9, 3.2)), .1, .2 * nz(t, 2, 12), .05, fold=1.)
    g = ease(lt / .7); light(0, (0, 30, 26), (0, -1, 1), 5000 * g + 1500, '#ff9a2a', 12); light(1, (-5, -5, 5), (0, -1, 2), 420, '#a07cff', 3); light(2, (5, -4, 5), (0, -1, 2), 340, '#7a94ff', 3); cam_at(cam, V3(.3, -9.6 + lt * .8, 1.3) + shake(t, .05, 8), (0, 12, 9.0), 22, fstop=6, focus=9)
def city_fly(lt, D, t):    # ONE WEEK EARLIER: down the main street of Lantern City at golden hour
    city(); look('city'); u = lt / D; light(0, (3, -28 + 34 * u, 8), (0, 0 + 34 * u, 3), 1200, '#ffd9a0', 5); cam_at(cam, (1.0 - 1.6 * u, -34 + 40 * ease(u * .9 + .05), 3.0 + 3.6 * u * u), (-.3, 30 + 34 * u, 7.5), 22, math.radians(3 - 6 * u))
def feet_wake(lt, D, t):   # Nora's own shadow twitches... and opens its eyes
    city(); look('teal'); k = stand(kid('nora'), 0, 0, -.15, t=t); k.no_shadow(); u = lt / D; a = ease(lt / .6); p = pool('n', 'teal'); w = nz(t, 1, 9) * .35 * a; p.set([(0, .1, .35), (.1 + w, -1.1, .7), (.12 - w * 1.5, -2.2, .85), (.15 + w * 1.4, -3.2, .95), (.2, -4.5, .4)], jag=.12 + .3 * a, seed=t * 2.2)
    ey = need('floor_eyes', lambda: [setattr(rbox('fe', .46, .2, .03, .012, glow('fe', '#c8fff6', 9.)), 'location', (0, 0, 0)) or bpy.data.objects[-1] for _ in (0, 1)] and [o for o in bpy.data.objects if o.name.startswith('fe') and o.type == 'MESH' and len(o.name) in (2, 6)])
    for i, o in enumerate(ey): s = -1 if i else 1; o.location = (.14 + s * .4, -2.95, .06); o.rotation_euler = (0, 0, s * .4); o.scale = (1, max(.05, back((lt - .45) / .22)), 1); o.hide_render = lt < .45
    light(0, (-3, -6, 5), (0, -1.5, .5), 340, '#e8fff8', 3); light(1, (-4.6, 2.2, 3.6), (0, 0, 1.2), 420, '#7affe8', 2); cam_at(cam, V3(-1.9 + u * .5, -8.6 + u * .7, 2.7) + hit(t, t - lt + .45, .12), (.25, -1.7, .72), 34, fstop=3.5, focus=6.3)
def wolf_rise(lt, D, t):   # the wolf climbs out of the ground behind her
    city(); look('teal'); u = lt / D; k = stand(kid('nora'), -1.3, -2.8, -.05, t=t, mood='calm' if lt < .35 else 'cocky', mouth='grin' if lt > .35 else 'closed', look=(.6, -.3)); w = wolf(); a = back(lt / .62, 1.4); w.stand(t, .1 + .6 * ease((lt - .35) / .3)); w.place(1.0, 2.0, -5.0 + 5.0 * a, .12, 1.25); w.rot(neck=-.45 * ease((lt - .3) / .4), head=-.1); pool('n', 'teal').set([(-1.3, -2.6, .3), (-.4, -1.2, .7), (.5, .6, 1.9), (1.1, 3.0, 2.2), (1.2, 5.6, .7)], seed=t * 1.5)
    motes('t', 'teal').set((1, 2, 0), (2.6, 2.6, 7), t, .16, .5); keyrim(k, 170, 420, '#f4fff8', '#5affe0', 1); light(2, (-5, -4, 7), (1, 1, 3), 800, '#d8fff4', 3); light(3, (6, 5, 7), (1, 2, 3), 1500, '#3affd8', 3); cam_at(cam, V3(-.3, -11.6 + u * 1.2, 1.4) + hit(t, t - lt + .25, .25), (0, 1, 3.7), 25, .04, fstop=5)
def clash(lt, D, t):       # two shadows crash together in mid-air
    T0 = .62; a = arena(t, 1.); look('day'); u = min(1, lt / T0); w, b = wolf(), bear(); hold_ = max(0, lt - T0); q = ease(u) ** 1.2; g = 4 * u * (1 - .55 * u)
    w.leap(u * .7, .7); w.place(-7.4 + 5.0 * q - hold_ * 1.6, 0, .3 + g * 1.0 - hold_ * 1.0, math.pi / 2, 1.15); b.upright(t, -1.7 + .3 * math.sin(lt * 9), -.5, -1.1, .7); b.place(6.9 - 4.3 * q + hold_ * 1.3, .4, max(0, .2 + g * .5 - hold_ * 1.5), -math.pi / 2, 1.05)
    c = (0, .2, 4.4); shockring('c', '#fff4d0', c, hold_ / .5, 15); s = AR[4]; burst('c', '#fff0c0', 46, 9.).set(c, lt - T0, 15, 10); light(2, (0, -6, 6), (0, 0, 4), 700 + 9000 * math.exp(-hold_ * 8) * (lt > T0), '#fff0d0', 4); light(0, (-9, -6, 8), (-3, 0, 3), 1900, '#7affe8', 4); light(1, (9, -6, 8), (3, 0, 3), 900, '#ffb060', 4)
    cam_at(cam, V3(-1.6 + lt * 1.3, -13.8 + lt * .8, 1.7) + hit(t, t - lt + T0, .7, 5), (0, 0, 4.1), 18.5, .08 * (1 - 2 * lt / D))
def nora_pose(lt, D, t):   # hero card: Nora and the wolf
    city(); look('teal'); u = lt / D; k = stand(kid('nora'), -.75, -1.6, .1, 'Idle_FoldArms_Loop', t, mood='cocky', mouth='grin', look=(0, 0)); w = wolf(); w.stand(t, .35); w.place(1.35, 1.7, 0, -.12, 1.3); motes('t', 'teal').set((.5, 1.5, 0), (4, 3, 8), t, .15, .3); pool('n', 'teal').set([(-.7, -1.4, .3), (.2, -.2, .9), (1.0, 1.6, 2.0), (1.4, 4.2, 1.8), (1.4, 6, .5)], seed=t); keyrim(k, 180, 420, '#f4fff8', '#5affe0', 1); light(2, (-5, -4, 7), (1, 1, 4), 900, '#d8fff4', 3); light(3, (6, 5, 7), (1, 2, 4), 1500, '#3affd8', 3); cam_at(cam, V3(-1.2 + u * .7, -10.2 + u * 1.2, 1.4), (.3, .6, 3.75), 24.5, -.03, fstop=4, focus=8.6)
def train(lt, D, t):       # it can outrun a train
    z = need('train', _train); look('teal'); v = 34 * t; [setattr(o.location, 'y', (v % 59.4) - 60) for o in z['bg']]; z['pol'].location.y = v % 12 - 20; z['slp'].location.y = v % 1.5 - 20; z['tuft'].location.y = v % 60 - 80; z['tr'].location = (0, 7.5 + lt * 3.0, .04 * math.sin(t * 40)); w = wolf(); w.run(t, 2.7); w.place(-2.4, 7.5 - lt * 6.6, 0, 0, 1.25); pool('n', 'teal').set([(-2.4, 5 - lt * 6.6, .5), (-2.4, 7 - lt * 6.6, 1.1), (-2.5, 10 - lt * 6.6, 1.2), (-2.3, 14 - lt * 6.6, .8), (-2.4, 20 - lt * 6.6, .2)], jag=.5, seed=t * 6); motes('t', 'teal').set((-2.4, 13 - lt * 6.6, .5), (1.6, 6, 4), t * 2, .22, .4)
    light(0, (-9, -8, 7), (0, 4, 2.5), 2200, '#f0fff8', 4); light(1, (8, 12, 9), (-1, 5, 3), 1800, '#7affe8', 4); cam_at(cam, V3(-3.6 - lt * .5, -13.5 - lt * .6, 1.2) + shake(t, .14, 11), (.2, 5 - lt * 2, 3.1), 27, .05, fstop=9)
def otto_pose(lt, D, t):   # hero card: Otto and the bear
    city(); look('orange'); u = lt / D; k = stand(kid('otto'), .8, -1.8, -.1, 'Idle_FoldArms_Loop', t, mood='cocky', mouth='closed'); b = bear(); b.upright(t, -1.9 + 1.65 * ease(lt / .5), -.6, -1.35, .25 + .5 * ease((lt - .2) / .3)); b.place(-1.55, 2.4, 0, .12, 1.12); motes('o', 'orange').set((-1, 2, 0), (4, 3, 9), t, .16, .3); pool('o', 'orange').set([(.8, -1.6, .4), (.1, -.4, 1.0), (-.9, 1.8, 2.3), (-1.3, 4.6, 2.0), (-1.3, 6.5, .5)], seed=t); keyrim(k, 230, 420, '#fff6e4', '#ffa040', -1); light(2, (5, -4, 8), (-1, 1, 5), 1100, '#ffe8c0', 3); light(3, (-7, 5, 8), (-1, 2, 5), 1700, '#ff9a3a', 3); cam_at(cam, V3(1.3 - u * .7, -10.6 + u * 1.3, 1.3) + hit(t, t - lt + .4, .18), (-.2, .6, 3.9), 26, .03, fstop=4.5, focus=9)
def _bridge_common(lt, t, sag):
    z = need('bridge', _bridge); look('orange'); w = need('bridge_gap', lambda: None); L = z['L']; L[0].rotation_euler = (0, sag, 0); L[1].rotation_euler = (0, -sag, 0); z['pp'].scale = (1.25,) * 3; z['pp'].location = (0, 0, 14.95 - math.sin(sag) * 8.5 + .12 * abs(math.sin(t * 13))); b = bear(); s = 1.62; b.upright(t, -2.95 + .05 * math.sin(t * 20), -.12, -1.4, .75, .015); b.place(0, .4, -.15 - math.sin(sag) * 9.5, 0, s); return b
def bridge_a(lt, D, t):    # the falling bridge stops: the bear has it
    T0 = .34; sag = .16 * min(1, lt / T0) ** 2 if lt < T0 else .16 - .055 * back((lt - T0) / .35); _bridge_common(lt, t, sag); burst('stone', '#d9b48c', 34, plain=True, size=(.2, .7)).set((0, -2.5, 13), lt - .1, 6, 16, floor=-3); light(0, (-8, -16, 12), (0, 0, 8), 5200, '#fff0d0', 6); light(1, (12, 10, 16), (0, 0, 9), 5000, '#ffb050', 6); light(2, (0, -10, 1), (0, 0, 8), 1600, '#8ad8ff', 6); cam_at(cam, V3(-3 + lt, -30 + lt * 2.5, 2.6) + hit(t, t - lt + T0, .8, 5), (0, 0, 9.3), 23, .03)
def bridge_b(lt, D, t):    # close on its face, straining, everyone alive above it
    b = _bridge_common(lt, t, .105 + .008 * math.sin(t * 9)); burst('stone', '#d9b48c', 34, plain=True, size=(.2, .7)).set((0, -2.5, 14), lt + .15, 5, 13, floor=-3); light(0, (-6, -13, 11), (0, 0, 11), 3600, '#fff0d0', 5); light(1, (9, 6, 16), (0, 0, 11), 3600, '#ffb050', 5); cam_at(cam, V3(2.6 - lt, -17.5, 8.6) + shake(t, .16, 8), (0, 0, 11.6), 26, -.06)
def dax_smirk(lt, D, t):   # And Dax?
    arena(t); look('violet'); k = stand(kid('dax'), 0, 0, .1, 'Idle_FoldArms_Loop', t, mood='cocky', look=(.2, 0)); k.add_rot('head', x=-.08 + lt * .1, y=.06); keyrim(k, 220, 520, '#ffeedd', '#b070ff', 1); cu(k, 4.7 - lt * .6, -.4 + lt * .4, -.45, 44, .42)
P_IDLE = ((0, 0, -.5), (.5, 1.2, 2.4), (-.7, 1.5, 4.6), (.1, .2, 6.6), (.1, -1.9, 7.1))
def psway(t, k=.35): return tuple((x + k * (i / 4) * math.sin(t * 1.7 + i * .6), y + k * .6 * (i / 4) * math.sin(t * 1.3 + i), z + k * .5 * (i / 4) * math.sin(t * 2.1 + i * .4)) for i, (x, y, z) in enumerate(P_IDLE))
def dragon_tilt(lt, D, t): # Dax has a dragon: tilt up... and up
    arena(t, .6); look('violet'); u = eio(min(1, lt / .85)); k = stand(kid('dax'), .2, .6, .05, 'Idle_FoldArms_Loop', t, mood='cocky', mouth='grin'); d = drag(); d.root.scale = (1.5,) * 3; d.root.location = (.2, 8.0, 0); d.root.rotation_euler = (0, 0, 0); r = ease((lt - .7) / .3); d.pose(psway(t), .62 - .25 * r, .12 * math.sin(t * 2), .2 + .55 * r + .04 * nz(t, 1, 20) * r, .12 * math.sin(t * 3)); pool('d', 'violet').set([(.2, .4, .3), (.3, 2.4, 1.0), (.1, 5.0, 2.5), (.2, 8.0, 4.2), (.2, 12, 1.4)], seed=t); motes('v', 'violet').set((.2, 7.5, 0), (7, 4, 13), t, .2, .3); motes('vd', 'violet', True).set((.2, 7.5, 0), (6, 4, 12), t + 3, .24, .25)
    keyrim(k, 260, 420, '#ffe9d4', '#b070ff', 1); light(2, (-8, -4, 10), (0, 6, 7), 2200, '#ffe6d0', 5); light(3, (10, 11, 12), (0, 7, 9), 4500, '#b070ff', 4); light(4, (-10, 13, 13), (0, 7, 9), 4500, '#ff7ac0', 4); cam_at(cam, V3(-.5, -9.4 - 1.4 * u, 1.5) + shake(t, .16 * r, 14), V3(.15, .6, 2.6).lerp(V3(.1, 5, 7.9), u), 22, .0, fstop=6, focus=12)
def _line(t, faces=True):  # the class in the ring: Nora, Otto, Dax with their shadows
    n = stand(kid('nora'), -3.6, 2.6, .2, t=t + 1, look=(.6, .2)); o = stand(kid('otto'), -6.2, 3.6, .3, t=t, look=(.6, .2)); d = stand(kid('dax'), 3.9, 2.6, -.25, 'Idle_FoldArms_Loop', t, mood='cocky', look=(-.7, .2)); return n, o, d
def milo_line(lt, D, t):   # then it was my turn
    arena(t, .3); look('day'); lans(); u = lt / D; k = stand(kid('milo'), 0, 0, 0, t=t, mood='calm' if lt < .5 else 'sad', look=(0, .2 if lt < .5 else -.1)); k.no_shadow(); k.add_rot('head', x=.1 - .15 * ease(lt / .5)); _line(t); keyrim(k); cu(k, 6.2 - 1.3 * u, .5, -.15, 42, .5, 2.2)
def boots(lt, D, t):       # red boots step into the light
    arena(t, .3); look('day'); spot(); r = 1.0; x = lt * r * 2.1; k = kid('milo'); k.place(0, 3.6 - x, 0, 0); k.pose('Walk_Loop', lt * r + .55); k.face(mood='calm', mouth='closed', look=(0, 0), blink=0.); k.no_shadow(); p = k.root.location; light(0, (-3, p.y - 5, 4), (0, p.y, .8), 130, '#fff3e2', 3); light(1, (3, p.y + 3, 4), (0, p.y, 1), 300, '#ffc46a', 2); cam_at(cam, (1.0 - lt * .4, p.y - 5.0, .5), (0, p.y, .78), 38, fstop=2.6)
def nothing(lt, D, t):     # and... nothing. The empty floor behind him
    arena(t, 0); look('day'); spot(); k = kid('milo'); k.place(0, 0, 0, 0); a = ease((lt - .35) / .5); k.pose('Idle_Loop', t); k.add_rot('head', y=-.95 * a, x=.22 * a); k.add_rot('chest', y=-.3 * a); k.face(mood='calm' if lt < .4 else 'shock', mouth='closed', look=(.0, .1), blink=blink(t)); k.no_shadow(); u = lt / D; _line(t); light(0, (-5, -7, 8), (0, 0, 2), 520, '#fff3e2', 3); light(1, (5, 4, 6), (0, 0, 2), 700, '#ffc46a', 2); cam_at(cam, (-.9, -9.2 + u * .9, 5.4 - u * .5), (-.1, 1.6, 1.4), 28, fstop=7)
def _no(k, t, side): arena(t, 0); look('day'); spot(); k.no_shadow()
def no_wolf(lt, D, t):     # low behind his boots: nothing on the floor; Nora's wolf in the back
    k = kid('milo'); _no(k, t, 1); k.place(0, 0, 0, .3); k.pose('Idle_Loop', t); k.face(mood='sad', mouth='closed', look=(0, 0), blink=0.); stand(kid('nora'), -2.7, 4.8, .25, 'Idle_FoldArms_Loop', t, mood='cocky'); w = wolf(); w.stand(t, .3); w.place(-3.6, 7.4, 0, .3, 1.2); pool('n', 'teal').set([(-2.7, 4.9, .3), (-3, 5.8, .9), (-3.5, 7.2, 1.8), (-4, 9.6, .5)], seed=t); light(0, (-6, -4, 6), (-1, 3, 2), 900, '#fff3e2', 3); light(1, (3, 9, 7), (-3, 6, 3), 1300, '#5affe0', 3); cam_at(cam, (1.8 - lt * .4, -7.2, 1.0), (-1.2, 3, 2.5), 27, .04, fstop=8)
def no_bear(lt, D, t):
    k = kid('milo'); _no(k, t, -1); k.place(0, 0, 0, -.3); k.pose('Idle_Loop', t + 1); k.face(mood='sad', mouth='closed', look=(0, 0), blink=0.); stand(kid('otto'), 2.6, 4.8, -.2, 'Idle_FoldArms_Loop', t, mood='cocky'); b = bear(); b.upright(t, -1.0, -.7, -1.35, .3); b.place(3.7, 7.6, 0, -.25, 1.0); pool('o', 'orange').set([(2.6, 4.9, .4), (3, 5.8, 1.1), (3.6, 7.4, 2.0), (4, 9.8, .5)], seed=t); light(0, (6, -4, 6), (1, 3, 2), 900, '#fff3e2', 3); light(1, (-3, 9, 7), (3, 6, 3), 1300, '#ffa040', 3); cam_at(cam, (-1.8 + lt * .4, -7.2, 1.0), (1.2, 3, 2.7), 27, -.04, fstop=8)
def topdown(lt, D, t):     # from above: three beast-shaped shadows with eyes, and one boy with none
    arena(t, 0); look('day'); spot().location = (0, -2.6, .012); K = [kid(q) for q in ('milo', 'nora', 'otto', 'dax')]; [q.no_shadow() for q in K]; stand(K[0], 0, -2.6, 0, t=t, mood='sad', look=(0, -.3)).add_rot('head', x=-.5); stand(K[1], -3.0, .9, .1, t=t); stand(K[2], 0, 1.4, 0, t=t + 1); stand(K[3], 3.0, .9, -.1, 'Idle_FoldArms_Loop', t, mood='cocky')
    flat('wolf', 'teal').set(-3.0, 1.0, .1, .92, t); flat('bear', 'orange').set(0, 1.5, 0, .9, t + 3); flat('dragon', 'violet').set(3.0, 1.0, -.08, .86, t + 6); light(0, (-5, -9, 12), (0, 2, 0), 1500, '#fff3e2', 4); u = ease(lt / D); cam_at(cam, (0, 1.4 - 1.2 * u, 17.5 + 3.4 * u), (0, 1.9, 0), 25, .05 - .07 * u)
def laugh_wide(lt, D, t):  # Dax and the whole stadium
    arena(t, 1.6); look('day'); d = stand(kid('dax'), .5, 0, .1, 'Idle_Talking_Loop', t * 1.3, mood='closed', mouth='laugh' if math.sin(t * 22) > -.2 else 'wide'); d.add_rot('head', x=-.3 + .12 * math.sin(t * 22)); d.add_rot('chest', x=-.12 + .06 * math.sin(t * 22)); keyrim(d, 230, 460, '#ffeedd', '#b070ff'); cu(d, 5.6 - lt * .7, .5, -.6, 36, .35, 3., -.06)
def dax_empty(lt, D, t):   # He's empty!
    arena(t, 1.4); look('day'); d = stand(kid('dax'), 0, 0, 0, 'Idle_FoldArms_Loop', t, mood='cocky', mouth=talk(t, 'D', 'grin'), look=(0, .1)); d.add_rot('head', x=.05 - .07 * venv(t) * 3, y=.05 * math.sin(lt * 9)); keyrim(d, 240, 460, '#ffeedd', '#b070ff'); cu(d, 4.6 - lt * 1.1, .15, .1, 38, .35, 2.4, .05, shake(t, .04, 6))
def laugh_two(lt, D, t):   # Nora and Otto laughing
    arena(t, 1.6); look('day'); n = stand(kid('nora'), -.8, 0, .15, t=t * 1.4, mood='closed', mouth='laugh' if math.sin(t * 20) > -.2 else 'wide'); o = stand(kid('otto'), .95, .9, -.15, t=t * 1.4 + 1, mood='closed', mouth='laugh' if math.sin(t * 17) > -.3 else 'wide'); n.add_rot('chest', x=.1 + .1 * math.sin(t * 20)); o.add_rot('chest', x=-.1 + .09 * math.sin(t * 17)); n.add_rot('uaR', x=1.45 + .1 * math.sin(t * 20)); o.add_rot('uaL', x=1.3 + .1 * math.sin(t * 17)); n.add_rot('head', x=.2 * math.sin(t * 20) - .1, y=.12); o.add_rot('head', x=.18 * math.sin(t * 17) - .2, y=-.1); keyrim(n, 200, 420); light(2, (4, -5, 7), H(o), 260, '#fff3e2', 3); cam_at(cam, (0, -8.6 + lt * .8, 3.0), (.1, 0, 2.95), 32, .05, fstop=3.4, focus=7.0)
def milo_sad(lt, D, t):    # alone in the ring, everyone laughing around him
    arena(t, 1.6); look('day'); spot(); k = stand(kid('milo'), 0, 0, 0, t=t, mood='sad', look=(0, .7)); k.add_rot('head', x=.32); k.no_shadow(); keyrim(k); cu(k, 7.5 + lt * 1.2, .2, 1.0, 34, .75, 4.)
def wick_face(lt, D, t):   # one face is not laughing
    arena(t, 1.5); look('day'); k = stand(kid('wick'), 0, 9, 0, t=t, mood='shock', mouth='closed', look=(0, .3)); keyrim(k, 240, 420, '#fff0dc', '#ffb85a'); cu(k, 6.4 - lt * 1.3, -.3, 0, 44, .5, 1.8)
def wick_full(lt, D, t):   # the old man who lights the street lamps
    city(); look('city'); u = lt / D; k = stand(kid('wick'), -.75, 0, .5, 'Idle_Torch_Loop', t, mood='calm', look=(.5, -.6)); k.add_rot('head', x=-.12); L = hold(k); g = ease((lt - .35) / .3); lp = need('hlamp', lambda: (lambda r: r)(_streetlamp())); bpy.data.materials['hl_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .3 + 12 * g; light(0, (1.55, -1.0, 5.2), (-.75, 0, 2.5), 40 + 260 * g, '#ffc880', .8); light(1, (-5, -6, 6), H(k), 300, '#fff0e0', 3); light(2, (2, 6, 7), H(k), 700, '#ff9a6a', 3); cam_at(cam, (.8 - u * .9, -10.2 + u * .7, 1.7), (.15, 0, 3.2), 28, fstop=3.2)
def _streetlamp():
    m = mat('hl_metal', '#3a3550', .4, .6); g = glow('hl_glass', '#ffc25a', 9.); r = joint('hlamp', None, (1.7, .2, 0)); P = lambda o, z: (setattr(o, 'parent', r), setattr(o, 'location', (0, 0, z)))
    P(cyl('p', .11, 4.8, m, 12), 2.4); P(cyl('b', .3, .5, m, 12, .16), .25); P(cyl('c', .4, .12, m, 6), 4.85); P(cyl('g', .34, .85, g, 6, .42), 5.35); P(cyl('t', .56, .4, m, 6, .08), 5.98); return r
def ots_ground(lt, D, t):  # over Wick's shoulder: the floor behind the boy is empty
    arena(t, 1.2); look('day'); spot(); w = stand(kid('wick'), 1.5, 7.6, -.12, t=t, mood='shock'); k = stand(kid('milo'), -.3, 0, 0, t=t, mood='sad'); k.no_shadow(); k.add_rot('head', x=.3); u = lt / D; light(0, (-5, 3, 8), (0, 0, 1.5), 900, '#fff3e2', 3); h = H(w); light(1, (5, 12, 7), h, 420, '#ffb85a', 2); cam_at(cam, V3(-.7 + u * .3, 13.6 - u * 1.6, 6.6 - u * .4), V3(-.1, 2.2 + u * .4, .9), 26 + 9 * u, .03, fstop=7, focus=12)
def lantern_drop(lt, D, t):# the lantern falls and breaks
    T0 = .62; arena(t, .2); look('day', .8); k = stand(kid('wick'), .6, 1.0, .1, t=t, mood='shock'); L = lant(); u = min(1, lt / T0); a = lt - T0; L.scale = (1.25,) * 3; b = min(1, max(0, a) / .25); L.location = (-.35 - .25 * b, -1.2, (2.7 - 2.6 * u * u) if a < 0 else .34 + .25 * math.sin(b * math.pi)); L.rotation_euler = (.35 * u, .5 * u + 1.15 * b, .4 + b); burst('gl', '#ffb44a', 44, 7., (.05, .15)).set((-.35, -1.25, .35), a, 4.0, 9, .03); f = math.exp(-max(0, a) * 2.6) if a > 0 else 1.
    bpy.data.materials['ln_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = (5 if a < 0 else 3) * f + .02; light(0, L.location + V3(0, -.7, .8), (0, 0, 0), 60 * f, '#ffa030', .8); light(1, (-3, -5, 5), (0, 0, 1), 300, '#fff3e2', 3); light(2, (3, 4, 4), (0, 0, 1), 340, '#ffc46a', 2); cam_at(cam, V3(-.7 + lt * .2, -6.6 + lt * .4, .8) + hit(t, t - lt + T0, .16), (-.1, 0, 1.25 - .55 * u), 32, -.03, fstop=2.4, focus=5.3)
def _street(t): city(); look('night'); light(3, (3.9, -3, 6), (0, 0, 2.4), 170, '#ffc890', 1.2); light(4, (-3.9, 7, 6), (0, 0, 2.6), 520, '#ffa860', 1.2)
def street_two(lt, D, t):  # night: he grabs the boy's shoulder
    _street(t); w = kid('wick'); u = ease(lt / .22); w.place(-1.3 - .5 * (1 - u), .2, 0, math.pi / 2 - .75); w.pose('Idle_Loop', t, 'Interact', .9, .9 * u); w.add_rot('chest', x=.14 * u); w.face(mood='shock', mouth=talk(t, 'W', 'small'), look=(0, .2)); w.add_rot('head', x=.12); k = stand(kid('milo'), .95 + .12 * u, -.2, -math.pi / 2 + .85, t=t, mood='shock' if u > .3 else 'calm', look=(0, -.2)); light(0, (0, -6.5, 5), (0, 0, 2.9), 420, '#fff0e0', 3); cam_at(cam, V3(.4 - lt * .3, -9.6 + lt * .9, 2.7) + hit(t, t - lt + .15, .15), (.0, 0, 2.75), 32, .03, fstop=3)
def wick_cu(lt, D, t):     # never stand in the dark
    _street(t); w = stand(kid('wick'), 0, 0, 0, t=t, mood='shock', mouth=talk(t, 'W'), look=(0, .1)); w.add_rot('head', x=.08); keyrim(w, 170, 340, '#fff0e0', '#ffa860', 1); light(2, H(w) + V3(-3.4, -1.5, .4), H(w), 160, '#7a8cff', 2); cu(w, 5.0 - lt * .5, .3, -.1, 44, .5, 1.8, .03)
def milo_why(lt, D, t):
    _street(t); k = stand(kid('milo'), 0, 0, 0, t=t, mood='sad', mouth='o' if S_(23) < t < E_(23) - .08 else 'closed', look=(0, -.3)); k.add_rot('head', y=.05, x=-.12, z=.08); keyrim(k, 160, 340, '#fff2e4', '#ffa860', -1); cu(k, 4.5 - lt * .4, -.3, .15, 44, .45, 1.8)
def wick_cu2(lt, D, t):    # who do you think I've kept these lamps burning for?
    _street(t); w = stand(kid('wick'), 0, 0, -.12, t=t, mood='calm' if lt < .8 else 'shock', mouth=talk(t, 'W'), look=(.4 - .4 * ease((lt - .5) / .3), -.4 + .4 * ease((lt - .5) / .3))); keyrim(w, 170, 380, '#ffeedd', '#ff9a50', -1); light(2, H(w) + V3(3.4, -1.5, .4), H(w), 150, '#7a8cff', 2); cu(w, 4.7 - lt * .55, -.35, -.25, 44, .45, 1.8, -.04)
def city_crane(lt, D, t):  # up over the roofs: a whole city of lamps
    city(); look('night', 1.5, 2.2); u = eio(.12 + .88 * lt / D); w = stand(kid('wick'), -.9, -6, math.pi - .3, t=t); k = stand(kid('milo'), 1.0, -6.4, math.pi + .3, t=t); light(0, (0, -10, 7), (0, -6, 2), 500, '#ffb85a', 2); light(1, (0, 14, 9), (0, 20, 2), 2600, '#ffa84a', 5); cam_at(cam, (0, -15 - 14 * u, 4 + 34 * u), (0, 14 + 34 * u, 4 + 2 * u), 24)
def games(lt, D, t):       # THE SHADOW GAMES
    a = arena(t, 2.); look('day'); lans(); need('ringcity', _ringcity); u = ease(lt / D); an = -2.3 + u * .36; k = stand(kid('milo'), 0, -1, 0, t=t); k.no_shadow(); w = wolf(); w.stand(t); w.place(-4, 3, 0, .4); b = bear(); b.upright(t); b.place(4, 3, 0, -.4); light(0, (0, -8, 12), (0, 0, 2), 2600, '#fff0d0', 6); cam_at(cam, (math.cos(an) * (33 - 5 * u), math.sin(an) * (33 - 5 * u), 19.5 - 3.5 * u), (0, 0, 4.2 + 1.5 * u), 20)
def grab(lt, D, t):        # the rule: the bear's shadow races over the floor and catches hers
    arena(t, .8); look('day'); T0 = .72; n = kid('nora'); r = min(lt, T0); n.place(.1 - r * 1.0, -3.4 - r * 2.0, 0, -.45); n.pose('Jog_Fwd_Loop', r * 1.15); n.no_shadow(); n.face(mood='shock', mouth='o' if lt > T0 else 'open', look=(-.4, 0)); p = n.root.location; b = bear(); b.upright(t, -1.5 - .3 * ease(lt / T0), -.3, -1.2, .6); b.place(1.7, 7.4, 0, -.12, 1.1); pool('n', 'teal').set([(p.x, p.y + .1, .3), (p.x + .4, p.y + 1.2, .65), (p.x + .8, p.y + 2.3, .6), (p.x + 1.1, p.y + 3.4, .25)], seed=t if lt < T0 else 3); u = ease(lt / T0); e = V3(1.7, 6.0, 0).lerp(p + V3(.85, 2.5, 0), u); q = e - V3(1.7, 6, 0); pool('o', 'orange').set([(1.8, 9.5, .8), (1.7, 7.4, 1.8)] + [(1.7 + q.x * f + math.sin(f * 5) * .3 * u, 6 + q.y * f, lerp(1.3, .5, f)) for f in (.0, .5, 1.)] + [(e.x - .1, e.y - .3, .3)], jag=.35, seed=t * 3)
    for i, dx in enumerate((-.75, 0, .75)): pool('o%d' % i, 'orange').set([(e.x, e.y + .3, .2), (e.x + dx * .9, e.y - .5 * u, .3), (e.x + dx * (1.2 - .5 * (lt > T0)), e.y - 1.2 * u, .2), (e.x + dx * (.8 - .5 * (lt > T0)), e.y - 1.9 * u, .06)], z=.05, seed=i + t)
    light(0, (-6, -7, 8), (0, 0, 1.5), 1300, '#fff3e2', 4); light(1, (6, 10, 9), (1, 6, 4), 1600, '#ffa040', 3); cam_at(cam, V3(-1.3 + lt * .4, -13.2, 5.6) + hit(t, t - lt + T0, .3), (.2, .4, 1.9), 24, .05)
def frozen(lt, D, t):      # you can't move: only her eyes do
    arena(t, .8); look('day', .85); n = kid('nora'); n.place(0, 0, 0, -.25); n.pose('Sprint_Loop', .22); n.face(mood='shock', mouth='small', blink=0., look=(round(.9 * math.sin(lt * 9), 1), .1)); n.no_shadow(); tr = nz(t, 1, 26) * .025; n.add_rot('head', z=tr); n.add_rot('chest', x=tr); pool('n', 'teal').set([(0, .1, .3), (.4, 1.2, .7), (.9, 2.6, .6), (1.2, 3.8, .2)], seed=3)
    for i in range(3): a = lt * .5 + i * 2.1; pool('o%d' % i, 'orange').set([(1.6 + i * .3, 5, .5), (1.0 + (i - 1) * .7, 3.2, .45), (.6 + (i - 1) * .5, 1.8, .3), (.2 + (i - 1) * .3, .5, .08)], z=.05, seed=i + t)
    motes('o', 'orange').set((.2, 1.2, 0), (2.2, 1.4, 4.6), t, .075, .5); keyrim(n, 220, 620, '#fff3e2', '#ff9a30', 1); u = lt / D; cam_at(cam, V3(1.6 - 1.7 * u, -6.9 + u * .9, 2.2), (.0, 0, 2.35), 31, -.05 + .06 * u, fstop=3)
def milo_smile(lt, D, t):  # but I didn't have one
    arena(t, .4); look('day'); spot(); u = eio(min(1, lt / .75)); k = stand(kid('milo'), 0, 0, 0, t=t, mood='determined' if lt < .55 else 'cocky', look=(0, .1)); k.no_shadow(); keyrim(k, 220, 460); h = H(k); cam_at(cam, V3(.7, -5.6 + .5 * u, .6 + (h.z - .7) * u), V3(0, 1.0 * (1 - u), .35).lerp(h - UP * .45, u), 38, fstop=2.4, focus=5)
def wolf_jump(lt, D, t):   # FIGHT 1
    arena(t, 1.5); look('day'); u = lt / D; k = stand(kid('milo'), 0, -2.6, math.pi + .1, 'Crouch_Idle_Loop', t); k.no_shadow(); w = wolf(); q = ease(u) * .55 + u * .45; w.leap(u, .8); w.place(1.0 - .8 * q, 11 - 11.5 * q, 4.6 * 4 * (q * .62) * (1 - q * .62) * .75, 0, 1.3); motes('t', 'teal').set((.5, 11 - 11 * q, 2), (2, 3, 4), t * 2, .18, .5); light(0, (-6, -8, 8), (0, 1, 3), 620, '#fff3e2', 4); light(1, (6, 10, 9), (0, 5, 4), 1000, '#5affe0', 3); light(2, (0, -3, 1), (0, 4, 5), 160, '#e8fffa', 3); cam_at(cam, V3(-.9, -8.6 + .6 * u, 1.2) + shake(t, .08, 8), (.2, 3, 3.3), 24, .06, fstop=9)
def wolf_nothing(lt, D, t):# its claws close on bare floor
    arena(t, .6); look('day'); k = stand(kid('milo'), -1.4, .4, .5, t=t, mood='cocky', look=(-.5, .5)); k.no_shadow(); w = wolf(); a = ease(lt / .22); w.stand(t, .15); s = math.sin(lt * 26) * .3; w.rot(body=.3, FL=(-.75 + s, 0, 0), FR=(-.75 - s, 0, 0), neck=.35, head=(.1, 0, .35 * ease((lt - .35) / .2))); w.place(1.5, 1.7, 1.6 * (1 - a), -.35, 1.15); pool('n', 'teal').set([(1.6, 3.6, .8), (1.5, 2.0, 1.2), (.9, -.4 + s, .7), (.5, -1.3 + s, .15)], jag=.5, seed=t * 6); light(0, (-5, -7, 7), (0, 0, 1.5), 900, '#fff3e2', 3); light(1, (5, 6, 6), (1, 1, 2), 1100, '#5affe0', 3); cam_at(cam, V3(.4, -8.2 + lt * .8, 3.0) + hit(t, t - lt + .2, .3), (.2, 0, 1.95), 29, -.05, fstop=5)
def _out(lt, D, t, b, z, col, key):
    T0 = .34; arena(t, 2.2); look('day'); u = lt / T0; k = stand(kid('milo'), -1.7, -2.2, math.pi - .2, t=t); k.no_shadow(); a = lt - T0
    if a < 0: b.place(.6 * u, 3 + 11 * u, .6 + 3.0 * u * (1.2 - u), z + u * 2.5, 1.1); b.J['body'].rotation_euler.x += -u * 3.0
    else: b.place(.6 + a, 14.2, 1.0 + 2.2 * math.sin(min(1, a / .5) * math.pi) * .6, z + 2.5 + a * 2, 1.1); b.J['body'].rotation_euler.x += -3.0 - a * 2.6
    burst('dust' + key, '#f3e6cf', 40, plain=True, size=(.15, .6)).set((.6, 14.4, 2), a, 10, 13); shockring('o' + key, col, (.6, 14.2, 2.6), a / .4, 7); light(0, (-6, -6, 9), (0, 5, 2), 1700, '#fff3e2', 4); light(1, (0, 8, 7), (.6, 14, 2), 1300, col, 3); cam_at(cam, V3(-.4, -9.6 + lt, 2.5) + hit(t, t - lt + T0, .55, 6), (.1, 6, 3.0), 26, -.05)
def wolf_out(lt, D, t): w = wolf(); w.leap(.3 + lt, .5); _out(lt, D, t, w, 0, COL['teal'], 'w')
def bear_slam(lt, D, t):   # FIGHT 2
    arena(t, 1.7); look('day'); u = ease(lt / .5) ** 2; k = stand(kid('milo'), -.5, -2.4, math.pi - .1, t=t); k.no_shadow(); b = bear(); b.upright(t, -2.9 + 1.7 * u, -.25, -1.45 + .55 * u, .75); b.place(.5, 3.7 - .9 * u, 0, 0, 1.25); light(0, (-6, -8, 8), (0, 1, 3), 1400, '#fff3e2', 4); light(1, (7, 7, 10), (0, 3, 5), 2200, '#ffa040', 3); light(2, (1, -1.5, 1.5), (0, 3, 6), 160, '#fff0d8', 3); cam_at(cam, V3(1.2, -10.2, .9) + hit(t, t - lt + .5, .5), (.1, 2.4, 4.5), 21, -.06, fstop=9)
def bear_nothing(lt, D, t):# it looks at its empty paws
    arena(t, .6); look('day'); k = stand(kid('milo'), -1.75, -.8, .5, t=t, mood='cocky', look=(-.4, -.4)); k.no_shadow(); b = bear(); b.upright(t, -.75 + .1 * math.sin(lt * 14), -.95, -1.4, .1); b.rot(neck=1.15, head=(.55, 0, .3 * math.sin(lt * 8))); b.place(1.2, 2.4, 0, -.15, 1.0); light(0, (-5, -7, 7), (0, 0, 3), 1100, '#fff3e2', 3); light(1, (6, 7, 8), (1, 2, 4), 1600, '#ffa040', 3); cam_at(cam, V3(-.2, -11.6 + lt * 1.4, 2.6), (.1, 0, 3.4), 25, .04, fstop=6)
def bear_out(lt, D, t): b = bear(); b.upright(t, -2.2 + .4 * math.sin(lt * 20), -.3, -1.2, .7); _out(lt, D, t, b, 0, COL['orange'], 'b')
def final_wide(lt, D, t):  # THE FINAL
    arena(t, 1.6); look('violet'); u = lt / D; k = stand(kid('milo'), -1.5, -5.6, math.pi + .12, t=t); k.no_shadow(); x = stand(kid('dax'), .35, 1.6, .05, 'Idle_FoldArms_Loop', t, mood='cocky', mouth='grin'); d = drag(); d.root.scale = (1.28,) * 3; d.root.location = (.3, 7.2, 0); d.root.rotation_euler = (0, 0, 0); d.pose(psway(t), .62, .15 * math.sin(t * 2), .3 + .1 * math.sin(t * 7), .1 * math.sin(t * 3)); pool('d', 'violet').set([(.35, 1.4, .3), (.4, 3.0, .9), (.1, 5.0, 2.2), (.3, 7.4, 4.0), (.3, 11, 1.4)], seed=t); motes('v', 'violet').set((.3, 7, 0), (6, 3.6, 11), t, .18, .3); motes('vd', 'violet', True).set((.3, 7, 0), (6, 3.6, 10), t + 2, .22, .25)
    light(0, (-7, -4, 9), (0, 5, 5), 900, '#ffe6d0', 5); light(1, (9, 10, 10), (0, 6, 7), 3000, '#b070ff', 4); light(2, (-9, 12, 11), (0, 6, 8), 3000, '#ff7ac0', 4); light(3, (.4, -2.6, 4.6), (.35, 1.6, 2.6), 420, '#ffe9d4', 2); light(4, (-5, -7, 4), (-1.5, -5.6, 2.5), 120, '#ffd0a0', 2); cam_at(cam, (-.55 + .5 * u, -13.4 + 1.6 * u, 1.35), (.05, 4, 5.0), 22, fstop=4.5, focus=14.2)
def dax_nograb(lt, D, t):  # no shadow to grab?
    arena(t, .5); look('violet'); k = stand(kid('dax'), 0, 0, .1, 'Idle_FoldArms_Loop', t, mood='cocky', mouth=talk(t, 'D'), look=(.1, .1)); k.add_rot('head', y=.1 * math.sin(lt * 2.4), z=.06); keyrim(k, 230, 560, '#ffeedd', '#b070ff'); cu(k, 4.9 - lt * .45, -.3, -.4, 44, .42, 1.8, .03)
def dax_lights(lt, D, t):  # his eyes go up to the floodlights
    arena(t, .4); look('violet', .92); a = ease((lt - .45) / .3); k = stand(kid('dax'), 0, 0, -.08, t=t, mood='angry', mouth=talk(t, 'D', 'grin'), look=(round(-.5 * a, 1), round(-.9 * a, 1))); k.add_rot('head', x=-.2 * a, y=.12 * a); keyrim(k, 220, 640, '#ffeedd', '#b070ff', -1); cu(k, 4.4 - lt * .5, .35, -.5, 42, .35, 1.8, -.05)
def dragon_wings(lt, D, t):# the dragon spreads out over the lights
    arena(t, .4); look('violet', .8); u = ease(lt / D); k = stand(kid('dax'), 0, .5, 0, 'Idle_Loop', t, mood='angry', mouth=talk(t, 'D', 'grin')); r_ = ease(lt / .35); k.add_rot('uaL', x=.4 * r_, z=1.9 * r_); k.add_rot('uaR', x=.4 * r_, z=-1.9 * r_); d = drag(); d.root.scale = (1.55,) * 3; d.root.location = (0, 8.5, 0); d.root.rotation_euler = (0, 0, 0); d.pose(tuple((x, y, z * (1 + .22 * u)) for x, y, z in psway(t)), .55 - .3 * u, 0, .3 + .5 * u, .35 * u); pool('d', 'violet').set([(0, .4, .3), (.2, 2.4, 1.0), (.1, 5.0, 2.5), (0, 8.5, 4.5), (0, 12.5, 1.6)], seed=t, jag=.3); motes('v', 'violet').set((0, 8, 0), (8, 4, 15), t, .22, .5); keyrim(k, 240, 420, '#ffe9d4', '#b070ff'); light(2, (-8, -4, 10), (0, 7, 8), 2400, '#ffe6d0', 5); light(3, (10, 12, 13), (0, 8, 10), 4800, '#b070ff', 4); light(4, (-10, 14, 14), (0, 8, 10), 4800, '#ff7ac0', 4); cam_at(cam, V3(0, -11.0 + u, .9) + shake(t, .08, 9), (0, 5, 6.7), 21, fstop=7)
def _smash(lt, t, ti, dpos, rz, cpos, tgt, T0, amb, on_, lens=26, sx=1):
    fl = 1 if lt < T0 else (.5 if math.sin(lt * 90) > 0 and lt < T0 + .16 else 0); on = list(on_); on[ti] = fl; a = arena(t, .9, on); look('violet', amb, amb); hd = a.towers[ti]; b = max(0, lt - T0); l0 = a.t0[ti][0]; hd.location = l0 + V3(0, 0, -5.5 * b * b); hd.rotation_euler.x = sx * b * 1.5; hd.rotation_euler.y += b * .8; d = drag(); d.root.scale = (2.1,) * 3; d.root.location = dpos; d.root.rotation_euler = (0, 0, rz); return a, hd, l0, b, d
def _bite(d, l0, lt, T0, up=0.):
    """aim the neck so the jaws reach the lamp at T0"""
    M = d.root.matrix_basis if False else (T(d.root.location) @ d.root.rotation_euler.to_matrix().to_4x4() @ Matrix.Scale(d.root.scale.x, 4)); p = M.inverted() @ l0; u = ease(lt / T0) ** 1.6 if lt < T0 else 1.; w = max(0, lt - T0); e = V3(.1, .6, 6.6).lerp(p + V3(0, 1.6, .2), u) + V3(.8 * math.sin(w * 5), .5 * w, -.6 * w); m = V3(-.5, 2.2, 4.8).lerp(V3(p.x * .5, p.y * .5 + 1.6, max(3, p.z * .72)), u); d.pose(((0, 0, -.5), (.5, 1.4, 2.4), tuple(m), tuple(e + V3(0, 1.9, -.7)), tuple(e)), .1 - .2 * u, 0, .85 if lt < T0 else .25, .3 + .2 * math.sin(lt * 6), .3 * math.sin(w * 9))
def smash1(lt, D, t):      # the first light
    T0 = .62; a, hd, l0, b, d = _smash(lt, t, 1, (2.5, 33, 2), .1, None, None, T0, .82 - .2 * ease((lt - T0) / .1), (1,) * 6); d.root.location = (3.5, 35, 0); _bite(d, l0 + V3(0, -1.5, 0), lt, T0); burst('sp1', '#ffe9a8', 60, 12., (.12, .5)).set(l0 + V3(0, -.6, 0), lt - T0, 15, 15); burst('sp2', '#2a2540', 26, plain=True, size=(.3, 1.)).set(l0, lt - T0, 9, 15); light(0, l0 + V3(0, -6, 2), l0, 9000 * math.exp(-b * 7) if b > 0 else 2600, '#ffe0a0', 5); light(1, (12, 22, 22), (2, 30, 16), 9000, '#b070ff', 5); light(2, (-12, 20, 12), (1, 30, 14), 7000, '#ff8ac8', 5); cam_at(cam, V3(-3.5 + lt, 4.5, 6.5) + hit(t, t - lt + T0, 1.0, 4.5), l0 + V3(1.0, 0, -1.0), 27, .07)
def smash2(lt, D, t):      # the second: from the floor, the ring goes half dark
    T0 = .36; a, hd, l0, b, d = _smash(lt, t, 2, (-26, 20, 0), .0, None, None, T0, .62 - .22 * ease((lt - T0) / .1), (1, 0, 1, 1, 1, 1), sx=-1); d.root.location = (-30, 20, 0); d.root.rotation_euler = (0, 0, .9); _bite(d, l0 + V3(1.0, -1.2, 0), lt, T0); burst('sp1', '#ffe9a8', 60, 12., (.12, .5)).set(l0 + V3(.6, -.5, 0), lt - T0, 15, 15); burst('sp2', '#2a2540', 26, plain=True, size=(.3, 1.)).set(l0, lt - T0, 9, 15); k = stand(kid('milo'), -2.6, 1.3, 2.2, t=t, mood='shock'); k.no_shadow(); h = H(k); light(3, h + V3(3, -4, 2), h, 260, '#ffe0c0', 3); light(0, l0 + V3(3, -6, 2), l0, 9000 * math.exp(-b * 7) if b > 0 else 2600, '#ffe0a0', 5); light(1, (-12, 26, 22), (-24, 16, 15), 9000, '#b070ff', 5); light(2, (-16, 2, 12), (-24, 14, 13), 6000, '#ff8ac8', 5); cam_at(cam, V3(3.0, -1.6, 2.7) + hit(t, t - lt + T0, .9, 5), l0 * .62 + V3(0, .6, -1.6), 25, -.07)
def wick_no(lt, D, t):     # No!
    arena(t, .3, (1, 0, 0, 1, 1, 1)); look('violet', .5, .4); w = stand(kid('wick'), 0, 8, 0, 'Idle_Rail_Call', t, mood='shock', mouth=talk(t, 'W', 'wide')); keyrim(w, 260, 640, '#ffd8a8', '#a070ff'); cu(w, 5.2 - lt * 1.3, .2, -.2, 40, .4, 2., .04, shake(t, .07, 9))
def wick_run(lt, D, t):    # Keep the lights on!
    arena(t, .3, (1, 0, 0, 0, 1, 0)); look('violet', .42, .3); w = kid('wick'); r = 1.25; y = 11 - lt * r * 4.3; w.place(.2, y, 0, 0); w.pose('Sprint_Loop', lt * r); w.face(mood='shock', mouth=talk(t, 'W', 'open'), look=(0, -.5)); w.add_rot('uaL', x=-1.2); w.add_rot('head', x=-.2); h = H(w); light(0, h + V3(2.5, -5, 3), h, 420, '#ffd8a8', 3); light(1, h + V3(-3.5, 3, 2.5), h, 800, '#a070ff', 2); light(2, (0, y + 6, 8), (0, y + 12, 5), 1500, '#7a5cff', 5); cam_at(cam, V3(.9, y - 7.6 + lt * .3, 1.2) + shake(t, .1, 9), (.15, y, 2.65), 27, .05, fstop=3.4)
def last_light(lt, D, t):  # the last light: flicker, flicker, out
    a = LN[41]['e'] - (t - lt) - .16; f = 0. if lt > a else (1. if lt < .3 else (1. if nz(t, 5, 17) > -.12 else .15)); ar_ = arena(t, 0, (0, f, 0, 0, 0, 0)); ar_.towers[1].location.z -= 5.5; look('dark', .2 + .9 * f); k = stand(kid('milo'), 0, -1.2, math.pi, t=t); k.no_shadow(); k.add_rot('head', x=-.2); light(0, (0, 19, 13), (0, -1, 2), 9000 * f, '#ffe6b0', 4); light(1, (-4, -5, 4), (0, -1, 2.4), 60 * f, '#8a7cff', 3); cam_at(cam, V3(0, -8.6 + lt * .7, 1.9), (0, 12, 6.0), 25, fstop=5, focus=8)
    if lt > a: look('dark', .0, 0.); [setattr(o, 'hide_render', True) for o in AR]
def _moon(k, a=170, b=420): h = H(k); z = k.root.rotation_euler.z; light(0, h + rgt(z) * 2.6 + fwd(z) * 5 + UP * 2.4, h, a, '#9fb0ff', 3); light(1, h - rgt(z) * 3.4 - fwd(z) * 2.6 + UP * 1.9, h, b, '#8a5cff', 1.8); light(2, (0, 6, 9), (0, 18, 4), 1500, '#5a4cff', 6)
TINY = ((0, 0, -.3), (.3, .8, 1.2), (-.4, 1.1, 2.2), (-.2, .4, 3.2), (.2, -.9, 3.2))
def dragon_hide(lt, D, t): # the great dragon shrinks and scuttles behind his legs
    arena(t, 0, (0,) * 6); look('dark', 1.5); k = stand(kid('dax'), 0, 0, 0, t=t, mood='cocky' if lt < .85 else 'terror', mouth='closed' if lt < .85 else 'o', look=(round(-.7 * ease((lt - .8) / .2), 1), round(.8 * ease((lt - .8) / .2), 1))); k.add_rot('head', y=.35 * ease((lt - .8) / .25), x=.2 * ease((lt - .8) / .25)); _moon(k, 85, 460); u = ease((lt - .1) / .95); d = drag(); s = lerp(1.0, .3, u); hop = abs(math.sin(lt * 17)) * .25 * (1 - u); d.root.scale = (s,) * 3; p = V3(4.6, 6.0, 0).lerp(V3(.95, .75, 0), u); d.root.location = p + UP * hop; d.root.rotation_euler = (0, 0, lerp(-.5, .15, u)); d.pose(tuple(Vector(a).lerp(Vector(b), u) for a, b in zip(P_IDLE, TINY)), lerp(.4, .05, u), .3 * math.sin(t * 13), .1, 0, 0, u); light(3, p + V3(1.5, -3.5, 3), p + UP, 300, '#c090ff', 2); cam_at(cam, (.6 - lt * .1, -10.2 + lt * .9, 1.7), (.35, 0, 2.3), 29, fstop=4)
def dragon_peek(lt, D, t): # two small frightened eyes between his boots
    arena(t, 0, (0,) * 6); look('dark', 1.5); k = stand(kid('dax'), -.35, 0, .1, t=t, mood='shock'); _moon(k, 100, 260); d = drag(); d.root.scale = (.32,) * 3; tr = nz(t, 1, 24) * .035; d.root.location = (.95 + tr, .85, 0); d.root.rotation_euler = (0, 0, .1); d.pose(TINY, .0 + tr, .5 * math.sin(lt * 3.2), .04 + abs(tr), 0, .12, 1.); light(3, (1.8, -3.4, 2.2), (.9, .4, .9), 170, '#c090ff', 1.5); light(4, (0, -5, 1.2), (.6, .4, .8), 90, '#ffa030', 2); cam_at(cam, (1.1 - lt * .15, -5.3 + lt * .5, .8), (.72, .4, 1.05), 33, .03, fstop=3, focus=5.0)
def dax_up(lt, D, t):      # what is that?
    arena(t, 0, (0,) * 6); look('dark', 1.6); a = ease((lt - .15) / .45); k = stand(kid('dax'), 0, 0, 0, t=t, mood='shock' if lt < .7 else 'terror', mouth=('open' if talk(t, 'D') == 'scream' else 'o'), look=(0, round(.3 - 1.1 * a, 1))); k.add_rot('head', x=.18 - .34 * a); h = H(k); light(0, h + V3(.8, -4.5, 1.2), h, 110 + 90 * a, '#ffd9a4', 3.5); light(1, h + V3(-3.2, 2.2, 1.6), h, 520, '#8a5cff', 1.8); light(2, h + V3(3.2, 2.4, 1.2), h, 420, '#5a7cff', 1.8); light(3, (0, 6, 9), (0, 18, 4), 2000, '#6a4cff', 6); cu(k, 5.2 - lt * .4, -.2, .3 - .5 * a, 42, .4, 1.8)
def dax_back(lt, D, t):    # he backs away
    arena(t, 0, (0,) * 6); look('dark', 1.6); k = kid('dax'); k.place(0, lt * 1.5, 0, 0); k.pose('Walk_Loop', 2 - lt * .75); k.face(mood='terror', mouth=talk(t, 'D', 'o'), look=(0, -.8), blink=0.); k.add_rot('head', x=-.25); k.add_rot('uaL', x=-.5); k.add_rot('uaR', x=-.5); h = H(k); light(0, h + V3(.8, -5.5, 2.2), h, 280, '#ffd9a4', 3.5); light(1, h + V3(-3.2, 2.2, 1.6), h, 520, '#8a5cff', 1.8); light(2, h + V3(3.2, 2.4, 1.2), h, 420, '#5a7cff', 1.8); light(3, (0, 6, 9), (0, 18, 4), 2000, '#6a4cff', 6); d = drag(); d.root.scale = (.3,) * 3; d.root.location = (.95, lt * 1.5 + .9, 0); d.root.rotation_euler = (0, 0, .1); d.pose(TINY, 0, .3 * math.sin(t * 9), .1, fold=1.); cam_at(cam, V3(-.3, -7.0, 4.4) + shake(t, .06, 7), (0, .6, 2.4), 30, .06, fstop=3)
def milo_calm(lt, D, t):   # my shadow was never missing
    arena(t, 0, (0,) * 6, (1,)); look('dark', 1.2); giant(.012); u = ease(lt / D); k = stand(kid('milo'), 0, 0, 0, t=t, mood='calm' if lt < 1.0 else 'determined', look=(0, .1)); k.add_rot('head', x=.1 - .1 * u); h = H(k); light(0, h + V3(-2.4, -5, 1.4), h, 120, '#a8b4ff', 3); light(1, h + V3(3, 3, 1.8), h, 260 + 420 * u, '#ff9a30', 2); light(2, h + V3(-3, 3, 1.8), h, 260 + 300 * u, '#ff9a30', 2); cu(k, 5.6 - 1.0 * u, .15, -.25, 40, .4, 2.2)
def eyes_open(lt, D, t):   # it was just too big to see
    arena(t, 0, (0,) * 6, (1,)); look('dark'); T0 = .75; a = ease((lt - T0) / .28); o = .012 + .16 * ease((lt - .15) / .5) + .83 * a; giant(o, 0, -.25 * ease((lt - 1.3) / .4)); k = stand(kid('milo'), 0, 0, 0, t=t, mood='determined', look=(0, 0)); h = H(k); light(0, h + V3(-3.2, -5, 1), h, 110, '#9fb0ff', 2.5); light(1, h + V3(3, 3.5, 2.4), h, 160 + 330 * a, '#ffa030', 2); light(2, (-9, 36, 30), (0, 0, 1), 12000 * o, '#ff9a2a', 7); light(3, (9, 36, 30), (0, 0, 1), 12000 * o, '#ff9a2a', 7); u = lt / D; cam_at(cam, V3(0, -7.6 - 1.7 * u, .9) + hit(t, t - lt + T0, .35, 4), V3(0, 6, 4.0).lerp(V3(0, 6, 6.6), ease(lt / .9)), 20, fstop=6, focus=8.6)
def eyes_wide(lt, D, t):   # the whole city under two eyes
    arena(t, 0, (0,) * 6, (1, 4)); look('dark', 1.3); need('ringcity', _ringcity); u = lt / D; bl = 1 - math.exp(-((lt - .95) / .07) ** 2); giant(max(.03, bl), .55 * math.sin(min(1, lt / .8) * 1.5), -.45); need('ghands', _hands); k = stand(kid('milo'), 0, 0, 0, t=t); light(0, (-9, 36, 30), (0, -10, 0), 30000, '#ff9a2a', 8); light(1, (9, 36, 30), (0, -10, 0), 30000, '#ff9a2a', 8); light(2, (0, -60, 60), (0, -30, 0), 26000, '#6a6cff', 20); cam_at(cam, (0, -58 - 12 * u, 29 + 6 * u), (0, 22, 17.5), 22)

def cover_shot(lt=0, D=1, t=1.): # the cover: the boy, and what is behind him
    arena(t, 0, (0,) * 6, (1,)); look('dark', 1.6); giant(1., 0, -.3); k = stand(kid('milo'), 0, -6.5, .12, t=t, mood='determined', look=(0, 0)); k.add_rot('head', x=.06); h = H(k); light(0, h + V3(-2.6, -5, 1.6), h, 420, '#f6f4ff', 2.5); light(1, h + V3(3, 3, 2.2), h, 620, '#ff9a30', 2); light(2, h + V3(-3, 3, 2.2), h, 560, '#ff9a30', 2); light(3, (-9, 30, 30), (0, 0, 1), 9000, '#ff9a40', 6); light(4, (9, 30, 30), (0, 0, 1), 9000, '#ff9a40', 6)
    cam_at(cam, h + V3(.1, -7.6, -1.0), h + V3(.22, 0, 1.75), 23.6, fstop=9, focus=7.4)
W0 = lambda i: S_(i) - .05
SH = [(0, cold_a), (1.22, cold_b), (2.08, city_fly), (W0(2), feet_wake), (S_(2) + 1.0, wolf_rise), (W0(3), clash), (W0(4), nora_pose), (W0(5), train), (W0(6), otto_pose), (W0(7), bridge_a), (S_(7) + 1.0, bridge_b), (W0(8), dax_smirk), (W0(9), dragon_tilt),
      (W0(10), milo_line), (W0(11), boots), (W0(12), nothing), (W0(13), no_wolf), (W0(14), no_bear), (W0(15), topdown), (W0(16), laugh_wide), (S_(16) + 1.32, dax_empty), (W0(17), laugh_two), (S_(17) + .62, milo_sad), (W0(18), wick_face), (W0(19), wick_full), (W0(20), ots_ground), (W0(21), lantern_drop),
      (W0(22) - .1, street_two), (S_(22) + 1.15, wick_cu), (W0(23), milo_why), (W0(24), wick_cu2), (S_(24) + 1.7, city_crane), (W0(25), games), (W0(26), grab), (W0(27), frozen), (W0(28), milo_smile), (W0(29), wolf_jump), (W0(30), wolf_nothing), (W0(31), wolf_out), (W0(32), bear_slam), (W0(33), bear_nothing), (W0(34), bear_out),
      (W0(35), final_wide), (W0(36), dax_nograb), (W0(37), dax_lights), (S_(37) + 1.45, dragon_wings), (W0(38), smash1), (W0(39), smash2), (W0(40), wick_no), (S_(40) + .95, wick_run), (W0(41), last_light), (W0(42) - .1, dragon_hide), (S_(42) + 1.75, dragon_peek), (W0(43), dax_up), (W0(44), dax_back), (S_(45) - .1, cold_a), (W0(46) - .15, milo_calm), (W0(47) - .1, eyes_open), (E_(47) + .15, eyes_wide)]
SH = [(round(s * FPS) / FPS, f) for s, f in SH]
def shot_at(t):
    k = max(i for i in range(len(SH)) if SH[i][0] <= t + 1e-6); return k, SH[k][0], SH[k + 1][0] if k + 1 < len(SH) else DUR
def clear():
    for r, c in REG.values(): c.hide_render = True
    for o in AR: o.hide_render = True
    for q in ('milo', 'nora', 'otto', 'dax', 'wick'):
        if q in REG and not getattr(REG[q][0], '_sh', True): [setattr(o, 'visible_shadow', True) for o in REG[q][0].root.children_recursive]; REG[q][0]._sh = True
    if 'lant' in REG: bpy.data.materials['ln_glass'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 7.
def frame(f):
    t = f / FPS; k, t0, t1 = shot_at(t); clear(); SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k
_ns = Kid.no_shadow
def _no_shadow(self): _ns(self) if getattr(self, '_sh', True) else None; self._sh = False
Kid.no_shadow = _no_shadow
def parse(a):
    out = []
    for p in a.split(','): x = p.split('-'); out += range(int(x[0]), int(x[-1]) + 1)
    return out
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'shots':
        for i, (s, f) in enumerate(SH): print(i, round(s, 2), round((SH[i + 1][0] if i + 1 < len(SH) else DUR) - s, 2), f.__name__)
        d = sorted((SH[i + 1][0] if i + 1 < len(SH) else DUR) - s for i, (s, f) in enumerate(SH)); print('shots', len(SH), 'median', round(d[len(d) // 2], 2), 'longest', round(d[-1], 2), 'frames', FR, 'dur', DUR)
    if c == 'cover': clear(); cover_shot(); sc.render.filepath = os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True)
    if c == 'still': frame(round(float(sys.argv[2]) * FPS)); sc.render.filepath = os.path.abspath(sys.argv[3]); bpy.ops.render.render(write_still=True)
    if c == 'sheet':   # sheet <shots> <dir> <u,u,..>: stills of each shot at the given fractions
        for i in parse(sys.argv[2]):
            t0 = SH[i][0]; t1 = SH[i + 1][0] if i + 1 < len(SH) else DUR
            for u in [float(x) for x in sys.argv[4].split(',')]:
                a = time.time()
                try: frame(min(FR - 1, round((t0 + (t1 - t0 - .05) * u) * FPS)))
                except Exception as e: import traceback; print('ERR', i, SH[i][1].__name__, traceback.format_exc()[-500:], flush=True); break
                b = time.time(); sc.render.filepath = os.path.join(os.path.abspath(sys.argv[3]), 's%02d_%02d.jpg' % (i, u * 100)); bpy.ops.render.render(write_still=True); print('SHEET', i, SH[i][1].__name__, u, 'set', round(b - a, 1), 'render', round(time.time() - b, 1), flush=True)
    if c == 'render':
        st = int(sys.argv[3]) if len(sys.argv) > 3 else 1; fd = os.environ.get('FDIR', os.path.join(OUT, 'frames')); os.makedirs(fd, exist_ok=True)
        for i in parse(sys.argv[2]):
            a0 = round(SH[i][0] * FPS); a1 = round((SH[i + 1][0] if i + 1 < len(SH) else FR / FPS) * FPS)
            for f in range(a0, min(a1, FR), st):
                fn = os.path.join(fd, 'f%05d.jpg' % f)
                if os.path.exists(fn): continue
                try: os.close(os.open(fn + '.lock', os.O_CREAT | os.O_EXCL))   # several processes can share one frame folder
                except FileExistsError: continue
                b = time.time(); frame(f); sc.render.filepath = fn + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fn + '.tmp.jpg', fn); os.remove(fn + '.lock'); print('FRAME', f, 'shot', i, round(time.time() - b, 1), 's', flush=True)
