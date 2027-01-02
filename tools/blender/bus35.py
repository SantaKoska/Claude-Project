# Split EP35 (a 4 km bus beats a 50 km scooter): path-traced Cycles film. Reuses the road and lot of auto31.py, the kit of meter05.py and the wheel of lorry07.py; new: a bus whose near side lifts off, 50 passengers, a scooter, a mileage podium.
# python3 tools/blender/bus35.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 28 spoken cues of build/split35/ev.json ("c"; cues 24 to 27 are the two-on-a-scooter lines, out of order in the list).
import os, sys; import numpy as np
__file__ = os.path.abspath(__file__); _l7 = open(os.path.join(os.path.dirname(__file__), 'lorry07.py')).read().replace("'inside07'", "'split35'"); _p6 = open(os.path.join(os.path.dirname(__file__), 'petrol06.py')).read()
exec(_l7.split('# ---------------------------------------------------------------- the lorry. Nose')[0]); exec('def block(' + _l7.split('\ndef block(')[1].split('\nTY = ')[0]); exec('def clear(' + _p6.split('\ndef clear(')[1].split("\nclear('petrol'")[0])
clear('petrol', (1, .52, .03), .34, .45); clear('diesel', (.80, .62, .10), .45, .45); clear('flask', (.93, .975, 1), 0, .95); clear('pane', (.60, .74, .78), .10, .55)
M.update(bred=mat('bred', (.60, .025, .018), 0, .27, .9, .03, 30), byel=mat('byel', (.92, .60, .08), 0, .30, .8, .03, 30), cream=mat('cream', (.80, .77, .68), 0, .42, .4), bfl=mat('bfl', (.16, .17, .18), 0, .6, .2), rex=mat('rex', (.015, .12, .30), 0, .45, .4, .1, 20), sblue=mat('sblue', (.012, .12, .46), 0, .20, 1), sgrey=mat('sgrey', (.05, .055, .06), 0, .5, .3, .1, 50), helm=mat('helm', (.85, .55, .02), 0, .18, 1), visor=mat('visor', (.01, .012, .016), 0, .05, 1), colg=mat('colg', (.03, .42, .22), 0, .35, .6), colb=mat('colb', (.02, .20, .60), 0, .35, .6), capw=mat('capw', (.02, .02, .025), 0, .4, .4))
for k, c in enumerate(((.62, .62, .60), (.10, .24, .50), (.55, .07, .06), (.08, .34, .20), (.70, .40, .06), (.34, .12, .38), (.24, .42, .55), (.66, .30, .32))): M['sh%d' % k] = mat('sh%d' % k, c, 0, .8, 0, .2, 30)
# ---------------------------------------------------------------- the bus: nose to +x, 10.8 m, standing on z = 0. NEAR = the side and roof that lift off
BUS, NEAR, FAR = empty('bus'), None, None; NEAR = empty('near', (0, 0, 0), BUS); FAR = empty('far', (0, 0, 0), BUS); BL = 10.8; HW = 1.24; X0, X1 = -5.6, 5.2
box((BL - .1, 2.40, .12), (-.2, 0, .86), 'bfl', .01, BUS); [box((BL - .4, .09, .24), (-.2, s * .45, .68), 'frame', .01, BUS) for s in (1, -1)]
for s, P_ in ((-1, NEAR), (1, FAR)):
    for (a_, b_) in ((X0, -3.52), (-2.28, 2.58), (3.82, X1 - .05)): box((b_ - a_, .05, .92), ((a_ + b_) / 2, s * HW, 1.00), 'bred', .012, P_)
    for c in (-2.9, 3.2): box((1.26, .05, .44), (c, s * HW, 1.24), 'bred', .01, P_); tube([(c + .62 * math.cos(q * math.pi / 12), s * (HW + .01), .55 + .50 * math.sin(q * math.pi / 12)) for q in range(13)], .030, 'sgrey', P_)
    box((BL - .1, .056, .20), (-.2, s * (HW + .003), 1.42), 'byel', .006, P_); box((BL - .1, .05, .16), (-.2, s * HW, 2.66), 'bred', .01, P_); box((BL - .1, .056, .035), (-.2, s * (HW + .005), 1.545), 'sgrey', .004, P_)
    for k in range(11): box((.085, .05, 1.12), (X0 + .05 + k * 1.065, s * HW, 2.06), 'byel', .008, P_)
    for k in range(10): box((.98, .012, .50), (X0 + .58 + k * 1.065, s * (HW - .01), 2.30), 'pane', 0, P_); [cyl(.011, 1.0, (X0 + .58 + k * 1.065, s * (HW + .0), 1.66 + q * .12), 'chrome', (0, P2, 0), P_, 10, 0) for q in range(3)]; box((.98, .02, .03), (X0 + .58 + k * 1.065, s * HW, 2.045), 'sgrey', 0, P_)
ROOF = empty('roof', (0, 0, 0), NEAR); rf = loft([(X0 + .02, 1.22, 2.70, 2.96), (X0 + .25, 1.255, 2.70, 3.06), (X1 - .45, 1.255, 2.70, 3.06), (X1 - .05, 1.22, 2.68, 2.94)], 'byel', ROOF, n=56, p=.35); [box((.05, 2.0, .03), (X0 + .9 + k * .95, 0, 3.065), 'bred', .006, ROOF) for k in range(10)]; box((4.6, 1.5, .05), (-1.8, 0, 3.16), 'sgrey', .01, ROOF) if 0 else None
# nose and tail
FRT = empty('frt', (0, 0, 0), BUS); box((.10, 2.50, .95), (X1, 0, .98), 'bred', .05, FRT); box((.11, 2.50, .18), (X1 + .004, 0, 1.47), 'byel', .03, FRT); ws = sheet(2.28, 1.02, 'visor', FRT); ws.location = (X1 + .015, 0, 2.08); box((.10, 2.50, .42), (X1 - .005, 0, 2.78), 'bred', .05, FRT); [box((.10, .09, 1.2), (X1, s * 1.20, 2.05), 'bred', .02, FRT) for s in (1, -1)]; box((.03, .05, 1.0), (X1 + .03, 0, 2.08), 'sgrey', .005, FRT)
im, d = im_(1000, 170, (12, 14, 18)); fit(d, (500, 90), 'KSRTC · ORDINARY', 120, 940, (255, 190, 40), FI); pic('brd', im, .3, .5, 1.0); q = sheet(1.9, .32, 'brd', FRT); q.location = (X1 + .052, 0, 2.80); box((.16, 2.54, .24), (X1 + .05, 0, .56), 'sgrey', .05, FRT); [(cyl(.125, .05, (X1 + .06, s * .88, .98), 'lamp', (0, P2, 0), FRT), cyl(.15, .04, (X1 + .045, s * .88, .98), 'chrome', (0, P2, 0), FRT), box((.03, .16, .09), (X1 + .06, s * 1.08, .80), 'orange', .01, FRT), box((.05, .18, .42), (X1 + .22, s * 1.42, 2.15), 'black', .03, FRT), tube([(X1, s * 1.2, 2.5), (X1 + .22, s * 1.42, 2.5), (X1 + .22, s * 1.42, 2.3)], .014, 'black', FRT)) for s in (1, -1)]; [box((.02, 1.1, .03), (X1 + .055, 0, .88 + k * .09), 'sgrey', .005, FRT) for k in range(4)]; box((.02, .60, .13), (X1 + .135, 0, .56), 'lyel', .005, FRT); label('KL 00 B 0050', .082, (X1 + .147, 0, .56), (P2, 0, P2), 'black', FRT, .001)
box((.10, 2.50, 2.3), (X0, 0, 1.75), 'bred', .05, BUS); box((.11, 2.50, .18), (X0 - .004, 0, 1.47), 'byel', .03, BUS); q = sheet(1.8, .62, 'visor', BUS); q.location = (X0 - .056, 0, 2.25); q.rotation_euler = (0, 0, math.pi)
BWH = [wheel((x, s * y, .52), BUS, s > 0) for x, ys in ((3.2, (1.02,)), (-2.9, (1.02, .70))) for y in ys for s in (1, -1)]
SEATS = [(3.05 - r * .84, y) for r in range(10) for y in (-1.0, -.58, .20, .62, 1.04)]; SX = [3.05 - r * .84 for r in range(10)]
for x in SX:
    for y, w_ in ((-.79, .86), (.62, 1.28)): box((.42, w_, .09), (x + .05, y, 1.30), 'rex', .03, BUS); box((.09, w_, .58), (x - .19, y, 1.60), 'rex', .035, BUS, (0, -.10, 0)); [cyl(.016, .36, (x + .05, y + q * (w_ / 2 - .08), 1.09), 'chrome', par=BUS, seg=12, w=0) for q in (1, -1)]; cyl(.013, w_ - .1, (x - .24, y, 1.93), 'chrome', (P2, 0, 0), BUS, 12, 0)
[cyl(.016, 8.2, (-.8, y, 2.58), 'chrome', (0, P2, 0), BUS, 12, 0) for y in (-.28, -.10)]; box((.5, .5, .5), (4.45, .62, 1.16), 'rex', .05, BUS); tube([(4.95 + .02 * math.cos(a), .62 + .24 * math.cos(a), 1.62 + .24 * math.sin(a)) for a in [q * math.pi / 12 for q in range(25)]], .018, 'black', BUS)
PC = []
for k in range(8):
    c_ = bpy.data.collections.new('psg%d' % k); sc.collection.children.link(c_); r_ = empty('pr'); ob = person('sh%d' % k, 0, 0, r_, False)
    if k in (2, 4, 5, 7): ob.append(ball((-.075, 0, .60), (.055, .075, .13), 'hair', r_)); ob.append(loft([(-.02, .20, -.13, .125), (.40, .215, -.105, .125), (.46, .15, -.08, .09)], 'sh%d' % ((k + 3) % 8), r_, p=.86, n=28, cap=False, solid=.01)) if 0 else None
    for o in ob + [r_]: [q.objects.unlink(o) for q in list(o.users_collection)]; c_.objects.link(o)
    bpy.context.view_layer.layer_collection.children[c_.name].exclude = True; PC.append(c_)
_rs = random.Random(9); PSG = []; ORD = list(range(50)); _rs.shuffle(ORD); ORD = sorted(ORD, key=lambda i: (SEATS[i][1] > -.3) * .0 + _rs.random())
for k, i in enumerate(ORD): x, y = SEATS[i]; e = empty('psg', (x - .06, y, 1.345), BUS); e.instance_type = 'COLLECTION'; e.instance_collection = PC[_rs.randrange(8)]; e.scale = (.80, .80, .80 * _rs.uniform(.95, 1.04)); e.rotation_euler = (0, 0, _rs.gauss(0, .10)); e['z'] = 1.345; PSG.append(e)
BDR = empty('bdr', (4.36, .62, 1.41), BUS); BDR.instance_type = 'COLLECTION'; BDR.instance_collection = PC[1]; BDR.scale = (.84,) * 3
def people(n, t0=None, t=0, gap=.06):   # n sit; with t0 they drop in one after another
    for k, e in enumerate(PSG):
        u = 1. if t0 is None else max(0, min(1, (t - t0 - k * gap) / .22)); on = k < n and u > 0; e.instance_type = 'COLLECTION' if on else 'NONE'; e.location.z = e['z'] + 1.1 * (1 - u) ** 2
def psgoff(on): BDR.instance_type = 'COLLECTION' if on else 'NONE'; [setattr(e, 'instance_type', 'COLLECTION' if on else 'NONE') for e in BWH]
def cutb(h): NEAR.location = (0, -1.2 * h, 3.4 * h); vis(NEAR, h < .96)
def busat(x, y, z=0., rz=0., s=1.): BUS.location = (x, y, z); BUS.rotation_euler = (0, 0, rz); BUS.scale = (s,) * 3
def busroll(x): [setattr(e, 'rotation_euler', (0, (-1 if e['flip'] else 1) * x / .52, math.pi if e['flip'] else 0)) for e in BWH]
# ---------------------------------------------------------------- the scooter: nose to +x; the rider of auto31.py with a helmet
SCO = empty('sco'); SWH = []
for x in (.64, -.60):
    e = empty('sw', (x, 0, .215), SCO); SWH.append(e); bpy.ops.mesh.primitive_torus_add(major_radius=.165, minor_radius=.050, major_segments=56, minor_segments=16, rotation=(P2, 0, 0)); q = bpy.context.object; q.data.materials.append(M['rubber']); q.parent = e; bpy.ops.object.shade_smooth(); cyl(.125, .055, (0, 0, 0), 'steel', (P2, 0, 0), e, 40); cyl(.05, .10, (0, 0, 0), 'chrome', (P2, 0, 0), e, 28); [cyl(.018, .062, (.085 * math.cos(a), 0, .085 * math.sin(a)), 'black', (P2, 0, 0), e, 14, 0) for a in [k * 1.0472 for k in range(6)]]
fz = loft([(-.17, .060, -.02, .015), (-.08, .082, -.01, .045), (.05, .085, -.01, .055), (.17, .060, -.03, .025)], 'sblue', SCO, n=32, p=.7); fz.location = (.64, 0, .42); [tube([(.64, s * .085, .22), (.60, s * .085, .50), (.52, s * .05, .74)], .020, 'chrome', SCO) for s in (1, -1)]
ap = loft([(.28, .15, -.03, .03), (.40, .20, -.045, .055), (.60, .215, -.05, .075), (.80, .19, -.05, .08), (.93, .13, -.045, .06)], 'sblue', SCO, n=44, p=.6, sub=1); ap.rotation_euler = (0, -P2 - .0, 0); ap.location = (.44, 0, 0); ap.rotation_euler = (0, -P2 + .17, 0); ap.location = (.60, 0, .02)
box((.50, .34, .07), (.17, 0, .30), 'sgrey', .03, SCO); box((.52, .30, .06), (.17, 0, .245), 'sblue', .025, SCO); [box((.34, .03, .012), (.17, -.11 + k * .055, .338), 'black', .004, SCO) for k in range(5)]
loft([(-.92, .06, .58, .68), (-.80, .125, .46, .72), (-.55, .165, .34, .74), (-.25, .165, .30, .72), (-.08, .145, .28, .66), (-.02, .11, .30, .60)], 'sblue', SCO, n=48, p=.55, sub=1); loft([(-.86, .09, .72, .78), (-.70, .135, .72, .815), (-.35, .145, .70, .79), (-.05, .125, .69, .76), (.03, .08, .69, .73)], 'sgrey', SCO, n=44, p=.55, sub=1)
box((.42, .10, .16), (-.45, .14, .24), 'sgrey', .04, SCO); cyl(.045, .44, (-.58, -.17, .26), 'chrome', (0, P2 + .12, 0), SCO, 28, .01); box((.05, .20, .07), (-.93, 0, .60), 'tail', .02, SCO); box((.012, .24, .13), (-.975, 0, .45), 'white', .004, SCO); tube([(-.62, s_ * .15, .78) if 0 else p for s_ in (1,) for p in ((-.70, .14, .77), (-.90, .12, .84), (-.90, -.12, .84), (-.70, -.14, .77))], .014, 'chrome', SCO)
loft([(-.10, .10, -.05, .06), (.02, .15, -.07, .08), (.10, .13, -.06, .06), (.145, .08, -.04, .03)], 'sblue', SCO, n=40, p=.7, sub=1).location = (.46, 0, .97); ball((.60, 0, .965), (.035, .085, .055), 'lamp', SCO); tube([(.40, -.36, 1.01), (.44, -.14, .99), (.44, .14, .99), (.40, .36, 1.01)], .015, 'black', SCO); [(cyl(.021, .11, (.405, s * .33, 1.01), 'rubber', (P2, 0, 0), SCO, 20, .004), tube([(.42, s * .22, 1.0), (.42, s * .27, 1.20)], .007, 'chrome', SCO), ball((.415, s * .275, 1.245), (.014, .062, .042), 'visor', SCO)) for s in (1, -1)]; ball((.20, 0, .99), (.02, .02, .02), 'black', SCO) if 0 else None
RID = person('sh1', -.04, .775, SCO, True); ball((-.02, 0, 1.47), (.142, .128, .145), 'helm', SCO, 48); ball((.055, 0, 1.455), (.092, .108, .062), 'visor', SCO, 40)
PIL = person('sh2', -.46, .805, SCO, False) + [ball((-.44, 0, 1.50), (.142, .128, .145), 'cream', SCO, 48), ball((-.365, 0, 1.485), (.092, .108, .062), 'visor', SCO, 40)]   # the second one on the scooter, helmet on
def scoat(x, y, z=0., rz=0., s=1., roll_=0.): SCO.location = (x, y, z); SCO.rotation_euler = (0, 0, rz); SCO.scale = (s,) * 3; [setattr(e, 'rotation_euler', (0, roll_ / .215, 0)) for e in SWH]
# ---------------------------------------------------------------- the podium: two columns whose height is the distance, a litre bottle before each
K2 = .0125   # metres a km
def num(nm, s, c): im, d = im_(520, 300, c); fit(d, (260, 128), s, 200, 480, (255, 255, 255), FI); fit(d, (260, 252), 'KM', 62, 200, (230, 240, 240), FI); pic(nm, im, .4, .3, .22); return nm
COLS = []
for q, (m_, c) in enumerate((('colb', (8, 62, 150)), ('colg', (10, 118, 66)))):
    e = empty('col'); b_ = box((.96, 1.02, 1), (0, 0, .5), m_, 0, e); pl = empty('pl', (0, 0, 0), e); top = box((1.04, 1.10, .05), (0, 0, 0), 'cream', .012, pl); N_ = {}
    for v in ((50, 100) if q == 0 else range(0, 201, 4)): o = sheet(.94, .54, num('n%d_%d' % (q, v), str(v), c), pl); o.location = (.492, 0, -.62); N_[v] = o
    COLS.append((e, b_, pl, N_))
def col(q, y, km, shown=None):   # the column stands for km; the number shown is the nearest one it has
    e, b_, pl, N_ = COLS[q]; vis(e, True); e.location = (LOT + .6, y, 0); h = .72 + km * K2; b_.scale = (1, 1, h); b_.location.z = h / 2; pl.location.z = h; v = min(N_, key=lambda k: abs(k - (km if shown is None else shown))); [setattr(o, 'hide_render', k != v) for k, o in N_.items()]; return h + .025
BOT = []
for m_, s_ in (('petrol', 'PETROL'), ('diesel', 'DIESEL')):
    e = empty('bot'); cyl(.155, .44, (0, 0, .23), 'flask', par=e, seg=56, w=0); _n = loft([(0, .155, -.155, .155), (.05, .135, -.135, .135), (.11, .06, -.06, .06), (.17, .055, -.055, .055)], 'flask', e, p=1, n=48, cap=False); _n.rotation_euler = (0, -P2, 0); _n.location = (0, 0, .45); cyl(.068, .07, (0, 0, .645), 'redarr' if m_ == 'petrol' else 'capw', par=e, seg=36, w=.01); lq = cyl(.146, 1, (0, 0, .2), m_, par=e, seg=56, w=0); im, d = im_(420, 260, (250, 250, 246)); fit(d, (210, 105), '1 L', 150, 380, (20, 22, 28), FI); fit(d, (210, 215), s_, 54, 380, (190, 30, 20) if m_ == 'petrol' else (20, 90, 60), FI); pic('lb' + m_, im, .5, .2, .12); q = sheet(.22, .136, 'lb' + m_, e); q.location = (.158, 0, .24); BOT.append((e, lq))
def bottle(q, x, y, f): e, lq = BOT[q]; vis(e, True); e.location = (x, y, 0); h = max(.004, .40 * f); lq.scale.z = h; lq.location.z = .02 + h / 2; lq.hide_render = f < .01
S = [0, T[3], T[4], T[6], T[8], T[10], T[24], T[13], T[15], T[17], T[19], T[22]]
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X = LOT
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    for q in [AUTO, STK, WIRE, BUS, SCO] + [c[0] for c in COLS] + [c[0] for c in BOT]: vis(q, False)
    [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False); people(0); psgoff(False)
    def bus(np_=50, h=0.): vis(BUS, True); psgoff(True); cutb(h); people(np_)
    def toybus(z, y, np_): bus(np_); busat(X + .55, y, z, -.62, .165); busroll(0)
    def toysco(z, y, two_=False): vis(SCO, True); [setattr(o, 'hide_render', not two_) for o in PIL]; scoat(X + .6, y, z, -.62, .68)
    def podium(lens=37, zt=1.5, dz=0.): look((X + lerp(9.6, 9.0, e), lerp(-1.5, 1.1, e), lerp(2.0, 2.3, e) + dz), (X + .6, 0, zt), lens, 7, (X + 1, 0, 1.2)); key(X, -1, 430)
    if n == 1:      # the two together on the road
        x = -22 + 4.6 * v; w_ = ramp(t, T[1] - .3, 1.3); bus(); busat(x - 3.0, 1.55); busroll(x); vis(SCO, True); [setattr(o, 'hide_render', True) for o in PIL]; scoat(x + lerp(-4.5, 3.9, w_), -1.25, 0, 0, 1, x + lerp(-4.5, 3.9, w_)); ww = ramp(t, T[2] - .3, .8)
        look((x + lerp(8.6, lerp(8.2, 9.0, ww), w_), lerp(-4.6, -3.9, w_), lerp(2.3, 1.55, w_)), (x + lerp(-.6, lerp(3.2, .8, ww), w_), lerp(1.3, lerp(-.4, .9, ww), w_), lerp(1.75, lerp(1.25, 1.6, ww), w_)), lerp(30, 31, w_), 7, (x + lerp(1, 3.6, w_), lerp(.8, -1, w_), 1.2)); fill((x + 8, -6, 3.5), (x + 1, .5, 1.3), 260, 4)
    elif n == 2:    # the two bottles
        bottle(0, X + 1.0, -.34, 1); bottle(1, X + 1.0, .34, 1); [bounce_ for bounce_ in ()]; look((X + lerp(4.0, 3.5, e), lerp(-.9, .5, e), lerp(.85, .75, e)), (X + 1.0, 0, .44), 42, 4, (X + 1.1, 0, .35)); key(X, -1, 260); fill((X + 4, -2.2, 2.4), (X + 1, 0, .3), 46, 1.5)
    elif n == 3:    # the scooter: 50
        g = ramp(t, T[5] - .5, max(.7, b - T[5])); z = col(0, 0, 50 * g, 50); [setattr(o, 'hide_render', g < .12) for o in COLS[0][3].values()]; toysco(z, 0); bottle(0, X + 1.65, .78, 1 - g); look((X + lerp(7.4, 6.6, e), lerp(-1.7, 1.0, e), lerp(1.5, 1.7, e)), (X + .6, .05, lerp(1.05, 1.52, e)), 41, 5, (X + .9, 0, 1)); key(X, -1, 380)
    elif n == 4:    # the bus: 4
        g = ramp(t, T[7] - .45, .5); z = col(1, 0, 4 * g, 4); [setattr(o, 'hide_render', k != 4 or g < .2) for k, o in COLS[1][3].items()]; toybus(z, 0, 50); bottle(1, X + 1.65, .80, 1 - ramp(t, T[7] - .45, .9)); look((X + lerp(7.0, 6.2, e), lerp(-1.8, .9, e), lerp(1.4, 1.5, e)), (X + .6, .05, lerp(.92, .90, e)), 44, 5, (X + .9, 0, .8)); key(X, -1, 380)
    elif n == 5:    # look inside: the near side lifts off, fifty people
        h = ramp(t, a + .25, .95); bus(50, h); busat(X - .3, 0); busroll(0); look((X + lerp(10.6, 9.0, e), lerp(-7.0, -8.0, e), lerp(3.2, 5.2, e)), (X + lerp(.9, .5, e), lerp(-.3, -.2, e), lerp(1.7, 1.45, e)), lerp(33, 32, e), 9, (X, -.8, 1.8)); fill((X + 4, -9, 5), (X, 0, 1.7), 420, 4)
    elif n == 6:    # 4 x 50 = 200
        g = ramp(t, T[11] - .9, 1.15); z0 = col(0, -.82, 50); z1 = col(1, .82, 4 + 196 * g); toysco(z0, -.82); toybus(z1, .82, 50); podium(lerp(46, 37, ramp(t, T[11] - .9, 1.1)), lerp(1.40, 2.45, ramp(t, T[11] - .9, 1.1)))
    elif n == 7:    # two on the scooter: 100, still half of a full bus
        g = ramp(t, T[25] - .35, .6); z0 = col(0, -.82, 50 + 50 * g); z1 = col(1, .82, 200); toysco(z0, -.82, True); toybus(z1, .82, 50); dr = 1 - ramp(t, a + .1, .35); [setattr(o.location, 'z', o.location.z) for o in ()]; podium(37, 2.45)
    elif n == 8:    # the bus is almost empty
        h = ramp(t, a + .1, .7); bus(0, h); k_ = ramp(t, T[14] - .15, .2); people(5 if t > T[14] - .2 else 0, T[14] - .2, t, .12); busat(X - .3, 0); busroll(0); look((X + lerp(9.6, 8.6, e), lerp(-7.6, -8.3, e), lerp(4.6, 5.3, e)), (X + .5, -.2, 1.45), 32, 9, (X, -.8, 1.8)); fill((X + 4, -9, 5), (X, 0, 1.7), 420, 4)
    elif n == 9:    # 20: the scooter wins
        g = ramp(t, a + .15, .8); z0 = col(0, -.82, 50); z1 = col(1, .82, 200 - 180 * g); jp = .16 * abs(math.sin((t - T[16]) * 6.5)) * (t > T[16]) * math.exp(-1.2 * max(0, t - T[16])); toysco(z0 + jp, -.82); toybus(z1, .82, 5); podium(lerp(37, 46, g), lerp(2.40, 1.42, g))
    elif n == 10:    # how many? thirteen
        w_ = max(0, min(13, int((t - a - .35) / max(.3, T[18] + .1 - a - .35) * 13))) if t < T[18] else 13; kk = 20 + (52 - 20) * (max(0, w_ - 5) / 8); g2 = ramp(t, T[27] - .05, .7); z0 = col(0, -.82, 50 + 50 * g2); z1 = col(1, .82, (kk if w_ > 5 else 20) + 52 * ramp(t, T[27] + .5, .6)); toysco(z0, -.82, t > T[27] - .05); toybus(z1 + (.05 * abs(math.sin(max(0, t - T[18]) * 7)) * math.exp(-max(0, t - T[18])) if t > T[18] else 0), .82, max(5, w_)); podium(lerp(47, 42, g2), lerp(1.42, 1.75, g2), -.1)
    elif n == 11:   # it is you: everyone who climbs in adds 4
        q = t - T[20] + .1; np_ = 13 if q < 0 else min(50, 13 + int(q / .085)); bus(np_, 1.); busat(X - .3, 0); busroll(0)
        for k, p_ in enumerate(PSG):
            if k >= 13 and k < np_: uu = min(1, (q - (k - 13) * .085) / .22); p_.location.z = p_['z'] + 1.2 * (1 - uu) ** 2
        look((X + lerp(7.4, 9.4, e), lerp(-8.6, -7.8, e), lerp(5.4, 4.6, e)), (X + lerp(.3, .6, e), -.2, 1.45), lerp(34, 32, e), 9, (X, -.8, 1.8)); fill((X + 4, -9, 5), (X, 0, 1.7), 420, 4)
    else:           # the question
        x = -20 + 3.2 * v; bus(); busat(x - 2.6, 1.55); busroll(x); vis(SCO, True); [setattr(o, 'hide_render', True) for o in PIL]; scoat(x + 2.6, -1.25, 0, 0, 1, x); look((x + lerp(9.6, 8.6, e), lerp(-2.4, -.4, e), lerp(1.7, 1.45, e)), (x + lerp(.9, 1.5, e), lerp(.55, .62, e), lerp(1.55, 1.5, e)), 27, 7, (x + 2.6, -.6, 1.2)); fill((x + 8, -5, 3.5), (x + 1, .3, 1.3), 260, 4)
    return info
def anchors(info): bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, Vector(p))))] for k, p in dict(pet=(LOT + 1.1, -.34, .7), die=(LOT + 1.1, .34, .7)).items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
