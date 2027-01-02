# HOT 1 (Gulf flight cancelled: don't press cancel yourself): path-traced Cycles film. Reuses the kit of meter05.py; new: an airport hall with a departures board, standing travellers, an airliner, a relief map of the Arabian Sea, a ticket phone, refund calendars.
# python3 tools/blender/gulf13.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 24 spoken cues of build/hot01/ev.json ("c").
import os, sys
__file__ = os.path.abspath(__file__); _D = os.path.dirname(__file__); _m5 = open(os.path.join(_D, 'meter05.py')).read().replace("'inside05'", "'hot01'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0])
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
OLD = [o for o in sc.objects if o.type in ('MESH', 'CURVE', 'FONT')]   # the whole road world: never in this film
M.update(floorm=mat('floorm', (.42, .44, .46), 0, .16, .6, .02, 30), wallm=mat('wallm', (.62, .64, .66), 0, .7, .1), steelb=mat('steelb', (.30, .33, .37), .9, .32), seatb=mat('seatb', (.02, .10, .26), 0, .45, .3), planew=mat('planew', (.80, .82, .84), 0, .22, .9), planet=mat('planet', (.01, .32, .42), 0, .25, .9), planer=mat('planer', (.72, .05, .03), 0, .25, .9), planeg=mat('planeg', (.80, .50, .05), 0, .25, .9), winb=mat('winb', (.01, .015, .025), 0, .05, 1), seam=mat('seam', (.012, .16, .27), 0, .55, .0, .10, 3, (.008, .10, .20)), landm=mat('landm', (.46, .36, .22), 0, .9, 0, .5, 9, (.34, .26, .15)), indm=mat('indm', (.08, .36, .10), 0, .8, .1, .4, 9, (.05, .24, .07)), edge=mat('edge', (.85, .80, .66), 0, .6), pathm=mat('pathm', (1, .78, .06), 0, .35, .3, emit=1.0), pathr=mat('pathr', (1, .05, .02), 0, .35, .3, emit=1.2), pathg=mat('pathg', (.25, 1, .08), 0, .35, .3, emit=1.0), backd=mat('backd', (.20, .46, .62), 0, .8, .1), tablem=mat('tablem', (.16, .34, .44), 0, .30, .5), bodyp=mat('bodyp', (.03, .032, .04), .9, .25, .4), strapm=mat('strapm', (.03, .03, .035), 0, .5), suitA=mat('suitA', (.70, .07, .04), 0, .30, .6), suitB=mat('suitB', (.03, .18, .50), 0, .30, .6), shA=mat('shA', (.80, .42, .06), 0, .8, 0, .2, 30), shB=mat('shB', (.06, .30, .55), 0, .8, 0, .2, 30), shC=mat('shC', (.52, .07, .12), 0, .8, 0, .2, 30), pant=mat('pant', (.035, .04, .06), 0, .85, 0, .2, 40), pant2=mat('pant2', (.18, .15, .10), 0, .85, 0, .2, 40), notem=mat('notem', (.42, .40, .36), 0, .7), ceil=mat('ceil', (1, .97, .90), 0, .5, emit=3.0), glassb=mat('glassb', (.42, .62, .80), 0, .1, .8, emit=.55), limes=mat('limes', (.34, .85, .03), 0, .4, .3, emit=.35), reds=mat('reds', (.85, .03, .02), 0, .4, .3, emit=.25), greys=mat('greys', (.16, .18, .21), 0, .5, .3))
xray('cloud', (1, .12, .06), .55)
SW, SI, SR, SG = (255, 255, 255), (14, 18, 26), (235, 52, 40), (60, 210, 90)
# ---------------------------------------------------------------- an airliner, nose to +x, 2 units long
def plane(tail, par=None):
    e = empty('plane', (0, 0, 0), par); loft([(-1.0, .012, .05, .075), (-.80, .045, .0, .09), (-.55, .085, -.06, .10), (-.2, .10, -.10, .10), (.5, .10, -.10, .10), (.72, .092, -.092, .088), (.88, .065, -.075, .050), (.97, .030, -.050, .005), (1.0, .008, -.035, -.015)], 'planew', e, p=1, n=40, sub=1)
    def slab(P, th, m): me = bpy.data.meshes.new('wg'); n = len(P); me.from_pydata([(x, y, z - th / 2) for x, y, z in P] + [(x, y, z + th / 2) for x, y, z in P], [], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); return add(me, m, 'wing', e)
    for s in (1, -1):
        slab([(.28, s * .07, -.05), (-.10, s * .07, -.05), (-.36, s * .98, .03), (-.24, s * .98, .03)], .018, 'planew'); slab([(-.72, s * .03, .05), (-.90, s * .03, .05), (-1.02, s * .36, .08), (-.94, s * .36, .08)], .012, 'planew'); slab([(-.24, s * .98, .03), (-.36, s * .98, .03), (-.42, s * 1.02, .14), (-.36, s * 1.02, .14)], .012, tail); cyl(.050, .22, (.10, s * .34, -.095), tail, (0, P2, 0), e, 28, .01); cyl(.040, .01, (.212, s * .34, -.095), 'winb', (0, P2, 0), e, 28, 0)
        for k in range(20): box((.022, .004, .026), (.62 - k * .060, s * .0985, .030), 'winb', .002, e)
    me = bpy.data.meshes.new('fin'); P = [(-.62, .08), (-.92, .07), (-1.04, .42), (-.92, .42)]; me.from_pydata([(x, -.009, z) for x, z in P] + [(x, .009, z) for x, z in P], [], [(0, 1, 2, 3), (7, 6, 5, 4)] + [(i, 4 + i, 4 + (i + 1) % 4, (i + 1) % 4) for i in range(4)]); add(me, tail, 'fin', e); box((.06, .10, .035), (.855, 0, .052), 'winb', .01, e, (0, .55, 0)); return e
# ---------------------------------------------------------------- a standing traveller, facing +x
def human(shirt, pants, long_=False, tache=True, par=None):
    e = empty('hum', (0, 0, 0), par); H = empty('hip', (0, 0, .88), e); o_ = []
    def pt(secs, m, p=.86, loc=(0, 0, 0)): o = loft(secs, m, H, p=p, n=30); o.rotation_euler = (0, -P2, 0); o.location = loc; return o
    w = .93 if long_ else 1.; pt([(-.05, .165 * w, -.12, .11), (.06, .168 * w, -.118, .112), (.22, .17 * w, -.11, .115), (.36, .195 * w, -.10, .12), (.47, .195 * w, -.09, .10), (.55, .15, -.07, .075), (.595, .06, -.05, .05)], shirt); cyl(.046, .12, (0, 0, .63), 'skin', par=H, seg=20, w=0)
    pt([(-.125, .036, -.03, .045), (-.105, .052, -.055, .072), (-.05, .066, -.082, .085), (.02, .073, -.094, .088), (.08, .067, -.088, .078), (.118, .04, -.05, .045)], 'skin', 1, (.01, 0, .77)); pt([(-.11 if long_ else -.07, .060, .04, .105), (-.03, .079, -.01, .112), (.03, .085, -.060, .112), (.09, .077, -.090, .100), (.132, .044, -.055, .055)], 'hair', 1, (.005, 0, .773))
    if long_: tube([(-.10, 0, .78), (-.135, 0, .62), (-.13, 0, .42)], .060, 'hair', H, .6)
    [(ball((.084, q * .029, .79), (.012, .013, .009), 'white', H, 12), ball((.094, q * .029, .79), (.006, .007, .008), 'black', H, 10), box((.012, .034, .007), (.090, q * .030, .815), 'hair', .002, H), ball((.0, q * .077, .765), (.018, .01, .028), 'skin', H, 12)) for q in (1, -1)]; ball((.105, 0, .757), (.019, .014, .023), 'skin', H, 14); (ball((.097, 0, .728), (.012, .034, .008), 'hair', H, 12) if tache else None); ball((.094, 0, .716), (.008, .022, .006), 'red', H, 10)
    A = []
    for s in (1, -1):
        q = loft([(0, .088, -.092, .092), (.40, .070, -.070, .072), (.80, .058, -.058, .062)], pants, e, p=1, n=24); q.rotation_euler = (0, P2, 0); q.location = (0, s * .088, .88); ball((.04, s * .088, .035), (.125, .048, .038), 'black', e, 18)
        a = empty('am', (0, s * .20, .51), H); tube([(0, 0, .02), (-.01, s * .028, -.12), (0, s * .032, -.27)], .054, shirt, a, .86); f = empty('fo', (0, s * .032, -.26), a); tube([(0, 0, .01), (.0, 0, -.14), (.0, 0, -.25)], .035, 'skin', f, .78); ball((.0, 0, -.285), (.034, .030, .050), 'skin', f, 14); A.append((a, f))
    e['h'] = 1; return e, H, A
def arms(h, sh, el, k=None): [(setattr(a, 'rotation_euler', (0, -sh, 0)), setattr(f, 'rotation_euler', (0, -el, 0))) for i, (a, f) in enumerate(h[2]) if k is None or i == k]
def case(m, par, loc): e = empty('case', loc, par); box((.26, .42, .60), (0, 0, .38), m, .05, e); [box((.268, .018, .52), (0, (k - 1.5) * .10, .38), 'strapm', .004, e) for k in range(4)]; [cyl(.035, .03, (x, y, .035), 'black', (P2, 0, 0), e, 16, .004) for x in (.09, -.09) for y in (.16, -.16)]; [cyl(.010, .36, (-.10, y, .84), 'chrome', par=e, seg=12, w=0) for y in (.10, -.10)]; box((.03, .24, .03), (-.10, 0, 1.02), 'black', .01, e); return e
# ---------------------------------------------------------------- HALL at x = 2000: departures board, window wall with a parked aircraft
HX = 2000.; HALL = empty('HALL', (HX, 0, 0)); box((26, 22, .2), (4, 0, -.1), 'floorm', 0, HALL); [box((26, .012, .004), (4, -10 + k * 1.25, .001), 'greys', 0, HALL) for k in range(17)]; [box((.012, 22, .004), (-8 + k * 1.25, 0, .001), 'greys', 0, HALL) for k in range(20)]
box((.3, 22, 1.1), (-5.2, 0, .55), 'wallm', .01, HALL); box((.3, 22, 2.2), (-5.2, 0, 6.6), 'wallm', .01, HALL); [box((.20, .14, 4.6), (-5.15, -10.5 + k * 2.1, 3.3), 'steelb', .01, HALL) for k in range(11)]; box((.16, 22, .10), (-5.12, 0, 3.0), 'steelb', .01, HALL)
apr = box((60, 90, .1), (-36, 0, -.55), 'greys', 0, HALL); sky_ = box((.2, 90, 40), (-62, 0, 12), 'glassb', 0, HALL); PKD = plane('planet', HALL); PKD.location = (-13.5, -1.2, 1.9); PKD.scale = (6.4,) * 3; PKD.rotation_euler = (0, 0, -1.15)
[box((7, .35, .06), (1 + 0 * k, -8 + k * 3.2, 7.6), 'ceil', .01, HALL) for k in range(6)]; box((26, 22, .2), (4, 0, 7.9), 'wallm', 0, HALL)
def boardpic(nm, rows):
    im, d = im_(1500, 900, (9, 13, 20)); d.rectangle([0, 0, 1500, 130], fill=(250, 190, 30)); tx(d, (60, 66), 'DEPARTURES', 84, (12, 14, 20), FI, 'lm'); d.polygon([(1330, 84), (1440, 40), (1452, 58), (1380, 104)], fill=(12, 14, 20))
    for i, (a_, b_, s_, c_) in enumerate(rows): y = 215 + i * 142; d.line([0, y + 70, 1500, y + 70], fill=(40, 50, 64), width=4); tx(d, (60, y), a_, 80, (255, 214, 90), FI, 'lm'); tx(d, (330, y), b_, 80, (238, 242, 248), FI, 'lm'); (d.rounded_rectangle([905, y - 52, 1455, y + 52], 18, fill=c_), fit(d, (1180, y + 2), s_, 72, 510, SW, FI))
    pic(nm, im, .4, .2, .95); return nm
GR, RD = (20, 130, 66), (206, 30, 24); CI = ['DUBAI', 'DOHA', 'KUWAIT', 'BAHRAIN', 'MUSCAT']; TI = ['09:10', '09:40', '10:25', '11:05', '11:50']
BRD = empty('BRD', (-3.2, .0, 4.15), HALL); box((.22, 5.2, 3.16), (-.12, 0, 0), 'bodyp', .05, BRD); [box((.07, .07, 3.2), (-.12, s * 2.0, 3.1), 'steelb', 0, BRD) for s in (1, -1)]; BP = []
for k in range(6): o = sheet(5.0, 3.0, boardpic('brd%d' % k, [(TI[i], CI[i], 'CANCELLED' if i < k else 'ON TIME', RD if i < k else GR) for i in range(5)]), BRD); o.location = (.004, 0, -1.5); BP.append(o)
def board(k): [setattr(o, 'hide_render', i != k) for i, o in enumerate(BP)]
HA, HB, HC = human('shA', 'pant', False, True, HALL), human('shB', 'pant2', False, False, HALL), human('shC', 'pant', True, False, HALL); CA, CB = case('suitA', HALL, (0, 0, 0)), case('suitB', HALL, (0, 0, 0))
[(box((.5, .52, .07), (-4.2, -6 + k * .6, .45), 'seatb', .03, HALL), box((.07, .52, .5), (-4.47, -6 + k * .6, .74), 'seatb', .03, HALL)) for k in list(range(5)) + list(range(15, 20))]
MPH = empty('mph', (0, 0, 0), HALL); box((.012, .085, .17), (0, 0, 0), 'bodyp', .006, MPH); box((.003, .076, .155), (-.008, 0, 0), 'reds', .002, MPH)
# ---------------------------------------------------------------- STUDIO at x = 3000: dark table and a curved backdrop
def studio(x): e = empty('ST', (x, 0, 0)); box((30, 40, .2), (0, 0, -.1), 'tablem', 0, e); box((.4, 60, 30), (-12, 0, 14), 'backd', 0, e); return e
PX = 3000.; PS = studio(PX); PHO = empty('pho', (0, 0, 1.9), PS); box((.20, 1.86, 3.72), (-.11, 0, 0), 'bodyp', .16, PHO)
def phonepic(nm, on):
    im, d = im_(880, 1800, (244, 246, 250)); d.rectangle([0, 0, 880, 250], fill=(12, 84, 120)); fit(d, (440, 150), 'MY TRIP', 92, 700, SW, FI); d.rounded_rectangle([50, 300, 830, 980], 44, fill=SW, outline=(205, 212, 222), width=5); tx(d, (100, 400), 'KOCHI', 74, SI, FI, 'lm'); tx(d, (780, 400), 'DUBAI', 74, SI, FI, 'rm'); d.line([330, 520, 550, 520], fill=(12, 84, 120), width=10); d.polygon([(550, 490), (600, 520), (550, 550)], fill=(12, 84, 120)); tx(d, (100, 520), 'COK', 84, (12, 84, 120), FI, 'lm'); tx(d, (780, 520), 'DXB', 84, (12, 84, 120), FI, 'rm'); d.line([90, 640, 790, 640], fill=(220, 224, 232), width=4); tx(d, (100, 730), 'TICKET', 54, (120, 128, 140), FI, 'lm'); tx(d, (780, 730), '₹12,000', 86, SI, FI, 'rm'); tx(d, (100, 870), 'EXAMPLE', 46, (150, 156, 166), FI, 'lm')
    d.rounded_rectangle([80, 1130, 800, 1370], 60, fill=(150, 16, 12) if on else SR); fit(d, (440, 1250), 'CANCEL', 150, 640, SW, FI); d.rounded_rectangle([80, 1440, 800, 1620], 60, outline=(12, 84, 120), width=10); fit(d, (440, 1530), 'FLIGHT STATUS', 80, 640, (12, 84, 120), FI); pic(nm, im, .25, .5, .45); return nm
PP = [sheet(1.70, 3.48, phonepic('ph%d' % k, k), PHO) for k in (0, 1)]; [setattr(o, 'location', (.0, 0, -1.74)) for o in PP]; PHO.rotation_euler = (0, -.13, 0)
FNG = empty('fng', (0, 0, 0), PHO); HN = empty('hn', (0, 0, 0), FNG); HN.rotation_euler = (math.radians(18), math.radians(180 - 34), 0)   # local z runs from the finger tip back to the arm
FL = [loft([(-.0, .035, -.035, .035), (.04, .075, -.07, .07), (.14, .092, -.085, .085), (.42, .098, -.09, .09), (.50, .104, -.10, .10), (.90, .112, -.11, .11), (1.05, .12, -.12, .12)], 'skin', HN, p=1, n=32, sub=1)]; NL = ball((-.072, 0, .11), (.022, .058, .075), 'edge', HN, 20)
FL.append(loft([(.86, .30, -.14, .15), (.96, .40, -.17, .17), (1.25, .43, -.18, .19), (1.60, .36, -.17, .18), (1.82, .24, -.14, .14), (2.0, .21, -.13, .13)], 'skin', HN, p=.9, n=36, sub=1)); FL[-1].location = (0, -.27, 0)
[(tube([(.0, -.21 * k - .03, .98), (.0, -.21 * k - .03, .80 + .03 * k), (.16, -.21 * k - .03, .74 + .03 * k), (.25, -.21 * k - .03, .90 + .03 * k), (.22, -.21 * k - .03, 1.08)], .103, 'skin', HN)) for k in (1, 2, 3)]
tube([(.06, .06, 1.52), (.15, .16, 1.28), (.20, .10, 1.02), (.22, -.08, .90)], .10, 'skin', HN, .85); FL.append(loft([(1.9, .30, -.21, .21), (2.0, .33, -.24, .24), (4.6, .46, -.36, .36)], 'shA', HN, p=.9, n=32)); FL[-1].location = (0, -.27, 0); [setattr(o, 'rotation_euler', (0, -P2, 0)) for o in FL]
def note(par):
    if 'note500' not in M: im, d = im_(900, 400, (176, 174, 160)); d.rectangle([24, 24, 876, 376], outline=(120, 118, 104), width=8); d.ellipse([360, 90, 560, 310], fill=(150, 148, 132)); tx(d, (170, 290), '₹500', 120, (60, 74, 62), FI); tx(d, (740, 120), '500', 90, (60, 74, 62), FI); pic('note500', im, .7, .05)
    o = sheet(.66, .29, 'note500', par, 7, 2); o.data.materials.append(M['note500']); return o
NT = [note(PS) for _ in range(24)]
# money stacks: a whole refund, and one with a bite taken out
def wad(par, loc, n, sc_=1.): e = empty('wad', loc, par); e.scale = (sc_,) * 3; [(box((.29, .66, .034), (.0 + .006 * math.sin(k * 2.1), .008 * math.sin(k * 1.3), .02 + k * .036), 'notem', .003, e), box((.294, .10, .035), (.006 * math.sin(k * 2.1), .008 * math.sin(k * 1.3), .02 + k * .036), 'reds' if k % 2 else 'pathm', .002, e)) for k in range(n)]; tp = sheet(.66, .29, 'note500', e); tp.rotation_euler = (0, -P2, 0); tp.location = (.145, 0, .04 + n * .036); return e
# ---------------------------------------------------------------- MAP at x = 4000: the Arabian Sea, Gulf to Kerala. x = north, y = -east
MX = 4000.; MS = studio(MX); box((.4, 90, 40), (14.8, 0, 19), 'backd', 0, MS); box((60, .4, 40), (0, 19.8, 19), 'backd', 0, MS); KM = .21; LO, LA = 60.5, 17.5; mp = lambda lon, lat, z=0.: Vector(((lat - LA) * KM, -(lon - LO) * KM, .30 + z)); BB = (40., 98., 4., 38.)
def clip(P, ax, lim, sgn):
    O = []
    for i in range(len(P)):
        a_, b_ = P[i - 1], P[i]; ia, ib = sgn * (a_[ax] - lim) >= 0, sgn * (b_[ax] - lim) >= 0
        if ia != ib: t_ = (lim - a_[ax]) / (b_[ax] - a_[ax]); O.append([a_[0] + t_ * (b_[0] - a_[0]), a_[1] + t_ * (b_[1] - a_[1])])
        if ib: O.append(b_)
    return O
def slab_(polys, m, h, z, eps):
    cu = bpy.data.curves.new('land', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = h / 2; cu.bevel_depth = .006; k = 0
    for ring in polys:
        P = [list(q[:2]) for q in ring[:-1]]
        for ax, lim, s in ((0, BB[0], 1), (0, BB[1], -1), (1, BB[2], 1), (1, BB[3], -1)):
            if len(P) > 2: P = clip(P, ax, lim, s)
        if len(P) < 4: continue
        Q_ = [P[0]]; [Q_.append(p) for p in P[1:] if abs(p[0] - Q_[-1][0]) + abs(p[1] - Q_[-1][1]) > eps]
        if len(Q_) < 5: continue
        sp = cu.splines.new('POLY'); sp.points.add(len(Q_) - 1); sp.use_cyclic_u = True; k += 1
        for p, c_ in zip(sp.points, Q_): v = mp(*c_); p.co = (v.x, v.y, 0, 1)
    o = bpy.data.objects.new('land', cu); sc.collection.objects.link(o); o.data.materials.append(M[m]); o.parent = MS; o.location.z = z; return o
def rings(g): return [r for P in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'] if g['type'] == 'MultiPolygon' else []) for r in P]
_l = json.load(open(os.path.join(ROOT, 'tools/mapdata/land_region.geojson'))); _i = json.load(open(os.path.join(ROOT, 'tools/mapdata/india_official.geojson')))
box(((BB[3] - BB[2]) * KM + .3, (BB[1] - BB[0]) * KM + .3, .22), ((((BB[2] + BB[3]) / 2) - LA) * KM, -(((BB[0] + BB[1]) / 2) - LO) * KM, .14), 'steelb', .03, MS); box(((BB[3] - BB[2]) * KM, (BB[1] - BB[0]) * KM, .06), ((((BB[2] + BB[3]) / 2) - LA) * KM, -(((BB[0] + BB[1]) / 2) - LO) * KM, .25), 'seam', .005, MS)
slab_([r for g in _l['geometries'] for r in rings(g)], 'landm', .08, .32, .06); slab_([r for f in _i['features'] for r in rings(f['geometry'])], 'indm', .10, .335, .05)
KOC, DXB, EUR = (76.4, 10.1), (55.4, 25.2), (43.5, 30.5)
def route(pts, m, n=46):
    O = []
    for i in range(n): u = i / (n - 1); k = min(len(pts) - 2, int(u * (len(pts) - 1))); w = u * (len(pts) - 1) - k; g = lambda j: pts[max(0, min(len(pts) - 1, j))]; cr = lambda a_: .5 * ((2 * g(k)[a_]) + (-g(k - 1)[a_] + g(k + 1)[a_]) * w + (2 * g(k - 1)[a_] - 5 * g(k)[a_] + 4 * g(k + 1)[a_] - g(k + 2)[a_]) * w * w + (-g(k - 1)[a_] + 3 * g(k)[a_] - 3 * g(k + 1)[a_] + g(k + 2)[a_]) * w ** 3); O.append(mp(cr(0), cr(1), .16 + .55 * math.sin(math.pi * u)))
    D_ = []
    for i in range(0, n - 1): a_, b_ = O[i], O[i + 1]; e = box(((b_ - a_).length * .62, .030, .012), (a_ + b_) / 2, m, .003, MS); e.rotation_euler = (b_ - a_).to_track_quat('X', 'Z').to_euler(); D_.append(e)
    return O, D_
R1 = route([KOC, (66, 18.5), DXB], 'pathm'); R2 = route([KOC, (64, 14), (52, 16.2), (44, 23), EUR], 'pathg'); RX = route([KOC, (63, 20), (53, 26.5), EUR], 'pathm')
AP = plane('planet', MS); AP.scale = (.34,) * 3; AP2 = plane('planer', MS); AP2.scale = (.34,) * 3
def onroute(p, R, u, dr=1.):
    O, D_ = R; f = max(0, min(.9999, u)) * (len(O) - 1); i = int(f); q = O[i].lerp(O[min(i + 1, len(O) - 1)], f - i); a_ = O[max(0, i - 1)]; b_ = O[min(len(O) - 1, i + 2)]; p.location = q + Vector((0, 0, .05)); p.rotation_euler = (b_ - a_).to_track_quat('X', 'Z').to_euler()
    for k, d in enumerate(D_): d.hide_render = k > dr * len(D_)
ZN = empty('zn', mp(54.0, 25.6, .0), MS); ZC = cyl(1.02, .62, (0, 0, .40), 'cloud', par=ZN, seg=72, w=0); ZR = [cyl(.030, .74, (1.03 * math.cos(a_), 1.03 * math.sin(a_), .40), 'reds', par=ZN, seg=14, w=0) for a_ in [k * math.pi / 12 for k in range(24)]]; ZT = tube([(1.03 * math.cos(a_), 1.03 * math.sin(a_), .74) for a_ in [k * math.pi / 36 for k in range(73)]], .020, 'reds', ZN)
def dot(ll, m): return cyl(.075, .05, mp(*ll, .09), m, par=MS, seg=32, w=.01)
dot(KOC, 'limes'); dot(DXB, 'pathm')
# ---------------------------------------------------------------- CHOICE at x = 5000: another flight, or all the money; the phone-sized calendar tiles; the stamp
CX_ = 5000.; CS_ = studio(CX_); BK = []
for s, m in ((1, 'planet'), (-1, 'limes')): e = empty('ped', (0, s * 1.06, 0), CS_); cyl(.98, .46, (0, 0, .23), 'greys', par=e, seg=72, w=.04); cyl(.90, .05, (0, 0, .48), m, par=e, seg=72, w=.01); BK.append(e)
CP = plane('planet', BK[0]); CP.scale = (.80,) * 3; CW = [wad(BK[1], ((k % 2) * .36 - .18, 0, .50), 11 + 5 * (k % 3), 1.15) for k in range(2)] + [wad(BK[1], (.36, 0, .50), 8, 1.15)]
HD = human('shB', 'pant2', False, False, CS_); HD[0].location = (-.95, 0, 0); HD[0].scale = (1.25,) * 3
def tile(s, c, nm): im, d = im_(300, 300, c); fit(d, (150, 158), s, 190, 250, SW if c[0] < 200 else SI, FI); pic(nm, im, .4, .3, .25); e = empty('tl', (0, 0, 0), CS_); box((.12, .50, .50), (-.065, 0, 0), 'greys', .04, e); q = sheet(.46, .46, nm, e); q.location = (.002, 0, -.23); return e
T7 = [tile(str(k + 1), (18, 120, 150) if k < 6 else (60, 170, 30), 'ta%d' % k) for k in range(7)]; T14 = [tile(str(k + 1), (200, 110, 10) if k < 13 else (60, 170, 30), 'tb%d' % k) for k in range(14)]
def lab_(s, w, h, c, nm, f=FB, fg=SW): im, d = im_(int(w * 400), int(h * 400), c); fit(d, (w * 200, h * 205), s, int(h * 300), int(w * 370), fg, f); pic(nm, im, .4, .3, .25); e = empty('lb', (0, 0, 0), CS_); box((.10, w + .06, h + .06), (-.055, 0, 0), 'greys', .03, e); q = sheet(w, h, nm, e); q.location = (.002, 0, -h / 2); return e
L7 = lab_('CARD', 1.5, .50, (12, 84, 120), 'lc7', FI); L14 = lab_('AGENT · WORKING DAYS', 3.4, .46, (150, 76, 6), 'lc14', FI); CRD = lab_('CREDIT SHELL', 2.6, 1.15, (70, 76, 90), 'lcr', FI); CMP = lab_('COMPENSATION', 3.0, 1.3, (70, 76, 90), 'lcm', FI); im_q, d_q = im_(1200, 520, (70, 76, 90)); tx(d_q, (600, 262), '?', 420, (255, 205, 60), FI); pic('lq', im_q, .4, .3, .25); q_ = sheet(3.0, 1.3, 'lq', CMP); q_.rotation_euler = (0, 0, math.pi); q_.location = (-.108, 0, -.65); XX = empty('xx', (0, 0, 0), CS_); [setattr(box((.10, 2.9, .12), (0, 0, 0), 'reds', .03, XX), 'rotation_euler', (s * .46, 0, 0)) for s in (1, -1)]
FPL = [plane(m, CS_) for m in ('planer', 'planeg', 'planet')]
ALLS = [HALL, PS, MS, CS_]
S = [0, T[1], T[4], T[8], T[9], T[11], T[13], T[16], T[19], T[22], T[23]]
AR = bpy.data.lights.new('soft', 'AREA'); SOFT = bpy.data.objects.new('soft', AR); sc.collection.objects.link(SOFT); AR2 = bpy.data.lights.new('soft2', 'AREA'); SOFT2 = bpy.data.objects.new('soft2', AR2); sc.collection.objects.link(SOFT2)
def lamp_(o, loc, tgt, e, size, col=(1, .95, .88)): o.hide_render = False; o.location = loc; o.data.energy = e; o.data.size = size; o.data.color = col; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n)
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    [setattr(o, 'hide_render', True) for o in OLD]; night(False); HLAMP.hide_render = True; FILL.hide_render = True
    setn = {1: HALL, 2: PS, 3: MS, 4: HALL, 5: PS, 6: HALL, 7: CS_, 8: CS_, 9: CS_, 10: CS_, 11: HALL}[n]; [vis(q, q is setn) for q in ALLS]; SUN.hide_render = setn is not HALL
    if setn is HALL: lamp_(SOFT, (HX + 7, -4, 6.6), (HX, 0, 1.4), 420, 5); lamp_(SOFT2, (HX + 4, 6, 6), (HX - 1, 0, 1.2), 200, 4, (.85, .93, 1)); vis(MPH, False)
    else: lamp_(SOFT, (setn.location.x + 7, -5.5, 8), (setn.location.x, 0, 1.2), 1900 if setn is MS else 900, 4); lamp_(SOFT2, (setn.location.x + 3, 7, 5), (setn.location.x, 0, 1.2), 320, 3, (.70, .86, 1))
    def put(h, x, y, rz): h[0].location = (x, y, 0); h[0].rotation_euler = (0, 0, rz); br = .008 * math.sin(t * 1.7 + y); h[1].location.z = .88 + br
    X = HX
    if n == 1:      # the board turns red
        board(min(5, int(max(0, t - .25) / .30))); vis(HC[0], False); put(HA, .2, -.75, math.pi + .1); put(HB, .5, .85, math.pi - .1); arms(HA, .05, .1); arms(HB, .05, .15); CA.location = (.35, -1.35, 0); CB.location = (.6, 1.45, 0); look((X + lerp(8.2, 6.4, e), lerp(-.9, -.2, e), lerp(1.55, 1.75, e)), (X - 2, 0, lerp(2.75, 3.25, e)), lerp(27, 29, e), 8, (X - 2, 0, 3.4))
    elif n == 2:    # the red button, and the money that flies off
        PHO.location.y = 0; pr = ramp(t, T[2] - .25, .2) ; away = ramp(t, T[2] + .35, .6); FNG.location = (lerp(lerp(1.1, .42, sm(v / max(.5, T[2] - .3 - a))), .0, pr) + .9 * away, -.05, -.62 - .0 * away); [setattr(o, 'hide_render', (k == 1) != (pr > .6 and away < .9)) for k, o in enumerate(PP)]
        for k, o in enumerate(NT): q = t - T[2] - .15 - k * .05; o.hide_render = q < 0; o.location = (.35 + 1.0 * q + .1 * math.sin(k * 3), math.sin(k * 2.4) * (.35 + .75 * q), 1.95 + (2.2 + .5 * math.sin(k)) * q - .85 * q * q); o.rotation_euler = (math.sin(k + q * 3) * .8, q * 2.5 + k, math.sin(k * 1.7) * .7)
        look((PX + lerp(6.6, 5.6, e), lerp(-2.2, -.5, e), lerp(2.7, 2.2, e)), (PX, .0, lerp(2.35, 2.45, e)), 35, 6, (PX, 0, 1.9))
    elif n == 3:    # roads in the sky, and one of them shut
        cl = ramp(t, T[5] + .9, .9); vis(ZN, cl > .01); ZN.scale = (1, 1, max(.02, bounce(t - T[5] - .9))); w = t - T[6]; [setattr(d, 'hide_render', True) for d in R1[1] + R2[1] + RX[1]]; vis(AP2, t > T[5] - .1)
        if t < T[5] + .9: onroute(AP, R1, .10 + .62 * (t - a) / (T[5] + .9 - a), ramp(t, a, 1.2))
        else: onroute(AP, R1, .72 - .70 * sm((t - T[5] - .9) / 2.6), 1.)
        if t > T[7] - .1: vis(AP, False); [setattr(d, 'hide_render', True) for d in R1[1]]
        if t > T[5] - .1:
            if w < -.1: onroute(AP2, RX, .02 + .16 * (t - T[5]) / max(1, T[6] - T[5]), ramp(t, T[5], .8))
            else: [setattr(d, 'hide_render', True) for d in RX[1]]; onroute(AP2, R2, .10 + .80 * sm(w / max(1.5, b - T[6])), ramp(t, T[6] - .1, .6))
        look((MX + lerp(-4.1, -3.7, e), lerp(-5.9, -6.2, e), lerp(5.5, 6.3, e)), (MX + lerp(.62, .72, e), lerp(-.55, -.45, e), .2), lerp(33, 31.5, e), 14)
    elif n == 4:    # two travellers, one flight
        board(0); vis(HC[0], False); put(HA, 1.2, -.62, lerp(.10, .0, e)); put(HB, 1.2, .62, lerp(-.10, 0, e)); arms(HA, .05, .12); arms(HB, .05, .12); CA.location = (1.1, -1.20, 0); CB.location = (1.1, 1.20, 0); look((X + lerp(6.6, 5.9, e), lerp(-.9, .4, e), 1.65), (X + 1.2, 0, lerp(1.48, 1.50, e)), 35, 6, (X + 1.3, 0, 1.4)); PHO.location.z = 1.9
    elif n == 5:    # the first one pressed: part of the money is gone
        pr = ramp(t, a + 1.0, .2); away = ramp(t, a + 1.6, .5); FNG.location = (lerp(.5, .0, pr) + 1.2 * away, -.05, -.62); [setattr(o, 'hide_render', (k == 1) != (pr > .6)) for k, o in enumerate(PP)]; PHO.location.y = 4.6 * ramp(t, a + 1.75, .55)
        for k, o in enumerate(NT): i, j = k % 4, k // 4; gone = j < 2; q = max(0, t - T[10] + .1 - .04 * k) if gone else 0; on = t > a + 1.95 + k * .03; o.hide_render = not on or q > 1.6; o.location = (.3 + 1.3 * q, (k % 4 - 1.5) * .74, .62 + (5 - k // 4) * .42 + 1.6 * q * q); o.rotation_euler = (q * (1 + .3 * i), -.22 + q * 1.6, 0)
        look((PX + lerp(7.0, 6.2, e), lerp(1.4, -.7, e), lerp(2.5, 2.1, e)), (PX + .1, 0, lerp(2.3, 2.05, e)), 36, 9, (PX + .2, 0, 1.6))
    elif n == 6:    # the second one waited: the airline cancels
        board(0 if t < T[12] + .5 else min(5, 1 + int((t - T[12] - .5) / .22))); vis(HA[0], False); vis(CA, False); vis(HC[0], False); put(HB, .6, .0, math.pi); arms(HB, .05, .12); CB.location = (.8, .62, 0); look((X + lerp(5.8, 5.0, e), lerp(1.3, .5, e), lerp(1.6, 1.7, e)), (X - 1.6, lerp(.25, .1, e), lerp(2.65, 3.2, e)), 27, 7, (X - 1.5, 0, 3.2))
    elif n == 7:    # the traveller decides: another flight, or all the money
        HD[1].location.z = .88 + .008 * math.sin(t * 1.7); arms(HD, .05, .12); arms(HD, .55 * ramp(t, T[14] - .1, .4), .9 * ramp(t, T[14] - .1, .4) + .1, 0); arms(HD, .55 * ramp(t, T[15] - .1, .4), .9 * ramp(t, T[15] - .1, .4) + .1, 1); [vis(o, False) for o in T7 + T14 + [L7, L14, CRD, CMP, XX] + FPL]; g1, g2 = bounce(t - T[14] + .1), bounce(t - T[15] + .1); CP.location = (0, 0, 1.06 + .05 * math.sin(t * 2) + .5 * (1 - min(1, g1))); CP.rotation_euler = (0, -.12, .5 + .25 * v); vis(CP, t > T[14] - .1); [(vis(w_, t > T[15] - .1), setattr(w_, 'scale', (1.15, 1.15, 1.15 * max(.02, g2)))) for w_ in CW]; look((CX_ + lerp(7.6, 6.9, e), lerp(-1.2, .9, e), lerp(2.2, 2.0, e)), (CX_, 0, lerp(1.50, 1.42, e)), 33, 9, (CX_ - .3, 0, 1))
    elif n == 8:    # 7 days, 14 working days, never forced credit
        [vis(o, False) for o in BK + [CMP] + FPL]; c_ = t - T[18] + .05; on = c_ < 0
        for k, o in enumerate(T7): g = t - a - .25 - k * .10; vis(o, g > 0 and on); o.location = (.0, (k - 3) * .56, 3.02); o.scale = (max(.02, bounce(g)),) * 3
        for k, o in enumerate(T14): g = t - T[17] - .15 - k * .06; vis(o, g > 0 and on); o.location = (.0, (k % 7 - 3) * .56, 1.42 - (k // 7) * .58); o.scale = (max(.02, bounce(g)),) * 3
        vis(L7, on); L7.location = (0, 0, 3.62); vis(L14, on and t > T[17] - .05); L14.location = (0, 0, 2.02); vis(CRD, not on); CRD.location = (0, 0, 1.75); CRD.rotation_euler = (0, 0, .25 * math.sin(c_)); vis(XX, c_ > 1.45); XX.location = (.22, 0, 1.75); XX.scale = (max(.02, bounce(c_ - 1.45)),) * 3
        look((CX_ + lerp(9.0, 8.4, e), lerp(-1.0, .8, e), lerp(2.7, 2.4, e)), (CX_, 0, 2.20 if on else 1.95), 37 if on else 44, 9, (CX_, 0, 2))
    elif n == 9:    # what you do not get
        [vis(o, False) for o in BK + T7 + T14 + [L7, L14, CRD] + FPL]; g = t - T[20] + .05; CMP.location = (0, 0, 1.75 + .03 * math.sin(v * 2)); CMP.scale = (1, 1, 1); CMP.rotation_euler = (0, 0, math.pi * (1 - sm(min(1, max(0, g + .15) / .4))) + .18 * math.sin(v)); vis(XX, t > T[20] + .55); XX.location = (.25, 0, 1.75); XX.scale = (max(.02, 1.1 * bounce(t - T[20] - .55)),) * 3; look((CX_ + lerp(7.8, 6.9, e), lerp(1.1, -.8, e), lerp(2.3, 2.0, e)), (CX_, 0, 1.95), 40, 8, (CX_, 0, 1.8))
    elif n == 10:   # airlines of other countries
        [vis(o, False) for o in BK + T7 + T14 + [L7, L14, CRD, CMP, XX]]
        for k, p_ in enumerate(FPL): p_.scale = (1.5,) * 3; p_.location = (.9 - 1.1 * k + .35 * v, (k - 1) * 1.05, 1.15 + .85 * k + .05 * math.sin(t * 2 + k)); p_.rotation_euler = (.0, -.10, -.35)
        look((CX_ + lerp(7.6, 7.0, e), lerp(-2.6, -1.6, e), lerp(2.4, 2.2, e)), (CX_, 0, 2.0), 36, 9, (CX_, 0, 1.9))
    else:           # somebody at home is waiting to travel
        board(3); put(HA, .9, -.95, .25); put(HB, 1.1, 0, 0); put(HC, .9, .95, -.25); arms(HA, .05, .12); arms(HB, .55, 1.25, 0); arms(HB, .05, .12, 1); arms(HC, .05, .12); CA.location = (1.0, -1.5, 0); CB.location = (1.2, 1.55, 0); look((X + lerp(5.4, 6.4, e), lerp(.9, -.3, e), lerp(1.55, 1.75, e)), (X + .9, 0, lerp(1.42, 1.62, e)), lerp(35, 31, e), 7, (X + 1, 0, 1.5))
    if n in (4, 11): vis(BRD, False)
    if setn is CS_ and n != 7: vis(HD[0], False)
    return info
def anchors(info): bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, Vector(p))))] for k, p in dict(koc=Vector((MX, 0, 0)) + mp(*KOC, .12), dxb=Vector((MX, 0, 0)) + mp(*DXB, .12), ha=(HX + 1.2, -.62, 1.78), hb=(HX + 1.2, .62, 1.78), cp=(CX_, 1.06, 1.55), cw=(CX_, -1.06, 1.5)).items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
