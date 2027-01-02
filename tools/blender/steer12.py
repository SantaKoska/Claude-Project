# Inside EP12 (the auto with a steering wheel): path-traced Cycles film. Reuses auto31.py, the kit of meter05.py and the fork, car and steering wheel of wheels02.py; new: a six-seat electric auto with a steering wheel, a handlebar rig, a geared steering rig, a two-wheel axle.
# python3 tools/blender/steer12.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 26 spoken cues of build/inside12/ev.json ("c").
import os, sys
__file__ = os.path.abspath(__file__); _D = os.path.dirname(__file__); _m5 = open(os.path.join(_D, 'meter05.py')).read().replace("'inside05'", "'inside12'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0]); _END = END
exec('M.update(green=' + open(os.path.join(_D, 'wheels02.py')).read().split('M.update(green=')[1].split('# ---------------------------------------------------------------- stools')[0]); END = _END
def key(x, y, e): fill((x + 13, y, 6.5), (x, 0, 1.1), e, 5)
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
M.update(bbody=mat('bbody', (.72, .75, .76), 0, .25, .9), bteal=mat('bteal', (.01, .30, .42), 0, .25, .9), bseat=mat('bseat', (.05, .06, .08), 0, .5, .3, .1, 40), gearS=mat('gearS', (.95, .62, .04), .2, .3, .6), gearB=mat('gearB', (.10, .42, .85), .3, .3, .6), dialm=mat('dialm', (.80, .78, .70), 0, .6, .2), rodm=mat('rodm', (.75, .76, .78), 1, .2), arrR=mat('arrR', (1, .06, .02), 0, .35, .4, emit=.5), arrG=mat('arrG', (.25, .9, .05), 0, .35, .4, emit=.5), plgr=mat('plgr', (.01, .24, .08), 0, .4, .3), plye=mat('plye', (1, .8, .05), 0, .4, .3, emit=.2), stand=mat('stand', (.06, .07, .09), 0, .35, .5), tagm=mat('tagm', (.96, .72, .03), 0, .4, .4), pain=mat('pain', (1, .03, .01), 0, .4, emit=3.2))
for k, c in enumerate(((.62, .62, .60), (.10, .24, .50), (.55, .07, .06), (.08, .34, .20), (.70, .40, .06), (.34, .12, .38))): M['sh%d' % k] = mat('sh%d' % k, c, 0, .8, 0, .2, 30)
# ---------------------------------------------------------------- the six-seat electric auto: nose to +x, 3.3 m, one front wheel, steering wheel
BIG = empty('BIG'); BGW = []
loft([(1.72, .26, .34, .62), (1.62, .44, .28, .86), (1.38, .58, .26, 1.00), (1.05, .68, .26, 1.02), (.92, .70, .26, .98)], 'bteal', BIG, p=.55, n=56)
loft([(.95, .70, .24, .44), (.2, .72, .24, .44), (-1.5, .72, .24, .44), (-1.62, .70, .26, .46)], 'bteal', BIG, p=.45); loft([(-1.30, .72, .40, .92), (-1.50, .72, .40, .96), (-1.64, .68, .42, .92)], 'bteal', BIG, p=.45)
loft([(1.18, .56, 1.80, 1.86), (1.02, .68, 1.80, 1.93), (-.2, .71, 1.81, 1.97), (-1.50, .69, 1.80, 1.93), (-1.64, .60, 1.79, 1.87)], 'bbody', BIG, p=.45)
for s in (1, -1):
    tube([(1.40, s * .55, .98), (1.24, s * .58, 1.45), (1.10, s * .62, 1.84)], .032, 'bbody', BIG); tube([(.38, s * .70, .44), (.38, s * .705, 1.1), (.36, s * .69, 1.84)], .030, 'bbody', BIG); tube([(-1.56, s * .69, .9), (-1.57, s * .69, 1.4), (-1.55, s * .67, 1.84)], .034, 'bbody', BIG); tube([(-.58, s * .70, .92), (-.58, s * .70, 1.84)], .020, 'bbody', BIG)
    box((.70, .030, .44), (-1.0, s * .705, .66), 'bteal', .02, BIG); ball((1.60, s * .30, .72), (.06, .10, .085), 'lamp', BIG); box((.03, .10, .05), (1.50, s * .47, .58), 'orange', .01, BIG); box((.05, .14, .22), (1.22, s * .80, 1.28), 'black', .03, BIG); tube([(1.28, s * .58, 1.3), (1.24, s * .76, 1.34)], .012, 'black', BIG); box((.02, .12, .16), (-1.655, s * .52, .72), 'red', .01, BIG)
box((.05, 1.14, .05), (1.13, 0, 1.80), 'bbody', .02, BIG); box((.05, 1.10, .05), (1.40, 0, .99), 'black', .02, BIG); tube([(1.42, -.05, 1.0), (1.31, -.35, 1.36)], .010, 'black', BIG); box((.34, 1.10, .16), (1.18, 0, .98), 'stand', .05, BIG); box((.02, .30, .12), (1.005, .28, 1.07), 'black', .01, BIG)
box((.012, .44, .11), (1.735, 0, .47), 'plgr', .004, BIG); label('KL 00 E 0006', .060, (1.744, 0, .47), (P2, 0, P2), 'plye', BIG, .001); im, d = im_(700, 150, (8, 60, 84)); fit(d, (350, 78), 'ELECTRIC', 110, 640, (255, 255, 255), FI); pic('elec', im, .3, .5, .3); q = sheet(.60, .13, 'elec', BIG); q.location = (1.205, 0, 1.885); box((.02, .66, .16), (1.19, 0, 1.885), 'stand', .01, BIG)
loft([(1.66, .10, .42, .50), (1.45, .13, .46, .57), (1.20, .12, .42, .54)], 'stand', BIG, p=.6, n=24)
for x, y in ((1.42, 0), (-1.12, .56), (-1.12, -.56)):
    e = empty('bw', (x, y, .235), BIG); BGW.append(e); bpy.ops.mesh.primitive_torus_add(major_radius=.172, minor_radius=.064, major_segments=48, minor_segments=14, rotation=(P2, 0, 0)); t_ = bpy.context.object; t_.data.materials.append(M['rubber']); t_.parent = e; bpy.ops.object.shade_smooth(); cyl(.13, .07, (0, 0, 0), 'steel', (P2, 0, 0), e, 40); cyl(.05, .10, (0, 0, 0), 'chrome', (P2, 0, 0), e, 24); [cyl(.016, .084, (.085 * math.cos(a), 0, .085 * math.sin(a)), 'black', (P2, 0, 0), e, 12, 0) for a in [k * 1.2566 for k in range(5)]]
SEATX = (-.38, -1.22)
for x in (.52,) + SEATX: w_ = .62 if x > 0 else 1.28; box((.44, w_, .13), (x + .04, 0, .74), 'bseat', .04, BIG); box((.11, w_, .56), (x - .20, 0, 1.06), 'bseat', .045, BIG, (0, -.12, 0)); box((.36, w_ - .08, .26), (x + .02, 0, .55), 'stand', .02, BIG)
def seated(sh, x, y, z, k, drv): e = empty('st', (x, y, z), BIG); e.scale = (k,) * 3; e['z'] = z; person(sh, 0, 0, e, drv); return e
BDRV = seated('khaki', .48, 0, .80, .86, False); SIX = [seated('sh%d' % (k % 6), SEATX[k // 3] + .0, (-.43, 0, .43)[k % 3], .805, .80, False) for k in range(6)]
# the driver's own arms on the steering wheel
for o in [q for q in BDRV.children if q.type == 'CURVE' and q.data.materials[0].name.startswith(('skin', 'khaki'))]: o['arm'] = 1
GLS = [o for o in kids(AUTO) if o.type in ('MESH', 'CURVE') and o.data.materials and o.data.materials[0] and 'glass' in o.data.materials[0].name]; PLT = [o for o in kids(AUTO) if abs(o.location.x - 1.29) < .012 and abs(o.location.z - .565) < .03]; print('glass', len(GLS), 'plates', len(PLT))
def steerwheel(par, loc, tilt, r=1.):
    a = empty('sa', loc, par); a.rotation_euler = (0, tilt, 0); w = empty('sw', (0, 0, 0), a); w.scale = (r,) * 3
    for o in SWH.children: q = o.copy(); sc.collection.objects.link(q); q.parent = w; q.matrix_parent_inverse = o.matrix_parent_inverse.copy()
    return w
BSW = steerwheel(BIG, (.925, 0, 1.13), -.62, 1.12); tube([(.94, 0, 1.11), (1.15, 0, .80)], .024, 'black', BIG)
SKN = [o for o in BDRV.children if (o.type == 'CURVE' and min(p.co.z for s_ in o.data.splines for p in s_.points) > .0 and abs(max(p.co.x for s_ in o.data.splines for p in s_.points) - .34) < .03) or (o.type == 'MESH' and abs(o.location.x - .34) < .01 and abs(o.location.z - .06) < .02)]
for o in SKN: bpy.data.objects.remove(o)
HND = [empty('hn', (0, 0, 0), BIG) for _ in (0, 1)]; [ball((0, 0, 0), (.042, .034, .036), 'skin', h) for h in HND]; FARM = []
for s in (1, -1): c_ = tube([(0, 0, 0), (.1, 0, 0), (.2, 0, 0)], .031, 'skin', BIG, .8); FARM.append(c_)
def bigsteer(a):   # steering wheel angle; hands and forearms follow a little
    BSW.rotation_euler.z = a; bpy.context.view_layer.update(); IV = BIG.matrix_world.inverted(); g = .5 * math.sin(a)
    for k, s in enumerate((1, -1)):
        q = BSW.parent; th = s * P2 + g; h = IV @ (q.matrix_world @ Vector((.215 * math.cos(th), .215 * math.sin(th), .03))); HND[k].location = h; el = Vector((.48 + .15 * .86, s * .235, .80 + .17)); pts = [el, (el + h) / 2 + Vector((0, s * .02, -.01)), h]
        sp = FARM[k].data.splines[0]; P_ = sp.points if sp.type != 'BEZIER' else sp.bezier_points; n_ = len(P_)
        for i, p in enumerate(P_): v = el.lerp(h, i / (n_ - 1)); p.co = (v.x, v.y, v.z, 1) if sp.type != 'BEZIER' else v
def bigat(x, y, z=0., rz=0., roll_=0., st=0.): BIG.location = (x, y, z); BIG.rotation_euler = (0, 0, rz); [setattr(e, 'rotation_euler', (0, roll_ / .235, 0)) for e in BGW]; BGW[0].rotation_euler.z = st
# ---------------------------------------------------------------- the two rigs on the lot: a front wheel three times life size
def gear(r, n, h, m, par, loc=(0, 0, 0), hole=0):
    V = []; F = []; N = n * 4
    for z in (-h / 2, h / 2):
        for i in range(N): a = 2 * math.pi * (i + .5) / N; rr = r * (1 if i % 4 in (1, 2) else 1) + (.030 if i % 4 in (1, 2) else -.030); V.append((rr * math.cos(a), rr * math.sin(a), z))
    F = [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)] + [tuple(range(N, 2 * N)), tuple(reversed(range(N)))]; me = bpy.data.meshes.new('gr'); me.from_pydata(V, [], F); o = add(me, m, 'gear', par); o.location = loc; b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .008; b_.segments = 2; b_.limit_method = 'ANGLE'; return o
def frontwheel(par, top):   # fork and wheel turning about the z axis of par
    bpy.ops.mesh.primitive_torus_add(major_radius=.34, minor_radius=.115, major_segments=72, minor_segments=20, rotation=(P2, 0, 0)); t_ = bpy.context.object; t_.data.materials.append(M['rubber']); t_.parent = par; t_.location = (0, 0, .46); bpy.ops.object.shade_smooth(); cyl(.25, .13, (0, 0, .46), 'steel', (P2, 0, 0), par, 48); cyl(.07, .36, (0, 0, .46), 'chrome', (P2, 0, 0), par, 30)
    [cyl(.028, .17, (.16 * math.cos(a), 0, .46 + .16 * math.sin(a)), 'black', (P2, 0, 0), par, 16, 0) for a in [k * 1.2566 for k in range(5)]]; [tube([(0, s * .17, .46), (0, s * .19, .80), (0, s * .10, 1.02), (0, 0, 1.06)], .034, 'rodm', par) for s in (1, -1)]; cyl(.045, top - 1.02, (0, 0, (top + 1.02) / 2), 'rodm', par=par, seg=28, w=0)
def dial(par): cyl(.98, .03, (0, 0, .012), 'dialm', par=par, seg=96, w=.006); [box((.10 if k % 3 else .17, .018, .006), ((.90 if k % 3 else .865) * math.cos(a), (.90 if k % 3 else .865) * math.sin(a), .030), 'black', .001, par, (0, 0, a)) for k, a in [(k, k * math.pi / 18) for k in range(-9, 10)]]
def point(par, z, L_, m): box((L_, .035, .02), (L_ / 2, 0, z), m, .004, par); c_ = cyl(.055, .14, (L_ + .05, 0, z), m, (0, P2, 0), par, 24, 0, r2=.001)
def arrow(m, par): e = empty('arw', (0, 0, 0), par); cyl(.05, .50, (0, 0, .25), m, (0, 0, 0), e, 24, .004); cyl(.12, .22, (0, 0, .60), m, (0, 0, 0), e, 32, 0, r2=.002); return e
def bracket(par, z): box((.10, .10, z + .05), (-1.10, 0, (z + .05) / 2), 'stand', .01, par); box((1.10, .09, .07), (-.55, 0, z), 'stand', .01, par); cyl(.10, .13, (0, 0, z), 'stand', par=par, seg=36, w=.01); box((.5, .7, .05), (-1.10, 0, .025), 'stand', .01, par)
RA = empty('RA'); dial(RA); bracket(RA, 1.22); STA = empty('sta', (0, 0, 0), RA); frontwheel(STA, 1.62); point(STA, .045, .66, 'arrR'); HB = empty('hb', (0, 0, 1.62), STA); tube([(-.24, -.66, .02), (-.05, -.36, .06), (0, 0, 0), (-.05, .36, .06), (-.24, .66, .02)], .030, 'chrome', HB); [(tube([(-.14, s * .50, .045), (-.245, s * .68, .018)], .046, 'rubber', HB), ball((.02, s * .05, .03), (.05, .05, .05), 'chrome', HB)) for s in (1, -1)]; ARA = [arrow('arrR', HB) for _ in (0, 1)]
RB = empty('RB'); dial(RB); bracket(RB, 1.14); STB = empty('stb', (0, 0, 0), RB); frontwheel(STB, 1.44); point(STB, .045, .66, 'arrR'); gear(.50, 42, .09, 'gearB', STB, (0, 0, 1.44)); cyl(.10, .14, (0, 0, 1.44), 'rodm', par=STB, seg=30)
SHB = empty('shb', (.625, 0, 0), RB); gear(.125, 10, .12, 'gearS', SHB, (0, 0, 1.44)); cyl(.035, .84, (0, 0, 1.76), 'rodm', par=SHB, seg=24, w=0); RBW = steerwheel(SHB, (0, 0, 2.17), 0, 1.9); ARB = arrow('arrG', RBW); RB_GR = 42 / 10
def rigA(a, show_=False): STA.rotation_euler.z = a; [vis(e, show_) for e in ARA]
def rigB(a, show_=False): STB.rotation_euler.z = a; SHB.rotation_euler.z = -a * RB_GR; vis(ARB, show_)
for k, s in enumerate((1, -1)): ARA[k].location = (-.245, s * .68, .02); ARA[k].rotation_euler = (0, s * P2, 0) if 0 else (0, P2 if s < 0 else -P2, 0)
ARB.location = (0, -.20, .01); ARB.scale = (.16,) * 3; ARB.rotation_euler = (0, P2, 0)
# the front of a car: two wheels, a cross rod, a rack and a steering wheel
AX = empty('AX'); AXW = []
for s in (1, -1): e = empty('axw', (0, s * .74, .33), AX); AXW.append(e); cyl(.33, .22, (0, 0, 0), 'rubber', (P2, 0, 0), e, 64, .05); cyl(.21, .235, (0, 0, 0), 'steel', (P2, 0, 0), e, 48, .01); cyl(.06, .25, (0, 0, 0), 'chrome', (P2, 0, 0), e, 24); [cyl(.030, .245, (.13 * math.cos(a), 0, .13 * math.sin(a)), 'black', (P2, 0, 0), e, 16, 0) for a in [k * 1.2566 for k in range(5)]]; tube([(0, -s * .10, 0), (-.24, -s * .13, 0)], .024, 'rodm', e)
box((.10, 1.10, .08), (0, 0, .33), 'stand', .02, AX); RACK = empty('rack', (-.25, 0, .33), AX); cyl(.024, 1.26, (0, 0, 0), 'gearS', (P2, 0, 0), RACK, 24, .002); box((.10, .44, .10), (-.25, 0, .33), 'stand', .02, AX); tube([(-.27, .0, .38), (-.55, .18, .78), (-.72, .24, 1.02)], .022, 'rodm', AX); AXS = steerwheel(AX, (-.73, .24, 1.03), -.75, 1.05)
def axle(a): [setattr(e, 'rotation_euler', (0, 0, a)) for e in AXW]; RACK.location.y = .24 * math.sin(a); AXS.rotation_euler.z = a * 6
# price tag
TAG = empty('TAG'); box((.07, 1.50, .52), (0, 0, 0), 'tagm', .05, TAG); im, d = im_(1400, 460, (246, 190, 14)); fit(d, (700, 245), '₹6.5 ലക്ഷം', 230, 1280, (18, 20, 26), ML) if 'ML' in globals() else fit(d, (700, 245), '₹6,50,000', 230, 1280, (18, 20, 26), FI); pic('tagp', im, .4, .3, .2); q = sheet(1.38, .45, 'tagp', TAG); q.location = (.040, 0, 0)
# walls of the lane, shoulder marks
LANE = empty('LANE'); [(box((9, .30, 1.1), (0, s * 3.55, .55), 'laterite', .03, LANE), box((9, .40, .09), (0, s * 3.55, 1.13), 'laterite', .02, LANE)) for s in (1, -1)]
PAIN = [ball((.03, s * .205, .70 + .40), (.075, .065, .075), 'pain', AUTO) for s in (1, -1)]
S = [0, T[2], T[3], T[6], T[8], T[10], T[11], T[14], T[18], T[20], T[22], T[24]]
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X = LOT
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    for q in [STK, WIRE, LOAD, CAR, SWH, TAG, LANE, AX, RA, RB, BIG, AUTO]: vis(q, False)
    [setattr(o, 'hide_render', True) for o in ARC1 + ARC2 + PAIN]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False); FORK.rotation_euler.z = 0
    def auto(on=True): vis(AUTO, True); vis(LOAD, False); vis(STK, False); vis(WIRE, False); [setattr(o, 'hide_render', True) for o in kids(AUTO) if o.get('dead')]; [setattr(o, 'hide_render', True) for o in PAIN]; D40.hide_render = True; HLAMP.hide_render = True; [setattr(o, 'hide_render', True) for o in GLS]
    def big(six=True): vis(BIG, True); [vis(e_, bool(six)) for e_ in SIX]
    if n == 1:      # through the open front: hands on a steering wheel, in an auto
        x = -30 + 5 * v; w = .9 * math.sin(v * 1.5 + .4); big(False); bigat(x, -1.4, .004 * math.sin(x * 7), 0, x, .12 * math.sin(v * 1.5 + .4)); bigsteer(w); look((x + lerp(2.5, 2.9, e), -1.4 + lerp(-.42, -1.25, e), lerp(1.74, 1.64, e)), (x + .72, -1.4, lerp(1.20, 1.20, e)), lerp(34, 32, e), 5, (x + .9, -1.4, 1.15)); fill((x + 4, -4, 2.6), (x + .7, -1.4, 1.1), 130, 1.5)
    elif n == 2:    # the whole vehicle
        x = -14 + 5 * v; big(True); bigat(x, -1.4, .004 * math.sin(x * 7), 0, x, 0); bigsteer(.1 * math.sin(v * 2)); look((x + lerp(4.6, 4.9, e), lerp(-5.2, -4.4, e), lerp(1.5, 1.4, e)), (x + .1, -1.4, 1.12), lerp(37, 36, e), 6, (x + 1, -1.9, 1)); fill((x + 6, -6, 3.5), (x, -1.4, 1), 170, 3)
    elif n == 3:    # six seats, the price
        big(True); bigat(X, 0); bigsteer(0)
        for k, e_ in enumerate(SIX): q = t - (T[4] - .1 + k * .14); vis(e_, q > 0); e_.location.z = e_['z'] + .9 * (1 - min(1, max(0, q) / .2)) ** 2
        g = t - T[5] + .05; vis(TAG, g > 0); TAG.location = (X + 1.15, -1.35, lerp(.1, .52, min(1, bounce(g)))); TAG.rotation_euler = (0, 0, -.62); TAG.scale = (1, 1, max(.02, bounce(g))); look((X + lerp(4.4, 4.9, e), lerp(-5.6, -4.9, e), lerp(2.1, 1.75, e)), (X - .05, lerp(-.1, -.3, e), 1.15), 37, 7, (X, -.6, 1)); key(X, -2, 420); fill((X + 3, -6, 3), (X - .6, 0, 1), 130, 2)
    elif n == 4:    # ours: still the handle
        x = -20 + 4 * v; auto(); AUTO.location = (x, -1.4, .004 * math.sin(x * 9)); [setattr(e_, 'rotation_euler', (0, x / .205, 0)) for e_ in WHEELS]; z_ = ramp(t, T[7] - .9, 1.0); look((x + lerp(4.4, 2.5, z_), -1.4 + lerp(-2.6, -1.05, z_), lerp(1.35, 1.62, z_)), (x + lerp(.15, .50, z_), -1.4, lerp(1.10, 1.04, z_)), lerp(36, 37, z_), 5, (x + .6, -1.5, 1.05)); fill((x + 4, -4.4, 2.6), (x + .4, -1.4, 1.0), 130, 1.5)
    elif n == 5:    # handle and wheel, one to one
        q = t - T[9] + .15; an = 0 if q < 0 else .62 * math.sin(q * 2.2) * min(1, q * 3); vis(RA, True); RA.location = (X, 0, 0); rigA(an + .10 * math.sin(v * 2) * (q < 0)); look((X + lerp(4.3, 3.9, e), lerp(-1.9, -.6, e), lerp(2.5, 2.9, e)), (X - .1, 0, 1.06), 37, 7, (X, 0, 1.1)); key(X, -1, 380); fill((X + 3, 3, 3), (X, 0, 1), 60, 1.5)
    elif n == 6:    # a quick turn in a narrow lane
        vis(LANE, True); LANE.location = (X, 0, 0); auto(); th = lerp(-1.75, 1.45, e); R_ = 2.05; AUTO.location = (X + .2 + R_ * math.cos(th), R_ * math.sin(th), 0); AUTO.rotation_euler = (0, 0, th + P2); FORK.rotation_euler.z = WHEELS[0].rotation_euler.z = .50; [setattr(e_.rotation_euler, 'y', th * 2.05 / .205) for e_ in WHEELS]; look((X + lerp(8.6, 7.9, e), lerp(-.9, .6, e), lerp(8.6, 7.9, e)), (X + .7, 0, .3), 27, 11, (X + 2, 0, .6))
    elif n == 7:    # all the force comes from the arms; the shoulders
        auto(); AUTO.location = (X, 0, 0); AUTO.rotation_euler = (0, 0, 0); [setattr(e_, 'rotation_euler', (0, 0, 0)) for e_ in WHEELS]; p_ = ramp(t, T[13] - .15, .3); w = math.sin(v * 2.4) * .16 * (1 - p_); FORK.rotation_euler.z = WHEELS[0].rotation_euler.z = w
        for o in PAIN: o.hide_render = p_ < .05; o.scale = [q_ * (1 + .22 * math.sin(t * 9)) * max(.05, p_) for q_ in (.075, .065, .075)]
        z_ = ramp(t, T[12] - .3, 1.2); look((X + lerp(3.5, 2.55, z_), lerp(-1.9, -1.0, z_), lerp(1.45, 1.72, z_)), (X + lerp(.35, .12, z_), 0, lerp(1.02, 1.12, z_)), lerp(36, 36, z_), 5, (X + .2, -.2, 1.1)); key(X, -2, 260); fill((X + 3, -3, 2.4), (X, 0, 1.1), 90, 1.5)
    elif n == 8:    # the steering wheel: a small gear turns a big one
        vis(RB, True); RB.location = (X, 0, 0); q = t - T[16] + .1; an = .05 * math.sin(v) if q < 0 else -.02 + .72 * sm(min(1, q / max(.8, T[17] + .6 - T[16]))); rigB(an, t > T[17] - .05); z_ = ramp(t, T[15] - .2, .9) * (1 - ramp(t, T[16] - .3, .7)); look((X + lerp(4.5, 2.9, z_), lerp(-1.9, -1.2, z_), lerp(3.0, 2.5, z_)), (X + lerp(.05, .32, z_), 0, lerp(1.24, 1.46, z_)), 37, 7, (X + .5, 0, 1.45)); key(X, -1, 380); fill((X + 3, 3, 3), (X, 0, 1.3), 60, 1.5)
    elif n == 9:    # a car has two front wheels
        vis(AX, True); AX.location = (X, 0, 0); axle(.42 * math.sin(v * 1.9)); look((X + lerp(4.3, 3.7, e), lerp(-1.6, 1.0, e), lerp(1.9, 1.6, e)), (X - .15, 0, .60), 36, 7, (X, 0, .5)); key(X, -1, 380); fill((X + 3, 3, 2.4), (X, 0, .6), 60, 1.5)
    elif n == 10:   # an auto has one: a handle is enough
        vis(RA, True); RA.location = (X, 0, 0); rigA(.45 * math.sin(v * 2.4)); look((X + lerp(4.4, 4.0, e), lerp(1.4, .2, e), lerp(1.7, 2.1, e)), (X - .1, 0, 1.0), 37, 7, (X, 0, 1)); key(X, 1, 380); fill((X + 3, -3, 3), (X, 0, 1), 60, 1.5)
    elif n == 11:   # the Italian one: the buyer chose
        vis(RA, True); vis(RB, True); RA.scale = RB.scale = (1, 1, 1); g = t - T[23] + .1; RA.location = (X, -1.25, 0); RB.location = (X, 1.25, 0); rigA(.40 * math.sin(v * 2.2)); rigB(.30 * math.sin(v * 2.2)); auto(); vis(LOAD, True); vis(CAN, False); vis(RSEAT, False); [setattr(o, 'hide_render', True) for o in list(PASS) + PLT]; AUTO.location = (X - 2.6, 0, .0); AUTO.rotation_euler = (0, 0, lerp(-.5, .35, e)); [setattr(e_, 'rotation_euler', (0, 0, 0)) for e_ in WHEELS]; look((X + lerp(7.6, 7.0, e), lerp(-1.2, .8, e), lerp(3.0, 2.7, e)), (X, 0, 1.25), 34, 11, (X, 0, 1.2)); key(X, -1, 430)
    else:           # which one?
        x = -24 + 4 * v; auto(); AUTO.location = (x, -1.05, 0); AUTO.rotation_euler = (0, 0, 0); [setattr(e_, 'rotation_euler', (0, x / .205, 0)) for e_ in WHEELS]; big(True); bigat(x - .35, 1.05, 0, 0, x); bigsteer(.3 * math.sin(v * 2)); look((x + lerp(6.2, 5.6, e), lerp(-.5, .4, e), lerp(1.7, 1.5, e)), (x + .4, 0, 1.22), 33, 7, (x + 1, 0, 1)); fill((x + 6, -4, 3), (x, 0, 1), 170, 3)
    return info
def anchors(info): bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; w_ = lambda o, p: o.matrix_world @ Vector(p); out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, Vector(p))))] for k, p in dict(sw=w_(BSW, (0, 0, 0)), hb=w_(HB, (-.2, .6, 0)), whl=w_(STA, (.3, 0, .45)), gs=w_(SHB, (0, 0, 1.44)), gb=w_(STB, (-.2, -.45, 1.44)), rsw=w_(RBW, (0, 0, 0)), sh=w_(AUTO, (.03, -.2, 1.1)), w1=w_(AXW[0], (0, 0, 0)), w2=w_(AXW[1], (0, 0, 0)), am=w_(RA, (0, 0, 1.7)), bm=w_(RB, (.6, 0, 2.2))).items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
