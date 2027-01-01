# Inside EP9 (why a tanker drags a chain): path-traced Cycles film. The lorry of lorry07.py with a tank on it, cut open; new: a chain of real links, sloshing petrol, a comb with paper bits, a pump with an earthing wire.
# python3 tools/blender/tanker09.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 26 spoken cues of build/inside09/ev.json ("c").
import os, sys; import numpy as np
__file__ = os.path.abspath(__file__); _l7 = open(os.path.join(os.path.dirname(__file__), 'lorry07.py')).read().replace("'inside07'", "'inside09'"); _p6 = open(os.path.join(os.path.dirname(__file__), 'petrol06.py')).read()
exec(_l7.split('S = [0, T[2]')[0]); exec('def flame(' + _p6.split('def flame(')[1].split('\nFP, FE')[0])
def mesh(V, F_, m, par, name='m', smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(float(c) for c in v) for v in V], [], [tuple(int(k) for k in f) for f in F_]); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(M[m]); o.parent = par; return o
M.update(tankw=mat('tankw', (.80, .80, .78), 0, .26, .9, .03, 30), tankr=mat('tankr', (.62, .03, .02), 0, .30, .7, .03, 30), tanki=mat('tanki', (.34, .36, .39), .7, .42, 0, .15, 20), pet=mat('pet', (.95, .46, .03), 0, .07, 1, .10, 5, emit=.28), chg=mat('chg', (1, .88, .12), 0, .3, emit=8), spk=mat('spk', (.55, .75, 1), 0, .3, emit=34), link=mat('link', (.30, .31, .33), .85, .38, 0, .25, 60), linkw=mat('linkw', (.62, .63, .66), .95, .22, 0, .2, 60), comb=mat('comb', (.42, .03, .10), 0, .22, .8), paper=mat('paper', (.90, .88, .82), 0, .8), deskm=mat('deskm', (.10, .30, .32), 0, .5, .3, .06, 8), wallm=mat('wallm', (.55, .48, .36), 0, .8, 0, .1, 6), copw=mat('copw', (.02, .55, .14), 0, .35, .5, emit=.2), cop=mat('cop', (.85, .32, .10), 1, .28), cream=mat('cream', (.80, .77, .68), 0, .45, .3), case=mat('case', (.035, .037, .042), 0, .5, .3), redp=mat('redp2', (.72, .03, .02), 0, .32, .6), flo=mat('flo', (1, .20, .01), 0, .4, emit=1.9), fli=mat('fli', (1, .60, .08), 0, .4, emit=3.2), lampc=mat('lampc', (1, .96, .88), 0, .4, emit=5), mark=mat('markm', (1, .05, .02), 0, .4, emit=2.2), drum=mat('drum', (.04, .045, .05), .4, .45, 0, .2, 20))
exec('PMP = empty' + _p6.split('\nPMP = empty')[1].split('\n')[0])
# ---------------------------------------------------------------- the tank on the lorry: closed, and cut open along its near side
TX0, TX1, TZ, TA, TB = -5.35, 2.80, 2.06, 1.22, .86; TANK, TCUT = empty('tank', (0, 0, 0), LOR), empty('tcut', (0, 0, 0), LOR)
def ell(a, k=1.): return TA * k * math.cos(a), TZ + TB * k * math.sin(a)
def dish(x, m, par, d_, k=1.): N_ = 64; V, F_ = [(x + d_, 0, TZ)], []; R_ = 7; [V.append((x + d_ * (1 - (r / R_) ** 2.4), *(lambda q: (q[0], q[1]))(ell(i * 2 * math.pi / N_, k * r / R_)))) for r in range(1, R_ + 1) for i in range(N_)]; F_ += [(0, 1 + i, 1 + (i + 1) % N_) for i in range(N_)] + [(1 + (r - 1) * N_ + i, 1 + r * N_ + i, 1 + r * N_ + (i + 1) % N_, 1 + (r - 1) * N_ + (i + 1) % N_) for r in range(1, R_) for i in range(N_)]; return mesh(V, F_, m, par, 'dish', True)
def shell(par, a0, a1, m, k=1., x0=TX0, x1=TX1, th=0., n=72): A_ = np.linspace(a0, a1, n); V = [(x, *ell(a, k)) for x in (x0, x1) for a in A_]; o = mesh(V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, par, 'shell', True); (lambda q: (setattr(q, 'thickness', th), setattr(q, 'offset', -1)))(o.modifiers.new('s', 'SOLIDIFY')) if th else None; return o
FULL = 2 * math.pi
for par, a0, a1 in ((TANK, 0, FULL), (TCUT, -math.radians(112), math.radians(108))):   # a = 0 is the far side (+y); the open part faces -y
    shell(par, a0, a1, 'tankw', th=.03); dish(TX1, 'tankw', par, .20); dish(TX0, 'tankw', par, -.20)
    for x in (TX0 + .03, TX0 + 2.05, TX0 + 4.08, TX0 + 6.11, TX1 - .03): shell(par, a0, a1, 'tankr' if x in (TX0 + .03, TX1 - .03) else 'tankw', 1.014, x - .045, x + .045)
for par in (TANK, TCUT):
    for k in range(4): x = TX0 + 1.02 + k * 2.035; cyl(.27, .10, (x, 0, TZ + TB + .03), 'steel', par=par, seg=48, w=.01); cyl(.21, .05, (x, 0, TZ + TB + .10), 'drum', par=par, seg=40, w=.01); tube([(x - .16, 0, TZ + TB + .12), (x - .10, 0, TZ + TB + .20), (x + .10, 0, TZ + TB + .20), (x + .16, 0, TZ + TB + .12)], .014, 'chrome', par)
    box((7.6, .55, .02), (-1.27, .55, TZ + TB - .05), 'drum', .004, par, (-.28, 0, 0)); [box((.30, .18, .34), (x, s * .52, 1.24), 'frame', .02, par) for x in (-4.6, -2.6, -.5, 1.6) for s in (1, -1)]; [tube([(TX0 - .12, .62 + q * .36, .95), (TX0 - .26, .62 + q * .36, 1.3), (TX0 - .26, .62 + q * .36, 2.5), (TX0 + .05, .62 + q * .36, 2.95)], .018, 'steel', par) for q in (0, 1)]; [cyl(.014, .36, (TX0 - .26, .80, 1.2 + k * .26), 'steel', (P2, 0, 0), par, 12, 0) for k in range(6)]
shell(TANK, math.radians(172), math.radians(190), 'tankr', 1.012); shell(TANK, math.radians(-10), math.radians(8), 'tankr', 1.012)
def tag(w, h, s1, s2, bg_, fg, nm): im, d = im_(int(w * 500), int(h * 500), bg_); W_, H_ = im.size; fit(d, (W_ / 2, H_ * (.36 if s2 else .5)), s1, int(H_ * (.50 if s2 else .66)), W_ * .9, fg, FI); s2 and fit(d, (W_ / 2, H_ * .78), s2, int(H_ * .24), W_ * .9, fg, FI); pic(nm, im, .4, .3, .14); return nm
def side(w, h, nm, loc, par, rz): q = sheet(w, h, nm, par); q.location = loc; q.rotation_euler = (0, 0, rz); return q
tag(1.5, .24, 'PETROL', '', (150, 8, 5), (255, 255, 250), 'tpet'); tag(.62, .46, '1203', 'FLAMMABLE', (255, 140, 20), (15, 15, 18), 'thaz'); side(1.5, .24, 'tpet', (-.4, -TA * 1.012 - .016, TZ - .015), TANK, -P2).rotation_euler = (-.10 * 0, 0, -P2)
box((.03, .66, .50), (TX0 - .21, -.45, TZ + .10), 'drum', .01, TANK); side(.62, .46, 'thaz', (TX0 - .228, -.45, TZ + .10), TANK, math.pi); box((.03, .66, .50), (TX0 - .21, -.45, TZ + .10), 'drum', .01, TCUT); side(.62, .46, 'thaz', (TX0 - .228, -.45, TZ + .10), TCUT, math.pi)
box((1.6, .30, .34), (.1, -1.05, .92), 'drum', .03, TANK); [cyl(.085, .10, (-.45 + k * .37, -1.23, .92), 'chrome', (P2, 0, 0), TANK, 28, .01) for k in range(4)]; box((1.6, .30, .34), (.1, -1.05, .92), 'drum', .03, TCUT); [cyl(.085, .10, (-.45 + k * .37, -1.23, .92), 'chrome', (P2, 0, 0), TCUT, 28, .01) for k in range(4)]
PARTX = [TX0 + 2.035, TX0 + 4.07, TX0 + 6.11]; [dish(x, 'tanki', TCUT, .10, .985) for x in PARTX]
# the petrol: four rooms, every room with its own moving surface
NX, NA = 22, 30; ROOMS = [(TX0 + .02, PARTX[0] - .03), (PARTX[0] + .13, PARTX[1] - .03), (PARTX[1] + .13, PARTX[2] - .03), (PARTX[2] + .13, TX1 - .02)]; LIQ = []
for x0, x1 in ROOMS: o = mesh([(0, 0, 0)] * (NX * (NA + 8)), [(i * (NA + 8) + j, i * (NA + 8) + (j + 1) % (NA + 8), (i + 1) * (NA + 8) + (j + 1) % (NA + 8), (i + 1) * (NA + 8) + j) for i in range(NX - 1) for j in range(NA + 8)] + [tuple(range(NA + 8))[::-1], tuple((NX - 1) * (NA + 8) + j for j in range(NA + 8))], 'pet', TCUT, 'liq', True); o.data.set_sharp_from_angle(angle=.9); LIQ.append(o)
def slosh(t, amp):   # amp 0 still .. 1 wild
    for r, (o, (x0, x1)) in enumerate(zip(LIQ, ROOMS)):
        V = []
        for x in np.linspace(x0, x1, NX):
            q = (x - x0) / (x1 - x0); h = .20 + amp * (.17 * math.cos(math.pi * q) * math.sin(4.6 * t + r * .9) + .05 * math.sin(9 * q + 7.5 * t + r) + .02 * math.sin(21 * q - 11 * t)); tl = amp * .10 * math.sin(3.3 * t + r * 1.3 + q * 2); k = .965
            aL, aR = math.pi - math.asin(max(-.95, min(.95, (h - tl) / (TB * k)))), math.asin(max(-.95, min(.95, (h + tl) / (TB * k)))); A_ = np.linspace(aL, aR + 2 * math.pi, NA); P_ = [ell(a, k) for a in A_]; yl, zl = P_[0]; yr, zr = P_[-1]
            V += [(x, *p) for p in P_] + [(x, yr + (yl - yr) * (j + 1) / 9, zr + (zl - zr) * (j + 1) / 9 + amp * .018 * math.sin(j * 1.7 + 8 * t + q * 9)) for j in range(8)]
        o.data.vertices.foreach_set('co', np.array(V, float).ravel()); o.data.update()
# the charge: small lights that gather on the tank wall
_rc = random.Random(5); CHP = []; CHG = []
for k in range(64): a = math.radians(_rc.choice((_rc.uniform(-100, -60), _rc.uniform(70, 104), _rc.uniform(-30, 60)))); x = _rc.uniform(TX0 + .2, TX1 - .2); CHP.append(Vector((x, *ell(a, .95)))); CHG.append(ball((0, 0, 0), (.040,) * 3, 'chg', LOR, 14))
# ---------------------------------------------------------------- the chain: real links along a curve, hanging from the rear beam
bpy.ops.mesh.primitive_torus_add(major_radius=.030, minor_radius=.0095, major_segments=28, minor_segments=12); _lk = bpy.context.object; _lk.scale = (1, 1, 1); LKM = _lk.data; [setattr(v.co, 'x', v.co.x + math.copysign(.016, v.co.x)) for v in LKM.vertices]; [setattr(p, 'use_smooth', True) for p in LKM.polygons]; LKM.materials.append(M['linkw']); bpy.data.objects.remove(_lk); LK = []; PIT = .070
for k in range(20): o = bpy.data.objects.new('lk', LKM); sc.collection.objects.link(o); o.parent = LOR; LK.append(o)
CA = Vector((-5.44, -.30, .665)); box((.10, .16, .05), (-5.44, -.30, .69), 'frame', .008, CH); cyl(.020, .14, (-5.44, -.30, .665), 'steel', (P2, 0, 0), CH, 16, 0)
def chain(t, n=18, drag=1.):   # n links; drag 1 = moving, 0 = hanging still; the tail lies on the road when it is long enough
    p = CA.copy(); d_ = .0; z_min = .020 - LOR.location.z
    for k, o in enumerate(LK):
        o.hide_render = k >= n
        if k >= n: continue
        q = k / 9.; th = drag * (.10 + .26 * q + .07 * math.sin(t * 9 + k * .5)); dv = Vector((-math.sin(th), drag * .05 * math.sin(t * 6.1 + k * .6), -math.cos(th))); p2 = p + dv * PIT
        if p2.z < z_min + .004: dz = max(-PIT * .97, min(0, z_min + drag * .006 * (1 + math.sin(t * 23 + k * 2.1)) - p.z)); h_ = math.sqrt(PIT ** 2 - dz ** 2); p2 = p + Vector((-h_ * .995, h_ * .10 * math.sin(t * 7 + k * .8) * drag, dz))
        dv = (p2 - p).normalized(); o.location = (p + p2) / 2; r = dv.to_track_quat('X', 'Z').to_matrix().to_4x4() @ __import__('mathutils').Matrix.Rotation(P2 * (k % 2) + .3, 4, 'X'); o.rotation_euler = r.to_euler(); p = p2
    return p
DUST = [ball((0, 0, 0), (.03,) * 3, 'paper', LOR, 10) for _ in range(0)]; GAPM = [box((.16, .012, .012), (0, 0, 0), 'mark', .002, LOR) for _ in range(2)] + [box((.012, .012, 1), (0, 0, 0), 'mark', 0, LOR)]
# ---------------------------------------------------------------- the desk: a comb and paper bits
DX = Vector((1400., 0, 0)); DSK = empty('dsk', DX); box((5, 4, .08), (0, 0, -.04), 'deskm', .01, DSK); box((.1, 9, 6), (-2.4, 0, 1.2), 'wallm', 0, DSK); box((9, 9, .1), (0, 0, -1.3), 'wallm', 0, DSK)
CMB = empty('cmb', (0, 0, 0), DSK); loft([(-.62, .030, .05, .17), (-.56, .034, .02, .20), (0, .034, .02, .215), (.56, .034, .02, .20), (.62, .030, .05, .17)], 'comb', CMB, n=32, p=.5).rotation_euler = (0, 0, P2); [box((.030, .0115, .30), (0, -.545 + k * .0242, -.125), 'comb', .004, CMB) for k in range(46)]
_rp = random.Random(11); PBT = []
for k in range(46): y = _rp.uniform(-.62, .62); x = _rp.uniform(-.30, .42); o = box((_rp.uniform(.05, .09), _rp.uniform(.05, .09), .003), (x, y, .004 + k * .0006), 'paper', 0, DSK); PBT.append((o, Vector((x, y, .004 + k * .0006)), _rp.uniform(0, 6.28), _rp.random(), Vector((_rp.uniform(-.02, .035), y * .82 + _rp.gauss(0, .03), _rp.uniform(-.27, -.10)))))
# ---------------------------------------------------------------- one spark: an open hatch, vapour, a metal nozzle coming near
SPX = Vector((1600., 0, 0)); SPS = empty('sps', SPX); cyl(.62, .9, (0, 0, -.45), 'tankw', par=SPS, seg=96, w=.03); cyl(.44, .30, (0, 0, .12), 'steel', par=SPS, seg=72, w=.015); cyl(.37, .02, (0, 0, .262), 'pet', par=SPS, seg=72, w=0); [cyl(.022, .07, (.42 * math.cos(k * .5236), .42 * math.sin(k * .5236), .28), 'chrome', par=SPS, seg=10, w=0) for k in range(12)]; box((30, 30, .1), (0, 0, -1.3), 'drum', 0, SPS); box((.1, 30, 20), (-6, 0, 4), 'drum', 0, SPS)
NZL = empty('nzl', (0, 0, 0), SPS); tube([(0, 0, 0), (0, .05, .20), (0, .30, .55), (0, .85, .80)], .055, 'chrome', NZL); cyl(.085, .34, (0, .95, .85), 'redarr', (P2 - .42, 0, 0), NZL, 32, .02); _ra = random.Random(2); ARC = []
for k in range(6): pts = [Vector((0, -.38, .30)).lerp(Vector((0, -.15, .60)), i / 7) + (Vector((_ra.gauss(0, .020), _ra.gauss(0, .018), _ra.gauss(0, .012))) if 0 < i < 7 else Vector((0, 0, 0))) for i in range(8)]; ARC.append(tube(pts, .007, 'spk', SPS))
def fire(name, lo, hi, st, body):   # soft-edged fire: bright heart, edges fade, colour runs from lo (root) to hi (tip)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; out, tr, em, mx, lw, tc, sp, rm, pw, ml = (N('ShaderNode' + k) for k in ('OutputMaterial', 'BsdfTransparent', 'Emission', 'MixShader', 'LayerWeight', 'TexCoord', 'SeparateXYZ', 'ValToRGB', 'Math', 'Math')); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.4; ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = body; iv = N('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1
    rm.color_ramp.elements[0].color = (*lo, 1); rm.color_ramp.elements[1].color = (*hi, 1); rm.color_ramp.elements[1].position = .8; em.inputs[1].default_value = st; L(tc.outputs['Object'], sp.inputs[0]); L(sp.outputs[0], rm.inputs[0]); L(rm.outputs[0], em.inputs[0]); L(lw.outputs['Facing'], iv.inputs[1]); L(iv.outputs[0], pw.inputs[0]); L(pw.outputs[0], ml.inputs[0]); L(ml.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0]); M[name] = m
fire('flo', (1, .32, .02), (1, .05, .0), 1.5, .85); fire('fli', (1, .75, .18), (1, .30, .02), 3.4, 1.)
bpy.ops.object.light_add(type='POINT'); SPL = bpy.context.object; SPL.parent = SPS; SPL.location = (.15, -.27, .45); SPL.data.color = (.6, .78, 1); SPL.data.shadow_soft_size = .03
FIR = []
for k, (x, y, h) in enumerate(((0, 0, 2.1), (.16, .14, 1.5), (-.10, -.18, 1.7), (.10, -.20, 1.3), (-.14, .17, 1.4))): e = empty('fir', (x, y, .05), SPS); FIR.append((e, flame(e, h, 'flo', 'fli'), k * 1.7))
exec('def flick(' + _p6.split('def flick(')[1].split('\n\n')[0].split('\ndef ')[0]) if 'def flick(' not in _p6.split('def flame(')[1].split('\nFP, FE')[0] else None
# ---------------------------------------------------------------- the pump yard: canopy, pump, earth post, wire with a clip
YRD = empty('yrd', (LOT, 0, 0)); box((11, 9.5, .55), (-1.0, 4.6, 5.3), 'cream', .05, YRD); box((11.1, 9.6, .20), (-1.0, 4.6, 5.10), 'redp', .03, YRD); [box((.34, .34, 5.1), (x, 4.6, 2.55), 'cream', .03, YRD) for x in (-4.4, 2.4)]; box((8.6, 1.1, .20), (-1.0, 4.6, .10), 'cream', .05, YRD); [box((.9, .5, .03), (x, y, 5.0), 'lampc', .01, YRD) for x in (-4, -1, 2) for y in (2.4, 6.6)]
PMPS = []; PMP.parent = YRD; PMP.location = (-1.0, 4.45, .2); PMP.rotation_euler = (0, 0, -P2)
CLK = empty('clk', (0, 0, 0), YRD); 
def clockpic(k): im, d = im_(700, 700, (246, 246, 240)); d.ellipse([20, 20, 680, 680], outline=(20, 22, 28), width=26); [d.line([(350 + 270 * math.sin(a), 350 - 270 * math.cos(a)), (350 + 306 * math.sin(a), 350 - 306 * math.cos(a))], fill=(20, 22, 28), width=12) for a in [i * math.pi / 6 for i in range(12)]]; d.pieslice([90, 90, 610, 610], -90, -90 + 60 * k / 10, fill=(40, 190, 90)); tx(d, (350, 455), '%d' % k, 250, (20, 22, 28)); tx(d, (350, 590), 'MIN', 70, (90, 94, 100)); return im
CKS = []
for k in range(11): pic('ck%d' % k, clockpic(k), .4, .3, .22); q = sheet(1.5, 1.5, 'ck%d' % k, CLK); q.location = (.062, 0, 1.35); CKS.append(q)
box((.12, 1.62, 1.62), (0, 0, 1.35), 'frame', .06, CLK); box((.12, .12, .62), (0, 0, .30), 'frame', .02, CLK); box((.6, .9, .06), (0, 0, .03), 'frame', .02, CLK)
# near side of the chassis, rear: a copper lug; the post stands on the ground to the left of it
LUG = Vector((-4.62, -.60, .98)); box((.30, .10, .24), (-4.62, -.50, .98), 'cop', .012, LOR); cyl(.030, .10, (-4.62, -.60, .98), 'cop', (P2, 0, 0), LOR, 24, .005)
PST_ = empty('pst', (0, 0, 0), LOR); box((.20, .20, 1.15), (-3.55, -1.95, .575), 'lyel', .02, PST_); box((.5, .5, .06), (-3.55, -1.95, .03), 'cream', .01, PST_); im, d = im_(420, 420, (255, 196, 30)); [d.line([(210 - w_, y), (210 + w_, y)], fill=(15, 15, 18), width=26) for w_, y in ((130, 215), (84, 272), (38, 329))]; d.line([(210, 70), (210, 215)], fill=(15, 15, 18), width=26); pic('erth', im, .4, .3, .2); side(.18, .18, 'erth', (-3.55, -2.052, .95), PST_, -P2)
CLIP = empty('clip', (0, 0, 0), LOR); JAWS = []
for s in (1, -1): j_ = empty('jaw', (0, 0, 0), CLIP); loft([(-.02, .030, -.012, .016), (.10, .036, -.014, .022), (.26, .030, -.006, .022), (.36, .024, .0, .016)], 'cop', j_, n=24, p=.5); loft([(-.02, .034, -.018, .022), (-.16, .034, -.020, .020), (-.24, .026, -.016, .012)], 'redarr', j_, n=24, p=.5); [box((.014, .05, .02), (.16 + k * .030, 0, -.012), 'cop', 0, j_) for k in range(6)]; j_.location = (0, 0, s * .030); j_['s'] = s; JAWS.append(j_)
cyl(.026, .10, (0, 0, 0), 'chrome', (P2, 0, 0), CLIP, 24, 0); WR = []; NWR = 26
bpy.ops.curve.primitive_bezier_curve_add(); WRC = bpy.context.object; WRC.data.splines.clear(); sp_ = WRC.data.splines.new('POLY'); sp_.points.add(NWR - 1); WRC.data.bevel_depth = .017; WRC.data.bevel_resolution = 5; WRC.data.materials.append(M['copw']); WRC.parent = LOR; WRC.location = (0, 0, 0); FLW = [ball((0, 0, 0), (.034,) * 3, 'chg', LOR, 14) for _ in range(12)]
WP = []
def wire(a, b, sag):   # from the clip's tail to the post
    global WP; WP = [a.lerp(b, k / (NWR - 1)) - Vector((0, 0, sag * 4 * (k / (NWR - 1)) * (1 - k / (NWR - 1)))) for k in range(NWR)]; WP = [Vector((p.x, p.y, max(.03, p.z))) for p in WP]
    for q, p in zip(sp_.points, WP): q.co = (*p, 1)
S = [0, T[2], T[5], T[8], T[11], T[13], T[15], T[18], T[20], T[24]]
PROPS = [LOR, TY, PR, FINE, TON, DSK, SPS, YRD] + DMG + CUB + ARW
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X = LOT
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    vis(AUTO, n == 10); [setattr(o, 'hide_render', True) for o in AUTO.children if o.get('dead')]; vis(STK, False); vis(WIRE, False); [vis(q, False) for q in PROPS]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False); GAP.hide_render = True; SPL.hide_render = True
    if n in (3, 5): vis(DSK if n == 3 else SPS, True)
    else:
        vis(LOR, True); [vis(q, False) for q in (BED, AXL, CLIP, PST_)]; WRC.hide_render = True; cut = n in (4, 6); vis(TANK, not cut); vis(TCUT, cut); [setattr(q, 'hide_render', True) for q in CHG + FLW + GAPM + PUF]; BED.location = TNK.location = CAB.location = (0, 0, 0); [vis(q, False) for q in BAGS]; [setattr(q, 'hide_render', True) for q in CH.children if q.type == 'CURVE']
    if n == 1:      # behind the tanker, then down to the chain
        x = -26 + 4.2 * v; put(x, 1.5); roll(x); chain(t); w_ = ramp(t, T[1] - .35, 1.2); look((x + lerp(-13.2 + .5 * v, -7.25, w_), lerp(-2.6, -.75, w_), lerp(2.3, .46, w_)), (x + lerp(-3.6, -5.55, w_), lerp(1.2, 1.22, w_), lerp(1.55, .46, w_)), lerp(35, 30, w_), 5, (x + lerp(-5.4, -5.6, w_), 1.2, lerp(1.6, .3, w_))); fill((x - 11, -4, 3), (x - 5, 1.3, .8), lerp(240, 90, w_), 4)
    elif n == 2:    # forgotten? no
        x = -12 + 3.0 * v; put(x, 1.5); roll(x); chain(t); look((x + lerp(-6.55, -6.75, e), lerp(.10, .62, e), lerp(.30, .22, e)), (x + lerp(-5.55, -5.62, e), 1.2, lerp(.42, .26, e)), lerp(34, 44, e), 3.5, (x - 5.55, 1.2, .25)); fill((x - 8, -1.5, 1.6), (x - 5.5, 1.2, .3), 60, 2)
    elif n == 3:    # the comb and the paper
        w_ = ramp(t, a + .1, .9); dn_ = ramp(t, T[6] - .55, .45); CMB.location = (.02, lerp(-.75, 0, w_), lerp(.86, .78, w_) - .20 * dn_ + .22 * ramp(t, T[7] - .1, .6)); CMB.rotation_euler = (lerp(.5, 0, w_), .0, 0); up = ramp(t, T[7] - .1, .6)
        for o, p0, ph, r_, tg in PBT:
            q = max(0, min(1, (t - T[6] + .12 - r_ * .55) / .16)) if r_ < .8 else 0; q = q * q; trem = (1 - q) * .010 * max(0, math.sin(t * 24 + ph * 5)) * dn_; g = CMB.location + tg; o.location = p0.lerp(g, q) + Vector((0, 0, trem)); o.rotation_euler = (q * 1.35 * math.sin(ph), q * (1.2 + .3 * math.cos(ph)), ph + q * 1.5)
        look(DX + Vector((lerp(3.3, 2.7, e), lerp(-.9, .5, e), lerp(1.15, .95, e))), DX + Vector((0, 0, lerp(.44, .50, e))), lerp(38, 41, e), 5, DX + Vector((.03, 0, .45))); fill(DX + Vector((3.2, -2.6, 2.6)), DX + Vector((0, 0, .3)), 75, 2)
    elif n == 4:    # inside the tank: petrol moves, charge gathers
        x = -24 + 4.0 * v; put(x, 1.5); roll(x); chain(t); slosh(t, 1.); ng = 64 * ramp(t, T[10] - .25, max(1.2, b - T[10] - .1))
        for k, o in enumerate(CHG): o.hide_render = k >= ng; o.location = CHP[k] + Vector((.02 * math.sin(t * 13 + k), 0, .02 * math.cos(t * 11 + k * 2))); o.scale = (.052 + .012 * math.sin(t * 17 + k),) * 3
        w_ = ramp(t, T[9] - .3, 1.3); look((x + lerp(-3.9, lerp(-1.2, -2.5, e), w_), lerp(-10.5, -6.4, w_), lerp(3.0, 2.9, w_)), (x + lerp(-1.2, lerp(-1.6, -2.0, e), w_), 1.4, lerp(1.75, 1.92, w_)), lerp(27, 26, w_), 9, (x - 1.5, 1.2, 2)); fill((x + 1, -7, 4.5), (x - 1.5, 1.4, 2), 420, 4)
    elif n == 5:    # one spark
        night(True); q = ramp(t, a + .05, .75); NZL.location = (0, lerp(.10, -.15, q), lerp(.95, .60, q)); on = t > a + .85 and t < T[12] + .25 and (int(t * 24) % 5 != 0); k_ = int(t * 24) // 2 % 6; [setattr(o, 'hide_render', not (on and i == k_)) for i, o in enumerate(ARC)]; SPL.hide_render = not on; SPL.data.energy = 26 + 14 * math.sin(t * 90); fr = ramp(t, T[12] + .05, .55)
        for e_, R_, ph in FIR: vis(e_, fr > .01); e_.scale = (max(.05, fr),) * 3; flick(R_, t, ph)
        look(SPX + Vector((lerp(2.9, 2.5, e), lerp(-1.9, -1.5, e), lerp(1.15, 1.05, e) + .25 * fr)), SPX + Vector((0, -.05, lerp(.42, .50, e) + .42 * fr)), lerp(36, 33, e), 4, SPX + Vector((0, -.25, .45))); FILL.data.color = (.6, .75, 1) if fr < .05 else (1, .55, .2); fill(SPX + Vector((2.6, -2.4, 2.6)), SPX + Vector((0, 0, .2)), 46 + 190 * fr, 2)
    elif n == 6:    # down the chain into the ground
        x = -18 + 3.0 * v; put(x, 1.5); roll(x); en = chain(t); slosh(t, .7); w_ = ramp(t, a + .1, 1.2); f0 = T[14] - .5; mid = [Vector((-5.0, -.35, 1.25)), CA.copy()] + [LK[j].location.copy() for j in range(0, 18, 3)]
        for k, o in enumerate(CHG):
            o.hide_render = False; s_ = (t - f0 - k * .034) / .95; o.scale = (.050,) * 3
            if s_ <= 0: o.location = CHP[k] + Vector((.02 * math.sin(t * 13 + k), 0, 0))
            else:
                pa = [CHP[k], Vector((-4.9, CHP[k].y * .5, max(1.25, CHP[k].z - .3)))] + mid; i_ = min(s_, .999) * (len(pa) - 1); j = int(i_); o.location = pa[j].lerp(pa[j + 1], i_ - j); o.hide_render = s_ >= 1; o.scale = (.040,) * 3
        look((x + lerp(-9.6, -8.3, w_), lerp(-6.6, -3.6, w_), lerp(2.6, 1.45, w_)), (x + lerp(-3.4, -4.9, w_), 1.3, lerp(1.6, .98, w_)), lerp(28, 29, w_), 7, (x - 5.2, 1.2, .8)); fill((x - 8, -5, 3.5), (x - 4.5, 1.3, 1.2), 260, 3)
    elif n == 7:    # the chain wears out and no longer touches
        x = -14 + 3.2 * v; put(x, 1.5); roll(x); q = ramp(t, T[16] - .2, max(.6, T[17] - T[16])); en = chain(t, 18 - int(round(11 * q))); g_ = ramp(t, T[17] - .05, .2) > .5
        if g_: zc = (en.z - .02) / 2 + .01; GAPM[0].location = (-5.66, -.30, en.z - .02); GAPM[1].location = (-5.66, -.30, .012); GAPM[2].location = (-5.66, -.30, zc); GAPM[2].scale = (1, 1, max(.02, en.z - .03)); [setattr(o, 'hide_render', False) for o in GAPM]
        w_ = ramp(t, T[16] - .3, 1.); look((x + lerp(-7.6, -6.75, w_), lerp(-1.1, .05, w_), lerp(.85, .30, w_)), (x + lerp(-5.4, -5.55, w_), 1.2, lerp(.55, .33, w_)), lerp(30, 34, w_), 4, (x - 5.5, 1.2, .3)); fill((x - 8.2, -1.8, 1.8), (x - 5.5, 1.2, .3), 75, 2)
    elif n in (8, 9):
        vis(YRD, True); vis(CLK, n == 8 and t > T[19] - .15); LOR.location = (X + .9, 1.2, 0); LOR.rotation_euler = (0, 0, 0); roll(0); chain(0, 18, 0.)
        if n == 8:  # the yard: ten still minutes
            k_ = min(10, max(0, int(round(10 * ramp(t, T[19] + .1, max(1., b - T[19] - .8)))))); [setattr(q, 'hide_render', CLK.hide_render or i != k_) for i, q in enumerate(CKS)]; CLK.location = (-.2, -3.0, 0); CLK.rotation_euler = (0, 0, -1.30); w_ = ramp(t, T[19] - .5, 1.2); CLK.scale = (1, 1, max(.02, bounce((t - T[19] + .15) * 1.2)))
            look((X + lerp(9.6, 2.1, w_), lerp(-8.6, -9.3, w_), lerp(2.0, 1.8, w_)), (X + lerp(1.6, -.35, w_), lerp(1.3, .2, w_), lerp(2.0, 1.65, w_)), 27, 8, (X + lerp(2, -.2, w_), lerp(0, -2.9, w_), 1.5)); fill((X + 4, -10, 4), (X - 1, 0, 1.5), 420, 4)
        else:       # the clip bites the chassis, the charge runs to earth
            vis(CLIP, True); vis(PST_, True); WRC.hide_render = False; q = ramp(t, T[21] - .75, .65); op = .34 * (1 - ramp(t, T[21] - .08, .12)); g = LUG + Vector((-.02, -.05, 0)); st = Vector((-3.95, -1.60, 1.30)); tip = st.lerp(g, q); d3 = Vector((-.62, .78, -.02)).normalized(); CLIP.location = tip - d3 * .30; CLIP.rotation_euler = d3.to_track_quat('X', 'Z').to_euler()
            for j_ in JAWS: j_.rotation_euler = (0 if j_['s'] > 0 else math.pi, -j_['s'] * op if 0 else (-op), 0)
            wire(CLIP.location - d3 * .24, Vector((-3.55, -1.95, 1.16)), .22)
            for k, o in enumerate(FLW): f_ = (t * .85 + k / 12) % 1; o.hide_render = t < T[22] - .1; i_ = f_ * (NWR - 1.001); j = int(i_); o.location = WP[j].lerp(WP[j + 1], i_ - j)
            w_ = ramp(t, T[22] - .2, 1.2); look((X + lerp(-2.6, -2.0, w_), lerp(-3.0, -4.4, w_), lerp(1.75, 1.75, w_)), (X + lerp(-3.5, -3.1, w_), lerp(.35, -.2, w_), lerp(1.06, .88, w_)), lerp(30, 30, w_), 5, (X - 3.5, .4, 1.0)); fill((X - 2.2, -4.6, 2.8), (X - 3.4, .4, .9), 130, 2)
    else:           # the question: you in an auto behind the tanker
        x = -24 + 3.0 * v; put(x + 10.6, 1.5); roll(x + 10.6); chain(t); drive(x, 1.5); look((x + lerp(-3.6, -2.2, e), lerp(-3.6, -3.9, e), lerp(1.9, 1.5, e)), (x + lerp(4.4, 4.2, e), 1.35, lerp(1.45, 1.15, e)), lerp(24, 25, e), 8, (x + 5, 1.2, 1)); fill((x + 3, -7, 3), (x + 5, 1.3, 1), 230, 4)
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = dict(ch=LOR.matrix_world @ Vector((-5.55, -.30, .30)), gap=LOR.matrix_world @ Vector((-5.66, -.30, .10)), clip=CLIP.matrix_world @ Vector((.1, 0, .05)), post=LOR.matrix_world @ Vector((-3.55, -1.95, .6)))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
