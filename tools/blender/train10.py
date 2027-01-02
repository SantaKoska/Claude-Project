# Inside EP10 (a train has no steering): path-traced Cycles film. Reuses the kit of meter05.py and the plants of auto31.py; new: a railway curve, a white and blue trainset, a wheelset with (exaggerated) cones, a small curve to show it on, two paper cups on two sticks.
# python3 tools/blender/train10.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 23 spoken cues of build/inside10/ev.json ("c").
import os, sys; import numpy as np
__file__ = os.path.abspath(__file__); _m5 = open(os.path.join(os.path.dirname(__file__), 'meter05.py')).read().replace("'inside05'", "'inside10'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0])
def mesh(V, F_, m, par, name='m', smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(float(c) for c in v) for v in V], [], [tuple(int(k) for k in f) for f in F_]); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(M[m]); o.parent = par; return o
def lathe(prof, m, par, n=96, sharp=.6):   # profile of (y, r) turned round the y axis
    k = len(prof); V = [(r * math.cos(a), y, r * math.sin(a)) for a in [i * 2 * math.pi / n for i in range(n)] for y, r in prof]; o = mesh(V, [(i * k + j, i * k + j + 1, ((i + 1) % n) * k + j + 1, ((i + 1) % n) * k + j) for i in range(n) for j in range(k - 1)], m, par, 'lathe'); o.data.set_sharp_from_angle(angle=sharp); return o
def sweep(prof, pts, m, par, closed=True, smooth=True):   # profile of (n, z) carried along pts [(x, y, heading)]
    k = len(prof); V = [(x - math.sin(h) * n_, y + math.cos(h) * n_, z) for x, y, h in pts for n_, z in prof]; L = k if closed else k - 1; o = mesh(V, [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(len(pts) - 1) for j in range(L)] + ([tuple(range(k))[::-1], tuple((len(pts) - 1) * k + j for j in range(k))] if closed else []), m, par, 'sweep', smooth); o.data.set_sharp_from_angle(angle=.5); return o
M.update(rail=mat('rail', (.34, .30, .27), .8, .38, 0, .15, 40), railt=mat('railt', (.78, .78, .80), 1, .16), conc=mat('conc', (.46, .44, .40), 0, .85, 0, .3, 18), stone=mat('stone', (.23, .20, .18), 0, .9, 0, .8, 9, (.34, .31, .28)), grass=mat('grassg', (.10, .17, .035), 0, .95, 0, .6, 3, (.16, .20, .05)), tw=mat('tw', (.82, .83, .84), 0, .20, 1, .01, 20), tb=mat('tb', (.015, .10, .40), 0, .22, 1), tgr=mat('tgr', (.05, .055, .065), 0, .5, .3, .1, 20), gls=mat('gls', (.008, .012, .018), 0, .05, 1), wst=mat('wst', (.42, .43, .46), 1, .30, 0, .05, 30), wax=mat('wax', (.10, .26, .46), .3, .35, .5), orc=mat('orc', (1, .36, .03), 0, .35, .5, emit=.35), redg=mat('redg', (1, .05, .02), 0, .4, emit=2.6), blug=mat('blug', (.05, .45, 1), 0, .4, emit=2.6), limg=mat('limg', (.35, 1, .10), 0, .4, emit=2.0), floorT=mat('floorT', (.10, .30, .32), 0, .5, .3, .05, 5), wallC=mat('wallC', (.55, .48, .36), 0, .8, 0, .1, 4), cupw=mat('cupw', (.84, .82, .76), 0, .6, .1, .06, 50), cupr=mat('cupr', (.70, .05, .03), 0, .5, .2), tape=mat('tape', (.62, .44, .16), 0, .3, .6), stick=mat('stick', (.55, .33, .14), 0, .5, .2, .2, 12), hl=mat('hlamp', (1, .97, .88), 0, .3, emit=9), mast=mat('mast', (.44, .46, .47), .6, .45))
xray('ghost', (1, .62, .25)); GZ = .8725   # half the distance between the rail heads' middles (broad gauge 1,676 mm)
RP_ = [(-.075, 0), (.075, 0), (.075, .012), (.010, .035), (.010, .120), (.036, .130), (.036, .165), (.030, .172), (-.030, .172), (-.036, .165), (-.036, .130), (-.010, .120), (-.010, .035), (-.075, .012)]
def track(par, R, a0, a1, zb, step, n):   # curve to the left, touching the x axis at the origin; the rail tops lie at zb + .172
    P_ = lambda r, a: (r * math.sin(a), R - r * math.cos(a), a); A_ = np.linspace(a0, a1, n)
    for s in (1, -1): r = R - s * GZ; sweep([(q, zb + z) for q, z in RP_], [P_(r, a) for a in A_], 'rail', par); sweep([(-.028, zb + .1725), (.028, zb + .1725)], [P_(r, a) for a in A_], 'railt', par, False)
    c0 = [box((.24, 2.65, .20), (0, 0, 0), 'conc', .02, par)] + [box((.15, .30, .035), (0, 0, 0), 'tgr', .008, par) for _ in (0, 1)]   # one sleeper and its two plates; the rest share their meshes
    for k in range(int((a1 - a0) * R / step)):
        x, y, h = P_(R, a0 + (k + .5) * step / R)
        for o0, n_, z in zip(c0, (0, GZ, -GZ), (-.10, .012, .012)): o = o0 if k == 0 else o0.copy(); (k and sc.collection.objects.link(o)); o.location = (x - math.sin(h) * n_, y + math.cos(h) * n_, zb + z); o.rotation_euler = (0, 0, h)
# ---------------------------------------------------------------- outdoors: a long curve, ballast, masts, green on both sides
OX = Vector((2000., 0, 0)); RLW = empty('out', OX); RO = 150.; TZ0 = .62; RT = TZ0 + .172
pO = lambda s, n_=0., z=0.: Vector(((RO - n_) * math.sin(s / RO), RO - (RO - n_) * math.cos(s / RO), z)); hO = lambda s: s / RO
sweep([(-3.4, -.05), (-1.75, TZ0 - .02), (1.75, TZ0 - .02), (3.4, -.05)], [(*pO(s)[:2], hO(s)) for s in np.linspace(-170, 130, 121)], 'stone', RLW, False, False); track(RLW, RO, -165 / RO, 125 / RO, TZ0, .62, 160)
gp = plane(260, 220, (OX.x, 0, -.06), 'grass'); gp.parent = None
_st = bpy.data.meshes.new('st'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=.045); [setattr(v, 'co', v.co * random.uniform(.7, 1.25)) for v in bm.verts]; bm.to_mesh(_st); bm.free(); _st.materials.append(M['stone'])
bm = bmesh.new(); _R = random.Random(3); _Mx = __import__('mathutils').Matrix; _E = __import__('mathutils').Euler
_bv = [v.co.copy() for v in _st.vertices]; _bf = [tuple(f.vertices) for f in _st.polygons]; V, F_ = [], []
for k in range(5200):
    s = _R.uniform(-26, 20); n_ = _R.uniform(-2.5, 2.5); c = pO(s, n_, (TZ0 - .005 if abs(n_) < 1.75 else TZ0 - .02 - (abs(n_) - 1.75) * .39) + _R.uniform(-.01, .03)); q = _E([_R.random() * 6 for _ in range(3)]).to_matrix() * _R.uniform(.6, 1.35); b0 = len(V); V += [c + q @ v for v in _bv]; F_ += [tuple(b0 + i for i in f) for f in _bf]
mesh(V, F_, 'stone', RLW, 'stones', False); bm.free()
for k in range(-4, 4): s = k * 38 + 14; q = pO(s, 3.3); cyl(.10, 7.4, (q.x, q.y, 3.6), 'mast', par=RLW, seg=16, w=0); w_ = pO(s, 0, 6.35); tube([(q.x, q.y, 6.9), tuple(pO(s, 1.6, 7.0)), tuple(pO(s, 0, 6.5))], .045, 'mast', RLW); tube([(q.x, q.y, 6.0), tuple(pO(s, 0, 6.42))], .035, 'mast', RLW)
tube([tuple(pO(s, 0, 6.38)) for s in np.linspace(-150, 120, 40)], .018, 'tgr', RLW); tube([tuple(pO(s, 0, 7.0)) for s in np.linspace(-150, 120, 40)], .018, 'tgr', RLW)
for k in range(420):
    s = random.uniform(-165, 120); n_ = random.choice((-1, 1)) * (random.uniform(6.5, 46) if random.random() < .8 else random.uniform(5.5, 9)); q = OX + pO(s, n_); z_ = random.uniform(.8, 1.7) if abs(n_) < 11 else random.uniform(1.6, 4.4); (abs(n_) > 11 or n_ > 0) and bush(q.x, q.y, z_); (k % 7 == 0 and abs(n_) > 9) and palm(q.x, q.y, random.uniform(6, 10))
for k in range(1500): q = OX + pO(random.uniform(-45, 35), random.choice((-1, 1)) * (3.5 + abs(random.gauss(0, 1.5)))); o = bpy.data.objects.new('g', gm); sc.collection.objects.link(o); o.location = (q.x, q.y, -.05); o.scale = [random.uniform(.7, 1.7)] * 3; o.rotation_euler.z = random.random() * 6.28
[ball((OX.x + x, y, -8), (rx, 60, h), 'ghat', None, 64) for x, y, rx, h in ((-190, 130, 130, 50), (-60, 200, 120, 42), (80, 210, 130, 58), (230, 90, 90, 44), (-250, -60, 90, 46), (20, -190, 150, 40))]
# ---------------------------------------------------------------- the train: a driving car and four coaches, each on two bogies
CL = 20.; TR = []
def carbody(k):
    e = empty('car%d' % k, (0, 0, 0), RLW); Z0, Z1 = RT + .95, RT + 3.75; P_ = .26
    if k == 0:
        loft([(-9.8, 1.60, Z0, Z1), (4.6, 1.60, Z0, Z1), (6.4, 1.58, Z0 - .05, Z1 - .06), (8.0, 1.48, Z0 - .15, Z1 - .55), (9.2, 1.24, Z0 - .22, Z1 - 1.25), (9.9, .90, Z0 - .22, Z1 - 1.80), (10.25, .45, Z0 - .10, Z1 - 2.15)], 'tw', e, n=72, p=.34, sub=1); loft([(5.9, 1.30, Z0 + 1.55, Z1 + .015), (6.9, 1.30, Z0 + 1.45, Z1 - .17), (8.0, 1.20, Z0 + 1.25, Z1 - .525), (8.9, 1.02, Z0 + 1.0, Z1 - 1.055)], 'gls', e, n=64, p=.34, sub=1)
        for s in (1, -1): ball((9.46, s * .86, Z0 + .60), (.20, .20, .085), 'gls', e, 32); ball((9.53, s * .84, Z0 + .60), (.17, .13, .055), 'hl', e, 32); box((9.0, .03, .42), (-4.6, s * 1.603, Z0 + .30), 'tb', .01, e)
        loft([(4.4, 1.612, Z0 + .10, Z0 + .52), (6.4, 1.595, Z0 + .07, Z0 + .52), (8.0, 1.50, Z0 - .02, Z0 + .46), (9.2, 1.262, Z0 - .08, Z0 + .36), (9.9, .925, Z0 - .06, Z0 + .26), (10.28, .48, Z0 + .0, Z0 + .18)], 'tb', e, n=64, p=.30, sub=1); ball((10.0, 0, Z0 + .22), (.30, .42, .24), 'tgr', e, 40); box((.5, 1.9, .30), (9.2, 0, Z0 - .28), 'tgr', .08, e); a_, b_ = -9.4, 4.2
    else: loft([(-9.8, 1.60, Z0, Z1), (9.8, 1.60, Z0, Z1)], 'tw', e, n=64, p=.26); [box((19.5, .03, .42), (0, s * 1.603, Z0 + .30), 'tb', .01, e) for s in (1, -1)]; a_, b_ = -9.2, 9.2
    for s in (1, -1): box((b_ - a_, .025, .95), ((a_ + b_) / 2, s * 1.603, Z0 + 1.55), 'gls', .01, e); box((b_ - a_, .03, .10), ((a_ + b_) / 2, s * 1.604, Z0 + 2.15), 'tb', .005, e); [box((.07, .03, .95), (a_ + j * (b_ - a_) / 9, s * 1.606, Z0 + 1.55), 'tw', .004, e) for j in range(1, 9)]; [box((.95, .034, 2.15), (x, s * 1.604, Z0 + 1.22), 'tw', .02, e) for x in ((-9.2,) if k == 0 else (-9.0, 9.0))]; [box((.40, .04, .8), (x, s * 1.607, Z0 + 1.62), 'gls', .02, e) for x in ((-9.2,) if k == 0 else (-9.0, 9.0))]
    box((18.6 if k else 15, 2.3, .34), (0 if k else -1.8, 0, Z1 + .05), 'tgr', .05, e); box((6.5, 2.7, .50), (0, 0, RT + .68), 'tgr', .04, e); box((.5, 2.5, 2.5), (-10.0, 0, Z0 + 1.35), 'tgr', .04, e)
    for x in (-6.9, 6.3 if k == 0 else 6.9):
        box((3.3, .16, .26), (x, 1.08, RT + .60), 'tgr', .03, e); box((3.3, .16, .26), (x, -1.08, RT + .60), 'tgr', .03, e); box((.4, 2.2, .3), (x, 0, RT + .62), 'tgr', .03, e)
        for d_ in (-1.28, 1.28): cyl(.075, 2.0, (x + d_, 0, RT + .457), 'wst', (P2, 0, 0), e, 20, 0); [(cyl(.457, .13, (x + d_, s * GZ, RT + .457), 'wst', (P2, 0, 0), e, 48, .012), cyl(.487, .028, (x + d_, s * (GZ - .080), RT + .457), 'wst', (P2, 0, 0), e, 48, .006), box((.34, .22, .28), (x + d_, s * 1.10, RT + .46), 'tgr', .05, e)) for s in (1, -1)]
    TR.append(e)
[carbody(k) for k in range(5)]
def train(s):   # s = the nose's place along the curve
    for k, e in enumerate(TR): m_ = s - 10.2 - k * (CL + .25); p, q = pO(m_ - 6.9), pO(m_ + 6.9); c = (p + q) / 2; e.location = (c.x, c.y, 0); e.rotation_euler = (0, 0, math.atan2(q.y - p.y, q.x - p.x))
# ---------------------------------------------------------------- the wheelset, cones much steeper than in life
KS, RM_ = .6667, .44   # slope and radius at the middle of the rail head
rad = lambda d: RM_ - KS * d   # d = outwards from the middle
def wheelset(par, name):
    e = empty(name, (0, 0, 0), par); sp = empty(name + 's', (0, 0, 0), e); cyl(.080, 2.34, (0, 0, 0), 'wax', (P2, 0, 0), sp, 48, .01); parts = dict(cone=[], flange=[], ghost=[], half={})
    for s in (1, -1):
        h = empty('half', (0, 0, 0), sp); parts['half'][s] = h; Y = lambda d: s * (GZ + d)
        pr = [(-.135, .10), (-.135, .40), (-.135, .548), (-.122, .562), (-.108, .548), (-.094, rad(-.09)), (.092, rad(.092)), (.092, .315), (.045, .295), (.025, .24), (.025, .17), (.085, .15), (.085, .10)]; o = lathe([(Y(d), r) for d, r in pr], 'wst', h, 112)
        parts['cone'].append(lathe([(Y(-.090), rad(-.090) + .003), (Y(.090), rad(.090) + .003)], 'orc', h, 112)); parts['flange'].append(lathe([(Y(d), r + .004) for d, r in pr[1:6]], 'redg', h, 112)); ap = (.090, RM_ / KS); parts['ghost'].append(lathe([(Y(-.090), rad(-.090) + .008), (Y(ap[1] - .002), .004)], 'ghost', h, 96)); [cyl(.032, .05, (.21 * math.cos(a), Y(.055), .21 * math.sin(a)), 'tgr', (P2, 0, 0), h, 20, 0) for a in [i * 1.2566 for i in range(5)]]; box((.05, .012, .26), (0, Y(.094), .22), 'limg', .004, h) if 0 else None
    return e, sp, parts
WO, WOS, WOP = wheelset(RLW, 'wo')
# ---------------------------------------------------------------- the small curve indoors (radius 8 m): the same wheelset really rolls round it
DX = Vector((2600., 0, 0)); DEM = empty('dem', DX); RD = 8.; box((60, 60, .1), (0, 0, -.25), 'floorT', 0, DEM); box((.2, 60, 30), (-14, 0, 12), 'wallC', 0, DEM); box((60, .2, 30), (0, 17, 12), 'wallC', 0, DEM); track(DEM, RD, -1.35, 1.35, 0., .60, 130); WD, WDS, WDP = wheelset(DEM, 'wd'); DTOP = .172
pD = lambda a, r=RD, z=0.: Vector((r * math.sin(a), RD - r * math.cos(a), z)); NSG = 90; SEGO, SEGI = [], []
for k in range(NSG): a0, a1 = -1.2 + 2.4 * k / NSG, -1.2 + 2.4 * (k + 1.02) / NSG; [L.append(sweep([(-.034, DTOP + .004), (.034, DTOP + .004), (.034, DTOP + .016), (-.034, DTOP + .016)], [(*pD(a, r)[:2], a) for a in (a0, a1)], m, DEM)) for L, r, m in ((SEGO, RD + GZ, 'redg'), (SEGI, RD - GZ, 'blug'))]
RNG = []
for m in ('redg', 'blug'): bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.018, major_segments=112, minor_segments=10, rotation=(P2, 0, 0)); q = bpy.context.object; bpy.ops.object.transform_apply(rotation=True); q.data.materials.append(M[m]); q.parent = WD; RNG.append(q)
def paint(f0, f1): [(setattr(a_, 'hide_render', not f0 <= k / NSG < f1), setattr(b_, 'hide_render', not f0 <= k / NSG < f1)) for k, (a_, b_) in enumerate(zip(SEGO, SEGI))]
def roll(E_, SP_, c, h, zt, sh, spin, rings=False):   # sh = how far the set has moved outwards (towards -n)
    ro, ri = rad(-sh), rad(sh); E_.location = c + Vector((math.sin(h) * sh, -math.cos(h) * sh, zt + (ro + ri) / 2)); E_.rotation_euler = (-(ro - ri) / (2 * GZ), 0, h); SP_.rotation_euler = (0, spin, 0)
    if rings: [(setattr(q, 'location', (0, y, 0)), setattr(q, 'scale', (r + .012, 1, r + .012)), setattr(q, 'hide_render', False)) for q, y, r in zip(RNG, (-GZ + sh, GZ + sh), (ro, ri))]
SHMAX = RM_ * (GZ / RD) / KS   # where the two rolling radii fit the curve exactly
# ---------------------------------------------------------------- two paper cups on two sticks (five times life size)
CX_ = Vector((2900., 0, 0)); DSK = empty('dsk', CX_); box((7, 5, .1), (0, 0, -.05), 'floorT', .01, DSK); box((.1, 14, 9), (-4.6, 0, 2), 'wallC', 0, DSK); box((14, 14, .1), (0, 0, -1.6), 'wallC', 0, DSK); SY, SR = .25, .032; ZS = .62
[cyl(SR, 4.6, (-.3, s * SY, ZS), 'stick', (0, P2, 0), DSK, 24, .004) for s in (1, -1)]; [box((.22, .95, ZS - SR), (x, 0, (ZS - SR) / 2), 'tb', .03, DSK) for x in (-2.35, 1.75)]
CUP = empty('cup', (0, 0, 0), DSK); CSP = empty('csp', (0, 0, 0), CUP); R1, R0_, HC = .245, .160, .50; crad = lambda y: R1 - (R1 - R0_) * abs(y) / HC; HCP = {}
for s in (1, -1): h = empty('hc', (0, 0, 0), CSP); HCP[s] = h; lathe([(s * .004, R1 - .008), (s * .0, R1), (s * .012, R1 + .010), (s * .024, R1), (s * HC, R0_), (s * HC, R0_ - .012), (s * (HC - .03), R0_ - .014), (s * (HC - .03), .001)], 'cupw', h, 80); lathe([(s * .13, crad(.13) + .0062), (s * .36, crad(.36) + .0042)], 'cupr', h, 80)
TAPE = lathe([(-.045, R1 - .004), (-.045, R1 + .013), (.045, R1 + .013), (.045, R1 - .004)], 'tape', CSP, 80)
DKEY = [(2.6, -3.0, 3.4)]
S = [0, T[3], T[6], T[7], T[9], T[13], T[16], T[18], T[21]]; ROOMS_ = [RLW, DEM, DSK]
_CH = {}; [_CH.setdefault(o.parent.name, []).append(o) for o in bpy.data.objects if o.parent]
def kids(e, _m={}):   # the family tree never changes after this point: read it once
    if e.name not in _m: L = []; [L.extend([c] + kids(c)) for c in _CH.get(e.name, [])]; _m[e.name] = L
    return _m[e.name]
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n)
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    pl = RLW if n in (1, 2, 9) else DSK if n == 8 else DEM; [vis(q, q is pl) for q in ROOMS_]; [vis(q, False) for q in (AUTO, STK, WIRE)]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False)
    O = lambda x, y, z: OX + Vector((x, y, z)); D_ = lambda x, y, z: DX + Vector((x, y, z)); K_ = lambda x, y, z: CX_ + Vector((x, y, z))
    if pl is RLW: vis(WO, n == 2); [vis(q, n != 2) for q in TR]
    if n == 2: [setattr(o, 'hide_render', True) for k_ in ('cone', 'ghost', 'flange') for o in WOP[k_]]
    if pl is DEM: paint(0, 0); [setattr(o, 'hide_render', True) for k_ in ('cone', 'ghost', 'flange') for o in WDP[k_]]; [setattr(q, 'hide_render', True) for q in RNG]; [setattr(h, 'location', (0, 0, 0)) for h in WDP['half'].values()]
    if n == 1:      # it comes round the bend, straight at us
        s = 3 + 5.6 * t; train(s); w_ = ramp(t, T[1] - .2, 2.2); c = pO(lerp(21, 46, w_), lerp(-3.6, -6.8, w_), lerp(1.5, 4.6, w_)); q = pO(s - lerp(1.5, 9, w_), 0, lerp(2.65, 2.3, w_)); look(O(*c), O(*q), lerp(36, 33, w_), 9, O(*pO(s, 0, 2.3))); p = pO(s + 16, -9, 5); fill(O(*p), O(*pO(s, 0, 2)), 420, 6)
    elif n == 2:    # the rim: not what steers, only the last guard
        s = -3.2 + 1.5 * v; fl = ramp(t, a + .3, .3); roll(WO, WOS, pO(s), hO(s), RT, 0, s / RM_); gr = t > T[5] - .05; [setattr(o, 'hide_render', fl < .5 or (t > T[4] + .0 and not gr and int((t - T[4]) * 8) % 2 == 1)) for o in WOP['flange']]; [o.data.materials.__setitem__(0, M['limg'] if gr else M['redg']) for o in WOP['flange']]
        c = pO(s + lerp(2.3, 2.0, e), lerp(-2.9, -2.1, e), RT + lerp(.62, .40, e)); g = pO(s + .05, lerp(-.55, -.62, e), RT + lerp(.50, .40, e)); look(O(*c), O(*g), lerp(33, 36, e), 4, O(*pO(s + .2, -GZ, RT + .35))); fill(O(*pO(s + 2.5, -4.0, RT + 2.2)), O(*pO(s, -.6, RT + .4)), 95, 2)
    elif n == 3:    # the outer rail is longer
        f = ramp(t, a + .9, max(1., b - a - 1.6)); paint(0, f); vis(WD, True); [setattr(o, 'hide_render', True) for k_ in ('cone', 'ghost', 'flange') for o in WDP[k_]]; [setattr(q, 'hide_render', True) for q in RNG]; an = -1.24; roll(WD, WDS, pD(an), an, DTOP, 0, 0); look(D_(lerp(1.4, .0, e), lerp(-8.5, -7.2, e), lerp(9.0, 9.6, e)), D_(lerp(-.1, 0, e), lerp(2.3, 2.5, e), 0), lerp(25, 26, e), 12, D_(0, 1, 0)); fill(D_(5, -7, 9), D_(0, 2, 0), 700, 5)
    elif n == 4:    # one axle: both wheels can only turn together
        sp_ = 3.2 * v; roll(WD, WDS, pD(0), 0, DTOP + .55, 0, sp_); look(D_(lerp(3.9, 3.3, e), lerp(-2.3, -1.3, e), lerp(1.75, 1.5, e)), D_(0, lerp(-.06, 0, e), lerp(.98, .95, e)), 27, 6, D_(.3, -.3, 1)); fill(D_(4, -3.5, 4), D_(0, 0, .9), 260, 2.5)
    elif n == 5:    # not flat: a cone, thick inside, thin outside
        roll(WD, WDS, pD(0), 0, DTOP, 0, .6 * v); cn = ramp(t, T[10] - .1, .3); [setattr(o, 'hide_render', cn < .5) for o in WDP['cone']]; gh = ramp(t, T[12] - .15, .6); [(setattr(o, 'hide_render', gh < .02), setattr(o, 'scale', (1, 1, 1))) for o in WDP['ghost']]
        for s in (1, -1): WDP['half'][s].location = (0, 0, 0)
        w_ = ramp(t, a + .1, 1.3); w2 = ramp(t, T[12] - .4, 1.0); look(D_(lerp(3.4, lerp(2.5, 4.3, w2), w_), lerp(-2.2, lerp(-1.15, -.5, w2), w_), lerp(1.3, lerp(.60, .95, w2), w_)), D_(0, lerp(-.2, lerp(-.80, 0, w2), w_), lerp(.60, lerp(.78, .62, w2), w_)), lerp(28, lerp(38, 27, w2), w_), 6, D_(.3, -.7, .6)); fill(D_(3.6, -3.2, 2.8), D_(0, -.4, .5), 190, 2)
    elif n == 6:    # it moves outwards: a big circle outside, a small one inside
        sh = SHMAX * ramp(t, a + .7, max(.7, T[14] - a - .8)); an = -.10 + .05 * v; roll(WD, WDS, pD(an), an, DTOP, sh, 1.2 * v, True); RNG[0].hide_render = t < T[14] - .1; RNG[1].hide_render = t < T[15] - .1; [setattr(o, 'hide_render', False) for o in WDP['cone']]; c = pD(an); look(D_(c.x + lerp(3.9, 3.5, e), c.y + lerp(-1.0, .15, e), lerp(1.15, .95, e)), D_(c.x, c.y - .02, lerp(.62, .56, e)), lerp(28, 27, e), 7, D_(c.x + .3, c.y, .6)); fill(D_(c.x + 3.6, c.y - 3.2, 3), D_(c.x, c.y, .5), 210, 2.2)
    elif n == 7:    # same turns, more road outside: it steers itself
        f = min(1, v / max(1., b - a)); an = lerp(-.98, .82, .15 * sm(f) + .85 * f); roll(WD, WDS, pD(an), an, DTOP, SHMAX, (an + .98) * RD / RM_, True); paint((-.98 + 1.2) / 2.4, (an + 1.2) / 2.4); [setattr(o, 'hide_render', False) for o in WDP['cone']]; c = pD(an); look(D_(lerp(3.6, 7.8, e), lerp(-5.6, -3.2, e), lerp(3.4, 3.9, e)), D_(lerp(c.x, c.x * .8, .5), lerp(c.y, 2.0, .35), .4), 28, 9, D_(c.x, c.y, .5)); fill(D_(6, -7, 7), D_(c.x, c.y, 0), 620, 4)
    elif n == 8:    # the cups
        j = ramp(t, a + .7, .7); tp = ramp(t, a + 1.5, .5); go = max(0, t - T[19] + .1); dur = max(2.2, b - T[19]); x = -1.75 + 3.0 * (1 - (1 - min(1, go / dur)) ** 1.35); dx = x + 1.75; y = .135 * math.exp(-1.15 * dx) * math.cos(4.6 * dx); yaw = math.atan2(.135 * math.exp(-1.15 * dx) * (-1.15 * math.cos(4.6 * dx) - 4.6 * math.sin(4.6 * dx)), 1) * (go > 0)
        rl, rr_ = crad(-SY - y), crad(SY - y); z = ZS + SR * .9 + (rl + rr_) / 2; CUP.location = (x, y, z); CUP.rotation_euler = ((rr_ - rl) / (2 * SY) * 1., 0, yaw); CSP.rotation_euler = (0, dx / (R1 * .86), 0); [setattr(HCP[s], 'location', (0, s * .55 * (1 - j), 0)) for s in (1, -1)]; TAPE.hide_render = tp < .05; TAPE.scale = (lerp(1.25, 1, tp),) * 1 + (1, lerp(1.25, 1, tp))
        w_ = ramp(t, T[19] - .4, 1.1); look(K_(lerp(.9, lerp(2.9, 3.1, e), w_), lerp(-2.1, lerp(-1.5, -.9, e), w_), lerp(1.75, lerp(1.9, 1.75, e), w_)), K_(lerp(-1.7, lerp(-.5, .35, ramp(t, T[19], dur)), w_), 0, lerp(.86, .76, w_)), lerp(34, 33, w_), 6, K_(x + .2, 0, .85)); fill(K_(2.6, -2.8, 3.2), K_(-.4, 0, .6), 130, 1.8)
    else:           # the question, from the inside of the bend
        s = 22 + 4.2 * v; train(s); c = pO(lerp(58, 63, e), -9.0, lerp(7.5, 5.2, e)); q = pO(s - lerp(16, 12, e), .5, 2.0); look(O(*c), O(*q), lerp(33, 36, e), 9, O(*pO(s, 0, 2))); fill(O(*pO(s + 18, -12, 7)), O(*pO(s, 0, 2)), 620, 6)
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); W_ = WO if info['n'] == 2 else WD; P = dict(fl=W_.matrix_world @ Vector((.1, -GZ + .12, .50)), ax=W_.matrix_world @ Vector((.08, 0, 0)), big=WD.matrix_world @ Vector((.30, -GZ + .085, .30)), small=WD.matrix_world @ Vector((.24, -GZ - .09, .22)), ro=WD.matrix_world @ Vector((0, -GZ, .44)), ri=WD.matrix_world @ Vector((0, GZ, .40)), lo=DX + pD(.1, RD + GZ, .2), li=DX + pD(.1, RD - GZ, .2))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
