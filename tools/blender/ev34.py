# Split EP34 (diesel or electric auto): path-traced Cycles film. Reuses the auto, the road and the lot of auto31.py and the kit of meter05.py.
# python3 tools/blender/ev34.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 25 spoken cues of build/split34/ev.json ("c"), so a new voice take only needs new cue times.
import os, sys
__file__ = os.path.abspath(__file__); _m5 = open(os.path.join(os.path.dirname(__file__), 'meter05.py')).read().replace("'inside05'", "'split34'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0])
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
def pop(e, u, sx=True): g = max(.02, bounce(u)) if u > 0 else .02; vis(e, u > 0); e.scale = (1, 1, g)
M.update(ebody=mat('ebody', (.010, .20, .115), 0, .25, .9), etop=mat('etop', (.78, .80, .78), 0, .38, .35, .06, 60), plateg=mat('plateg', (.01, .22, .07), 0, .4, .3), platey=mat('platey', (1, .78, .05), 0, .4, .3, emit=.15), cellm=mat('cellm', (.02, .30, .62), .25, .32, .5), copper=mat('copper', (.95, .42, .18), 1, .25), board=mat('board', (.01, .16, .06), 0, .4, .5), glow=mat('glow', (.10, 1, .35), 0, .3, emit=5),
         plinth=mat('plinth', (.62, .60, .55), 0, .75, .05, .35, 20), greenp=mat('greenp', (.02, .36, .12), 0, .4, .4), orangep=mat('orangep', (.90, .28, .02), 0, .38, .4), cream=mat('cream', (.80, .77, .68), 0, .45, .3, .05, 40), rubberc=mat('rubberc', (.015, .015, .017), 0, .6, .1))
GRNc, ORAc = (34, 150, 78), (255, 140, 30)
# ---------------------------------------------------------------- the electric auto: the same body, white and green, green plate, no engine, a battery under the seat
EAUTO = empty('EAUTO'); MAP = {AUTO: EAUTO}; ESKIN = []; SRC = kids(AUTO)
for o in SRC:
    q = o.copy(); q.data = o.data.copy() if o.data else None; sc.collection.objects.link(q); MAP[o] = q
for o in SRC: q = MAP[o]; q.parent = MAP.get(o.parent, EAUTO); q.matrix_parent_inverse = o.matrix_parent_inverse.copy()
for o in list(AUTO.children):
    q = MAP[o]
    if o.type not in ('MESH', 'CURVE', 'FONT') or not q.data.materials: continue
    m = q.data.materials[0].name if q.data.materials[0] else ''; D = sorted(o.dimensions)
    if m == 'yellow': q.data.materials[0] = M['plateg'] if D[2] < .47 and D[1] < .12 else M['etop']
    elif m == 'black' and o.type == 'FONT': q.data.materials[0] = M['platey']
    elif m == 'black' and o.type == 'MESH' and D[2] > .44 and abs(o.location.z - .34) > .01 and abs(o.location.z - .50) > .01: q.data.materials[0] = M['ebody']
    if o.type == 'MESH' and not o.get('dead') and q.data.materials[0].name in ('ebody', 'etop') and D[2] > .44: ESKIN.append((q, q.data.materials[0]))
    if (o.location - Vector((-.78, 0, .54))).length < .01: q.location.z = .635; q.scale = (1, 1, .45)
EDEAD = [q for o, q in MAP.items() if o.get('dead') or o in kids(STK) + [STK] + kids(WIRE) + [WIRE]]; ADEAD = [o for o in MAP if MAP[o] in EDEAD]; EWH = [MAP[e] for e in WHEELS]; EPASS = [MAP[o] for o in PASS]; EDRV = [MAP[o] for o in DRIVER]
label('EV', .15, (.95, -.445, .78), (P2, 0, -.34 + .0), 'platey', EAUTO, .002) if 0 else None
xray('xe', (.55, .92, .75)); xray('xw', (.90, .95, .95))
def eghost(on): [o.data.materials.__setitem__(0, (M['xe'] if m.name == 'ebody' else M['xw']) if on else m) for o, m in ESKIN]
PK = empty('pack', (-.78, 0, .385), EAUTO); TRAY = empty('tray', (0, 0, 0), PK); box((.60, .92, .05), (0, 0, .0), 'steel', .012, TRAY); [box((.03, .92, .10), (s * .285, 0, .05), 'steel', .01, TRAY) for s in (-1, 1)]; [box((.60, .03, .10), (0, s * .445, .05), 'steel', .01, TRAY) for s in (-1, 1)]
CELLS = []
for i in range(4):
    for j in range(6): e = empty('cell', (0, 0, 0), PK); box((.118, .128, .15), (0, 0, .075), 'cellm', .012, e); [cyl(.016, .012, (s * .032, 0, .156), 'copper', par=e, seg=20, w=.002) for s in (-1, 1)]; CELLS.append((e, (i - 1.5) * .130, (j - 2.5) * .140))
BMS = empty('bms', (0, 0, 0), PK); box((.30, .46, .014), (0, 0, 0), 'board', .004, BMS); [box((.05, .05, .022), ((i - 1) * .09, (j - 1.5) * .10, .015), 'black', .004, BMS) for i in range(3) for j in range(4)]; LID = empty('lid', (0, 0, 0), PK); box((.62, .94, .045), (0, 0, 0), 'case', .018, LID); [box((.50, .02, .018), (0, (k - 2) * .17, .026), 'bez', .005, LID) for k in range(5)]; box((.05, .16, .035), (.32, .30, -.03), 'orangep', .01, LID)
def pack(p, out):   # p: 0 closed .. 1 taken apart; out: lifted out of the auto, towards the camera side
    PK.location = Vector((-.78, 0, .385)).lerp(Vector((-.40, -1.62, .86)), out) + Vector((0, 0, .55 * math.sin(math.pi * out))); PK.rotation_euler = (0, 0, 0); q = sm(p); TRAY.location = (0, 0, -.30 * q); LID.location = (0, 0, .225 + .62 * q); BMS.location = (0, 0, .19 + .36 * q)
    for k, (e, x, y) in enumerate(CELLS): e.location = (x * (1 + .45 * q), y * (1 + .34 * q), .026 + .02 * q * math.sin(k * 1.7))
def drv(E_, W_, x, y, gx=0.): E_.location = (x + gx, y, .004 * math.sin(x * 9)); E_.rotation_euler = (.004 * math.sin(x * 5), .003 * math.sin(x * 7), 0); [setattr(e, 'rotation_euler', (0, x / .205, 0)) for e in W_]
def key(x, y, e): fill((x + 13, y, 6.5), (x, 0, 1.1), e, 5)
def park(E_, W_, x, y, rz=0., z=0.): E_.location = (LOT + x, y, z); E_.rotation_euler = (0, 0, rz); [setattr(e, 'rotation_euler', (0, 0, 0)) for e in W_]
# ---------------------------------------------------------------- printed blocks: (width, height, depth, big line, small line, colours)
def block(name, w, h, d_, s1, s2, bg_, fg, side, z1=None, mal2=True, par=None, emit=.14):
    k = 420 if max(w, h) < 1.6 else 300; im, d = im_(int(w * k), int(h * k), bg_); W_, H_ = im.size; d.rounded_rectangle([10, 10, W_ - 10, H_ - 10], 22, outline=tuple(int(q * .78) for q in bg_), width=7)
    if s2: fit(d, (W_ / 2, H_ * .38), s1, int(z1 or H_ * .5), W_ * .88, fg, FI); fit(d, (W_ / 2, H_ * .78), s2, int(H_ * .24), W_ * .86, fg, FB)
    else: fit(d, (W_ / 2, H_ * .51), s1, int(z1 or H_ * .62), W_ * .86, fg, FI)
    pic(name, im, .4, .3, emit); return panel(w, h, d_, name, side, par, .025)
HB = .118; BD = block('bd', .62, 11.2 * HB, .5, '₹11', 'ഡീസൽ', YELc, INKc, 'yellow'); BE_ = block('be', .62, 2.5 * HB + .08, .5, '₹2.50', None, GRNc, (255, 255, 255), 'greenp')
B290 = [block('b290', 1.55, .78, .6, '₹290', None, LIMc, INKc, 'limep') for _ in range(1)]; B290 += [panel(1.55, .78, .6, 'b290', 'limep', None, .025) for _ in range(6)]
# ---------------------------------------------------------------- the can, the meter with its plug
CAN = empty('can'); box((.34, .74, .88), (0, 0, .44), 'redp', .07, CAN); tube([(0, -.18, .86), (0, -.18, 1.0), (0, .12, 1.0), (0, .12, .86)], .030, 'redp', CAN); cyl(.075, .10, (0, .27, .92), 'black', (.25, 0, 0), CAN, 32, .012); im, d = im_(600, 460, WHT); tx(d, (300, 170), '₹370', 205, INKc); fit(d, (300, 365), 'ഡീസൽ · 100 km', 92, 540, REDc); pic('canp', im, .4, .3, .1); q = sheet(.60, .46, 'canp', CAN); q.location = (.174, 0, .20)
PLG = empty('plg'); box((.20, .74, .88), (0, 0, .44), 'cream', .05, PLG); im, d = im_(600, 460, (16, 92, 48)); tx(d, (300, 170), '₹80', 225, (255, 255, 255)); fit(d, (300, 365), 'കറന്റ് · 100 km', 92, 540, LIMc); pic('plgp', im, .4, .3, .14); q = sheet(.60, .46, 'plgp', PLG); q.location = (.104, 0, .35); cyl(.085, .05, (.10, .0, .18), 'black', (0, P2, 0), PLG, 40, .008); cyl(.06, .15, (.19, 0, .18), 'rubberc', (0, P2, 0), PLG, 32, .015); tube([(.26, 0, .18), (.42, 0, .16), (.50, .10, .03), (.46, .42, .022), (.10, .72, .022), (-.5, .8, .022), (-1.6, .9, .022)], .022, 'rubberc', PLG); ball((.108, .28, .24), (.012, .022, .022), 'glow', PLG, 20)
# ---------------------------------------------------------------- price plinths: height = price (0.38 m a lakh)
PH = .38; PL1 = empty('pl1'); box((3.1, 1.62, 2.16 * PH), (0, 0, 1.08 * PH), 'plinth', .03, PL1); PL2 = empty('pl2'); box((3.1, 1.62, 2.16 * PH), (0, 0, 1.08 * PH), 'plinth', .03, PL2); q = block('p1', 1.5, .62, .05, '₹2.2 ലക്ഷം', None, WHT, INKc, 'paper', None, par=PL1); q.location = (1.60, 0, .10); q = panel(1.5, .62, .05, 'p1', 'paper', PL2); q.location = (1.60, 0, .10)
for k_, o_ in (('p1', 0),):   # Malayalam needs the Malayalam font
    im, d = im_(630, 260, WHT); fit(d, (315, 135), '₹2.2 ലക്ഷം', 150, 560, INKc, FB); im.save(os.path.join(B5, 'tex_p1.png')); [setattr(n_, 'image', bpy.data.images.load(os.path.join(B5, 'tex_p1.png'))) for n_ in M['p1'].node_tree.nodes if n_.type == 'TEX_IMAGE']
EXH = 1.34 * PH; EXT = empty('ext'); box((3.1, 1.62, EXH), (0, 0, EXH / 2), 'redp', .03, EXT); im, d = im_(680, 200, REDc); fit(d, (340, 105), '+ ₹1 ലക്ഷം', 150, 620, (255, 255, 255), FB); pic('extp', im, .4, .3, .2); q = sheet(1.56, .458, 'extp', EXT); q.location = (1.556, 0, .026)
# ---------------------------------------------------------------- pump, clock, charging pole
PMP = empty('pmp'); box((.62, 1.0, 1.95), (0, 0, .975), 'cream', .05, PMP); box((.64, 1.02, .26), (0, 0, 1.80), 'redp', .04, PMP); box((.64, 1.02, .22), (0, 0, .13), 'case', .03, PMP); im, d = im_(840, 560, (10, 14, 16)); tx(d, (420, 120), 'DIESEL', 110, (255, 180, 40)); tx(d, (420, 350), '₹104.15', 180, (255, 90, 50)); tx(d, (420, 500), '1 L', 84, (200, 205, 210)); pic('pmps', im, .15, .8, 1.1); q = sheet(.80, .53, 'pmps', PMP); q.location = (.318, 0, 1.04); HOSE = None
NZ = empty('nz'); tube([(0, 0, 0), (-.10, .0, .02), (-.20, 0, -.05)], .016, 'chrome', NZ); box((.20, .05, .06), (.10, 0, .0), 'case', .015, NZ); tube([(.03, 0, -.03), (.05, 0, -.11), (.17, 0, -.11), (.20, 0, -.03)], .010, 'black', NZ)
CLK = empty('clk'); cyl(.62, .12, (0, 0, 0), 'case', (0, P2, 0), CLK, 72, .02); cyl(.56, .125, (.006, 0, 0), 'etop', (0, P2, 0), CLK, 72, .006); [box((.012, .030 if k % 3 else .045, .07 if k % 3 else .12), (.072, .47 * math.sin(k * math.pi / 6), .47 * math.cos(k * math.pi / 6)), 'black', .003, CLK, (-k * math.pi / 6, 0, 0)) for k in range(12)]
HM, HH = empty('hm', (.080, 0, 0), CLK), empty('hh', (.090, 0, 0), CLK); box((.012, .034, .46), (0, 0, .20), 'black', .004, HM); box((.012, .046, .30), (0, 0, .12), 'redp', .004, HH); cyl(.035, .05, (.085, 0, 0), 'redp', (0, P2, 0), CLK, 32, .005); WED = [box((.004, .060, .36), (.071, .18 * math.sin(a_), .18 * math.cos(a_)), 'limep', 0, CLK, (-a_, 0, 0)) for a_ in [math.radians(3 + 6 * k) for k in range(5)]]
POL = empty('pol'); cyl(.085, 7, (0, 0, 3.5), 'plinth', par=POL, r2=.065, w=0); box((.20, .36, .52), (.16, 0, 1.35), 'ebody', .04, POL); box((.012, .24, .10), (.264, 0, 1.47), 'glow', .004, POL); label('EV', .17, (.266, 0, 1.28), (P2, 0, P2), 'platey', POL, .004)
CPT = [Vector(p) for p in ((.28, 0, 1.12), (.50, .05, .80), (.62, .25, .28), (.70, .62, .10), (.72, 1.0, .22), (.66, 1.34, .48), (.60, 1.50, .66))]; CBL = tube(CPT, .022, 'rubberc', POL); CP = [ball((0, 0, 0), (.055,) * 3, 'glow', POL, 20) for _ in range(6)]
def along2(P_, u):
    L_ = [(b - a).length for a, b in zip(P_, P_[1:])]; s_ = max(0., min(.9999, u)) * sum(L_)
    for i, q in enumerate(L_):
        if s_ <= q: return P_[i].lerp(P_[i + 1], s_ / q)
        s_ -= q
    return P_[-1]
# ---------------------------------------------------------------- the extra money on the roof, and the road signs it is paid back along
im, d = im_(520, 240, REDc); tx(d, (260, 122), '₹20,000', 112, (255, 255, 255)); pic('brk', im, .4, .3, .2); BRK = []
for k in range(6): e = empty('brk', (0, 0, 0), EAUTO); q = panel(.66, .30, .62, 'brk', 'redp', e, .02); q.rotation_euler = (0, 0, -P2); q.location = (0, -.31, 0); BRK.append(e)
def signs(L, tag): 
    R_ = []
    for k, s in enumerate(L):
        im, d = im_(760, 460, LIMc if k < len(L) - 1 else YELc); n_, u_ = s.split(' '); tx(d, (380, 165), n_, 270, INKc); fit(d, (380, 365), u_, 150, 660, INKc, FB); pic('%s%d' % (tag, k), im, .4, .3, .2); e = empty('sg'); q = panel(2.3, 1.39, .14, '%s%d' % (tag, k), 'limep' if k < len(L) - 1 else 'yellow', e, .02); q.rotation_euler = (0, 0, -P2); q.location = (0, 0, 2.35); cyl(.04, 2.35, (0, .07, 1.17), 'steel', par=e, seg=20, w=0); R_.append(e)
    return R_
SG1, SG2 = signs(['6 മാസം', '12 മാസം', '18 മാസം'], 'm'), signs(['1 വർഷം', '2 വർഷം', '3 വർഷം'], 'y')
def bricks(x01):   # x01: how much of the extra price has been earned back, 0..1
    for k, e in enumerate(BRK):
        j = 5 - k; g = min(1, max(0, x01 * 6 - (5 - k))); e.location = (-.62 + .70 * (k % 3) * 1.0 - .05 + (.35 if 0 else 0), -.02, 1.79 + .31 * (k // 3) + 1.5 * g * g); s_ = 1 - g; vis(e, s_ > .02); e.scale = (max(.02, s_),) * 3
ROW = [empty('row%d' % k, (LOT, (k - 3) * 2.02, 0)) for k in range(8)]
for e in ROW: e.instance_type = 'NONE'; e.instance_collection = ACOL
S = [0, T[4], T[6], T[8], T[10], T[11], T[13], T[14], T[15], T[19], T[20], T[22], T[24]]; PROPS = [BD, BE_, CAN, PLG, PL1, PL2, EXT, PMP, NZ, CLK, POL] + B290 + SG1 + SG2; PUMPH = []
def state(t):
    global HOSE
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); A_ = n not in (4, 5, 8, 9, 11, 12); E_ = n not in (4, 5, 7)
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    for e_ in ROW: e_.instance_type = 'COLLECTION' if n == 2 else 'NONE'; vis(e_, n == 2)
    vis(AUTO, True); vis(EAUTO, True); [setattr(q, 'hide_render', True) for q in EDEAD + ADEAD]; [vis(q, False) for q in PROPS + BRK]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(n == 8); HLAMP.hide_render = True; MAP[HLAMP].hide_render = True; eghost(n == 9); pack(0, 0); vis(PK, n == 9); [setattr(o, 'hide_render', n not in (3, 11, 12, 13)) for o in PASS + EPASS]; [setattr(o, 'hide_render', n == 8) for o in EDRV]
    if not A_ and n != 2: vis(AUTO, False)
    if not E_: vis(EAUTO, False)
    if n == 1:      # the same ride, two fuels: two autos, two blocks as tall as their cost
        park(AUTO, WHEELS, -.2, -1.02, .10); park(EAUTO, EWH, -.2, 1.02, -.10); BD.location = (LOT + 1.95, -.40, 0); BE_.location = (LOT + 1.95, .40, 0); pop(BD, t - T[1] - .35); pop(BE_, t - T[3] + .05); w_ = ramp(t, T[2] - .2, 1.6)
        look((LOT + lerp(8.7, 7.7, e), lerp(-.55, .35, e), lerp(1.55, 1.75, e)), (LOT + .6, lerp(-.06, .06, w_), 1.22), 38, 6, (LOT + 1.7, 0, .9)); key(LOT, -1.5, 420)
    elif n == 2:    # the stand: diesel after diesel, one electric
        AUTO.location = (0, 0, 0); AUTO.rotation_euler = (0, 0, 0); vis(ROW[4], False); ROW[4].instance_type = 'NONE'; park(EAUTO, EWH, 0, ROW[4].location.y); y = lerp(-3.6, 2.2, sm(u * .96 + .02)); look((LOT + lerp(5.3, 4.5, e), y - lerp(1.8, .9, e), 1.5), (LOT + .5, y, 1.04), 31, 6, (LOT + 1, y, 1.))
    elif n == 3:    # a hundred kilometres, side by side
        x = -32 + 5.2 * v; drv(AUTO, WHEELS, x, -1.0, -.35 * math.sin(v * .9)); drv(EAUTO, EWH, x, 1.0, .30 * math.sin(v * .9)); look((x + lerp(7.9, 7.0, e), lerp(-1.3, .9, e), lerp(1.15, 1.7, e)), (x + .2, 0, lerp(1.18, 1.25, e)), 36, 5, (x + .8, 0, 1)); key(x, 0, 380)
    elif n == 4:    # a day's fuel: the can, the plug
        CAN.location = (LOT + 2, -.47, 0); PLG.location = (LOT + 2, .47, 0); CAN.rotation_euler = (0, 0, .10); PLG.rotation_euler = (0, 0, -.10); pop(CAN, v * 1.1 + .05); pop(PLG, t - T[9] + .05); look((LOT + lerp(5.6, 5.0, e), lerp(-.75, .55, e), lerp(.95, 1.15, e)), (LOT + 2, lerp(-.05, .05, e), .64), 36, 5, (LOT + 2.1, 0, .5)); fill((LOT + 4.6, -1, 2.4), (LOT + 2, 0, .5), 40, 1.6)
    elif n == 5:    # what is left, every day
        dd = T[10] + (T[11] - T[10]) * .62
        for k, q in enumerate(B290):
            t0 = a + .02 if k == 0 else dd + (k - 1) * .11; w_ = min(1, max(0, (t - t0) / .28)) ** 2; vis(q, t >= t0); r_ = k % 2; q.location = (LOT + 2 - .02 * k, (0 if k == 0 else (.05 if k % 2 else -.05)), .79 * k + (1 - w_) * 2.6 + .03 * max(0, bounce((t - t0 - .28) * 1.5) - 1)); q.rotation_euler = (0, 0, .05 * math.sin(k * 2.3)); q.scale = (1, 1, 1)
        w_ = ramp(t, dd - .2, 1.3); look((LOT + lerp(lerp(5.6, 5.2, e), 14.6, w_), lerp(-.7, -1.7, w_), lerp(.95, 2.6, w_)), (LOT + 2, 0, lerp(.56, 3.75, w_)), 36, 5, (LOT + 2.2, 0, .5)); key(LOT + 2, -2, 380)
    elif n == 6:    # the price: the electric one stands higher
        h1 = 2.16 * PH; w_ = ramp(t, T[12] + 1.1, .8); park(AUTO, WHEELS, 0, -1.05, 0, h1); park(EAUTO, EWH, 0, 1.05, 0, h1 + EXH * w_); PL1.location = (LOT, -1.05, 0); PL2.location = (LOT, 1.05, 0); [vis(q, True) for q in (PL1, PL2)]; EXT.location = (LOT, 1.05, h1); vis(EXT, w_ > .01); EXT.scale = (1, 1, max(.02, w_))
        look((LOT + lerp(9.6, 8.7, e), lerp(-2.0, 1.0, e), lerp(1.5, 2.1, e)), (LOT + .4, 0, lerp(1.30, 1.55, e)), 37, 7, (LOT + 1.5, 0, 1.2)); key(LOT, -1, 480)
    elif n == 7:    # five minutes at the pump
        park(AUTO, WHEELS, -.1, .78, 0); PMP.location = (LOT - .55, -1.02, 0); vis(PMP, True); PMP.rotation_euler = (0, 0, .30); NZ.location = (LOT - .98, .02, .70); NZ.rotation_euler = (0, .35, P2); vis(NZ, True); CLK.location = (LOT + 2.0, -.52, .40); vis(CLK, True); CLK.scale = (.62,) * 3; w_ = ramp(v, .25, min(1.3, (b - a) * .7)); HM.rotation_euler = (-math.radians(30 * w_), 0, 0); HH.rotation_euler = (-math.radians(300 + 2.5 * w_), 0, 0); [setattr(q, 'hide_render', w_ * 5 < k + .5) for k, q in enumerate(WED)]
        if HOSE is None: HOSE = tube([(LOT - .30, -.62, 1.45), (LOT - .25, -.42, 1.0), (LOT - .50, -.38, .42), (LOT - .85, -.42, .40), (LOT - .98, -.22, .66), (LOT - .98, -.16, .70)], .020, 'rubberc')
        HOSE.hide_render = False; look((LOT + lerp(6.6, 5.9, e), lerp(-1.9, -1.1, e), lerp(1.3, 1.45, e)), (LOT + .2, -.10, 1.02), 36, 6, (LOT + 1.2, -.3, .8)); key(LOT, -2, 380)
    elif n == 8:    # hours at the pole, at night
        park(EAUTO, EWH, .35, .80, -.10); POL.location = (LOT - .25, -1.0, 0); vis(POL, True); CLK.location = (LOT + 2.2, -.42, .44); vis(CLK, True); CLK.scale = (.68,) * 3; [setattr(q, 'hide_render', True) for q in WED]; k_ = 4.5 * sm(min(1, v / max(.6, (b - a) * .92))); HM.rotation_euler = (-2 * math.pi * k_, 0, 0); HH.rotation_euler = (-math.radians(300 + 30 * k_), 0, 0)
        for k, q in enumerate(CP): q.location = along2(CPT, (v * .45 + k / 6) % 1)
        look((LOT + lerp(6.9, 6.1, e), lerp(-1.7, -.9, e), lerp(1.35, 1.5, e)), (LOT + .3, -.05, 1.05), 36, 5, (LOT + 1.3, -.2, .9)); key(LOT, -3.5, 620); FILL.data.color = (1, .80, .55)
    elif n == 9:    # the battery: seen through the body, lifted out, taken apart
        park(EAUTO, EWH, 0, .55, 0); o_ = ramp(t, T[16] - .25, 1.0); p_ = ramp(t, T[17] - .1, 1.2); pack(p_ * (1 - .0), o_); PK.rotation_euler = (0, 0, .30 * o_ + .16 * max(0, t - T[16])); w_ = ramp(t, T[16] - .3, 1.3)
        look((LOT + lerp(3.9, lerp(1.7, .9, e), w_), lerp(-5.0, lerp(-5.5, -5.1, e), w_), lerp(1.55, 2.15, w_)), (LOT + lerp(-.30, -.40, w_), lerp(.3, -1.4, w_), lerp(.86, 1.36, w_)), lerp(37, 47, w_), 7, (LOT - .4, lerp(-.1, -1.6, w_), .9)); fill((LOT + 2.5, -7.5, 4.2), (LOT - .4, -.8, .9), 190, 2.6)
    elif n == 10:   # who wins? nose to nose
        park(AUTO, WHEELS, .1, -1.55, .95); park(EAUTO, EWH, .1, 1.55, -.95); look((LOT + lerp(7.9, 7.2, e), lerp(-.8, .8, e), lerp(1.1, 1.35, e)), (LOT + .2, 0, 1.12), 36, 5, (LOT + .9, 0, 1)); key(LOT, 0, 420)
    elif n in (11, 12):   # the extra money is paid back along the road: 18 months, or three years
        SG = SG1 if n == 11 else SG2; sp = 7.; x0 = -2.; t1 = (b - .55) if n == 11 else min(b - .2, T[23] + .55); q_ = min(1., max(0., v / (t1 - a))); x = x0 + (3 * sp + .6 - x0) * (q_ * .55 + .45 * sm(q_)) + max(0, t - t1) * 1.2; drv(EAUTO, EWH, x, 1.5)
        for k, g in enumerate(SG): g.location = ((k + 1) * sp, 3.9, 0); g.scale = (1, 1, 1); vis(g, True)
        bricks(min(1, max(0, (x - .2) / (3 * sp - .2)))); strip(LIME, -60, x); look((x + lerp(.9, .1, e), lerp(-5.9, -6.3, e), lerp(1.7, 1.95, e)), (x + lerp(.55, .0, e), 2.2, lerp(1.72, 1.78, e)), 29, 7, (x, 1.2, 1.2))
    else:           # the question: both come to us
        x = -16 + 1.9 * v; drv(AUTO, WHEELS, x, -.92); drv(EAUTO, EWH, x, .92); look((x + lerp(7.9, 6.6, e), lerp(.9, -.35, e), lerp(1.0, 1.5, e)), (x + .25, 0, lerp(1.1, 1.24, e)), 36, 5, (x + .8, 0, 1.1)); key(x, 0, 420)
    if HOSE is not None and n != 7: HOSE.hide_render = True
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); ma, me_ = AUTO.matrix_world, EAUTO.matrix_world; P = dict(dtop=ma @ Vector((-.1, 0, 1.80)), etop=me_ @ Vector((-.1, 0, 1.80)), pack=PK.matrix_world @ Vector((0, 0, .2)), lid=LID.matrix_world @ Vector((0, 0, .05)), cell=CELLS[20][0].matrix_world @ Vector((0, 0, .1)), bms=BMS.matrix_world @ Vector((0, 0, .02)), tray=TRAY.matrix_world @ Vector((0, -.4, 0)))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
