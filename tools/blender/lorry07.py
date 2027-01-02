# Inside EP7 (why some lorry wheels hang in the air): path-traced Cycles film. Reuses the road, lot and auto of auto31.py and the kit of meter05.py; new: a 14-wheel lorry with a working lift axle.
# python3 tools/blender/lorry07.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 25 spoken cues of build/inside07/ev.json ("c").
import os, sys
__file__ = os.path.abspath(__file__); _m5 = open(os.path.join(os.path.dirname(__file__), 'meter05.py')).read().replace("'inside05'", "'inside07'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0])
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
def key(x, y, e): fill((x + 13, y, 6.5), (x, 0, 1.1), e, 5)
M.update(redarr=mat('redarr', (.90, .03, .01), 0, .35, .5, emit=.35), lred=mat('lred', (.55, .035, .02), 0, .34, .7, .04, 30), lblue=mat('lblue', (.02, .10, .42), 0, .32, .8, .03, 30), lyel=mat('lyel', (.90, .48, .02), 0, .38, .5, .04, 40), wood=mat('wood', (.30, .15, .06), 0, .7, .1, .35, 12, (.20, .09, .035)), frame=mat('frame', (.035, .037, .042), .3, .5, .1, .12, 60), bagr=mat('bagr', (.02, .02, .022), 0, .55, .25, .1, 50), cem=mat('cem', (.52, .47, .38), 0, .75, .05, .3, 40), glassd=mat('glassd', (.012, .018, .024), 0, .06, 1), hose=mat('hose', (.02, .30, .85), 0, .35, .5), air=mat('air', (.25, .75, 1), 0, .3, emit=7), hot=mat('hot', (1, .07, .02), 0, .4, emit=1.6), iron=mat('iron', (.10, .105, .115), .6, .42, 0, .2, 50), crack=mat('crack', (.006, .006, .006), 0, .95), tail=mat('tail', (.8, .02, .01), 0, .25, .6, emit=.5), orange=mat('orange', (1, .30, .02), 0, .35, .4, emit=.25))
# ---------------------------------------------------------------- one wheel, as a collection: tread blocks, rim, hub, ten nuts. Axis = y, outer side -y
WC = bpy.data.collections.new('wheel'); sc.collection.children.link(WC); _n0 = len(sc.collection.objects); RW = .52
_w = empty('w0'); loft([(-.145, .36, -.36, .36), (-.14, .455, -.455, .455), (-.105, .505, -.505, .505), (.105, .505, -.505, .505), (.14, .455, -.455, .455), (.145, .36, -.36, .36)], 'rubber', _w, n=72, p=1, cap=False, sub=1).rotation_euler = (0, 0, P2)
_b = bpy.data.meshes.new('blk'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(.052, .060, .022), verts=bm.verts); bm.to_mesh(_b); bm.free(); _b.materials.append(M['rubber'])
for k in range(44):
    for q in range(4): a = (k + (q % 2) * .5) * 6.2832 / 44; o = bpy.data.objects.new('blk', _b); sc.collection.objects.link(o); o.parent = _w; o.location = ((RW - .012) * math.cos(a), (q - 1.5) * .072, (RW - .012) * math.sin(a)); o.rotation_euler = (0, P2 - a, 0)
cyl(.37, .22, (0, .03, 0), 'frame', (P2, 0, 0), _w, 56, .01); bpy.ops.mesh.primitive_torus_add(major_radius=.355, minor_radius=.020, major_segments=64, minor_segments=10, rotation=(P2, 0, 0)); _q = bpy.context.object; _q.data.materials.append(M['steel']); _q.parent = _w; _q.location = (0, -.125, 0)
cyl(.325, .03, (0, -.075, 0), 'steel', (P2, 0, 0), _w, 56, .008); cyl(.16, .14, (0, -.13, 0), 'lred', (P2, 0, 0), _w, 40, .015); cyl(.085, .06, (0, -.215, 0), 'steel', (P2, 0, 0), _w, 32, .01)
for k in range(10): a = k * .62832; cyl(.019, .05, (.215 * math.cos(a), -.105, .215 * math.sin(a)), 'chrome', (P2, 0, 0), _w, 8, 0)
for k in range(8): a = k * .7854; cyl(.034, .034, (.275 * math.cos(a), -.088, .275 * math.sin(a)), 'black', (P2, 0, 0), _w, 20, 0)
for o in list(sc.collection.objects)[_n0:]: sc.collection.objects.unlink(o); WC.objects.link(o)
for o in WC.objects: o.hide_render = False
def wheel(loc, par, flip): e = empty('wh', loc, par); e.instance_type = 'COLLECTION'; e.instance_collection = WC; e.rotation_euler = (0, 0, math.pi if flip else 0); e['flip'] = flip; return e
WC_OFF = empty('wcoff')   # the original collection itself stays out of the picture: park it far below
_w.location = (0, 0, 0); _lc = bpy.context.view_layer.layer_collection.children['wheel']; _lc.exclude = True
# ---------------------------------------------------------------- the lorry. Nose to +x, standing on z = 0
LOR = empty('lor'); CH = empty('ch', (0, 0, 0), LOR); CAB = empty('cab', (0, 0, 0), LOR); BED = empty('bed', (0, 0, 0), LOR); LOAD = empty('load', (0, 0, 0), BED)
for s in (1, -1): box((10.4, .09, .27), (-.25, s * .42, .98), 'frame', .012, CH); [cyl(.014, .02, (x * .4 - 5, s * .47, .98 + (.07 if x % 2 else -.07)), 'steel', (P2, 0, 0), CH, 10, 0) for x in range(25)]
for x in (4.6, 2.2, .6, -.35, -1.8, -3.2, -5.2): box((.12, .84, .20), (x, 0, .98), 'frame', .01, CH)
TNK = empty('tnk', (0, 0, 0), LOR); cyl(.27, 1.15, (1.35, -.80, .80), 'steel', (0, P2, 0), TNK, 48, .02); [box((.05, .58, .58), (x, -.80, .80), 'frame', .02, TNK) for x in (1.05, 1.65)]   # diesel tank
cyl(.14, .85, (.10, .80, .84), 'hose', (0, P2, 0), CH, 32, .02); cyl(.14, .85, (1.35, .78, .84), 'frame', (0, P2, 0), CH, 32, .02)   # air tank
def axle(x, par, dual, w0): A_ = empty('ax', (x, 0, RW), par); cyl(.075, 1.9, (0, 0, 0), 'frame', (P2, 0, 0), A_, 24, 0); W_ = [wheel((0, s * y, 0), A_, s > 0) for s in (-1, 1) for y in ((1.07, .745) if dual else (1.13,))]; return A_, W_
def leaf(x, L): [tube([(x - L * (1 - k * .11), s * .56, .80 - 0 * k), (x, s * .56, .66 - k * .022), (x + L * (1 - k * .11), s * .56, .80)], .016, 'frame', CH) for k in range(5) for s in (1, -1)]
AX1, W1 = axle(3.85, CH, False, 0); AXL, WL = axle(-.95, CH, True, 0); AX2, W2 = axle(-2.35, CH, True, 0); AX3, W3 = axle(-3.72, CH, True, 0); leaf(3.85, .75); leaf(-2.35, .62); leaf(-3.72, .62)
[ball((0, 0, 0), (.24, .24, .24), 'frame', a_, 28) for a_ in (AX2, AX3)]; cyl(.05, 5.6, (.6, 0, .78), 'steel', (0, P2 + .04, 0), CH, 20, 0)
# the lift axle: an arm on each side reaches forward over an air bag that stands on a bracket of the frame
BAGS = []
for s in (1, -1):
    box((.95, .09, .07), (.42, s * .30, .07), 'lyel', .012, AXL); cyl(.10, .03, (.62, s * .30, .025), 'steel', par=AXL, seg=32, w=.004)
    box((.34, .26, .035), (-.33, s * .30, .345), 'lyel', .008, CH); [cyl(.017, .52, (-.17, s * .30 + q * .165, .61), 'lyel', par=CH, seg=16, w=0) for q in (1, -1)]; [cyl(.017, .52, (-.49, s * .30 + q * .165, .61), 'lyel', par=CH, seg=16, w=0) for q in (1, -1)]; box((.36, .36, .03), (-.33, s * .30, .345), 'lyel', .008, CH)
    g = empty('bag', (-.33, s * .30, .365), CH); [ball((0, 0, .125 + k * .25), (1, 1, .165), 'bagr', g, 40) for k in range(4)]; [cyl(.80, .03, (0, 0, .25 + k * .25), 'steel', par=g, seg=40, w=0) for k in range(3)]; BAGS.append(g)
HP = [Vector(p) for p in ((.10, .66, .84), (.02, .60, .72), (-.10, .48, .50), (-.20, .38, .40), (-.30, .30, .38))]; tube(HP, .014, 'hose', CH); tube([Vector((p.x, -p.y if k > 2 else p.y * (1 - k) if k < 2 else -.2, p.z + (.02 if k < 3 else 0))) for k, p in enumerate(HP)], .014, 'hose', CH); PUF = [ball((0, 0, 0), (.032,) * 3, 'air', CH, 16) for _ in range(5)]
def along(u): u = min(.999, max(0, u)) * (len(HP) - 1); i = int(u); return HP[i].lerp(HP[i + 1], u - i)
def lift(h, g=0.):   # h 0 down, 1 up
    AXL.location.z = RW + .24 * h; r = .15 + .045 * h + .015 * g
    for b in BAGS: b.scale = (r, r, (.075 + .24 * h + .17))
# cab
loft([(3.02, 1.20, .74, 2.86), (3.10, 1.235, .70, 2.96), (4.55, 1.235, .66, 2.96), (4.95, 1.225, .64, 2.72), (5.18, 1.20, .62, 1.62), (5.22, 1.17, .66, 1.05)], 'lblue', CAB, n=64, p=.16, sub=1)
ws = sheet(2.12, .98, 'glassd', CAB); ws.location = (5.215, 0, 1.66); ws.rotation_euler = (0, -.235, 0); [box((.03, 2.2, .035), (x_, 0, z_), 'black', .01, CAB, (0, -.235, 0)) for x_, z_ in ((5.225, 1.65), (4.985, 2.65))]
for s in (1, -1):
    box((1.0, .02, .78), (4.05, s * 1.236, 2.12), 'glassd', .01, CAB); box((1.32, .012, 1.96), (4.02, s * 1.238, 1.62), 'black', 0, CAB) if 0 else None; box((.16, .03, .03), (3.62, s * 1.255, 1.55), 'chrome', .008, CAB)
    tube([(5.0, s * 1.2, 2.35), (5.25, s * 1.42, 2.35), (5.25, s * 1.45, 2.1)], .016, 'black', CAB); box((.07, .22, .46), (5.24, s * 1.46, 2.02), 'black', .03, CAB); cyl(.64, .03, (3.85, s * 1.226, .55), 'black', (P2, 0, 0), CAB, 64, 0); [box((.014, .012, 1.72), (x_, s * 1.240, 1.95), 'black', 0, CAB) for x_ in (3.34, 4.74)]; box((1.41, .012, .014), (4.04, s * 1.240, 2.80), 'black', 0, CAB); box((1.98, .014, .15), (4.06, s * 1.240, 1.36), 'lyel', .004, CAB); box((1.98, .014, .035), (4.06, s * 1.240, 1.22), 'lred', .003, CAB)
    cyl(.115, .05, (5.27, s * .86, .93), 'lamp', (0, P2, 0), CAB); cyl(.135, .04, (5.255, s * .86, .93), 'chrome', (0, P2, 0), CAB); box((.03, .2, .07), (5.26, s * 1.02, 1.13), 'orange', .012, CAB); box((.55, .28, .05), (4.15, s * 1.12, .50), 'frame', .015, CAB) if 0 else None
box((.16, 2.42, .30), (5.22, 0, .68), 'lyel', .04, CAB); box((.03, 1.25, .30), (5.235, 0, 1.28), 'black', .02, CAB); [box((.02, 1.2, .018), (5.255, 0, 1.18 + k * .05), 'chrome', .004, CAB) for k in range(5)]; box((.45, 2.3, .09), (4.62, 0, 3.00), 'lyel', .03, CAB, (0, .1, 0)); box((.02, .62, .13), (5.31, 0, .68), 'lyel', .006, CAB); label('KL 00 L 0014', .085, (5.322, 0, .68), (P2, 0, P2), 'black', CAB, .001)
# bed: plank floor, painted high sides with posts
BL, BX = 8.10, -1.35; box((BL, 2.44, .09), (BX, 0, 1.24), 'wood', .01, BED); [box((.10, 2.40, .11), (BX - BL / 2 + .35 + k * .93, 0, 1.15), 'frame', .01, BED) for k in range(9)]
SIDE = {}
for s in (1, -1):
    e = SIDE[s] = empty('side', (0, 0, 0), BED); [box((BL, .05, .175), (BX, s * 1.22, 1.38 + k * .19), ('lred', 'lyel', 'lred')[k], .012, e) for k in range(3)]; [box((.09, .09, .62), (BX - BL / 2 + .05 + k * 1.143, s * 1.265, 1.57), 'lblue', .015, e) for k in range(8)]; box((BL + .1, .11, .06), (BX, s * 1.235, 1.89), 'lyel', .015, e)
    [box((.05, .02, .05), (BX - 3.6 + k * 1.2, s * 1.30, 1.20), 'orange', .01, BED) for k in range(7)]
[box((.05, 2.44, .235), (BX + BL / 2, 0, 1.41 + k * .25), 'lred', .012, BED) for k in range(6)]; TG = empty('tg', (0, 0, 0), BED); [box((.05, 2.44, .175), (BX - BL / 2, 0, 1.38 + k * .19), ('lred', 'lyel', 'lred')[k], .012, TG) for k in range(3)]
box((.10, 2.3, .14), (-5.42, 0, .72), 'frame', .02, CH); [box((.03, .30, .13), (-5.49, s * .85, .86), 'tail', .02, CH) for s in (1, -1)]; box((.02, .62, .14), (-5.48, 0, .72), 'lyel', .004, CH); label('KL 00 L 0014', .085, (-5.492, 0, .72), (P2, 0, -P2), 'black', CH, .001); [box((.02, .60, .40), (-4.45, s * .92, .42), 'black', .005, CH) for s in (1, -1)]
# 250 bags of cement: 10 x 5 x 5
_bg = loft([(-.37, .04, -.015, .015), (-.33, .19, -.055, .055), (-.15, .225, -.078, .078), (.15, .225, -.078, .078), (.33, .19, -.055, .055), (.37, .04, -.015, .015)], 'cem', None, n=28, p=.55); BGM = _bg.data; bpy.data.objects.remove(_bg); BAGL = []; _r = random.Random(7)
for L in range(5):
    for i in range(10):
        for j in range(5): o = bpy.data.objects.new('cb', BGM); sc.collection.objects.link(o); o.parent = LOAD; o.location = (BX - 3.6 + i * .80, (j - 2) * .462, 1.36 + L * .148); o.rotation_euler = (_r.gauss(0, .02), _r.gauss(0, .02), _r.gauss(0, .05)); m_ = o.modifiers.new('s', 'SUBSURF'); m_.levels = m_.render_levels = 1; o['z'] = o.location.z; o['d'] = (L + .75 * _r.random()) / 5.4; BAGL.append(o)
def bags(n, t0=None, t=0, d=1.):   # first n bags lie still; with t0 they fall in over d seconds
    for k, o in enumerate(BAGL):
        if t0 is None: o.hide_render = k >= n; o.location.z = o['z']
        else: w = (t - t0 - d * o['d']) / .30; o.hide_render = w <= 0; o.location.z = o['z'] + 1.9 * (1 - min(1, max(0, w)) ** 2)
def roll(x, up=True):
    for W_, r in ((W1, 1), (W2, 1), (W3, 1), (WL, 0 if up else 1)):
        for e in W_: e.rotation_euler = (0, (-1 if e['flip'] else 1) * r * x / RW, math.pi if e['flip'] else 0)
def put(x, y, z=0.): LOR.location = (x, y, .006 * math.sin(x * 4) + z); LOR.rotation_euler = (.0025 * math.sin(x * 3), .002 * math.sin(x * 4.4), 0)
# ---------------------------------------------------------------- blocks, weights, sixteen cubes
def block(name, w, h, d_, s1, s2, bg_, fg, side, z1=None, par=None, emit=.14, mal=False):
    k = 420; im, d = im_(int(w * k), int(h * k), bg_); W_, H_ = im.size; d.rounded_rectangle([10, 10, W_ - 10, H_ - 10], 22, outline=tuple(int(q * .78) for q in bg_), width=7)
    if s2: fit(d, (W_ / 2, H_ * .36), s1, int(z1 or H_ * .5), W_ * .88, fg, FB if mal else FI); fit(d, (W_ / 2, H_ * .76), s2, int(H_ * .28), W_ * .88, fg, FB)
    else: fit(d, (W_ / 2, H_ * .51), s1, int(z1 or H_ * .62), W_ * .88, fg, FB if mal else FI)
    pic(name, im, .4, .3, emit); return panel(w, h, d_, name, side, par, .02)
TY = empty('ty'); TYW = [wheel((0, 0, .145 + k * .292), TY, False) for k in range(4)]; [setattr(e, 'rotation_euler', (-P2, 0, k * .7)) for k, e in enumerate(TYW)]; PR = block('prc', 1.55, .62, .22, '₹1,00,000', 'ഏകദേശം · 4 ടയർ', YELc, INKc, 'lyel')
DMG = []; 
for q, n_ in ((0, 1), (1, 16)):
    e = empty('d%d' % q); wheel((0, 0, RW + .02), e, False); wheel((0, .34, RW + .02), e, False); [box((.62, .62, .34), (0, .17, 1.28 + k * .36), 'iron', .03, e) for k in range(1 + q)]; box((.12, .5, .12), (0, .17, 1.06), 'frame', .01, e); DMG.append(e)
def wt(name, s): im, d = im_(300, 160, (240, 240, 236)); fit(d, (150, 82), s, 110, 270, INKc, FI); pic(name, im, .45, .2, .1); return name
wt('wt', '10 t')
for q, e in enumerate(DMG): [setattr(sheet(.46, .245, 'wt', e), 'location', (0, -.155, 1.28 - .122 + k * .36)) for k in range(1 + q)]; [setattr(o, 'rotation_euler', (0, 0, -P2)) for o in e.children if o.name.startswith('sheet')]; box((1.05, 1.0, 1.25), (0, .12, -.625), 'asphalt', .03, e)
CUB = [block('cub', .30, .30, .30, '1', None, REDc, (255, 255, 255), 'hot' if 0 else 'lred', par=None) for _ in range(17)]
FINE = block('fine', 2.3, 1.15, .14, '₹20,000', '+ ₹2,000 · ഓരോ അധിക ടണ്ണിനും', REDc, (255, 255, 255), 'lred', 210); TON = block('ton', 2.9, 1.15, .24, '+12.5 ടൺ', None, (40, 176, 120), (255, 255, 255), 'limep', 190, mal=True)
ARW = []
for k in range(3): e = empty('arw'); cyl(.055, .55, (0, 0, .55), 'redarr', par=e, seg=24, w=0); cyl(.14, .26, (0, 0, .15), 'redarr', par=e, seg=32, w=0, r2=0.).rotation_euler = (math.pi, 0, 0); ARW.append(e)
GAP = box((1.05, .75, .006), (0, 0, .012), 'limep', 0)
S = [0, T[2], T[5], T[6], T[8], T[9], T[13], T[15], T[17], T[19], T[22], T[24]]
PROPS = [LOR, TY, PR, FINE, TON] + DMG + CUB + ARW
NPALM = [o for o in sc.objects if (o.name.startswith('fr') and o.type == 'MESH' and abs(o.location.x) < 120 and o.location.y < -5) or (o.type == 'CURVE' and o.parent is None and o.data.materials and o.data.materials[0] == M['trunk'] and max(p.co.y for s_ in o.data.splines for p in s_.points) < -5 and abs(o.data.splines[0].points[0].co.x) < 120)]   # palms on the camera's side of the road
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X = LOT
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    vis(AUTO, n == 12); [setattr(o, 'hide_render', True) for o in AUTO.children if o.get('dead')]; vis(STK, False); vis(WIRE, False); [vis(q, False) for q in PROPS]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False); GAP.hide_render = True
    if n not in (5, 10): vis(LOR, True)
    [setattr(o, 'hide_render', n == 9) for o in NPALM]
    bags(250 if n in (8, 9, 12) else 0); [setattr(p, 'hide_render', True) for p in PUF]; BED.location = TNK.location = CAB.location = (0, 0, 0); lift(1)
    if n == 1:      # the lorry ahead: along its side to the wheels that hang
        x = -26 + 4.2 * v; put(x, 1.5); roll(x); w_ = ramp(t, T[1] - .5, 1.4); look((x + lerp(13.6 - .5 * v, 1.5, w_), lerp(-5.2, -4.5, w_), lerp(2.1, .72, w_)), (x + lerp(1.2, -1.15, w_), lerp(1.0, 1.4, w_), lerp(1.55, .92, w_)), lerp(33, 32, w_), 6, (x + lerp(4, -.5, w_), .4, .9)); fill((x + 4, -7, 3), (x, 1, .8), 260, 4)
    elif n == 2:    # is it broken? no: still wheels beside rolling wheels
        x = -10 + 3.2 * v; put(x, 1.5); roll(x); look((x + lerp(-1.9, .3, e), lerp(-2.9, -2.5, e), lerp(.42, .55, e)), (x + lerp(-1.5, -1.2, e), 1.3, lerp(1.12, 1.02, e)), lerp(27, 29, e), 5, (x - 1, .4, .6)); fill((x + 2.5, -6, 2.4), (x - 1, 1, .7), 170, 3)
    elif n == 3:    # an empty bed
        x = -20 + 3.0 * v; put(x, 1.5); roll(x); look((x + lerp(-11.5, -9.8, e), lerp(-3.6, -2.2, e), lerp(5.6, 6.3, e)), (x + lerp(-1.9, -1.6, e), 1.4, lerp(1.55, 1.5, e)), 33, 8, (x - 3, 1.4, 1.5))
    elif n == 4:    # all fourteen rolling for nothing
        x = -18 + 4.4 * v; put(x, 1.5); roll(x, False); lift(0); strip(REDL, x - 60, x - 1.6); REDL.location.y = .42; REDL.scale.y = .32; look((x + lerp(-6.9, -5.4, e), lerp(-4.9, -4.6, e), lerp(1.0, .85, e)), (x + lerp(-2.4, -2.1, e), 1.2, lerp(1.0, .95, e)), 30, 6, (x - 2.3, .4, .6)); fill((x - 2, -7, 3), (x - 2, 1, .8), 200, 4)
    elif n == 5:    # four tyres, one lakh
        TY.location = (X + .6, -.55, 0); vis(TY, True); TY.scale = (1, 1, 1); [setattr(q, 'location', (0, 0, .145 + k * .292 + 2.4 * (1 - min(1, max(0, (v - k * .14 + .25) / .3))) ** 2)) for k, q in enumerate(TYW)]; pw = ramp(t, a + .65, .25); vis(PR, pw > 0); PR.location = (X + 1.15, .55, 0); PR.rotation_euler = (0, 0, .10); PR.scale = (1, 1, max(.02, bounce((t - a - .65) * 1.1)))
        look((X + lerp(6.2, 5.5, e), lerp(-1.1, .9, e), lerp(1.3, 1.6, e)), (X + .9, .06, .84), 34, 5, (X + .9, 0, .6)); key(X, -1.5, 360)
    elif n == 6:    # below the bed: the bag fills, the axle rises
        put(X + 1, 0); LOR.location = (X + 1, 0, 0); LOR.rotation_euler = (0, 0, 0); ex = ramp(t, a + .15, 1.0); BED.location = (0, 0, 2.6 * ex); vis(BED, ex < .97); h = ramp(t, T[11] + .15, max(.6, T[12] + .45 - T[11])); lift(h, .5 * math.sin(v * 9) * (0 < h < 1)); roll(0)
        for k, p in enumerate(PUF): q = ((t - T[11]) * 1.1 + k / 5) % 1; p.location = along(q); p.hide_render = not (T[11] - .1 < t < T[12] + .5)
        TNK.location = BED.location; vis(TNK, ex < .97); w_ = ramp(t, a + .5, 1.5)
        look((X + lerp(5.6, lerp(3.5, 3.1, e), w_), lerp(-6.0, lerp(-1.75, -1.35, e), w_), lerp(1.9, .80, w_)), (X + lerp(.2, .35, w_), lerp(0, -.36, w_), lerp(1.3, .66, w_)), lerp(26, 29, w_), 8, (X + .6, -.3, .6)); fill((X + 4.4, -3.2, 1.9), (X + .3, -.3, .6), 120, 2.)
    elif n == 7:    # bags fall in, the air goes out, the axle comes down
        LOR.location = (X + 1, 0, 0); LOR.rotation_euler = (0, 0, 0); roll(0); bags(0, a - .35, t, max(.8, T[14] - a + .2)); h = 1 - ramp(t, T[14] - .1, .45); lift(h); z = -.05 * ramp(t, a, T[14] - a) ; [setattr(q, 'location', (q.location.x, q.location.y, z)) for q in (BED, CAB)]
        look((X + lerp(4.6, 3.0, e), lerp(-7.6, -6.6, e), lerp(3.3, 2.1, e)), (X + lerp(-.2, -.3, e), 0, lerp(1.35, 1.15, e)), 27, 8, (X, -1, 1.2)); fill((X + 3, -8, 3), (X, 0, 1), 260, 4)
    elif n == 8:    # 250 bags
        LOR.location = (X - .5, 0, 0); LOR.rotation_euler = (0, 0, 0); roll(0); lift(0); TON.location = (X - 1.3, -2.9, 0); TON.rotation_euler = (0, 0, -1.60); w_ = ramp(t, a + .2, .3); vis(TON, w_ > 0); TON.scale = (1, 1, max(.02, bounce((v - .2) * 1.1))); bags(250)
        an = lerp(-1.95, -1.50, e); look((X - 1.6 + 11.6 * math.cos(an), 11.6 * math.sin(an), lerp(5.2, 5.9, e)), (X - 1.5, -.3, 1.55), 27, 9, (X - 1.5, -.5, 1.8)); fill((X + 2, -9, 4), (X, 0, 1), 300, 4)
    elif n == 9:    # loaded, and the axle still up: the rest carry it
        x = -18 + 3.0 * v; put(x, 1.5); roll(x); lift(1); w_ = ramp(t, T[18] - .1, .4); BED.location.z = CAB.location.z = -.05
        for k, (q, xx) in enumerate(zip(ARW[1:], (-2.35, -3.72))): vis(q, w_ > .02); q.location = (x + xx, -.12, 1.22 - .10 * math.sin(v * 7)); q.scale = (w_ * 1.7 + .01,) * 3
        look((x + lerp(-9.5, -7.2, e), lerp(-8.0, -9.0, e), lerp(2.3, 1.9, e)), (x + lerp(-1.0, -.7, e), 1.3, lerp(1.55, 1.5, e)), 27, 7, (x - 1, .3, 1)); fill((x + 1, -8, 3), (x, 1, .8), 260, 4)
    elif n == 10:   # twice the weight, sixteen times the harm
        for q, d_ in enumerate(DMG): d_.location = (X - .2, (-.98, .58)[q], 1.25); d_.rotation_euler = (0, 0, P2); vis(d_, q == 0 or t > a + .5); d_.scale = (1, 1, 1 if q == 0 else max(.02, bounce((v - .5) * 1.2)))
        CUB[0].location = (X + .95, -1.0, 0); vis(CUB[0], t > T[20] - .1); CUB[0].scale = (1, 1, max(.02, bounce((t - T[20] + .1) * 1.3)))
        for k, q in enumerate(CUB[1:]): w_ = (t - T[21] + .15 - k * .045) / .22; vis(q, w_ > 0); q.location = (X + .95, .10 + (k % 4) * .315, (k // 4) * .305 + 1.6 * (1 - min(1, max(0, w_))) ** 2); q.scale = (1, 1, 1)
        look((X + lerp(9.6, 8.8, e), lerp(-1.4, .9, e), lerp(2.0, 2.3, e)), (X + .3, .0, lerp(1.74, 1.66, e)), 42, 7, (X + .6, 0, 1.2)); key(X, -1, 400)
    elif n == 11:   # the fine
        LOR.location = (X - 6.0, .2, 0); LOR.rotation_euler = (0, 0, -.10); roll(0); bags(250); w_ = ramp(t, a + .1, .3); vis(FINE, w_ > 0); FINE.location = (X + 1.3, 0, .02); FINE.scale = (1, 1, max(.02, bounce((v - .1) * 1.0))); look((X + lerp(8.6, 7.9, e), lerp(-1.3, .9, e), lerp(1.3, 1.6, e)), (X + .9, 0, 1.38), 36, 5, (X + 1.3, 0, .6)); key(X, -1, 420)
    else:           # the question: you in an auto, the lorry ahead
        x = -24 + 3.0 * v; put(x + 9.0, 1.5); roll(x + 9); drive(x, 1.5); look((x + lerp(-3.4, -.2, e), lerp(-3.9, -4.6, e), lerp(1.7, 1.25, e)), (x + lerp(4.6, 6.4, e), 1.3, lerp(1.45, 1.2, e)), lerp(24, 26, e), 8, (x + 6, .8, 1)); fill((x + 4, -8, 3), (x + 6, 1, .8), 240, 4)
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = dict(bag=BAGS[1].matrix_world @ Vector((.6, -.9, .5)), axl=AXL.matrix_world @ Vector((.0, -.55, 0)), lw=AXL.matrix_world @ Vector((0, -1.25, -.42)), lw2=AXL.matrix_world @ Vector((0, -1.25, .3)), tank=LOR.matrix_world @ Vector((.1, .7, .9)))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
