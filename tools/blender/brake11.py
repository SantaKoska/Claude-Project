# Inside EP11 (the conductor, two stones and a bus brake): path-traced Cycles film. Reuses the bus and passengers of bus35.py and the trees of idukki03.py; new: a hill road, a woman conductor in khaki, an opened drum brake with its air chamber and spring, a gear lever.
# python3 tools/blender/brake11.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 25 spoken cues of build/inside11/ev.json ("c").
import os, sys
__file__ = os.path.abspath(__file__); _D = os.path.dirname(__file__); _b35 = open(os.path.join(_D, 'bus35.py')).read().replace("'split35'", "'inside11'"); exec(_b35.split('# ---------------------------------------------------------------- the podium')[0])
_i3 = open(os.path.join(_D, 'idukki03.py')).read(); exec('def nodes(' + _i3.split('def nodes(')[1].split('# ---------------------------------------------------------------- ground')[0]); exec('def crown_mesh(' + _i3.split('def crown_mesh(')[1].split("\ntx = np.asarray")[0]); from mathutils import noise as mno
R_ = random.Random(4); G_ = .125; TG = math.tan(G_); HY = 2000.; noi = lambda x, y, k, s=0.: mno.fractal(Vector((x * k, y * k, s)), 1., 2., 4)
M.update(hroad=mat('hroad', (.060, .060, .064), 0, .85, 0, .6, 26, (.095, .092, .088)), hgrn=mat('hgrn', (.05, .10, .022), 0, .95, 0, .9, 1.6, (.12, .15, .04)), hlat=mat('hlat', (.34, .12, .05), 0, .95, 0, 1., 2.2, (.20, .075, .035)), stone=mat('stone', (.30, .27, .24), 0, .9, 0, 1., 6, (.17, .15, .13)), hole=mat('hole', (.006, .006, .008), 0, .95), drumm=mat('drumm', (.10, .105, .115), .6, .42, 0, .2, 30), lin=mat('lin', (.20, .11, .055), 0, .85, 0, .6, 30), webm=mat('webm', (.55, .09, .02), 0, .4, .3), airb=mat('airb', (.08, .48, .95), 0, .2, .3, emit=.55), sprg=mat('sprg', (.92, .66, .05), .2, .28, .5), rodm=mat('rodm', (.75, .76, .78), 1, .2), knob=mat('knob', (.015, .015, .02), 0, .12, 1), bagm=mat('bagm', (.12, .055, .02), 0, .45, .3), drain=mat('drain', (.26, .25, .23), 0, .9, 0, .6, 8), conk=mat('conk', (.46, .32, .14), 0, .85, 0, .25, 45), cont=mat('cont', (.30, .20, .085), 0, .88, 0, .25, 45))
clear('cham', (.88, .94, 1), .05, .6); _hd = M['drumm'].node_tree.nodes['Principled BSDF']; _hl = M['lin'].node_tree.nodes['Principled BSDF']; [setattr(q.inputs['Emission Color'], 'default_value', (1, .055, .002, 1)) for q in (_hd, _hl)]
# ---------------------------------------------------------------- the hill road: falls towards +x. Valley on +y (the bus keeps left), laterite bank and the drain on -y
HILL = empty('HILL', (0, HY, 0)); hz = lambda x: -x * TG; h2 = lambda x, y, z=0.: Vector((x, HY + y, hz(x) + z))
def prof_(x, y):
    if -3.5 <= y <= 3.5: return 0.
    if y > 3.5: d = y - 3.5; return .05 * min(1, d) + (-(max(0, d - 1.1)) * .72 + .8 * noi(x, y, .11, 3) * min(1, max(0, d - 1.1) / 3)) + .10 * noi(x, y, .9) * min(1, d)
    d = -3.5 - y
    return 0. if d < .12 else -.42 if d < .78 else (0 if d < .95 else (min(4.2, (d - .95) * 2.6) + max(0, d - 2.6) * .55 + 1.0 * noi(x, y, .10, 7) * min(1, (d - .95) / 1.5)))
ys = sorted(set([round(q, 3) for q in np.linspace(-45, -6.6, 50)] + [-6.3, -6, -5.7, -5.4, -5.1, -4.8, -4.5, -4.46, -4.3, -4.28, -4.0, -3.63, -3.61, -3.5, -2, 0, 2, 3.5, 3.9, 4.3, 4.6] + [round(q, 3) for q in np.linspace(5, 70, 70)])); xs = np.linspace(-95, 75, 240); V = [(x, y, hz(x) + prof_(x, y)) for y in ys for x in xs]; nX = len(xs); Q = quads(len(ys), nX).reshape(len(ys) - 1, nX - 1, 4)
for m_, lo, hi in (('hlat', -7.6, -4.44), ('drain', -4.44, -3.5), ('hroad', -3.5, 3.5), ('hgrn', 3.5, 99), ('hgrn', -99, -7.6)):
    k = [i for i in range(len(ys) - 1) if lo <= (ys[i] + ys[i + 1]) / 2 < hi]; mesh(V, Q[k].reshape(-1, 4), m_, HILL, 'h' + m_, m_ not in ('drain',))
ROT = (0, G_, 0); [box((1.6, .11, .012), (i * 3.2, 0, hz(i * 3.2) + .004), 'white', 0, HILL, ROT) for i in range(-28, 23)]; [box((170, .10, .012), (-10, s * 3.25, hz(-10) + .004), 'white', 0, HILL, ROT) for s in (1, -1)]
for x in [i * 4.5 for i in range(-20, 16) if not -2 < i * 4.5 < 13]: box((.26, .26, .80), (x, 4.15, hz(x) + .36), 'church' if 'church' in M else 'cream', .03, HILL); box((.265, .265, .16), (x, 4.15, hz(x) + .60), 'black', .01, HILL)
n_ = 5200; rg = np.random.default_rng(3); px, py = rg.uniform(-94, 74, n_), rg.uniform(-44, 68, n_); ok = (py < -7.4) | (py > 25); P = np.array([(x, y, hz(x) + prof_(x, y) - .15) for x, y in zip(px[ok], py[ok])]); forest(P, np.where(P[:, 1] > 0, rg.uniform(1.2, 3.6, len(P)), rg.uniform(2.0, 5.2, len(P))), HILL, 'hf')
def rock(loc, size, seed, par=None):
    me = bpy.data.meshes.new('rk'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    for v in bm.verts: n = v.co.normalized(); v.co = n * (1 + .42 * mno.fractal(n * 1.1 + Vector((seed, 0, 0)), 1., 2., 5)); v.co.z = max(-.62, v.co.z)
    bm.to_mesh(me); bm.free(); o = add(me, 'stone', 'rock', par); o.location = loc; o.scale = size; return o
RK1, RK2 = rock((0, 0, 0), (.13, .15, .12), 4.), rock((0, 0, 0), (.25, .27, .22), 11.); RKS = [rock((x, R_.uniform(-4.2, -3.8), hz(x) - .33), (R_.uniform(.08, .2),) * 3, R_.random() * 20, HILL) for x in [R_.uniform(-20, 20) for _ in range(34)]]
# the door on the left side (+y), open
DOOR = empty('door', (0, 0, 0), BUS); box((.80, .09, 2.02), (4.40, HW + .004, 1.66), 'hole', 0, DOOR); [box((.05, .10, 2.06), (4.40 + s * .42, HW + .012, 1.66), 'sgrey', .01, DOOR) for s in (1, -1)]; box((.84, .10, .05), (4.40, HW + .012, 2.69), 'sgrey', .01, DOOR); [box((.78, .22, .05), (4.40, HW - .02 + .05 * k, .62 - .22 * k), 'sgrey', .01, DOOR) for k in range(2)]; [tube([(4.40 + s * .33, HW + .06, .95), (4.40 + s * .33, HW + .10, 1.5), (4.40 + s * .33, HW + .06, 2.1)], .016, 'chrome', DOOR) for s in (1, -1)]
# ---------------------------------------------------------------- the conductor, metres, facing +x: hips, torso and arms bend
PK = empty('pk'); HIP = empty('hip', (0, 0, .86), PK); LEG, ARM = [], []
def pt(secs, m, par, p=.86, n=30, loc=(0, 0, 0)): o = loft(secs, m, par, p=p, n=n); o.rotation_euler = (0, -P2, 0); o.location = loc; return o
pt([(-.24, .165, -.13, .12), (-.10, .182, -.135, .13), (.02, .168, -.115, .115), (.18, .150, -.10, .11), (.33, .178, -.10, .125), (.46, .185, -.09, .10), (.54, .15, -.07, .075), (.585, .06, -.05, .05)], 'conk', HIP); cyl(.045, .12, (0, 0, .625), 'skin', par=HIP, seg=20, w=0)
pt([(-.125, .034, -.03, .045), (-.105, .05, -.055, .070), (-.05, .064, -.080, .083), (.02, .071, -.092, .086), (.08, .065, -.086, .076), (.118, .04, -.05, .045)], 'skin', HIP, 1, 32, (.01, 0, .765)); pt([(-.11, .060, .04, .105), (-.03, .078, -.01, .110), (.03, .084, -.060, .110), (.09, .076, -.090, .098), (.132, .044, -.055, .055)], 'hair', HIP, 1, 32, (.005, 0, .768)); ball((-.115, 0, .765), (.055, .06, .055), 'hair', HIP); tube([(-.13, 0, .74), (-.16, 0, .58), (-.15, 0, .36), (-.14, .02, .18)], .030, 'hair', HIP, .5)
[(ball((.080, q * .030, .788), (.016, .0165, .0115), 'white', HIP, 20), ball((.0925, q * .029, .788), (.006, .0085, .0095), 'black', HIP, 16), tube([(.089, q * .013, .808), (.092, q * .030, .815), (.083, q * .048, .808)], .0032, 'hair', HIP), ball((0, q * .072, .770), (.016, .010, .024), 'skin', HIP, 14), ball((.008, q * .080, .748), (.006, .005, .006), 'lyel', HIP, 10)) for q in (1, -1)]; ball((.101, 0, .758), (.016, .012, .019), 'skin', HIP, 16); tube([(.086, -.024, .728), (.094, -.012, .7215), (.0965, 0, .7195), (.094, .012, .7215), (.086, .024, .728)], .0052, 'red', HIP); ball((.094, 0, .822), (.006, .006, .006), 'red', HIP, 10)
tube([(-.02, .16, .50), (.13, .02, .28), (.09, -.19, .05)], .014, 'bagm', HIP); box((.17, .07, .17), (.03, -.225, -.06), 'bagm', .025, HIP); box((.05, .10, .03), (.100, -.085, .40), 'lyel', .004, HIP); box((.02, .085, .09), (.112, .09, .36), 'cont', .008, HIP); tube([(.155 * math.cos(q * .2618) + .004, .176 * math.sin(q * .2618), .035) for q in range(25)], .020, 'bagm', HIP); [ball((.117, 0, .10 + k * .075), (.008, .008, .008), 'black', HIP, 10) for k in range(5)]; [box((.10, .075, .014), (0, q * .14, .535), 'cont', .004, HIP) for q in (1, -1)]
for s in (1, -1):
    h = empty('lg', (0, s * .085, .86), PK); LEG.append(h); q = loft([(-.06, .070, -.075, .075), (0, .088, -.095, .095), (.20, .084, -.084, .086), (.42, .072, -.070, .074), (.62, .066, -.064, .070), (.780, .068, -.066, .074), (.800, .068, -.066, .074), (.806, .068, -.066, .074), (.807, .058, -.056, .064), (.800, .050, -.050, .056)], 'cont', h, p=1, n=28, cap=False); q.rotation_euler = (0, P2, 0)
    sh_ = loft([(-.085, .028, -.858, -.800), (-.078, .040, -.860, -.780), (-.03, .046, -.860, -.765), (.04, .046, -.860, -.780), (.11, .050, -.860, -.800), (.155, .042, -.860, -.812), (.172, .024, -.856, -.826)], 'black', h, p=.8, n=24)
    a = empty('am', (0, s * .195, .50), HIP); ARM.append(a); tube([(0, 0, .02), (-.01, s * .03, -.12), (0, s * .035, -.26)], .052, 'conk', a, .85); tube([(0, s * .035, -.24), (.05, s * .025, -.38), (.10, s * .0, -.50)], .034, 'skin', a, .75); ball((.115, s * -.005, -.535), (.045, .032, .045), 'skin', a, 14)
def pinki(x, y, z=0., rz=0., run=0., bend=0., hold=0., lift=0., ph=0.):   # on the hill road; run = stride size, bend = how far she leans, hold = arms forward
    PK.location = h2(x, y, z - .16 * bend + .035 * run * abs(math.cos(ph))); PK.rotation_euler = (0, 0, rz); HIP.rotation_euler = (0, .10 * run + 1.25 * bend, 0); HIP.location = (-.10 * bend, 0, .86)
    for g in LEG: g.scale = (1, 1, (.86 - .16 * bend) / (.86 * math.cos(.30 * bend)))   # the knees give a little, the feet stay on the road
    for k, s in enumerate((1, -1)): LEG[k].rotation_euler = (0, .75 * run * math.sin(ph) * s - .30 * bend * s, 0); ARM[k].rotation_euler = (0, lerp(-.75 * run * math.sin(ph) * s * 1.0, -1.05 - lift, hold) - .55 * bend * (1 - 0 * hold), (-.18 * s) * hold)
def inhands(o): bpy.context.view_layer.update(); p = (ARM[0].matrix_world @ Vector((.13, 0, -.55)) + ARM[1].matrix_world @ Vector((.13, 0, -.55))) / 2; o.location = p; o.rotation_euler = (0, 0, .4)
# ---------------------------------------------------------------- the opened brake: drum, shoes, cam, lever, air chamber with the big spring. It faces +x at (LOT, 0, 1.25)
BRK = empty('BRK', (LOT, 0, 1.18)); DRM = empty('drm', (0, 0, 0), BRK)
def ring(r0, r1, d0, d1, m, par, a0=0, a1=2 * math.pi, n=96):
    full = a1 - a0 > 6.28; V = [(x, r * math.cos(a), r * math.sin(a)) for a in np.linspace(a0, a1, n, endpoint=not full) for r, x in ((r0, d0), (r1, d0), (r1, d1), (r0, d1))]; F_ = [(i * 4 + j, i * 4 + (j + 1) % 4, ((i + 1) % n) * 4 + (j + 1) % 4, ((i + 1) % n) * 4 + j) for i in range(n if full else n - 1) for j in range(4)]; F_ += [] if full else [(0, 3, 2, 1), tuple(4 * (n - 1) + j for j in range(4))]; o = mesh(V, F_, m, par, 'ring', True); o.data.set_sharp_from_angle(angle=.7); return o
ring(.70, .80, -.28, .14, 'drumm', DRM); ring(.80, .84, .04, .14, 'drumm', DRM); ring(.0, .80, -.30, -.27, 'drumm', DRM); [cyl(.030, .05, (.15, .82 * math.cos(k * .5236), .82 * math.sin(k * .5236)), 'chrome', (0, P2, 0), DRM, 6, 0) for k in range(12)]
SHO = []
for s in (1, -1):
    e = empty('sho', (0, s * .10, -.52), BRK); SHO.append(e); q = empty('sq', (0, -s * .10, .52), e); a0, a1 = ((-.95, 1.05) if s > 0 else (math.pi - 1.05, math.pi + .95)); ring(.60, .675, -.16, .10, 'lin', q, a0, a1, 48); ring(.565, .60, -.16, .10, 'rodm', q, a0, a1, 48); ring(.44, .57, -.05, -.01, 'webm', q, a0 - .12 * (s > 0), a1 + .12 * (s < 0), 48); cyl(.045, .2, (-.02, s * .10, -.52), 'chrome', (0, P2, 0), BRK, 24, .006)
SPR = tube([(0.03, -.34 + .68 * k / 60, .22 + .035 * math.sin(k * 1.6)) for k in range(61)], .012, 'rodm', BRK); cyl(.20, .18, (-.12, 0, -.05), 'steel', (0, P2, 0), BRK, 40, .02)
CAM = empty('cam', (.02, 0, .50), BRK); box((.20, .13, .17), (0, 0, 0), 'chrome', .05, CAM); cyl(.040, .46, (.20, 0, 0), 'rodm', (0, P2, 0), CAM, 24, .004); box((.06, .11, .58), (.36, 0, .27), 'lyel', .03, CAM); cyl(.035, .12, (.36, 0, .50), 'chrome', (0, P2, 0), CAM, 20, .004)
CHB = empty('chb', (.38, 0, 1.02), BRK); cyl(.24, .34, (0, -.62, 0), 'cham', (P2, 0, 0), CHB, 56, .03); cyl(.24, .46, (0, -1.04, 0), 'cham', (P2, 0, 0), CHB, 56, .03); [ring_ for ring_ in ()]; [cyl(.262, .035, (0, y, 0), 'steel', (P2, 0, 0), CHB, 56, .008) for y in (-.44, -.80, -1.28)]
ROD = empty('rod', (0, 0, 0), CHB); cyl(.028, .62, (0, -.36, 0), 'rodm', (P2, 0, 0), ROD, 20, .004); cyl(.20, .03, (0, -.66, 0), 'black', (P2, 0, 0), ROD, 48, .006); AIR1 = cyl(.215, 1, (0, 0, 0), 'airb', (P2, 0, 0), CHB, 48, 0); AIR2 = cyl(.215, 1, (0, 0, 0), 'airb', (P2, 0, 0), CHB, 48, 0); ROD2 = empty('rod2', (0, 0, 0), CHB); cyl(.20, .03, (0, 0, 0), 'black', (P2, 0, 0), ROD2, 48, .006); cyl(.026, .30, (0, .15, 0), 'rodm', (P2, 0, 0), ROD2, 20, .004)
SPG = tube([(.165 * math.cos(k * .42), k / 150, .165 * math.sin(k * .42)) for k in range(151)], .020, 'sprg', CHB); PIPE = [tube([(0, y, .24), (0, y, .42), (.0, y - .1, .55), (0, y - .5, .60)], .030, 'black', CHB) for y in (-.70, -.90)]
def brake(press, air2, spin, heat):   # press 0..1 foot air, air2 0..1 air that holds the big spring back, spin = drum angle, heat 0..1
    sp = 1 - air2; on = max(press, sp); d_ = .13 * on; y2 = lerp(-1.17, -.90, sp); AIR1.hide_render = press < .03; L1 = max(.01, d_ + .02); AIR1.scale = (1, 1, L1); AIR1.location = (0, -.79 + L1 / 2, 0); ROD.location.y = -.10 + d_; ROD2.location.y = y2; L2 = max(.01, (-.82 - y2) * air2 + .001); AIR2.hide_render = air2 < .05; AIR2.scale = (1, 1, L2); AIR2.location = (0, y2 + .015 + L2 / 2, 0); SPG.scale = (1, max(.05, y2 + 1.265), 1); SPG.location.y = -1.265
    CAM.rotation_euler.x = -.26 * on + .10; [setattr(e, 'rotation_euler', (-s * .032 * on + s * .008, 0, 0)) for e, s in zip(SHO, (1, -1))]; DRM.rotation_euler.x = spin; _hd.inputs['Emission Strength'].default_value = .42 * heat ** 2; _hl.inputs['Emission Strength'].default_value = 1.5 * heat ** 2
# ---------------------------------------------------------------- the gear lever
GLV = empty('GLV', (LOT, 0, .0)); box((1.5, 1.9, .5), (-.1, 0, .25), 'sgrey', .08, GLV); cyl(.26, .10, (0, 0, .53), 'black', par=GLV, seg=48, w=.02, r2=.16); LVR = empty('lvr', (0, 0, .52), GLV); tube([(0, 0, 0), (0, 0, .5), (.02, 0, 1.0)], .028, 'chrome', LVR); ball((.02, 0, 1.08), (.13, .13, .13), 'knob', LVR, 48)
for k, (n_, x, y) in enumerate((('1', .34, -.42), ('3', .34, 0), ('5', .34, .42), ('2', -.42, -.42), ('4', -.42, 0), ('6', -.42, .42))): label(n_, .20, (.62, -.5 + k * .0, .6), (P2, 0, P2), 'white', GLV, .004) if 0 else None
SMK = []
S = [0, T[2], T[4], T[5], T[7], T[9], T[12], T[13], T[16], T[19], T[20], T[21], T[23]]
HSUN = Vector((-.52, -.50, -.62)).to_track_quat('-Z', 'Y').to_euler()
def onhill(x, y=1.62, roll=None): BUS.location = h2(x, y, 0); BUS.rotation_euler = (0, G_, 0); BUS.scale = (1, 1, 1); busroll(x if roll is None else roll)
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X = LOT
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    for q in [AUTO, STK, WIRE, SCO]: vis(q, False)
    hill = n in (1, 2, 3, 4, 5, 6, 7, 11, 12, 13); vis(HILL, hill); vis(BUS, hill); vis(BRK, n in (8, 9)); vis(GLV, n == 10); vis(PK, n in (2, 5, 6, 12, 13)); RK1.hide_render = RK2.hide_render = True
    [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False); SUN.rotation_euler = HSUN if hill else _sun[2]; people(50 if hill else 0); psgoff(hill); cutb(0)
    L = lambda p, q, lens, f=0, foc=None: look(tuple(h2(*p)), tuple(h2(*q)), lens, f or 14, tuple(h2(*foc)) if foc else None)
    if n == 1:      # rushing down towards us
        x = -16 + 9.5 * v; onhill(x); sh = .03 * math.sin(t * 31); L((x + lerp(15, 9.5, e), lerp(4.6, 5.2, e), lerp(3.4, 2.2, e) + sh), (x + lerp(1, 2.6, e), 1.3, 1.45 + sh), lerp(33, 31, e), 9, (x + 5, 1.6, 1.5))
    elif n == 2:    # she jumps out, not to escape
        x = -8 + 5.2 * v; onhill(x); j = max(0, min(1, (v - .25) / .75)); g_ = max(0, v - 1.0); px_ = x + 4.5 - .0 * j - 1.6 * min(1, g_) * 0 + (0 if g_ <= 0 else -2.4 * (1 - math.exp(-1.1 * g_))); pinki(px_ + .2, 1.62 + lerp(1.05, 2.55, j) * 1.0 - .0, lerp(.72, 0, j ** 2) + .35 * math.sin(math.pi * j), lerp(1.2, .0, ramp(v, .6, .5)), lerp(.9, 1, j) * (1 if g_ <= 0 else .9), .10 * (1 - j), 0, 0, 2.0 + v * 9)
        L((x + lerp(12.0, 10.4, e), lerp(6.1, 5.5, e), lerp(2.3, 1.9, e)), (x + lerp(4.2, 3.4, e), lerp(2.2, 2.6, e), lerp(1.35, 1.15, e)), lerp(36, 38, e), 6, (x + 4.5, 3.6, 1.2))
    elif n == 3:    # where: the long steep road
        x = -44 + 7 * v; onhill(x); L((lerp(26, 20, e), lerp(18, 15, e), lerp(13, 11, e)), (lerp(-14, -10, e), lerp(0, 1, e), lerp(1, 0, e)), 30)
    elif n == 4:    # the handbrake slows it, but it does not stop
        d_ = 6 * v - .42 * v * v * (1 if v < 6 else 1); x = -12 + d_; onhill(x); L((x + lerp(8.6, 7.0, e), lerp(5.6, 5.0, e), lerp(1.5, 1.0, e)), (x + lerp(3.0, 3.4, e), 2.4, lerp(1.35, .85, e)), lerp(31, 35, e), 6, (x + 3.4, 2.7, .8))
    elif n == 5:    # the first stone
        w0 = T[8] - a; x = -4 + 1.05 * v; onhill(x); wx = x + 3.2; tp = wx + 1.30 if v < w0 + .45 else None; pl = ramp(v, w0 + .05, .45); RK1.hide_render = False; sx = -4 + 1.05 * (w0 + .5) + 3.2 + .62
        if v < w0 - .3: pinki(lerp(x + 3.4, sx + .55, sm(v / max(.3, w0 - .3))), 3.55, 0, 0.05, .9, 0, 1, 0, v * 10); inhands(RK1)
        else: q_ = ramp(v, w0 - .3, .5); pinki(sx + .55, lerp(3.55, 3.42, q_), 0, lerp(.05, -2.35, q_), 0, pl * (1 - ramp(v, w0 + .95, .5)), 1 - ramp(v, w0 + .7, .3)); (inhands(RK1) if pl < .97 and v < w0 + .52 else None)
        if v >= w0 + .5 - .02: RK1.location = h2(max(sx, wx + .54), 2.70, .09); RK1.rotation_euler = (0, .2, .4)
        cx = sx + .1 + .25 * v; L((cx + lerp(5.6, 4.9, e), lerp(6.9, 6.2, e), lerp(1.6, 1.15, e)), (cx + .15, 2.75, lerp(.95, .68, e)), lerp(33, 37, e), 5, (sx, 2.9, .7))
    elif n == 6:    # not enough; the bigger stone from the drain
        v0 = T[8] - S[4]; x0 = -4 + 1.05 * (S[5] - S[4]); k1, k2 = T[10] - a, T[11] - a; stopx = x0 + .36 * k2; x = x0 + .36 * min(v, k2) + .03 * math.exp(-3 * max(0, v - k2)) * math.sin(9 * max(0, v - k2)); onhill(x); wx = x + 3.2; onw = wx + .54; RK1.hide_render = False; RK1.location = h2(onw + .0, 2.70, .09); RK1.rotation_euler = (0, .2 + .5 * v, .4); RK2.hide_render = False; fx = stopx + 3.2 + 1.25
        fr = stopx + 6.7; p0 = (fr + .2, 2.2); p1 = (fr, -3.15); tb = k1 + .75; tc, td = tb + .55, k2 - .35; dr_ = h2(p1[0], -3.95, -.24)
        if v < tb: q_ = sm(v / tb); pinki(lerp(p0[0], p1[0], q_), lerp(p0[1], p1[1], q_), 0, -1.57, 1 - ramp(v, tb - .2, .2), 0, 0, 0, v * 11); RK2.location = dr_
        elif v < tc: q_ = math.sin(math.pi * (v - tb) / (tc - tb)); pinki(p1[0], p1[1], 0, -1.57, 0, .95 * q_, 1, 0); (inhands(RK2) if v > (tb + tc) / 2 else setattr(RK2, 'location', dr_))
        elif v < td:
            q_ = (v - tc) / max(.3, td - tc); q_ = q_ * (1.25 - .25 * q_); c_ = min(1, q_ / .72); d_ = sm(max(0, (q_ - .72) / .28)); pinki(lerp(fr, fx, d_), lerp(-3.15, 3.35, c_) + .07 * d_, 0, lerp(1.57, 3.9, d_), .9, .08, 1, 0, v * 11); inhands(RK2)
        else:
            q_ = ramp(v, td, .32); pinki(fx, 3.42, 0, 3.93, 0, q_ * (1 - ramp(v, k2 + .35, .6)), 1 - ramp(v, k2 + .2, .4))
            if q_ < .9: inhands(RK2)
            else: RK2.location = h2(stopx + 3.2 + .64, 2.34, .14); RK2.rotation_euler = (0, .1, 1.2)
        z_ = ramp(v, tc + .2, max(.5, k2 - tc)); L((lerp(16.6, 12.2, z_), lerp(3.2, 5.9, z_), lerp(2.5, 1.35, z_)), (lerp(fr - 1.0, stopx + 3.9, z_), lerp(-1.1, 2.7, z_), lerp(.7, .62, z_)), lerp(29, 38, z_), 0)
    elif n in (7, 11, 12, 13):
        x = 0.
        if n in (12, 13): RK1.hide_render = RK2.hide_render = False; RK1.location = h2(x + 3.74, 2.70, .09); RK2.location = h2(x + 3.84, 2.34, .14); RK1.rotation_euler = (0, .2, .4); RK2.rotation_euler = (0, .1, 1.2)
        if n == 7: onhill(x); L((x + lerp(7.6, 5.6, e), lerp(5.6, 4.6, e), lerp(1.9, .75, e)), (x + lerp(3.4, 3.2, e), 2.6, lerp(1.4, .55, e)), lerp(28, 40, e), 6, (x + 3.2, 2.7, .6))
        elif n == 11: x = -18 + 3.2 * v; onhill(x); L((x + lerp(12, 10.5, e), lerp(5.5, 5.0, e), lerp(2.6, 2.0, e)), (x + 2.4, 1.5, 1.4), 31, 9, (x + 5, 1.6, 1.5))
        elif n == 12: onhill(x); pinki(x + 4.75, 3.35, 0, lerp(.35, .55, e)); L((x + lerp(9.2, 7.9, e), lerp(5.2, 4.7, e), lerp(1.15, 1.3, e)), (x + lerp(3.9, 4.25, e), 2.95, lerp(.75, 1.0, e)), lerp(34, 38, e), 4, (x + 4.7, 3.3, 1.2))
        else: onhill(x); pinki(x + 4.75, 3.35, 0, .6); L((x + lerp(8.4, 13.5, e), lerp(5.0, 6.8, e), lerp(1.5, 3.4, e)), (x + lerp(3.9, 2.2, e), lerp(2.6, 1.7, e), 1.3), lerp(33, 30, e), 0)
    elif n == 8:    # air pushes; no air: the big spring does it alone
        p1 = ramp(t, T[13] + .9, .35) * (1 - ramp(t, T[14] - .5, .3)); a2 = 1 - ramp(t, T[15] - .25, .45); sp_ = t * 5.; spn = 5 * (min(v, T[13] + .9 - a) + .25 * (1 - math.exp(-4 * max(0, v - (T[13] + .9 - a))))); brake(p1, a2, spn, 0); look((X + lerp(5.2, 4.7, e), lerp(-1.3, .5, e), lerp(2.1, 2.0, e)), (X, -.34, 1.78), 34, 7, (X + .2, -.3, 1.5)); key(X, -1, 420); fill((X + 4, 2.2, 2.6), (X, -.2, 1.5), 70, 1.5)
    elif n == 9:    # held too long: it glows, and lets go
        ht = ramp(t, T[17] - .1, 2.1); brake(1, 1, 6.5 * v, ht); look((X + lerp(4.3, 3.1, e), lerp(1.4, .2, e), lerp(1.7, 1.45, e)), (X, lerp(-.15, .0, e), lerp(1.62, 1.60, e)), lerp(35, 36, e), 6, (X + .1, .2, 1.3)); key(X, 1, lerp(420, 190, ht)); fill((X + 3, -2, 2), (X, 0, 1.2), 30, 1.5)
    else:           # the low gear
        g_ = ramp(t, a + .5, .6); LVR.rotation_euler = (lerp(.20, -.16, g_), lerp(.20, -.24, g_), 0); look((X + lerp(3.0, 2.6, e), lerp(-1.5, -.9, e), lerp(2.0, 1.85, e)), (X, 0, 1.36), 36, 5, (X, 0, 1.4)); key(X, -1, 260); fill((X + 3, 2, 2.4), (X, 0, 1), 46, 1.5)
    return info
def anchors(info): bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; w_ = lambda o, p: o.matrix_world @ Vector(p); out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, Vector(p))))] for k, p in dict(pk=w_(HIP, (0, 0, .92)), dr=w_(BUS, (4.9, .62, 2.3)), air=w_(CHB, (0, -.75, .24)), spg=w_(CHB, (0, -1.05, -.24)), drum=w_(BRK, (.1, .55, -.55)), knob=w_(LVR, (.02, 0, 1.1)), rk=tuple(RK2.location)).items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
