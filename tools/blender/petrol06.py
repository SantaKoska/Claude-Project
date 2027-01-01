# Inside EP6 (what is inside your petrol, E20): path-traced Cycles film. Reuses the auto, road and lot of auto31.py and the kit of meter05.py; new: a lab bench.
# python3 tools/blender/petrol06.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Every shot hangs on the 26 spoken cues of build/inside06/ev.json ("c").
import os, sys
__file__ = os.path.abspath(__file__); _m5 = open(os.path.join(os.path.dirname(__file__), 'meter05.py')).read().replace("'inside05'", "'inside06'").replace("T = EV['t']", "T = EV['c']")
exec(_m5.split('# ---------------------------------------------------------------- the order, the calendar')[0]); exec("bpy.ops.object.light_add(type='SPOT')" + _m5.split("bpy.ops.object.light_add(type='SPOT')")[1].split('def metcam')[0])
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
def pop(e, u): vis(e, u > 0); e.scale = (1, 1, max(.02, bounce(u)))
def key(x, y, e): fill((x + 13, y, 6.5), (x, 0, 1.1), e, 5)
def clear(name, tint, body=0., edge=.55):   # glass or liquid without inner mirror images: tinted see-through, a little body colour, shine only at the edge
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; out = N('ShaderNodeOutputMaterial'); tr = N('ShaderNodeBsdfTransparent'); gl = N('ShaderNodeBsdfGlossy'); df = N('ShaderNodeBsdfDiffuse'); em = N('ShaderNodeEmission'); ad = N('ShaderNodeAddShader'); m1, m2 = N('ShaderNodeMixShader'), N('ShaderNodeMixShader'); lw = N('ShaderNodeLayerWeight'); pw = N('ShaderNodeMath'); ml_ = N('ShaderNodeMath')
    tr.inputs[0].default_value = (*tint, 1); df.inputs[0].default_value = (*tint, 1); em.inputs[0].default_value = (*tint, 1); em.inputs[1].default_value = .10; gl.inputs['Roughness'].default_value = .06; gl.inputs[0].default_value = (.95, .97, 1, 1); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.; ml_.operation = 'MULTIPLY'; ml_.inputs[1].default_value = edge; m1.inputs[0].default_value = body
    L(df.outputs[0], ad.inputs[0]); L(em.outputs[0], ad.inputs[1]); L(tr.outputs[0], m1.inputs[1]); L(ad.outputs[0], m1.inputs[2]); L(lw.outputs['Facing'], pw.inputs[0]); L(pw.outputs[0], ml_.inputs[0]); L(ml_.outputs[0], m2.inputs[0]); L(m1.outputs[0], m2.inputs[1]); L(gl.outputs[0], m2.inputs[2]); L(m2.outputs[0], out.inputs[0]); M[name] = m; return m
clear('petrol', (1, .52, .03), .34, .45); clear('water', (.14, .48, 1), .36, .45); clear('etha', (.05, .88, .45), .40, .45); clear('flask', (.93, .975, 1), 0, .95)
_cyl = cyl
def cyl(r, h, loc, m, rot=(0, 0, 0), par=None, seg=40, w=.006, r2=None):   # clear cylinders: flat ends, or no ends at all for glass
    if m not in ('petrol', 'water', 'etha', 'flask', 'mixm', 'drop'): return _cyl(r, h, loc, m, rot, par, seg, w, r2)
    me = bpy.data.meshes.new('cyl'); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=m != 'flask', segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h); bm.to_mesh(me); bm.free(); o = add(me, m, 'cyl', par); o.location = loc; o.rotation_euler = rot; me.set_sharp_from_angle(angle=.7); return o
M.update(mixm=mat('mixm', (.86, .66, .30), 0, .25, .9, .12, 30), tile=mat('tile', (.62, .70, .72), 0, .22, .6), grout=mat('grout', (.34, .40, .42), 0, .8), bench=mat('bench', (.030, .034, .040), 0, .22, .7, .03, 60), cream=mat('cream', (.80, .77, .68), 0, .45, .3, .05, 40), corn=mat('corn', (.95, .55, .03), 0, .32, .6), husk=mat('husk', (.20, .42, .06), 0, .6, .2, .3, 20), rice=mat('rice', (.88, .84, .74), 0, .38, .4), barrel=mat('barrel', (.035, .035, .04), .2, .35, .5, .05, 30), bgreen=mat('bgreen', (.02, .36, .12), 0, .32, .6), bowl=mat('bowl', (.10, .28, .50), 0, .25, .9),
         drop=mat('drop', (.25, .62, 1), 0, .05, 1, emit=.25), edrop=mat('edrop', (.12, .95, .55), 0, .1, 1, emit=1.0), fl1=mat('fl1', (1, .42, .03), 0, .5, emit=5), fl2=mat('fl2', (1, .80, .30), 0, .5, emit=9), fb1=mat('fb1', (.10, .32, 1), 0, .5, emit=3.5), fb2=mat('fb2', (.55, .80, 1), 0, .5, emit=6), greenp=mat('greenp', (.02, .36, .12), 0, .4, .4), rubberc=mat('rubberc', (.015, .015, .017), 0, .6, .1), markr=mat('markr', (1, .06, .03), 0, .4, emit=1.2), markg=mat('markg', (.25, 1, .25), 0, .4, emit=1.2))
GRNc, GOLc = (34, 150, 78), (236, 150, 24)
# ---------------------------------------------------------------- the lab: a dark bench in front of a tiled wall
LAB = Vector((1000., 0, 0)); LS = empty('lab', LAB); box((60, 60, .1), (-6, 0, -1.2), 'bench', 0, LS); box((5.4, 9, .16), (.9, 0, -.08), 'bench', .03, LS); box((.1, 16, 9), (-3.06, 0, 3), 'grout', 0, LS)
_t = bpy.data.meshes.new('tile'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(.05, .73, .36), verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.012, segments=2, affect='EDGES'); bm.to_mesh(_t); bm.free(); _t.materials.append(M['tile'])
for r in range(20):
    for q in range(-9, 10): o = bpy.data.objects.new('tl', _t); sc.collection.objects.link(o); o.parent = LS; o.location = (-3.0, q * .75 + (.375 if r % 2 else 0), -1.1 + r * .38)
BGL = empty('bgl', (0, 0, 0), LS); box((.5, 5.2, .06), (-2.6, 0, 1.75), 'cream', .01, BGL)
for k, (y, c_) in enumerate(((-1.9, 'petrol'), (-1.35, 'water'), (1.3, 'etha'), (1.95, 'petrol'))): cyl(.17, .34, (-2.6, y, 1.96), c_, par=BGL, r2=.13, seg=32); cyl(.06, .18, (-2.6, y, 2.2), 'flask', par=BGL, seg=24, w=0)
# ---------------------------------------------------------------- the measuring cylinder: 0.0088 m a millilitre
ML = .0088; R0 = .20; GC = empty('gc', (0, 0, 0), LS); cyl(R0 + .018, 1.62, (0, 0, .87), 'flask', par=GC, seg=56, w=0); cyl(.33, .05, (0, 0, .025), 'cream', par=GC, seg=56, w=.012); [tube([((R0 + .018) * math.cos(a_), (R0 + .018) * math.sin(a_), 1.68) for a_ in [k_ * math.pi / 24 for k_ in range(49)]], .010, 'chrome', GC)]; cyl(.235, .03, (0, 0, .063), 'chrome', par=GC, seg=56, w=.008)
for k in range(1, 16): box((.004, .16 if k % 5 == 0 else .09, .007), (R0 + .020, -.10 if k % 5 == 0 else -.135, .08 + k * 10 * ML), 'ink2' if 0 else 'black', 0, GC); (k % 5 == 0) and label('%d' % (k * 10), .088, (R0 + .024, .075, .08 + k * 10 * ML + .055), (P2, 0, P2), 'black', GC, .001)
def col(m, r=R0): o = cyl(r, 1, (0, 0, .5), m, par=GC, seg=56, w=0); return o
LQ = dict(w=col('water'), e=col('etha'), p=col('petrol'), m=col('mixm'))
def lay(**q):   # q: liquid -> (from ml, to ml)
    for k, o in LQ.items():
        a, b = q.get(k, (0, 0)); o.hide_render = b - a < .05; o.scale.z = max(.001, (b - a) * ML); o.location = (0, 0, .08 + (a + b) / 2 * ML)
MK30, MK50 = [empty(n, (0, 0, 0), GC) for n in ('mk30', 'mk50')]
for e_, v_, m in ((MK30, 30, 'markr'), (MK50, 50, 'markg')): bpy.ops.mesh.primitive_torus_add(major_radius=R0 + .028, minor_radius=.011, major_segments=64, minor_segments=10); q = bpy.context.object; q.data.materials.append(M[m]); q.parent = e_; q.location = (0, 0, .08 + v_ * ML)
EDR = [ball((0, 0, 0), (.020, .020, .024), 'edrop', GC, 16) for _ in range(34)]; _r = random.Random(4); EDP = [(_r.random() * 6.283, math.sqrt(_r.random()) * .17, _r.random(), _r.random()) for _ in EDR]
BK = empty('bk', (0, 0, 0), LS); cyl(.24, .42, (0, 0, .21), 'flask', par=BK, seg=48, w=0); BKW = cyl(.225, 1, (0, 0, .12), 'water', par=BK, seg=48, w=0); STR = cyl(.028, 1, (0, 0, 0), 'drop', par=LS, seg=24, w=0)
DRP = empty('drp', (0, 0, 0), LS); cyl(.05, .7, (0, 0, .62), 'flask', par=DRP, seg=32, w=0); cyl(.014, .22, (0, 0, .17), 'flask', par=DRP, r2=.05, seg=32, w=0); cyl(.040, .40, (0, 0, .50), 'water', par=DRP, seg=32, w=0); ball((0, 0, 1.05), (.085, .085, .17), 'redp', DRP); DRB = ball((0, 0, 0), (.045, .045, .058), 'drop', LS)
# ---------------------------------------------------------------- what the twenty is: a slab of ethanol
def block(name, w, h, d_, s1, s2, bg_, fg, side, z1=None, par=None, emit=.14, mal=False):
    k = 420; im, d = im_(int(w * k), int(h * k), bg_); W_, H_ = im.size; d.rounded_rectangle([10, 10, W_ - 10, H_ - 10], 22, outline=tuple(int(q * .78) for q in bg_), width=7)
    if s2: fit(d, (W_ / 2, H_ * .36), s1, int(z1 or H_ * .5), W_ * .88, fg, FB if mal else FI); fit(d, (W_ / 2, H_ * .76), s2, int(H_ * .28), W_ * .88, fg, FB)
    else: fit(d, (W_ / 2, H_ * .51), s1, int(z1 or H_ * .62), W_ * .88, fg, FB if mal else FI)
    pic(name, im, .4, .3, emit); return panel(w, h, d_, name, side, par, .02)
ETB = block('etb', .84, .50, .30, '20 ml', 'എഥനോൾ', (40, 176, 120), (255, 255, 255), 'greenp'); ETB.parent = LS
# ---------------------------------------------------------------- corn and rice
km_ = bpy.data.meshes.new('kernel'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=1); bm.to_mesh(km_); bm.free(); km_.materials.append(M['corn']); [setattr(p, 'use_smooth', True) for p in km_.polygons]
def cob(loc, rot, s=1.):
    e = empty('cob', loc, LS); e.rotation_euler = rot; e.scale = (s,) * 3
    for r in range(26):
        u = r / 25; rad = .135 * (1 - .75 * max(0, u - .55) ** 1.6 / .45 ** 1.6 * .8) * (.86 + .14 * min(1, u * 6))
        for q in range(14): a = (q + .0) * 2 * math.pi / 14; o = bpy.data.objects.new('k', km_); sc.collection.objects.link(o); o.parent = e; o.location = (rad * math.cos(a), rad * math.sin(a), .05 + u * .80); o.scale = (.026, .030 * rad / .135, .019); o.rotation_euler = (0, 0, a)
    for k in range(5): a = k * 1.257 + .4; w_ = .09; tube([(.10 * math.cos(a), .10 * math.sin(a), -.02), (.20 * math.cos(a), .20 * math.sin(a), .22), (.24 * math.cos(a), .24 * math.sin(a), .42), (.34 * math.cos(a), .34 * math.sin(a), .54)], .055, 'husk', e, .12)
    cyl(.05, .16, (0, 0, -.06), 'husk', par=e, seg=20, w=.01); return e
COB = [cob((.35, -.62, .20), (0, 1.25, .5)), cob((-.05, -.30, .17), (0, 1.35, 2.1), .95), cob((.15, -.66, .46), (.1, 1.2, 1.2), .9)]
RBW = empty('rbw', (.25, .48, 0), LS); loft([(0, .16, -.16, .16), (.05, .30, -.30, .30), (.16, .40, -.40, .40), (.26, .44, -.44, .44)], 'bowl', RBW, p=1, n=56, cap=False, solid=.02).rotation_euler = (0, -P2, 0)
rm_ = bpy.data.meshes.new('grain'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=8, radius=1); bmesh.ops.scale(bm, vec=(.011, .011, .034), verts=bm.verts); bm.to_mesh(rm_); bm.free(); rm_.materials.append(M['rice']); [setattr(p, 'use_smooth', True) for p in rm_.polygons]
ball((0, 0, .15), (.39, .39, .22), 'rice', RBW, 40)
for k in range(2400): a = _r.random() * 6.283; q = math.sqrt(_r.random()) * .405; o = bpy.data.objects.new('g', rm_); sc.collection.objects.link(o); o.parent = RBW; o.location = (q * math.cos(a), q * math.sin(a), .15 + .225 * math.sqrt(max(0, 1 - (q / .415) ** 2)) + _r.random() * .012); o.rotation_euler = (1.57 + _r.gauss(0, .35), 0, _r.random() * 6.283)
for k in range(60): a = _r.random() * 6.283; q = .46 + abs(_r.gauss(0, .16)); o = bpy.data.objects.new('g', rm_); sc.collection.objects.link(o); o.parent = RBW; o.location = (q * math.cos(a), q * math.sin(a), .012); o.rotation_euler = (1.57, 0, _r.random() * 6.283)
# ---------------------------------------------------------------- seventeen samples in a rack
RCK = empty('rck', (0, 0, 0), LS); SMP = []; PCT = [18, 19, 17, 18, 20, 19, 18, 17, 19, 18, 20, 19, 18, 19, 17, 18, 19]   # illustration inside the reported 17-20 range
for row, (n_, x_, z_) in enumerate(((6, .62, 0), (6, .05, .36), (5, -.52, .72))):
    box((.50, 1.98, z_ + .10), (x_, 0, (z_ + .10) / 2), 'cream', .02, RCK)
    for k in range(n_):
        e = empty('smp', (x_, (k - (n_ - 1) / 2) * .32, z_ + .10), RCK); pc = PCT[len(SMP)]; cyl(.105, .62, (0, 0, .31), 'flask', par=e, seg=36, w=0); h_ = .52; f_ = pc / 100; cyl(.092, h_ * f_, (0, 0, .02 + h_ * f_ / 2), 'etha', par=e, seg=36, w=0); cyl(.092, h_ * (1 - f_), (0, 0, .02 + h_ * (f_ + (1 - f_) / 2)), 'petrol', par=e, seg=36, w=0); cyl(.112, .07, (0, 0, .63), 'redp' if 0 else 'case', par=e, seg=36, w=.01); SMP.append(e)
TICK = empty('tick', (0, 0, 0), LS); im, d = im_(1100, 420, GRNc); d.rounded_rectangle([16, 16, 1084, 404], 40, outline=(255, 255, 255), width=12); fit(d, (550, 218), 'പരിധിക്കുള്ളിൽ', 210, 980, (255, 255, 255)); pic('tck', im, .4, .3, .15); panel(1.5, .573, .07, 'tck', 'greenp', TICK, .01)
# ---------------------------------------------------------------- two flames of equal litres; barrels; the hundred-rupee block; the jar at the pump
def flame(par, h, m1, m2):
    R_ = []
    for s, m, k in ((1, m1, 1.), (.56, m2, .58)):
        o = loft([(0, .05, -.05, .05), (.08, .135, -.135, .135), (.24, .165, -.165, .165), (.45, .125, -.125, .125), (.70, .065, -.065, .065), (.92, .022, -.022, .022), (1., .004, -.004, .004)], m, par, p=1, n=32); o.rotation_euler = (0, -P2, 0); o.scale = (h * k, s, s); o.location = (0, 0, .30); o['b'] = [c_ for v in o.data.vertices for c_ in v.co]; R_.append((o, h * k, s))
    return R_
def flick(R_, t, ph):
    for o, h, s in R_:
        b = o['b']
        for i, v in enumerate(o.data.vertices): x = b[3 * i]; v.co.y = b[3 * i + 1] + .09 * x * x * math.sin(9 * t + ph + 5 * x) + .03 * x * math.sin(17 * t + ph * 2 + 9 * x); v.co.z = b[3 * i + 2] + .05 * x * x * math.sin(7.3 * t + ph + 4 * x)
        o.data.update(); o.scale = (h * (1 + .035 * math.sin(11 * t + ph) + .02 * math.sin(23 * t)), s, s)
FP, FE = empty('fp', (.3, -.42, 0), LS), empty('fe', (.3, .42, 0), LS); FLP, FLE = flame(FP, 1.12, 'fl1', 'fl2'), flame(FE, .74, 'fb1', 'fb2')
for e_, m in ((FP, 'petrol'), (FE, 'etha')): cyl(.24, .24, (0, 0, .12), 'flask', par=e_, seg=48, w=0); cyl(.222, .17, (0, 0, .095), m, par=e_, seg=48, w=0); cyl(.11, .07, (0, 0, .27), 'chrome', par=e_, seg=40, w=.012)
def barrel(m): e = empty('brl'); cyl(.44, 1.28, (0, 0, .64), m, par=e, seg=56, w=.03); [cyl(.462, .05, (0, 0, z), m, par=e, seg=56, w=.018) for z in (.03, .43, .85, 1.25)]; cyl(.05, .03, (.2, .1, 1.29), 'chrome', par=e, seg=24, w=.006); return e
BRL = [barrel('barrel') for _ in range(5)]; BGR = barrel('bgreen'); _d = empty('bl', (0, 0, 0), BGR); im, d = im_(600, 300, GRNc); fit(d, (300, 158), 'എഥനോൾ', 150, 540, (255, 255, 255)); pic('blb', im, .4, .3, .15); sh_ = sheet(.62, .31, 'blb', BGR); sh_.location = (.47, 0, .5)
LN = 2.30; HU = empty('hu'); q = block('hu1', LN * .94, .92, .50, '₹100', None, (244, 196, 60), INKc, 'yellow', par=HU); q.location = (0, -LN * .03, 0); SLC = empty('slc'); panel(LN * .06, .92, .50, pic('slcm', im_(60, 400, REDc)[0], .4, .3, .3), 'redp', SLC, .006); SIX = block('six', .78, .42, .08, '₹6', None, REDc, (255, 255, 255), 'redp')
PMP = empty('pmp'); box((.62, 1.0, 1.95), (0, 0, .975), 'cream', .05, PMP); box((.64, 1.02, .26), (0, 0, 1.80), 'redp', .04, PMP); box((.64, 1.02, .22), (0, 0, .13), 'case', .03, PMP); im, d = im_(840, 560, (10, 14, 16)); tx(d, (420, 120), 'PETROL', 110, (255, 180, 40)); tx(d, (420, 350), '₹100.00', 180, (255, 90, 50)); tx(d, (420, 500), 'E20', 84, (120, 240, 150)); pic('pmps', im, .15, .8, 1.1); q = sheet(.80, .53, 'pmps', PMP); q.location = (.318, 0, 1.04)
JAR = empty('jar'); [tube([(r_ * math.cos(k_ * math.pi / 24), r_ * math.sin(k_ * math.pi / 24), z_) for k_ in range(49)], w_, 'chrome', JAR) for r_, z_, w_ in ((.20, 1.515, .014), (.46, 1.175, .005))]; cyl(.46, 1.15, (0, 0, .60), 'flask', par=JAR, seg=64, w=0); _sh = loft([(0, .46, -.46, .46), (.10, .42, -.42, .42), (.20, .22, -.22, .22), (.34, .20, -.20, .20)], 'flask', JAR, p=1, n=56, cap=False); _sh.rotation_euler = (0, -P2, 0); _sh.location = (0, 0, 1.175); JP = cyl(.435, 1, (0, 0, .5), 'petrol', par=JAR, seg=64, w=0); JE = cyl(.437, 1, (0, 0, .5), 'etha', par=JAR, seg=64, w=0); cyl(.46, .03, (0, 0, .02), 'flask', par=JAR, seg=64, w=.01)
NZ = empty('nz'); tube([(0, 0, -.16), (-.0, 0, 0), (.06, 0, .10), (.16, 0, .14)], .030, 'chrome', NZ); box((.34, .09, .11), (.32, 0, .155), 'case', .025, NZ); tube([(.20, 0, .10), (.24, 0, -.04), (.42, 0, -.04), (.47, 0, .10)], .016, 'black', NZ); tube([(.48, 0, .155), (.75, .05, .20), (.95, .30, .05), (1.0, .8, -.5), (1.02, 1.4, -.9)], .034, 'rubberc', NZ); PST = cyl(.022, 1, (0, 0, 0), 'petrol2' if 0 else 'petrol', seg=20, w=0)
def seg(o, p, z0, z1): o.hide_render = z1 - z0 < .01; o.location = (p[0], p[1], (z0 + z1) / 2); o.scale.z = max(.001, z1 - z0)
S = [0, T[2], T[4], T[6], T[7], T[10], T[13], T[16], T[17], T[20], T[21], T[23], T[25]]
PROPS = [GC, BK, DRP, ETB, RBW, RCK, TICK, FP, FE, HU, SLC, SIX, PMP, JAR, NZ, BGR, MK30, MK50] + COB + BRL
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n); X0 = LAB.x; lab = n in (2, 3, 4, 5, 6, 7, 9, 10)
    for i_ in INST: i_.instance_type = 'NONE'; i_.hide_render = True
    vis(AUTO, n in (11, 13)); vis(STK, False); vis(WIRE, False); [setattr(o, 'hide_render', True) for o in AUTO.children if o.get('dead')]; [vis(q, False) for q in PROPS]; [setattr(q, 'hide_render', True) for q in (STR, DRB, PST)]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; FILL.data.color = (1, .85, .7); night(False); GC.location = (0, 0, 0); GC.rotation_euler = (0, 0, 0)
    if n in (2, 3, 4, 5, 6): vis(GC, True); vis(MK30, False); vis(MK50, False); [setattr(q, 'hide_render', True) for q in EDR]
    if lab: fill((X0 + 3.2, -3.0, 3.4), (X0, 0, .9), 110, 2.2)
    if n == 1:      # a hundred rupees of petrol into a glass jar; a fifth of it changes colour
        PMP.location = (LOT + .1, -.66, 0); vis(PMP, True); PMP.rotation_euler = (0, 0, .22); JAR.location = (LOT + 1.35, .42, 0); vis(JAR, True); g = ramp(t, -.9, T[1] + .9); lv = 1.04 * g; f_ = .20 * ramp(t, T[1] + .25, .8)
        seg(JE, (0, 0), .045, .045 + lv * f_); seg(JP, (0, 0), .045 + lv * f_, .045 + lv); vis(NZ, t < T[1] + .3); NZ.location = (LOT + 1.35, .42, 1.66 + .9 * ramp(t, T[1] - .15, .45)); t < T[1] - .15 and seg(PST, (LOT + 1.35, .42), .045 + lv, 1.52)
        look((LOT + lerp(6.0, 4.9, e), lerp(-.9, .9, e), lerp(1.05, 1.25, e)), (LOT + 1.0, lerp(-.10, .04, e), lerp(1.06, 1.0, e)), 34, 5, (LOT + 1.3, .3, .7)); key(LOT, -1.5, 380)
    elif n == 2:    # what is it? a drop of water will tell
        lay(p=(0, 100)); vis(DRP, True); DRP.location = (0, 0, 1.98 - .06 * e); w_ = min(1, v / max(.3, T[3] - a)); td = t - T[3] - .35; DRB.hide_render = False; z_ = 2.0 - .06 * e if td < 0 else 1.94 - 4.9 * td * td; DRB.location = (0, 0, z_); DRB.scale = [q * (.35 + .65 * sm(w_)) for q in (.045, .045, .058)]; z_ < .98 and setattr(DRB, 'hide_render', True)
        look((X0 + lerp(5.0, 4.5, e), lerp(-.8, .5, e), lerp(1.85, 1.95, e)), (X0, 0, lerp(2.02, 2.08, e)), 40, 4, (X0, 0, 1.6))
    elif n == 3:    # a hundred of petrol, thirty of water, which sinks to the bottom
        w_ = ramp(t, T[5] + .15, max(.9, b - T[5] - .55)); q = 30 * w_; lay(w=(0, q), p=(q, 100 + q)); pr = .02 < w_ < .985; BK.location = (0, lerp(1.25, .66, ramp(t, T[5] - .5, .6)), lerp(.0, 1.86, ramp(t, T[5] - .5, .6))); BK.rotation_euler = (1.18 * ramp(t, T[5] - .1, .4) * (1 - ramp(t, b - .5, .4)), 0, 0); vis(BK, True); BKW.scale.z = .20 * (1 - .6 * w_)
        if pr: STR.hide_render = False; zz = .08 + (100 + q) * ML; STR.location = (0, .0, (zz + 1.92) / 2); STR.scale.z = 1.92 - zz
        look((X0 + lerp(5.0, 4.5, e), lerp(-1.0, .5, e), lerp(1.25, 1.45, e)), (X0, .05, lerp(.98, 1.08, e)), 35, 5, (X0, 0, .9))
    elif n == 4:    # shaken, then left alone
        q = ramp(t, a + .1, .25) * (1 - ramp(t, a + (b - a) * .55, .35)); lay(m=(0, 130)); GC.rotation_euler = (.30 * q * math.sin(v * 21), 0, 0); GC.location = (0, .10 * q * math.sin(v * 21), .30 * q + .05 * q * math.sin(v * 42)); look((X0 + lerp(4.6, 4.1, e), lerp(.7, -.5, e), 1.35), (X0, 0, 1.06), 37, 5, (X0, 0, .9))
    elif n in (5, 6):   # two layers; the water has grown from thirty to fifty
        s_ = ramp(t, S[4], .9) if n == 5 else 1; g = ramp(t, T[8] + .2, T[9] + .5 - T[8] - .2); lv = 30 + 20 * g; out = ramp(t, T[11] - .25, .7) if n == 6 else 0
        if s_ < 1: k_ = s_; lay(w=(0, 30 * k_), m=(30 * k_, 130 - 100 * k_), p=(130 - 100 * k_, 130))
        elif n == 5: lay(w=(0, lv), p=(lv, 130))
        else: lay(w=(0, 30), e=(30, 50), p=(50, 130))
        if n == 5 and T[8] - .1 < t:
            vis(MK30, True); vis(MK50, t > T[9] + .25)
            for i, o in enumerate(EDR): an, rr, h_, p_ = EDP[i]; w_ = (t - T[8] + .1 - p_ * (T[9] - T[8]) * .9) / .9; o.hide_render = not 0 < w_ < 1 or g >= 1; z0 = 55 + 70 * h_; o.location = (rr * math.cos(an + w_), rr * math.sin(an + w_), .08 + lerp(z0, lv - 4, w_ * w_) * ML)
        if n == 6: vis(MK30, True); vis(MK50, True); vis(ETB, out > .01); ETB.location = (lerp(.0, .42, out), lerp(.0, .66, out), lerp(.20, .26, out)); ETB.scale = (max(.05, out),) * 3; ETB.rotation_euler = (0, 0, .12)
        if n == 5: look((X0 + lerp(4.2, 3.3, e), lerp(-.55, .25, e), lerp(1.25, .95, e)), (X0, 0, lerp(.88, .70, e)), 38, 5, (X0, 0, .6))
        else: look((X0 + lerp(3.5, 4.1, e), lerp(-.5, .35, e), lerp(.95, 1.15, e)), (X0, lerp(0, .26, ramp(t, T[11] - .4, .9)), lerp(.74, .80, e)), 38, 5, (X0 + .1, .1, .5))
    elif n == 7:    # corn, rice
        for k, q in enumerate(COB): vis(q, True); q.location.z = (.20, .17, .46)[k] + 1.4 * (1 - ramp(t, T[14] - .45 + k * .12, .4))
        vis(RBW, True); w_ = ramp(t, T[15] - .5, .9); look((X0 + lerp(3.6, 3.3, e), lerp(-1.5, .6, e), lerp(1.55, 1.7, e)), (X0 + .2, lerp(-.34, .0, w_), lerp(.46, .44, w_)), 33, 4, (X0 + .3, lerp(-.5, .45, w_), .3))
    elif n == 8:    # fewer barrels from abroad: one of five becomes ethanol
        w_ = ramp(t, a + (b - a) * .42, .5); w2 = ramp(t, a + (b - a) * .42 + .25, .5); P_ = ((0, -1.0), (0, 0), (0, 1.0), (-.95, -.5), (-.95, .5))
        for k, q in enumerate(BRL): vis(q, k != 1 or w_ < .99); q.location = (LOT + 1 + P_[k][0], P_[k][1], (3.6 * w_ ** 2 if k == 1 else 0)); q.scale = (1, 1, 1)
        BGR.location = (LOT + 1, 0, 3.4 * (1 - w2) ** 2); vis(BGR, w2 > .02); look((LOT + lerp(7.3, 6.6, e), lerp(-1.3, .8, e), lerp(1.5, 1.8, e)), (LOT + .7, 0, 1.02), 36, 5, (LOT + 1.4, 0, .7)); key(LOT, -1, 400)
    elif n == 9:    # seventeen pumps, seventeen samples
        vis(RCK, True); [(vis(q, t > a + .15 + k * .10), setattr(q, 'scale', (1, 1, max(.02, bounce((t - a - .15 - k * .10) * 1.6))))) for k, q in enumerate(SMP)]; w_ = ramp(t, T[18] - .2, 1.2); w2 = ramp(t, T[19] - .1, .2); vis(TICK, w2 > 0); TICK.location = (lerp(1.9, 1.05, w2), 0, .34); TICK.rotation_euler = (-.07, 0, 0)
        look((X0 + lerp(5.3, 4.4, e), lerp(-1.2, .5, e), lerp(1.7, 1.5, e)), (X0 + .1, 0, lerp(.92, .86, w_)), lerp(36, 38, w_), 7, (X0 + .5, 0, .6))
    elif n == 10:   # a litre of each, burning: two thirds of the strength
        vis(FP, True); vis(FE, True); flick(FLP, t, 0); flick(FLE, t, 2.1); fill((X0 + 3.2, -3.0, 3.4), (X0, 0, .9), 40, 2.2); look((X0 + lerp(4.9, 4.3, e), lerp(-.9, .7, e), lerp(1.0, 1.2, e)), (X0 + .3, 0, .92), 37, 4, (X0 + .3, 0, .6))
    elif n == 11:   # the same litres end two to six kilometres in a hundred earlier
        q = sm(min(1, v / max(.5, T[22] + .2 - a))); x = lerp(-14, 9.4, q); drive(x, 1.5); strip(LIME, -60, x); strip(REDL, 0, 0); w_ = ramp(t, T[22] + .2, .6); REDL.hide_render = w_ < .02; REDL.location = (x + 1.3 + 1.7 * w_, 1.5, .007); REDL.scale.x = max(.01, 3.4 * w_)
        look((x + lerp(-4.6, -1.2, e), lerp(-5.4, -5.9, e), lerp(2.4, 3.0, e)), (x + lerp(.3, 1.5, e), 1.4, lerp(.95, .95, e)), lerp(34, 32, e), 7, (x + .6, 1.4, .8))
    elif n == 12:   # six rupees off every hundred
        HU.location = (LOT + 1.5, 0, 0); vis(HU, True); HU.scale = (1, 1, max(.02, bounce(v * 1.1 + .1))); w_ = ramp(t, T[24] - .1, .5); SLC.location = (LOT + 1.5, LN * .47 + .30 * w_, 0); vis(SLC, True); SLC.scale = HU.scale; SLC.rotation_euler = (-.12 * w_, 0, 0); vis(SIX, w_ > .3); SIX.location = (LOT + 1.9, .95, 1.05 + .06 * math.sin(v * 2)); SIX.scale = (max(.05, ramp(t, T[24] + .1, .3)),) * 3
        look((LOT + lerp(7.6, 6.9, e), lerp(-1.2, .9, e), lerp(1.2, 1.5, e)), (LOT + 1.4, .10, .92), 36, 5, (LOT + 1.6, .2, .6)); key(LOT + 1, -1, 380)
    else:           # the question
        x = -14 + 1.9 * v; drive(x, 1.5); look((x + lerp(5.0, 3.6, e), 1.5 + lerp(-2.2, -1.15, e), lerp(1.05, 1.34, e)), (x + .25, 1.49, lerp(1.02, 1.17, e)), lerp(33, 36, e), 4, (x + .72, 1.45, 1.1)); key(x, 0, 300)
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); G = GC.matrix_world; P = dict(m30=G @ Vector((.1, .22, .08 + 30 * ML)), m50=G @ Vector((.1, .22, .08 + 50 * ML)), pet=G @ Vector((.2, 0, .08 + 95 * ML)), wat=G @ Vector((.2, 0, .08 + 16 * ML)), fp=LAB + Vector((.3, -.42, 1.25)), fe=LAB + Vector((.3, .42, .95)), jar=JAR.matrix_world @ Vector((.3, .3, .15)))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
exec('L_ = [int(x)' + _m5.split('L_ = [int(x)')[-1])
