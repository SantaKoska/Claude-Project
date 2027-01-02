# Inside EP13 (why a JCB lifts its own wheels): path-traced Cycles film. Reuses the road, lot and kit of auto31.py and meter05.py; new: a backhoe loader with a working arm, bucket, stabiliser legs and turning seat, a cut-open tyre, a 15-foot pit.
# python3 tools/blender/jcb13.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 27 spoken cues of build/inside13/ev.json ("c"). The machine carries no maker's logo.
import os, sys
__file__ = os.path.abspath(__file__); _D = os.path.dirname(__file__); _m5 = open(os.path.join(_D, 'meter05.py')).read().replace("'inside05'", "'inside13'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0])
def key(x, y, e): fill((x + 13, y, 6.5), (x, 0, 1.1), e, 5)
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
R_ = math.radians
M.update(jyel=mat('jyel', (.86, .50, .003), 0, .36, .45, .03, 30), frame=mat('frame', (.030, .031, .035), .3, .5, .15, .12, 60), rim=mat('rim', (.78, .76, .70), 0, .4, .3), rodm=mat('rodm', (.86, .87, .90), 1, .12), cabin=mat('cabin', (.05, .055, .065), 0, .5, .2), soil=mat('soil', (.24, .085, .035), 0, .95, 0, 1., 5, (.13, .045, .022)), soil2=mat('soil2', (.42, .22, .09), 0, .95, 0, 1., 4, (.30, .13, .05)), soil3=mat('soil3', (.30, .24, .18), 0, .95, 0, 1., 4, (.20, .15, .11)), redarr=mat('redarr', (.90, .03, .01), 0, .35, .5, emit=.4), limeg=mat('limeg', (.40, .95, .05), 0, .35, .3, emit=.8), sky=mat('skyb', (.05, .45, 1), 0, .3, emit=.9), airb=mat('airb', (.75, .93, 1), 0, .2, .4, emit=1.6), tail=mat('tail', (.8, .02, .01), 0, .3, .5, emit=.4), plate=mat('plate', (.95, .72, .05), 0, .4, .3))
M['glassd'] = thin_glass('glassd'); xray('xair', (.45, .78, 1))
def prism(pts, y0, y1, m, par, w=.012):   # a flat shape in the x-z plane given a thickness along y
    me = bpy.data.meshes.new('pr'); bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; b = [bm.verts.new((x, y1, z)) for x, z in pts]; n = len(pts); bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i], b[i], b[(i + 1) % n], a[(i + 1) % n])) for i in range(n)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = add(me, m, 'prism', par); [setattr(p, 'use_smooth', False) for p in me.polygons]; return bev(o, w, 2) if w else o
def shell(pts, y0, y1, th, m, par):   # a bent sheet of steel
    me = bpy.data.meshes.new('sh'); V = [(x, y, z) for x, z in pts for y in (y0, y1)]; me.from_pydata(V, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pts) - 1)]); o = add(me, m, 'shell', par); s = o.modifiers.new('so', 'SOLIDIFY'); s.thickness = th; s.offset = 0; return o
def arc(cx, cz, r, a0, a1, n=14): return [(cx + r * math.cos(R_(a0 + (a1 - a0) * i / n)), cz + r * math.sin(R_(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
# ---------------------------------------------------------------- wheels: axis y, standing wheel centre at the origin of its empty
def wheel(R, Wd, rr, lugs, loc, par):
    st = empty('steer', loc, par); e = empty('spin', (0, 0, 0), st); h = Wd / 2
    q = loft([(-h, rr, -rr, rr), (-h * 1.02, rr + (R - rr) * .55, -(rr + (R - rr) * .55), rr + (R - rr) * .55), (-h * .80, R * .955, -R * .955, R * .955), (0, R * .965, -R * .965, R * .965), (h * .80, R * .955, -R * .955, R * .955), (h * 1.02, rr + (R - rr) * .55, -(rr + (R - rr) * .55), rr + (R - rr) * .55), (h, rr, -rr, rr)], 'rubber', e, n=72, p=1, cap=False, sub=1); q.rotation_euler = (0, 0, P2)
    for k in range(lugs):
        for s in (1, -1): a = (k + (.5 if s > 0 else 0)) * 6.28318 / lugs; o = box((.055 * R / .7 + .012, h * 1.12, .07 * R / .7), (0, 0, 0), 'rubber', .008, e); o.matrix_basis = Matrix.Rotation(-a, 4, 'Y') @ Matrix.Translation((R * .965, s * h * .50, 0)) @ Matrix.Rotation(s * .62, 4, 'X') @ Matrix.Rotation(P2, 4, 'Y')
    cyl(rr * 1.01, Wd * .72, (0, 0, 0), 'rim', (P2, 0, 0), e, 56, .01); [cyl(rr * .84, .02, (0, s * Wd * .365, 0), 'frame', (P2, 0, 0), e, 48, 0) for s in (1, -1)]; [cyl(rr * .62, .05, (0, s * Wd * .36, 0), 'rim', (P2, 0, 0), e, 48, .012) for s in (1, -1)]; [cyl(rr * .30, .10, (0, s * Wd * .40, 0), 'jyel', (P2, 0, 0), e, 32, .015) for s in (1, -1)]
    [cyl(.016 * R / .7 + .004, .03, (rr * .47 * math.cos(a), s * (Wd * .36 + .03), rr * .47 * math.sin(a)), 'chrome', (P2, 0, 0), e, 8, 0) for a in [k * .7854 for k in range(8)] for s in (1, -1)]; return st, e
JCB = empty('JCB'); RW, FW, RX, FX = .705, .455, -.95, 1.22; BW = [wheel(RW, .43, .40, 20, (RX, s * .82, RW), JCB) for s in (-1, 1)]; SW_ = [wheel(FW, .25, .24, 18, (FX, s * .86, FW), JCB) for s in (-1, 1)]; EW = [wheel(RW, .40, .40, 20, (FX + .12, s * .90, RW), JCB) for s in (-1, 1)]
# ---------------------------------------------------------------- body: nose to +x
BODY = empty('BODY', (0, 0, 0), JCB); box((3.5, .62, .30), (.10, 0, .78), 'frame', .03, BODY); box((.22, 1.55, .20), (FX, 0, .455), 'frame', .03, BODY); box((.26, 1.30, .28), (RX, 0, RW), 'frame', .04, BODY)
loft([(.30, .45, .90, 1.66), (1.10, .44, .90, 1.56), (1.75, .42, .90, 1.44), (1.92, .385, .94, 1.37)], 'jyel', BODY, n=56, p=.22); box((.03, .62, .34), (1.925, 0, 1.13), 'frame', .02, BODY); [box((.012, .58, .018), (1.945, 0, 1.00 + k * .055), 'chrome', .004, BODY) for k in range(5)]
tube([(1.25, -.30, 1.45), (1.25, -.30, 1.95), (1.20, -.30, 2.05)], .035, 'frame', BODY); [box((.50, .012, .16), (1.05, s * .446, 1.25), 'frame', .01, BODY) for s in (1, -1)]
for s in (1, -1):
    shell([(x, z) for x, z in arc(RX, RW, .80, 18, 168)], s * .57, s * 1.05, .03, 'jyel', BODY); prism([(.33, .88), (.33, 1.5), (-.25, 1.5), (-.10, 1.1), (-.12, .88)], s * .52, s * .60, 'jyel', BODY); box((.34, .30, .03), (.12, s * .78, .55), 'frame', .008, BODY); box((.34, .30, .03), (.12, s * .76, .86), 'frame', .008, BODY); tube([(-.03, s * .62, .86), (-.03, s * .88, .55)], .014, 'frame', BODY)
    tube([(.36, s * .70, 1.45), (.34, s * .70, 2.0), (.16, s * .69, 2.82)], .035, 'cabin', BODY); tube([(-.45, s * .71, 1.50), (-.46, s * .71, 2.82)], .030, 'cabin', BODY); tube([(-1.34, s * .70, 1.40), (-1.32, s * .69, 2.82)], .035, 'cabin', BODY)
    box((1.72, .05, .06), (-.49, s * .70, 1.47), 'cabin', .015, BODY); g = prism([(.33, 1.5), (.32, 2.0), (.14, 2.78), (-1.31, 2.78), (-1.32, 1.5)], s * .700, s * .704, 'glassd', BODY, 0); g['gl'] = 1
    box((.05, .16, .10), (.10, s * .52, 2.95), 'frame', .02, BODY); ball((.13, s * .52, 2.95), (.02, .07, .045), 'lamp', BODY); box((.05, .16, .10), (-1.30, s * .52, 2.95), 'frame', .02, BODY); tube([(.34, s * .71, 2.0), (.50, s * .92, 2.05), (.50, s * .95, 1.95)], .012, 'frame', BODY); box((.04, .20, .30), (.50, s * .97, 1.86), 'frame', .02, BODY); ball((1.90, s * .30, 1.28), (.03, .08, .06), 'lamp', BODY); box((.03, .10, .14), (-1.86, s * .62, 1.05), 'tail', .01, BODY)
loft([(.24, .70, 2.80, 2.90), (.16, .76, 2.79, 2.95), (-1.30, .76, 2.79, 2.95), (-1.42, .70, 2.80, 2.90)], 'jyel', BODY, n=56, p=.25); box((.04, 1.36, .06), (.36, 0, 1.47), 'cabin', .015, BODY); box((.04, 1.36, .06), (-1.33, 0, 1.47), 'cabin', .015, BODY); box((1.62, 1.10, .06), (-.49, 0, 1.02), 'cabin', .01, BODY); ball((-.50, .50, 3.0), (.06, .06, .08), 'orange', BODY)
ws = sheet(1.34, 1.32, 'glassd', BODY); ws.location = (.335, 0, 1.5); ws.rotation_euler = (0, -.14, 0); ws['gl'] = 1; box((.28, .60, .50), (.12, 0, 1.28), 'cabin', .05, BODY); tube([(.05, 0, 1.40), (-.03, 0, 1.68)], .022, 'frame', BODY)
bpy.ops.mesh.primitive_torus_add(major_radius=.17, minor_radius=.015, rotation=(0, -.5, 0)); t_ = bpy.context.object; t_.data.materials.append(M['frame']); t_.parent = BODY; t_.location = (-.04, 0, 1.70); [(tube([(-1.12, s * .16, 1.05), (-1.10, s * .16, 1.55)], .014, 'chrome', BODY), ball((-1.10, s * .16, 1.57), (.035,) * 3, 'redarr', BODY)) for s in (1, -1)]
box((.02, .50, .11), (-1.885, 0, .88), 'plate', .004, BODY); label('KL 00 J 0013', .064, (-1.898, 0, .88), (P2, 0, -P2), 'black', BODY, .001)
SEATE = empty('seat', (-.48, 0, 0), BODY); box((.46, .50, .12), (.0, 0, 1.44), 'seat', .04, SEATE); box((.11, .48, .58), (-.24, 0, 1.74), 'seat', .04, SEATE, (0, -.10, 0)); cyl(.07, .36, (0, 0, 1.22), 'frame', par=SEATE); DRV = person('shirt', -.02, 1.52, SEATE, False)
# ---------------------------------------------------------------- loader arms and bucket at the front
LA = empty('LA', (.42, 0, 1.52), BODY)
for s in (1, -1): prism([(-.08, .09), (1.00, .02), (1.92, -.86), (2.00, -1.14), (1.84, -1.16), (1.72, -.96), (.92, -.16), (-.08, -.09)], s * .54, s * .63, 'jyel', LA)
cyl(.05, 1.10, (1.20, 0, -.28), 'frame', (P2, 0, 0), LA, 24, 0); LB = empty('LB', (1.92, 0, -1.08), LA); BKP = [(.02, .52), (-.06, .30), (-.05, -.02), (.04, -.30), (.22, -.41), (.92, -.44)]
shell(BKP, -1.12, 1.12, .035, 'jyel', LB); [prism(BKP + [(.90, -.36), (.16, .50)], s * 1.10, s * 1.13, 'jyel', LB, .006) for s in (1, -1)]; box((.16, 2.28, .03), (.96, 0, -.44), 'steel', .004, LB); [box((.20, .07, .05), (1.06, (k - 3) * .34, -.435), 'steel', .012, LB) for k in range(7)]
def ram(par, r, Lb, Lr, y):  a = cyl(r, Lb, (0, 0, 0), 'frame', par=par, seg=24, w=.006); b = cyl(r * .55, Lr, (0, 0, 0), 'rodm', par=par, seg=20, w=0); return a, b, Lb, Lr, y
def setram(q, p0, p1): a, b, Lb, Lr, y = q; u = Vector((p0[0], y, p0[1])); v = Vector((p1[0], y, p1[1])); d = (v - u).normalized(); r = d.to_track_quat('Z', 'Y').to_euler(); a.location = u + d * Lb / 2; b.location = v - d * Lr / 2; a.rotation_euler = b.rotation_euler = r
LR = [ram(BODY, .055, .85, .95, s * .49) for s in (1, -1)]
def loader(up, tilt=0.):   # up: radians the arms rise, tilt: bucket curls back
    LA.rotation_euler.y = -up; LB.rotation_euler.y = up - tilt; c, s = math.cos(up), math.sin(up); p = (1.15 * c - (-.25) * s + .42, 1.15 * s + (-.25) * c + 1.52); [setram(q, (.25, .98), p) for q in LR]
# ---------------------------------------------------------------- stabiliser legs
box((.16, 2.14, .22), (-1.72, 0, .62), 'frame', .03, BODY); box((.16, 2.14, .20), (-1.72, 0, 1.28), 'frame', .03, BODY); LEG = []
for s in (1, -1): box((.20, .20, 1.30), (-1.72, s * 1.02, 1.05), 'jyel', .02, BODY); e = empty('leg', (-1.72, s * 1.02, 0), BODY); box((.13, .13, 1.25), (0, 0, .72), 'rodm', .01, e); box((.46, .44, .07), (0, 0, .035), 'frame', .02, e); [prism([(-.16, .07), (.16, .07), (.06, .22), (-.06, .22)], q * .05, q * .08, 'frame', e, .005) for q in (1, -1)]; LEG.append(e)
def legs(z): [setattr(e.location, 'z', z) for e in LEG]
def lift(h, lg=None):   # rear wheels h metres above the ground, turning about the front tyres
    ph = h / (FX - RX); JCB.rotation_euler.y = ph; JCB.location.z = JZ + FX * ph; legs(-(FX + 1.72) * ph if lg is None else lg)
# ---------------------------------------------------------------- the digging arm: boom, dipper, bucket; local +x runs outwards, local -z is the upper side
LB_, LD_ = 2.70, 1.95; KP = empty('KP', (-1.92, 0, .95), BODY); box((.24, .34, .80), (.02, 0, .0), 'frame', .04, KP); [cyl(.07, .40, (-.02, 0, z), 'steel', par=KP, seg=24) for z in (.22, -.22)]
BM = empty('BM', (0, 0, 0), KP); [prism([(-.10, .08), (.10, .12), (1.25, -.20), (2.60, .10), (2.80, .06), (2.78, -.08), (1.35, -.52), (1.05, -.50), (-.08, -.10)], s * .07, s * .15, 'jyel', BM) for s in (1, -1)]; prism([(.1, .09), (1.25, -.24), (2.5, .05), (2.5, -.06), (1.3, -.46), (.1, -.08)], -.07, .07, 'jyel', BM)
DP = empty('DP', (LB_, 0, 0), BM); prism([(-.52, -.20), (-.44, -.30), (.05, -.20), (1.90, -.08), (2.02, 0), (1.92, .08), (0, .13), (-.15, .10)], -.065, .065, 'jyel', DP); cyl(.07, .36, (0, 0, 0), 'steel', (P2, 0, 0), DP, 28)
BK = empty('BK', (LD_, 0, 0), DP); BP = [(-.06, -.10), (.14, -.38), (.44, -.50), (.74, -.40), (.94, -.14), (1.00, .12)]; shell(BP, -.33, .33, .03, 'frame', BK); [prism(BP + [(.92, .12), (.10, .10)], s * .32, s * .35, 'frame', BK, .006) for s in (1, -1)]; [prism([(.94, .06), (1.05, .10), (1.16, .30), (1.00, .16)], k * .145 - .03, k * .145 + .03, 'steel', BK, .005) for k in (-2, -1, 0, 1, 2)]; cyl(.05, .56, (0, 0, 0), 'steel', (P2, 0, 0), BK, 24); [prism([(-.10, .08), (.12, .10), (.10, -.34), (-.08, -.22)], s * .10, s * .13, 'frame', BK, .004) for s in (1, -1)]
LOADS = ball((.52, 0, -.06), (.44, .30, .30), 'soil', BK, 40); R1 = ram(KP, .065, 1.0, 1.0, 0.); R2 = ram(BM, .060, 1.05, 1.15, 0.); R3 = ram(DP, .050, .85, .85, 0.)
def rot2(p, a): c, s = math.cos(a), math.sin(a); return (c * p[0] + s * p[1], -s * p[0] + c * p[1])   # the same turn as rotation_euler.y = a, in (x, z)
def arm(a, b, c_, full=False, swing=0.):   # degrees above the level, pointing back
    A_, B_, C_ = R_(180 + a), R_(180 + b), R_(180 + c_); KP.rotation_euler.z = swing; BM.rotation_euler.y = A_; DP.rotation_euler.y = B_ - A_; BK.rotation_euler.y = C_ - B_; LOADS.hide_render = not full
    setram(R1, (-.06, -.30), rot2((1.10, -.18), A_)); q = rot2((-.48, -.25), B_ - A_); setram(R2, (.95, -.56), (q[0] + LB_, q[1])); q = rot2((.02, -.30), C_ - B_); setram(R3, (.15, -.27), (q[0] + LD_, q[1]))
POSES = [(0, 28, -35, -60, 0), (.22, 8, -62, -98, 0), (.50, 12, -96, -172, 1), (.72, 44, -86, -186, 1), (.88, 46, -50, -120, 1), (1, 28, -35, -60, 0)]
def dig(p):
    p %= 1.
    for q, r in zip(POSES, POSES[1:]):
        if p <= r[0]: u = sm((p - q[0]) / (r[0] - q[0])); arm(*[lerp(q[k], r[k], u) for k in (1, 2, 3)], full=bool(q[4]) and p < .84); return
def parked(): arm(72, -52, -150)
# ---------------------------------------------------------------- soil: a work-site floor, a heap with a hole, the cut earth with a pit
_r = random.Random(3)
def heap(rad, hh, hole, m='soil', seed=1):
    r_ = random.Random(seed); ph = [(r_.uniform(1, 5), r_.uniform(0, 6.28), r_.uniform(.03, .09)) for _ in range(9)]; V = []; F = []; NR, NA = 26, 72
    for i in range(NR + 1):
        for j in range(NA): a = 6.28318 * j / NA; q = i / NR; g = math.exp(-((q - .48) / .22) ** 2) if hole else (1 - q * q) ** 1.5; w_ = 1 + sum(k * math.sin(f * a + p_ + .35 * q * f) for f, p_, k in [(round(f), p_, k * .6) for f, p_, k in ph]); V.append((rad * q * math.cos(a) * w_, rad * q * math.sin(a) * w_, hh * g * w_ + .05 * r_.random() * g * hh - .02))
    for i in range(NR):
        for j in range(NA): k = (j + 1) % NA; F.append((i * NA + j, (i + 1) * NA + j, (i + 1) * NA + k, i * NA + k))
    me = bpy.data.meshes.new('heap'); me.from_pydata(V, [], F); return add(me, m, 'heap')
SITE = heap(9.5, .0, False); SITE.location = (LOT, 0, .045); SITE.scale.z = .2; HEAP = heap(1.9, .55, True, 'soil', 5); PILE = heap(1.5, .85, False, 'soil2', 8); CLOD = [ball((0, 0, 0), (.05, .06, .045), 'soil', None, 10) for _ in range(40)]
CUT = empty('CUT'); DH = 4.85
for z0, z1, m in ((DH - .55, DH, 'soil'), (DH - 2.6, DH - .55, 'soil2'), (0, DH - 2.6, 'soil3')): box((6.3, 3.0, z1 - z0), (.90, 0, (z0 + z1) / 2), m, .02, CUT); box((2.2, 3.0, z1 - z0), (-5.95, 0, (z0 + z1) / 2), m, .02, CUT); box((2.8, .4, z1 - z0), (-3.5, 1.3, (z0 + z1) / 2), m, .01, CUT)
RUL = empty('RUL', (-4.82, -1.56, 0), CUT); box((.13, .05, 4.57), (0, 0, DH - 2.285), 'white', .008, RUL); [box((.13, .056, .76), (0, -.002, DH - .38 - k * 1.523), 'redarr', .004, RUL) for k in range(3)]
# ---------------------------------------------------------------- the cut tyre, with the air inside
TYC = empty('TYC'); TS = empty('ts', (0, 0, 0), TYC)
def ring(Rc, r, a0, a1, m, th=0., n=96):
    V = []; F = []; K = 40; full = a1 - a0 >= 359
    for i in range(n if full else n + 1): a = R_(a0 + (a1 - a0) * i / n); [V.append(((Rc + r * math.cos(b)) * math.cos(a), 1.25 * r * math.sin(b), (Rc + r * math.cos(b)) * math.sin(a))) for b in [6.28318 * k / K for k in range(K)]]
    N = len(V) // K
    for i in range(N if full else N - 1): [F.append((i * K + k, ((i + 1) % N) * K + k, ((i + 1) % N) * K + (k + 1) % K, i * K + (k + 1) % K)) for k in range(K)]
    me = bpy.data.meshes.new('ring'); me.from_pydata(V, [], F); o = add(me, m, 'ring', TS)
    if th: s = o.modifiers.new('so', 'SOLIDIFY'); s.thickness = th; s.offset = -1
    return o
RC = .80; ring(RC, .30, 62, 332, 'rubber', .055); ring(RC, .225, 0, 360, 'xair'); cyl(.56, .44, (0, 0, 0), 'rim', (P2, 0, 0), TS, 64, .02); cyl(.40, .47, (0, 0, 0), 'frame', (P2, 0, 0), TS, 64, .01); cyl(.20, .52, (0, 0, 0), 'jyel', (P2, 0, 0), TS, 40, .02); [cyl(.026, .54, (.29 * math.cos(k * .7854), 0, .29 * math.sin(k * .7854)), 'chrome', (P2, 0, 0), TS, 10, 0) for k in range(8)]
for k in range(21):
    for s in (1, -1): a = R_(68 + k * 13 + (4 if s > 0 else 0)); o = box((.10, .34, .09), (0, 0, 0), 'rubber', .012, TS); o.matrix_basis = Matrix.Rotation(-a, 4, 'Y') @ Matrix.Translation((RC + .305, s * .17, 0)) @ Matrix.Rotation(s * .62, 4, 'X') @ Matrix.Rotation(P2, 4, 'Y')
AIR = [(ball((0, 0, 0), (.026,) * 3, 'airb', TS, 14), _r.uniform(0, 360), _r.uniform(0, .15), _r.uniform(0, 6.28), _r.choice((-1, 1)) * _r.uniform(18, 46)) for _ in range(90)]
def air(t):
    for o, a, r, p, w in AIR: q = R_(a + w * t); b = p + 2.2 * t * (1 if w > 0 else -1); o.location = ((RC + r * math.cos(b)) * math.cos(q), 1.2 * r * math.sin(b), (RC + r * math.cos(b)) * math.sin(q))
# ---------------------------------------------------------------- measuring posts, arrows, the three letters
def post(h, m): e = empty('post'); cyl(.022, h, (0, 0, h / 2), m, par=e, seg=20, w=0); [box((.06, .30, .03), (0, 0, z), m, .006, e) for z in (.015, h - .015)]; return e
MF, MR = post(.91, 'sky'), post(1.41, 'limeg'); ARW = []
for k in range(2): e = empty('arw'); cyl(.06, .60, (0, 0, .60), 'redarr', par=e, seg=24, w=0); cyl(.16, .30, (0, 0, .15), 'redarr', par=e, seg=32, w=0, r2=0.).rotation_euler = (math.pi, 0, 0); ARW.append(e)
ROWS = []
for k, (L, nm, full) in enumerate((('J', 'JOSEPH', 'ജോസഫ്'), ('C', 'CYRIL', 'സിറിൽ'), ('B', 'BAMFORD', 'ബാംഫോർഡ്'))):
    im, d = im_(520, 520, INKc); tx(d, (260, 268), L, 400, YELc); pic('l' + L, im, .35, .5, .25); im, d = im_(1120, 520, YELc); fit(d, (560, 190), nm, 230, 980, INKc, FI); fit(d, (560, 400), full, 170, 980, INKc, FB); pic('n' + L, im, .35, .4, .2); e = empty('row', (0, 0, 0)); a = panel(.72, .72, .20, 'l' + L, 'frame', e, .02); b = panel(1.55, .72, .16, 'n' + L, 'jyel', e, .02); ROWS.append((e, a, b))
LANE = empty('LANE'); [(box((15, .30, 1.1), (0, s * 5.1, .55), 'laterite', .03, LANE), box((15, .40, .09), (0, s * 5.1, 1.13), 'laterite', .02, LANE)) for s in (1, -1)]
CONE = [empty('cone') for _ in range(5)]; [(cyl(.17, .55, (0, 0, .30), 'orange', par=e, seg=32, w=0, r2=.03), box((.42, .42, .04), (0, 0, .02), 'frame', .01, e), cyl(.125, .09, (0, 0, .30), 'white', par=e, seg=32, w=0, r2=.10)) for e in CONE]
JZ = 0.; GLS = [o for o in kids(JCB) if o.get('gl')]
def at(x, y, z=0., rz=0., roll=0., st=0.):
    global JZ; JZ = z; JCB.location = (x, y, z); JCB.rotation_euler = (0, 0, rz); [setattr(e.rotation_euler, 'y', roll / RW) for _, e in BW + EW]; [setattr(e.rotation_euler, 'y', roll / FW) for _, e in SW_]; [setattr(s_.rotation_euler, 'z', st) for s_, _ in SW_ + EW]; lift(0, .42)
S = [0, T[3], T[6], T[7], T[8], T[10], T[11], T[12], T[13], T[16], T[17], T[18], T[20], T[24], T[25]]; PROPS = [JCB, CUT, TYC, MF, MR, LANE] + ARW + CONE + [r[0] for r in ROWS]; H_ = .18
def dirt(x, y, on=True): HEAP.hide_render = not on; HEAP.location = (x - 4.95, y, 0)
def throw(t, p, x, y):   # clods falling off the bucket
    for k, o in enumerate(CLOD): q = ((t * .9 + k / 40.) % 1); o.hide_render = not (.5 < (p % 1) < .9); o.location = (x - 4.15 + .5 * math.sin(k * 7.1), y + .3 * math.sin(k * 3.7), max(.05, 1.0 * (1 - q * q * 1.6)))
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X = LOT
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    for q in [AUTO, STK, WIRE] + PROPS: vis(q, False)
    [setattr(o, 'hide_render', True) for o in CLOD]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .88, .74); night(False); HEAP.hide_render = PILE.hide_render = True; SITE.hide_render = False; SEATE.rotation_euler.z = 0; loader(.10, .2)
    def jcb(eq=False, seat=0.): vis(JCB, True); [vis(s_, eq) for s_, _ in EW]; [vis(s_, not eq) for s_, _ in SW_]; SEATE.rotation_euler.z = seat
    if n == 1:      # standing on two legs, the big wheels in the air
        jcb(seat=math.pi); at(X, 0); lift(H_); loader(-.05, 0); p = .10 + v * .26; dig(p); dirt(X, 0); throw(t, p, X, 0); w = ramp(t, T[1] - .5, 1.3); look((X + lerp(-3.9, -1.55, w), lerp(-7.4, -3.3, w), lerp(1.5, .34, w)), (X + lerp(-1.9, -1.02, w), lerp(0, -.8, w), lerp(1.45, .52, w)), lerp(25, 30, w), 7, (X - 1, -1, .6)); fill((X - 1.5, -7, 2.6), (X - 1, 0, .8), 260, 3.5)
    elif n == 2:    # 3 feet and 4 and a half
        jcb(); at(X, 0); parked(); g = bounce(t - T[4] + .05); h = bounce(t - T[5] + .05); vis(MF, g > 0); vis(MR, h > 0); MF.location = (X + FX + .60, -1.12, 0); MR.location = (X + RX + .92, -1.18, 0); MF.scale = (1, 1, max(.02, g)); MR.scale = (1, 1, max(.02, h)); MF.rotation_euler = MR.rotation_euler = (0, 0, P2); look((X + lerp(1.2, .5, e), lerp(-8.6, -7.9, e), lerp(1.35, 1.15, e)), (X + .25, 0, lerp(1.50, 1.45, e)), 29, 8, (X, -1, .7)); fill((X + 2, -8, 3), (X, 0, .8), 300, 4)
    elif n == 3:    # the small wheel turns
        jcb(); at(X, 0, 0, 0, 0, .62 * math.sin(v * 2.3)); parked(); loader(.42, .5); look((X + lerp(3.9, 3.3, e), lerp(-3.4, -3.1, e), lerp(.75, .85, e)), (X + FX - .12, -.60, .70), 31, 6, (X + FX, -.9, .5)); fill((X + 4, -5, 2.5), (X + 1.2, -.6, .6), 170, 3)
    elif n == 4:    # round the bend of a narrow lane
        jcb(); SITE.hide_render = False; vis(LANE, True); LANE.location = (X, 0, 0); th = lerp(-1.60, 1.05, e); Rt = 2.35; at(X - .9 + Rt * math.cos(th), Rt * math.sin(th), 0, th + P2, th * 2.6, .60); parked(); loader(.35, .5); look((X + lerp(9.6, 8.8, e), lerp(-1.6, .4, e), lerp(10.6, 9.8, e)), (X + .1, 0, .5), 24, 11, (X + 1, 0, .8))
    elif n == 5:    # the big wheels push
        x = X - 2.6 + .62 * v; jcb(); at(x, 0, 0, 0, .9 * v * 1.0); parked(); loader(-.02, 0); PILE.hide_render = False; PILE.location = (x + 3.9, 0, 0); PILE.scale = (.8 + .05 * v, 1.25, .9 + .06 * v); w = ramp(t, T[9] - .2, .35)
        for q, s in zip(ARW[:1], (-1,)): vis(q, w > .02); q.location = (x + RX, -1.34, 1.30 - .08 * math.sin(v * 7)); q.scale = (w * .9 + .01,) * 3
        z_ = ramp(t, T[9] - .5, .9); look((x + lerp(lerp(4.6, 4.0, e), -2.2, z_), lerp(-8.4, -4.9, z_), lerp(1.5, 1.15, z_)), (x + lerp(1.1, -.55, z_), -.2, lerp(1.25, 1.15, z_)), lerp(26, 28, z_), 7, (x + lerp(1, RX, z_), -1, .8)); fill((x - 2, -6.5, 2.6), (x - .8, 0, .7), 230, 3.5)
    elif n in (6, 8):   # no legs: every stab rocks the machine on its tyres
        jcb(seat=math.pi); at(X, 0); p = .05 + v * .42 if n == 6 else .10 + v * .75; loader(.18, .3); dig(p); dirt(X, 0); throw(t, p, X, 0); k_ = .010 if n == 6 else .050; r = k_ * math.sin(v * (8 if n == 6 else 9.5)) * (1 if n == 8 else ramp(t, a + .3, .5)); JCB.rotation_euler.y = -abs(r) * .4 + r; JCB.location.z = (0 if n == 6 else .03 * abs(math.sin(v * 9.5))) + RX * r * .6
        for s_, q in BW: s_.scale = (1 + .05 * abs(r) / .05, 1, 1 - .07 * abs(r) / .05)
        if n == 6: look((X + lerp(-2.6, -2.2, e), lerp(-4.4, -3.6, e), lerp(.8, .65, e)), (X - 1.0, -.6, lerp(.95, .80, e)), 28, 6, (X - 1, -1, .6)); fill((X - 2, -6.5, 2.4), (X - 1, 0, .7), 210, 3)
        else: look((X + lerp(-1.6, -1.2, e), lerp(-9.6, -9.0, e), 1.35), (X - 1.1, 0, 1.55), 25, 8, (X, -1, 1)); fill((X + 1, -9, 3), (X - 1, 0, 1), 330, 4)
    elif n == 7:    # air inside
        vis(TYC, True); sq = abs(math.sin(v * 4.2)) * .045; TYC.location = (X, 0, 1.11 * (1 - sq) + .03); TS.scale = (1 + sq * .6, 1, 1 - sq); air(t); TYC.rotation_euler = (0, 0, lerp(.55, .18, e)); look((X + lerp(1.1, .6, e), lerp(-5.2, -4.3, e), lerp(1.6, 1.5, e)), (X + .02, 0, 1.20), 32, 6, (X, -.3, 1.3)); fill((X + 2.5, -5.5, 3), (X, 0, 1.1), 170, 2.5)
    elif n == 9:    # two legs down, the front bucket pressed down, the wheel leaves the ground
        jcb(seat=math.pi); at(X, 0); arm(28, -35, -60); dirt(X, 0); g = ramp(t, a + .15, .9); h = ramp(t, T[15] - .55, .8); q = ramp(t, T[14] - .1, .7); loader(lerp(.16, -.05 * h, q), lerp(.3, 0, q)); lift(H_ * h, lerp(.42, 0, g) if h <= 0 else None); wf = ramp(t, T[14] - .3, .6) * (1 - ramp(t, T[15] - .7, .6)); wr = ramp(t, T[15] - .7, .6)
        P0, Q0 = Vector((lerp(-4.3, -3.7, e), -3.9, .95)), Vector((-1.45, -.85, .80)); P1, Q1 = Vector((4.4, -4.6, .95)), Vector((1.7, -.3, .80)); P2_, Q2_ = Vector((lerp(-2.3, -1.9, e), -3.4, .36)), Vector((-1.18, -.85, .58)); pp = P0.lerp(P1, wf).lerp(P2_, wr); qq = Q0.lerp(Q1, wf).lerp(Q2_, wr); pp.y -= 2.6 * math.sin(math.pi * wf) * (wf < 1) * .6
        look((X + pp.x, pp.y, pp.z), (X + qq.x, qq.y, qq.z), lerp(30, 29, wr), 7, (X + qq.x, -1, .6)); fill((X + lerp(-2.5, 2.5, wf), -6.5, 2.6), (X + qq.x, 0, .6), 230, 3)
    elif n == 10:   # the seat turns to the back
        jcb(seat=math.pi * ramp(t, a + .25, max(.5, b - a - .7))); at(X, 0); lift(H_); arm(40, -70, -120); dirt(X, 0); [setattr(o, 'hide_render', True) for o in GLS]; look((X + lerp(-2.3, -2.7, e), lerp(-3.5, -3.2, e), lerp(2.5, 2.3, e)), (X - .55, 0, 1.86), 31, 5, (X - .5, 0, 1.9)); fill((X - 1.5, -4.5, 3), (X - .5, 0, 1.8), 110, 2)
    elif n == 11:   # fifteen feet down
        SITE.hide_render = False; jcb(seat=math.pi); vis(CUT, True); CUT.location = (X, 0, 0); at(X, 0, DH); lift(H_); w = sm(min(1, v / max(.9, b - a - .55))); arm(lerp(30, -71, w), lerp(-40, -93, w), lerp(-70, -112, w)); look((X + lerp(-1.2, -2.4, e), lerp(-21.5, -18.0, e), lerp(5.8, 4.4, e)), (X - 1.75, 0, lerp(4.9, 3.5, e)), 33, 11, (X - 2, -1, 3)); fill((X - 3, -12, 5), (X - 3.4, 0, 2.4), 900, 5)
    elif n == 12:   # four equal wheels
        jcb(True); at(X - .8 + .5 * v, 0, 0, 0, .5 * v); parked(); loader(.25, .4); look((X + lerp(5.3, 4.4, e), lerp(-6.6, -7.2, e), lerp(1.1, 1.3, e)), (X + lerp(0, .15, e), 0, 1.45), 28, 7, (X + 1, -1, .8)); fill((X + 4, -8, 3), (X, 0, .8), 300, 4)
    elif n == 13:   # J, C, B
        jcb(); at(X - 5.2, .2, 0, .35); parked(); loader(.10, .2); Z0 = 2.36; seg = (T[24] - T[23]) / 3.; op = [ramp(t, T[23] + seg * k * .95 - .05, .28) for k in range(3)]; cen = 1 - ramp(t, T[23] - .25, .35)
        for k, (r, L, N) in enumerate(ROWS): vis(r, True); g = bounce(t - T[20] - .25 - k * .13); vis(L, g > 0); r.location = (X + 1.5, 0, Z0 - k * .84 - .62); L.scale = (1, 1, max(.02, g)); L.location = (0, lerp(-.82, 0, cen), 0); vis(N, op[k] > .02); N.location = (-.02, lerp(-.60, .36, op[k]), 0); N.scale = (1, max(.03, op[k]), 1)
        look((X + lerp(8.3, 7.7, e), lerp(-.9, .5, e), lerp(1.35, 1.55, e)), (X + 1.4, 0, 1.45), 40, 4, (X + 1.6, 0, 1.2)); key(X, -1, 400)
    elif n == 14:   # loader in front, backhoe behind
        jcb(); at(X, 0); q = .5 + .5 * math.sin(v * 1.6); arm(lerp(20, 42, q), lerp(-60, -40, q), lerp(-120, -80, q)); loader(lerp(.15, .75, ramp(t, a + .2, 1.2)), .5); look((X + lerp(-1.3, -.4, e), lerp(-12.4, -11.8, e), lerp(1.5, 1.8, e)), (X - .85, 0, 1.75), 27, 9, (X, -1, 1)); fill((X + 1, -9, 3), (X - 1, 0, 1), 340, 4)
    else:           # beside the road: is the wheel on the ground?
        SITE.hide_render = True; x = 4.; y = 1.9; jcb(seat=math.pi); at(x, y); lift(H_); loader(-.05, 0); p = .12 + v * .24; dig(p); dirt(x, y); throw(t, p, x, y); w = ramp(t, T[26] - .4, 1.5)
        for k, q in enumerate(CONE): vis(q, True); q.location = (x - 7.2 + k * 2.6, y - 2.35, 0)
        look((x + lerp(-9.5, -1.6, w) + .25 * v * (1 - w), y + lerp(-6.0, -3.7, w), lerp(1.55, .42, w)), (x + lerp(-2.0, -1.0, w), y - lerp(.2, .8, w), lerp(1.45, .56, w)), lerp(28, 30, w), 7, (x - 1, y - 1, .6)); fill((x - 2, y - 7, 2.6), (x - 1, y, .8), 240, 3.5)
    if n not in (6, 8): [setattr(s_, 'scale', (1, 1, 1)) for s_, _ in BW]
    return info
def anchors(info): bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wv; w_ = lambda o, p: o.matrix_world @ Vector(p); out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, Vector(p))))] for k, p in dict(fw=w_(SW_[0][0], (0, -.15, .45)), rw=w_(BW[0][0], (0, -.2, .6)), ew=w_(EW[0][0], (0, -.15, .6)), gap=w_(BW[0][0], (0, -.2, -.70)), leg=w_(LEG[1], (0, -.1, .5)), ld=w_(LB, (.4, -1.0, .3)), bm=w_(BM, (1.3, 0, -.5)), bk=w_(BK, (.5, 0, 0)), seat=w_(SEATE, (0, 0, 2.3)), air=w_(TS, (RC * math.cos(.3), -.2, RC * math.sin(.3))), r5=w_(RUL, (0, 0, DH - 1.523)), r10=w_(RUL, (0, 0, DH - 3.046)), r15=w_(RUL, (0, 0, DH - 4.57)), mf=w_(MF, (0, 0, .91)), mr=w_(MR, (0, 0, 1.41))).items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
