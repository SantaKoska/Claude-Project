# Inside EP8 (your fan drinks 370 litres a night): path-traced Cycles film. Reuses the real terrain, the cut mountain and the hall of idukki03.py; new: a bedroom, a Pelton wheel with its generator, the outflow.
# python3 tools/blender/power08.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 23 spoken cues of build/inside08/ev.json ("c").
import os, sys
__file__ = os.path.abspath(__file__); _i3 = open(os.path.join(os.path.dirname(__file__), 'idukki03.py')).read(); exec(_i3.split('ALLO = [GEO')[0])
EV = json.load(open(os.path.join(ROOT, 'build', 'inside08', 'ev.json'))); T = EV['c']; END = EV['end']
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
def area(loc, tgt, e, size, col, par): bpy.ops.object.light_add(type='AREA'); q = bpy.context.object; q.parent = par; q.location = loc; q.data.energy = e; q.data.size = size; q.data.color = col; q.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return q
ROOM, PEL, RIV = empty('ROOM', (3000, 3000, 0)), empty('PEL', (-3000, 3000, 0)), empty('RIV', (-3000, -3000, 0))
r2w = lambda x, y, z: Vector((3000 + x, 3000 + y, z)); p2w = lambda x, y, z: Vector((-3000 + x, 3000 + y, z)); v2w = lambda x, y, z: Vector((-3000 + x, -3000 + y, z))
M.update(wallp=mat('wallp', (.50, .58, .52), 0, .75, 0, .05, 30), tilef=mat('tilef', (.60, .54, .44), 0, .16, .6, .02, 8), sheetb=mat('sheetb', (.10, .22, .48), 0, .85, 0, .25, 14), pill=mat('pill', (.85, .84, .80), 0, .85, 0, .2, 10), teak=mat('teak', (.20, .085, .03), 0, .35, .5, .2, 9, (.13, .05, .02)), fanw=mat('fanw', (.82, .78, .68), 0, .28, .7), fanb=mat('fanb', (.26, .12, .05), 0, .25, .8), buck=mat('buck', (.02, .20, .62), 0, .32, .5), water=mat('waterb', (.10, .48, .80), 0, .04, .9, .12, 6, emit=.25), night=mat('nightw', (.02, .05, .14), 0, .5, emit=.9), curt=mat('curt', (.62, .20, .09), 0, .8, 0, .2, 10), acw=mat('acw', (.84, .86, .88), 0, .3, .5), acl=mat('acl', (.3, .8, 1), 0, .3, emit=5),
         bronze=mat('bronze', (.62, .42, .20), 1, .24, .2, .05, 30), jet=mat('jet', (.45, .80, 1), 0, .08, .9, .5, 5, emit=.55), copper=mat('copperc', (.85, .30, .10), 1, .30), gene=mat('gene', (.02, .26, .16), 0, .3, .7), drk=mat('drk', (.045, .05, .058), 0, .5, .3, .2, 4), spark=mat('spark', (1, .85, .2), 0, .3, emit=9), rvw=wmat('rvw', (.03, .13, .13), 2.2, .35), foamw=mat('foamw', (.80, .88, .90), 0, .6, 0, .5, 6), tree2=None)
M.pop('tree2')
# ---------------------------------------------------------------- the bedroom, 4.4 x 4.8 m, metres. The camera looks along +y
RL = []
box((4.4, 4.8, .1), (0, 0, -.05), 'tilef', 0, ROOM); [box((4.4, .006, .003), (0, -2.4 + k * .6, .0015), 'drk', 0, ROOM) for k in range(9)]; [box((.006, 4.8, .003), (-2.1 + k * .6, 0, .0015), 'drk', 0, ROOM) for k in range(8)]
box((4.4, .1, 3.1), (0, 2.45, 1.5), 'wallp', 0, ROOM); [box((.1, 4.8, 3.1), (s * 2.25, 0, 1.5), 'wallp', 0, ROOM) for s in (1, -1)]; box((4.4, 4.8, .1), (0, 0, 3.05), 'pill', 0, ROOM); box((4.4, .02, .10), (0, 2.39, .05), 'teak', .004, ROOM)
box((1.5, .02, 1.25), (-.95, 2.395, 1.75), 'night', 0, ROOM); [box(q, (-.95 + x, 2.375, 1.75 + z), 'teak', .008, ROOM) for q, x, z in (((1.6, .05, .07), 0, .64), ((1.6, .05, .07), 0, -.64), ((.07, .05, 1.35), -.77, 0), ((.07, .05, 1.35), .77, 0), ((.05, .04, 1.3), 0, 0))]; [cyl(.010, 1.28, (-1.6 + k * .145, 2.35, 1.75), 'drk', par=ROOM, seg=10, w=0) for k in range(10)]
for s in (1, -1): loft([(z, .17, -.03, .03) for z in (.95, 1.5, 2.1, 2.55)], 'curt', ROOM, n=20, p=.8).rotation_euler = (0, -math.pi / 2, 0); ROOM.children[-1].location = (-.95 + s * .88, 2.32, 0)
BEDR = empty('bedr', (.55, 1.15, 0), ROOM); box((1.9, 2.1, .34), (0, 0, .24), 'teak', .02, BEDR); box((1.84, 2.04, .22), (0, 0, .50), 'pill', .07, BEDR); box((1.9, .07, .95), (0, 1.07, .60), 'teak', .03, BEDR); [ball((s * .44, .72, .68), (.36, .24, .10), 'pill', BEDR, 32) for s in (1, -1)]
loft([(-1.0, .80, .50, .66), (-.7, .90, .48, .80), (-.2, .92, .48, .86), (.25, .90, .48, .84), (.42, .88, .50, .68)], 'sheetb', BEDR, n=48, p=.55).rotation_euler = (0, 0, P2)
def fan(par, loc):
    e = empty('fan', loc, par); cyl(.055, .06, (0, 0, .42), 'fanw', par=e, seg=32); cyl(.014, .40, (0, 0, .22), 'fanw', par=e, seg=16, w=0); r = empty('fr', (0, 0, 0), e); cyl(.135, .085, (0, 0, .01), 'fanb', par=r, seg=56, w=.02); cyl(.10, .05, (0, 0, -.055), 'fanw', par=r, seg=48, w=.018)
    for k in range(3): b = empty('bl', (0, 0, 0), r); b.rotation_euler.z = k * 2.0944; box((.16, .05, .012), (.19, 0, .01), 'chrome', .004, b); q = loft([(.24, .045, -.005, .005), (.30, .062, -.005, .005), (.50, .070, -.005, .005), (.66, .062, -.005, .005), (.70, .035, -.004, .004)], 'fanb', b, n=28, p=.7); q.rotation_euler.x = .20; box((.34, .012, .002), (.47, 0, -.012), 'fanw', 0, b, (.20, 0, 0))
    return r
FR = fan(ROOM, (-.15, -.10, 2.52)); BKT = []
def bucket(loc): e = empty('bk', loc, ROOM); cyl(.118, .30, (0, 0, .15), 'buck', par=e, seg=40, w=.008, r2=.152); cyl(.138, .012, (0, 0, .297), 'water', par=e, seg=40, w=0); bpy.ops.mesh.primitive_torus_add(major_radius=.153, minor_radius=.009, location=(0, 0, .30)); q = bpy.context.object; q.data.materials.append(M['buck']); q.parent = e; tube([(-.155, 0, .28), (-.16, -.10, .22), (0, -.19, .17), (.16, -.10, .22), (.155, 0, .28)], .005, 'chrome', e); BKT.append(e); return e
for k in range(18): bucket((-.92 + (k % 6) * .345 + (.0 if (k // 6) % 2 else .10), -.35 - (k // 6) * .36, 0))
ACU = empty('acu', (.75, 2.30, 2.55), ROOM); box((1.05, .22, .30), (0, 0, 0), 'acw', .05, ACU); box((.92, .02, .035), (0, -.115, -.10), 'drk', .004, ACU); box((.05, .01, .018), (.40, -.113, .06), 'acl', 0, ACU); COOL = [box((.86, .012, .05), (0, 0, 0), 'acl', .02, ACU) for _ in range(5)]
RL += [area((-.95, 2.25, 1.9), (0, -1, .6), 30, 1.3, (.45, .62, 1), ROOM), area((1.9, -2.0, 2.7), (-.3, .2, .4), 85, 1.0, (1, .78, .50), ROOM), area((-1.6, -2.2, 1.4), (0, -.3, 1.6), 22, 1.4, (1, .86, .70), ROOM)]
# ---------------------------------------------------------------- the Pelton wheel: vertical shaft, 21 double buckets; the jet comes along +x
WH = empty('wh', (0, 0, 0), PEL); RP = 1.5; cyl(1.17, .16, (0, 0, 0), 'bronze', par=WH, seg=96, w=.02); cyl(.50, .34, (0, 0, 0), 'bronze', par=WH, seg=64, w=.03); [cyl(.035, .40, (.36 * math.cos(k * .785), .36 * math.sin(k * .785), 0), 'steel', par=WH, seg=12, w=0) for k in range(8)]
def cup():
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1, matrix=__import__('mathutils').Matrix.Rotation(P2, 4, 'Y')); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x < -.02], context='VERTS'); me = bpy.data.meshes.new('cup'); bm.to_mesh(me); bm.free(); return me
CP = cup(); NB = 21
for k in range(NB):
    a = k * 2 * math.pi / NB; e = empty('b', (RP * math.cos(a), RP * math.sin(a), 0), WH); e.rotation_euler.z = a + P2   # local +x = the way the rim travels
    for s in (1, -1): o = bpy.data.objects.new('cup', CP); sc.collection.objects.link(o); o.parent = e; o.scale = (.19, .27, .175); o.location = (0, 0, s * .168); (CP.materials.append(M['bronze']) if not CP.materials else None); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .10; [setattr(p, 'use_smooth', True) for p in CP.polygons]
    box((.10, .26, .10), (.03, .33, 0), 'bronze', .02, e)
NOZ = empty('noz', (-1.15, -RP, 0), PEL); loft([(-2.6, .46, -.46, .46), (-1.6, .46, -.46, .46), (-.9, .40, -.40, .40), (-.3, .27, -.27, .27), (0, .21, -.21, .21)], 'steel', NOZ, n=56, p=1, sub=1); bpy.ops.mesh.primitive_torus_add(major_radius=.47, minor_radius=.07, location=(-1.6, 0, 0), rotation=(0, P2, 0)); q = bpy.context.object; q.data.materials.append(M['gene']); q.parent = NOZ; [cyl(.035, .22, (-1.6, .47 * math.cos(k * .5236), .47 * math.sin(k * .5236)), 'chrome', (0, P2, 0), NOZ, 10, 0) for k in range(12)]
JET = loft([(0, .19, -.19, .19), (.3, .165, -.165, .165), (.9, .18, -.18, .18), (1.12, .24, -.21, .21), (1.2, .30, -.26, .26)], 'jet', PEL, n=40, p=1); JET.location = (-1.16, -RP, 0); _rr = random.Random(3); DRO = [ball((0, 0, 0), (.02,) * 3, 'jet', PEL, 10) for _ in range(800)]; DRP_ = [(_rr.random(), _rr.choice((1, -1)), _rr.gauss(0, 1), _rr.gauss(0, 1), _rr.uniform(.35, 1.25)) for _ in DRO]
SHF = cyl(.20, 3.0, (0, 0, 1.65), 'steel', par=PEL, seg=48, w=0); GN = empty('gn', (0, 0, 0), PEL); ROR = empty('ror', (0, 0, 3.35), PEL); cyl(1.02, .85, (0, 0, 0), 'drk', par=ROR, seg=72, w=.02); [(box((.16, .30, .86), (1.06 * math.cos(k * .3927), 1.06 * math.sin(k * .3927), 0), 'copper', .03, ROR, (0, 0, k * .3927))) for k in range(16)]; cyl(.42, .16, (0, 0, .50), 'chrome', par=ROR, seg=48, w=.02)
def arc(r0, r1, z0, z1, m, a0, a1, n=72):   # part of a thick ring, so the inside stays visible
    V = [(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(a0, a1, n) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))]; F_ = [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(n - 1) for j in range(4)] + [(3, 2, 1, 0), tuple(4 * (n - 1) + j for j in range(4))]; o = mesh(V, F_, m, GN, 'arc', True); o.data.set_sharp_from_angle(angle=.7); return o
A0, A1 = .1, 3.75; arc(1.32, 1.86, 2.78, 3.92, 'gene', A0, A1); arc(1.25, 1.34, 2.86, 3.84, 'drk', A0, A1); [box((.10, .07, 1.30), (1.27 * math.cos(a), 1.27 * math.sin(a), 3.35), 'copper', .02, GN, (0, 0, a)) for a in np.linspace(A0 + .05, A1 - .05, 28)]; arc(1.20, 1.90, 2.62, 2.78, 'gene', A0, A1); SPK = [ball((0, 0, 0), (.055,) * 3, 'spark', GN, 14) for _ in range(9)]; CBL = [Vector(p) for p in ((1.6, .9, 3.9), (1.9, 1.2, 4.3), (2.6, 1.6, 4.7), (3.8, 2.0, 5.0), (5.5, 2.4, 5.1))]; tube(CBL, .05, 'copper', GN)
M['floor2'] = mat('floor2', (.07, .065, .06), 0, .85, 0, .3, 3); M['floor2'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = .1; box((60, 60, .2), (0, 0, -1.6), 'floor2', 0, PEL); box((.3, 60, 30), (-9, 0, 10), 'hallw', 0, PEL); box((60, .3, 30), (0, 9, 10), 'hallw', 0, PEL)
area((3.5, -6, 5.5), (0, -.5, .6), 900, 3, (1, .84, .62), PEL); area((-4.5, -5.5, 2.5), (0, -1.2, .2), 360, 2.5, (.62, .80, 1), PEL); area((0, 2.5, 8.5), (0, 0, 3.2), 620, 3, (1, .88, .70), PEL); area((4.5, 1.5, .8), (0, 0, .3), 160, 2, (1, .6, .3), PEL)
# ---------------------------------------------------------------- the outflow: a tunnel mouth, a green hill, the river
mesh([(x, y, (0 if abs(x) < 4.4 else min(3.2, (abs(x) - 4.4) * .8) + .25 * mno.noise(Vector((x * .3, y * .3, 1)))) - .9 - (6 if abs(x) < 4 and 8.6 < y < 20 else 0) + (max(0, y - 9.5) * .9 + 4.2 if y > 9.5 else 0) + .9 * mno.noise(Vector((x * .09, y * .09, 4))) * (abs(x) > 6 or y > 11)) for y in np.linspace(-70, 60, 131) for x in np.linspace(-65, 65, 131)], quads(131, 131), 'grass', RIV, 'bank'); mesh([(x, y, -.25) for y in np.linspace(-70, 11, 60) for x in np.linspace(-6, 6, 14)], quads(60, 14), 'rvw', RIV, 'rv')
def portal():
    w_ = box((15.0, .9, 9.2), (0, 9.6, 2.6), 'conc', 0, RIV); k = cyl(3.0, 4, (0, 9.6, 1.1), 'conc', (P2, 0, 0), RIV, 72, 0); k2 = box((6.0, 4, 6), (0, 9.6, -1.9), 'conc', 0, RIV)
    for q in (k, k2): m_ = w_.modifiers.new('b', 'BOOLEAN'); m_.object = q; m_.operation = 'DIFFERENCE'; m_.solver = 'EXACT'; q['cut'] = 1
    for q in range(25): a = math.pi * q / 24; box((.62, .5, .36), (3.25 * math.cos(a), 9.05, 1.1 + 3.25 * math.sin(a)), 'conc', .05, RIV, (0, P2 - a, 0))
    [box((.6, .5, 2.2), (s_ * 3.28, 9.05, .1), 'conc', .05, RIV) for s_ in (1, -1)]; box((15.6, 1.3, .45), (0, 9.5, 7.3), 'conc', .06, RIV); box((7, .2, 9), (0, 10.5, 2), 'black', 0, RIV)
portal(); _g = np.random.default_rng(4); _p = np.stack([_g.uniform(-60, 60, 5200), _g.uniform(-55, 58, 5200)], -1); _p = _p[((np.abs(_p[:, 0]) > 9.5) & (_p[:, 1] < 9)) | ((_p[:, 1] > 13) & (np.abs(_p[:, 0]) > 8.6)) | (_p[:, 1] > 21)]; forest(np.array([(x, y, (2.3 if y < 9.5 else (y - 9.5) * .9 + 3.3) + 0) for x, y in _p]), _g.uniform(1.1, 2.6, len(_p)), RIV, 'f9'); FOM = [ball((0, 0, 0), (.5, .09, .03), 'foamw', RIV, 12) for _ in range(46)]; FP_ = [(_rr.uniform(-4, 4), _rr.random(), _rr.uniform(.35, 1.3)) for _ in FOM]
S = [0, T[2], T[3], T[4], T[6], T[7], T[8], T[9], T[12], T[14], T[16], T[18], T[20], T[21]]
ALLO = [GEO, SEC, CUT, HALL, ROOM, PEL, RIV]; PLACE = [ROOM, ROOM, GEO, GEO, CUT, CUT, CUT, PEL, PEL, PEL, HALL, ROOM, RIV, ROOM]
def state(t):
    sky.sun_elevation = math.radians(32); sky.sun_rotation = math.radians(120); n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); place = PLACE[n - 1]; [vis(q, q is place) for q in ALLO]; [setattr(o, 'hide_render', True) for o in RIV.children if o.get('cut')]
    for m_ in ('lake', 'river'): M[m_].node_tree.nodes[M[m_]['mp']].inputs['Location'].default_value = (t * .10, t * .06, t * .12)
    M['rvw'].node_tree.nodes[M['rvw']['mp']].inputs['Location'].default_value = (0, t * 2.2, t * .3)
    if place is GEO:
        light((-.75, .25, -.75), 4.2, (1, .90, .76), .10); CLINE.hide_render = True; [vis(q, False) for q in AW + AH + AB + [TAPE, BUSF, KD]]; [setattr(o, 'hide_render', True) for o in MIST]
        try: gates([0.] * 5)
        except NameError: pass
        if n == 3: an = lerp(-.45, .12, e); look(dn * (58 * math.cos(an)) + al * (58 * math.sin(an)) + Vector((0, 0, 6)), Vector((0, 0, -2.5)), 26)
        else: q = ramp(t, T[5] - .1, max(1., b - T[5])); look(dn * lerp(44, 10, q) + al * lerp(3, -20, q) + Vector((0, 0, lerp(-2, 74, q))), dn * lerp(0, -60, q) + al * lerp(0, -40, q) + Vector((0, 0, lerp(-5, 0, q))), lerp(27, 24, q))
    elif place is CUT:
        light((-.25, .80, -.55), 3.6, (1, .93, .82), .10); d0 = 0 if n == 5 else max(0, t - T[7]) * (LT + 30) / max(2., T[9] - T[7]) * 1.05
        for i, o in enumerate(FL): d = d0 - i * 8.6; on = 0 <= d < LT; o.hide_render = not on; p, dr = along(max(0, min(LT - 1, d))); o.location = p + Vector((0, -1.3, 0)); o.rotation_euler = dr.to_track_quat('Z', 'Y').to_euler()
        if n == 5: look(k2w(lerp(262, 285, e), lerp(-165, -95, e), lerp(-10, -38, e)), k2w(lerp(262, 292, e), 4, lerp(-14, -48, e)), lerp(28, 30, e))
        elif n == 6: look(k2w(lerp(24, 190, e), lerp(-95, -80, e), lerp(20, 6, e)), k2w(lerp(28, 196, e), 4, lerp(-3, -8, e)), 30)
        else: look(k2w(lerp(205, 284, e), lerp(-88, -74, e), lerp(2, -44, e)), k2w(lerp(212, 288, e), 4, lerp(-12, -52, e)), lerp(30, 32, e))
    elif place is HALL:
        light((0, 0, -1), 0, (1, 1, 1), .02); [setattr(q.rotation_euler, 'z', t * 5.2 + i) for i, q in enumerate(ROT)]; look(h2w(lerp(-5.0, 4.5, e), lerp(-5.4, -6.4, e), lerp(7.8, 6.2, e)), h2w(lerp(15, 24, e), .6, lerp(3.0, 2.4, e)), 21)
    elif place is ROOM:
        light((0, 0, -1), 0, (1, 1, 1), .01); FR.rotation_euler.z = -t * 8.2; vis(ACU, n == 14)
        for k, q in enumerate(BKT):
            w_ = (t - T[1] + .25 - k * .085) if n == 1 else 9 if n == 12 else 0; vis(q, w_ > 0 and n in (1, 12)); q.scale = (1, 1, max(.02, bounce(w_ * 1.6)))
        for k, q in enumerate(COOL): f_ = (t * .55 + k / 5) % 1; q.location = (0, -.16 - .95 * f_, -.16 - 1.0 * f_ * f_); q.scale = (1, 1, 1 - f_); q.hide_render = n != 14 or f_ > .93
        if n == 1: w_ = ramp(t, T[1] - .75, 1.0); look(r2w(lerp(.35, .05, w_), lerp(-2.25, -2.32, w_), lerp(.95, 1.72, w_)), r2w(lerp(-.1, .02, w_), lerp(.25, .25, w_), lerp(2.12, .62, w_)), lerp(21, 19, w_), 6, r2w(-.1, -.4, 1.2))
        elif n == 2: look(r2w(lerp(.5, .15, e), lerp(-1.35, -1.0, e), lerp(1.25, 1.35, e)), r2w(-.15, -.08, 2.34), 26, 5, r2w(-.15, -.1, 2.5))
        elif n == 12: w_ = ramp(t, T[19] - .2, 1.); look(r2w(lerp(.5, -.25, e), lerp(-2.3, -1.75, e), lerp(1.5, 1.05, e)), r2w(lerp(0, -.05, e), lerp(-.4, -.55, e), lerp(.55, .48, e)), lerp(22, 25, e), 6, r2w(0, -.7, .3))
        else: look(r2w(lerp(-.9, -.35, e), lerp(-2.2, -1.6, e), lerp(1.35, 1.65, e)), r2w(lerp(.45, .62, e), 2.2, lerp(1.72, 2.02, e)), lerp(21, 24, e), 6, r2w(.6, 1.9, 2.2))
    elif place is PEL:
        light((0, 0, -1), 0, (1, 1, 1), .012); sp = 3.0 if n > 8 else 3.0 * ramp(t, T[10], 1.2); th = 3.0 * max(0, t - T[10]); WH.rotation_euler.z = ROR.rotation_euler.z = th; vis(GN, n == 10); vis(ROR, n == 10); SHF.hide_render = n == 8; on = ramp(t, a + .1, .25) if n == 8 else 1; JET.scale = (max(.02, on), 1 + .05 * math.sin(t * 31), 1 + .05 * math.cos(t * 27)); WH.scale = (1, 1, 1)
        for o, (p0, s_, g1, g2, sz) in zip(DRO, DRP_): f_ = (t * 2.3 + p0) % 1; o.location = (.02 + .55 * g1 * f_, -RP - .08 - .85 * f_ * abs(g2), s_ * (.22 + 1.5 * f_ * (.6 + .4 * abs(g1))) - 1.0 * f_ * f_); k_ = .021 * sz * (1 - .5 * f_); o.scale = (k_, k_, k_ * 2.2); o.rotation_euler = (.5 * abs(g2) * -s_, .5 * g1 * s_, 0); o.hide_render = on < .9 or (n == 8 and t < a + .45)
        for k, q in enumerate(SPK): f_ = (t * .9 + k / 9) % 1 * 3.99; i_ = int(f_); q.location = CBL[i_].lerp(CBL[i_ + 1], f_ - i_); q.hide_render = n != 10 or t < T[15] - .25
        if n == 8: look(p2w(lerp(-3.4, -.9, e), lerp(-5.4, -5.0, e), lerp(1.3, .9, e)), p2w(lerp(-1.1, -.35, e), -RP + .2, lerp(.10, .05, e)), lerp(26, 29, e), 5, p2w(-.9, -RP, 0))
        elif n == 9: w_ = ramp(t, T[13] - .4, 1.3); look(p2w(lerp(1.3, 2.4, w_), lerp(-4.3, -5.4, w_), lerp(.9, 3.6, w_)), p2w(lerp(-.1, .1, w_), lerp(-1.3, -.5, w_), lerp(.05, -.05, w_)), lerp(30, 27, w_), 6, p2w(0, -1.5, 0))
        else: w_ = ramp(t, a + .1, 1.5); look(p2w(lerp(3.2, 4.6, e), lerp(-6.6, -7.2, e), lerp(2.2, lerp(3.6, 4.1, e), w_)), p2w(.1, 0, lerp(.8, 2.15, w_)), lerp(28, 27, w_), 7, p2w(0, -1, 2.5))
    else:
        light((-.45, .60, -.62), 4.0, (1, .86, .66), .10); look(v2w(lerp(5.5, 2.6, e), lerp(-16, -10.5, e), lerp(4.6, 3.0, e)), v2w(lerp(-.4, 0, e), 9, lerp(1.9, 2.1, e)), 25)
        for o, (x0, p0, s_) in zip(FOM, FP_): f_ = (t * .16 * s_ + p0) % 1; o.location = (x0 * (1 - .25 * (1 - f_)), 9 - 26 * f_, -.22); o.scale = (.028 * s_, .75 * s_, .010)
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = dict(PIN); P.update(tun=k2w(130, 0, -5.5), sh=k2w(258, 0, -36), ph=k2w(302, 0, -54), noz=p2w(-1.7, -RP, .25), whl=p2w(1.1, -1.0, -.1), gen=p2w(1.55, -1.1, 3.5), ror=p2w(-.3, -1.1, 3.35))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
exec("if __name__ == '__main__':" + _i3.split("if __name__ == '__main__':")[1])
