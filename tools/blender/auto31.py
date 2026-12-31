# Split EP31 (auto fare): path-traced Cycles film of a Kerala autorickshaw. Units = metres, the auto faces +X.
# python3 tools/blender/auto31.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
import bpy, bmesh, math, sys, os, json, random
from mathutils import Vector, Matrix
A = sys.argv; OUT = A[1]; F0, F1 = int(A[2]), int(A[3]); ST = int(A[4]) if len(A) > 4 else 1
W, H, SPP = (int(A[5]), int(A[6]), int(A[7])) if len(A) > 7 else (540, 960, 12)
FPS = 24; os.makedirs(OUT, exist_ok=True); random.seed(5); ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.use_denoising = True
c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = 6; c.sample_clamp_indirect = 6; c.caustics_reflective = c.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = float(os.environ.get('EXPO', 0))
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u)))
ramp = lambda t, a, d=1.: sm((t - a) / d)
lerp = lambda a, b, u: a + (b - a) * u
# ---------------------------------------------------------------- materials
def mat(name, base, metal=0., rough=.5, coat=0., bump=0., scale=8., base2=None, trans=0., emit=0., spec=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*base, 1); I['Metallic'].default_value = metal; I['Roughness'].default_value = rough; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .06; I['Transmission Weight'].default_value = trans
    if emit: I['Emission Color'].default_value = (*base, 1); I['Emission Strength'].default_value = emit
    if bump or base2:
        tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .65; nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
        if base2:
            r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .38; r.color_ramp.elements[1].position = .62; r.color_ramp.elements[0].color = (*base, 1); r.color_ramp.elements[1].color = (*base2, 1); nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], I['Base Color'])
        if bump: q = nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump; q.inputs['Distance'].default_value = .02; nt.links.new(n.outputs['Fac'], q.inputs['Height']); nt.links.new(q.outputs['Normal'], I['Normal'])
    return m
M = dict(black=mat('black', (.012, .012, .014), 0, .28, .8), yellow=mat('yellow', (.86, .42, .012), 0, .42, .25, .12, 60), rubber=mat('rubber', (.018, .018, .018), 0, .85, 0, .3, 40), chrome=mat('chrome', (.85, .85, .87), 1, .14),
         steel=mat('steel', (.5, .5, .52), 1, .35), seat=mat('seat', (.16, .02, .018), 0, .4, .3, .1, 30), khaki=mat('khaki', (.42, .29, .13), 0, .85, 0, .25, 45), skin=mat('skin', (.23, .11, .06), 0, .5), hair=mat('hair', (.008, .007, .007), 0, .5),
         glass=mat('glass', (.95, .98, 1), 0, .02, trans=1.), lamp=mat('lamp', (1, .86, .62), 0, .2, emit=9), orange=mat('orange', (1, .3, .02), 0, .25, .5), red=mat('red', (.7, .02, .02), 0, .25, .5), shirt=mat('shirt', (.05, .16, .42), 0, .85, 0, .25, 45),
         asphalt=mat('asphalt', (.045, .045, .05), 0, .82, 0, .7, 26, (.085, .083, .08)), earth=mat('earth', (.23, .085, .035), 0, .95, 0, .8, 1.3, (.07, .12, .025)), laterite=mat('laterite', (.3, .095, .04), 0, .95, 0, 1., 14, (.17, .055, .03)),
         white=mat('white', (.75, .75, .72), 0, .7, 0, .2, 30), leaf=mat('leaf', (.05, .15, .02), 0, .5, .2, 0, 2, (.1, .22, .03)), bush=mat('bush', (.02, .07, .012), 0, .8, 0, .9, 3, (.05, .13, .02)), trunk=mat('trunk', (.16, .12, .085), 0, .9, 0, .8, 9),
         lime=mat('lime', (.52, .92, .06), 0, .55, 0, .15, 26, None, 0, .55), grey=mat('grey', (.75, .06, .03), 0, .6, 0, .15, 26, None, 0, .28), gold=mat('gold', (.95, .6, .16), 1, .25, 0, .03, 50), silver=mat('silver', (.78, .79, .82), 1, .24, 0, .03, 50))
def thin_glass(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; o = N('ShaderNodeOutputMaterial'); x = N('ShaderNodeMixShader'); t = N('ShaderNodeBsdfTransparent'); g = N('ShaderNodeBsdfGlossy'); f = N('ShaderNodeFresnel')
    t.inputs[0].default_value = (.86, .9, .9, 1); g.inputs['Roughness'].default_value = .03; f.inputs['IOR'].default_value = 1.35; nt.links.new(f.outputs[0], x.inputs[0]); nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(g.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0]); return m
def paint(name, col):   # worn road paint: the asphalt shows through
    m = mat(name, col, 0, .62, 0, .5, 26); nt = m.node_tree; b = nt.nodes['Principled BSDF']; N = nt.nodes.new; g = N('ShaderNodeNewGeometry'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 7; n.inputs['Detail'].default_value = 12; n.inputs['Roughness'].default_value = .8; r = N('ShaderNodeMapRange')
    r.inputs['From Min'].default_value = .40; r.inputs['From Max'].default_value = .52; r.inputs['To Min'].default_value = .45; r.inputs['To Max'].default_value = .97; nt.links.new(g.outputs['Position'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs['Value']); nt.links.new(r.outputs[0], b.inputs['Alpha'])
    for q in nt.nodes:
        if q.type == 'TEX_NOISE': nt.links.new(g.outputs['Position'], q.inputs['Vector'])
    return m
M['glass'] = thin_glass('tglass'); M['lime'] = paint('lime', (.36, .80, .02)); M['grey'] = paint('redp', (.62, .018, .012)); M['ink'] = mat('ink', (.10, .055, .02), .6, .5)
def add(me, m, name='o', par=None):
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(M[m] if isinstance(m, str) else m); [setattr(p, 'use_smooth', True) for p in me.polygons]
    if par: o.parent = par
    return o
def bev(o, w=.02, s=3): b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = s; b.limit_method = 'ANGLE'; o.modifiers.new('wn', 'WEIGHTED_NORMAL'); return o
def box(size, loc, m, w=.02, par=None, rot=(0, 0, 0)):
    me = bpy.data.meshes.new('box'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts); bm.to_mesh(me); bm.free(); o = add(me, m, 'box', par); o.location = loc; o.rotation_euler = rot; return bev(o, w) if w else o
def cyl(r, h, loc, m, rot=(0, 0, 0), par=None, seg=40, w=.006, r2=None):
    me = bpy.data.meshes.new('cyl'); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h); bm.to_mesh(me); bm.free(); o = add(me, m, 'cyl', par); o.location = loc; o.rotation_euler = rot; return bev(o, w) if w else o
def tube(pts, r, m, par=None, tap=1.):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    cu.use_fill_caps = True
    for i_, (p, q) in enumerate(zip(s.points, pts)): p.co = (*q, 1); p.radius = 1 + (tap - 1) * i_ / (len(pts) - 1)
    o = bpy.data.objects.new('tube', cu); sc.collection.objects.link(o); cu.materials.append(M[m]); o.parent = par; return o
def loft(secs, m, par=None, n=40, p=.5, arch=False, cap=True, solid=0., sub=1):
    """Superellipse sections (x, half width, z bottom, z top) joined along x. arch=True: only the upper half (a canopy)."""
    me = bpy.data.meshes.new('loft'); bm = bmesh.new(); R = []; sg = lambda v, e: math.copysign(abs(v) ** e, v)
    for (x, hw, z0, z1) in secs:
        cz, hz = (z0, z1 - z0) if arch else ((z0 + z1) / 2, (z1 - z0) / 2)
        R.append([bm.verts.new((x, hw * sg(math.cos(a), p), cz + hz * sg(math.sin(a), p))) for a in ([math.pi * i / (n - 1) for i in range(n)] if arch else [2 * math.pi * i / n for i in range(n)])])
    for a, b in zip(R, R[1:]):
        for i in range(n - 1 if arch else n): j = (i + 1) % n; bm.faces.new((a[i], a[j], b[j], b[i]))
    if cap: bm.faces.new(R[0]); bm.faces.new(R[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = add(me, m, 'loft', par)
    if solid: s = o.modifiers.new('so', 'SOLIDIFY'); s.thickness = solid; s.offset = 0
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    return o
def ball(loc, scale, m, par=None, seg=28, rot=(0, 0, 0)):
    me = bpy.data.meshes.new('ball'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1); bm.to_mesh(me); bm.free(); o = add(me, m, 'ball', par); o.location = loc; o.scale = scale; o.rotation_euler = rot; return o
def label(txt, size, loc, rot, m, par=None, ext=.004):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.body = txt; cu.size = size; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf', check_existing=True); o = bpy.data.objects.new('txt', cu); sc.collection.objects.link(o); cu.materials.append(M[m] if isinstance(m, str) else m); o.location = loc; o.rotation_euler = rot; o.parent = par; return o
P2 = math.pi / 2
# ---------------------------------------------------------------- the auto
AUTO = bpy.data.objects.new('AUTO', None); sc.collection.objects.link(AUTO); n0 = len(sc.collection.objects)
loft([(1.27, .13, .60, .84), (1.22, .22, .50, .93), (1.08, .31, .47, 1.0), (.88, .45, .44, 1.03), (.70, .575, .33, 1.02), (.60, .60, .31, .99), (.56, .60, .31, .96)], 'black', AUTO, p=.62)          # nose cowl
box((1.95, 1.2, .08), (-.33, 0, .34), 'black', .03, AUTO)                                                                             # floor
for s in (1, -1):
    box((.98, .045, .46), (-.72, s * .60, .58), 'black', .02, AUTO); box((.98, .02, .05), (-.72, s * .626, .72), 'yellow', .008, AUTO)      # side panel + yellow line
    tube([(.80, s * .53, 1.0), (.66, s * .55, 1.3), (.54, s * .56, 1.6)], .022, 'black', AUTO); tube([(-.24, s * .60, .8), (-.24, s * .60, 1.45)], .018, 'black', AUTO); tube([(-.24, s * .60, .80), (-.50, s * .6, .95), (-.76, s * .60, .97)], .014, 'chrome', AUTO)
    tube([(.93, s * .42, 1.0), (.95, s * .55, 1.12), (.95, s * .62, 1.2)], .008, 'black', AUTO); ball((.95, s * .66, 1.24), (.025, .075, .055), 'black', AUTO); ball((.925, s * .66, 1.24), (.012, .064, .045), 'chrome', AUTO)
    ball((1.05, s * .335, .82), (.05, .03, .04), 'orange', AUTO); box((.03, .1, .06), (-1.315, s * .45, .66), 'red', .01, AUTO)
loft([(.66, .60, 1.40, 1.68), (.60, .635, 1.38, 1.73), (.1, .655, 1.37, 1.77), (-.6, .655, 1.37, 1.77), (-1.16, .64, 1.37, 1.74), (-1.24, .61, 1.37, 1.69)], 'yellow', AUTO, p=.42, arch=True, cap=False, solid=.02)   # canopy
loft([(-.76, .652, .80, 1.765), (-1.16, .642, .80, 1.735), (-1.25, .60, .80, 1.66), (-1.275, .50, .84, 1.55)], 'yellow', AUTO, p=.42, arch=True, cap=False, solid=.018)
box((.02, 1.0, .74), (-1.268, 0, 1.18), 'yellow', .01, AUTO); box((.02, .62, .24), (-1.282, 0, 1.36), 'glass', .01, AUTO)
loft([(-.95, .60, .31, .82), (-1.2, .60, .31, .84), (-1.30, .56, .36, .80)], 'black', AUTO, p=.3)                                      # engine box
tube([(.665, .60 * math.copysign(abs(math.cos(a_)) ** .42, math.cos(a_)), 1.40 + .28 * abs(math.sin(a_)) ** .42) for a_ in [math.pi * i / 24 for i in range(25)]], .013, 'black', AUTO)
for s in (1, -1): tube([(.64, s * .625, 1.385), (.1, s * .665, 1.372), (-.74, s * .665, 1.372)], .011, 'black', AUTO)
ws = box((.012, 1.02, .66), (.675, 0, 1.31), 'glass', 0, AUTO, (0, -.42, 0)); tube([(.805, -.53, 1.0), (.83, 0, 1.0), (.805, .53, 1.0)], .016, 'black', AUTO)
box((.36, .52, .17), (.02, 0, .50), 'black', .03, AUTO); box((.38, .56, .1), (.02, 0, .635), 'seat', .045, AUTO)                       # driver seat
box((.46, 1.08, .2), (-.78, 0, .54), 'seat', .06, AUTO); box((.13, 1.08, .5), (-1.03, 0, .86), 'seat', .06, AUTO, (0, -.14, 0))
tube([(.72, 0, .7), (.62, 0, 1.0)], .025, 'black', AUTO); tube([(.44, -.36, 1.0), (.58, -.2, 1.03), (.62, 0, 1.02), (.58, .2, 1.03), (.44, .36, 1.0)], .016, 'chrome', AUTO)
for s in (1, -1): cyl(.022, .13, (.47, s * .335, 1.005), 'rubber', (P2, 0, s * -.7), AUTO)
cyl(.105, .07, (1.262, 0, .80), 'chrome', (0, P2, 0), AUTO); ball((1.292, 0, .80), (.03, .088, .088), 'lamp', AUTO)
box((.012, .44, .1), (1.285, 0, .565), 'yellow', .004, AUTO); label('KL 00 A 0030', .058, (1.294, 0, .565), (P2, 0, P2), 'black', AUTO, .001)
box((.012, .46, .1), (-1.325, 0, .52), 'yellow', .004, AUTO); label('KL 00 A 0030', .058, (-1.334, 0, .52), (P2, 0, -P2), 'black', AUTO, .001)
mg = loft([(1.24, .09, .30, .40), (1.12, .105, .36, .47), (.98, .11, .39, .5), (.82, .105, .34, .46)], 'black', AUTO, p=.6, n=24)
WHEELS = []
for (x, y) in ((1.02, 0), (-.86, .5), (-.86, -.5)):
    e = bpy.data.objects.new('wheel', None); sc.collection.objects.link(e); e.parent = AUTO; e.location = (x, y, .205); WHEELS.append(e)
    bpy.ops.mesh.primitive_torus_add(major_radius=.15, minor_radius=.056, major_segments=48, minor_segments=14, rotation=(P2, 0, 0)); t_ = bpy.context.object; t_.data.materials.append(M['rubber']); t_.parent = e; bpy.ops.object.shade_smooth()
    cyl(.115, .06, (0, 0, 0), 'steel', (P2, 0, 0), e); cyl(.045, .09, (0, 0, 0), 'chrome', (P2, 0, 0), e)
    for k in range(5): a = k * 2 * math.pi / 5; cyl(.014, .074, (.075 * math.cos(a), 0, .075 * math.sin(a)), 'black', (P2, 0, 0), e, 12, 0)
def person(shirt, x, z, par, driving):
    ob = []; Y = (0, -P2, 0)
    t_ = loft([(-.04, .165, -.12, .11), (.10, .170, -.12, .115), (.26, .188, -.115, .12), (.38, .200, -.095, .11), (.445, .185, -.075, .085), (.485, .115, -.06, .06), (.505, .062, -.05, .045)], shirt, par, p=.86, n=32); t_.rotation_euler = Y; t_.location = (x, 0, z); ob.append(t_)
    co = loft([(0, .066, -.062, .058), (.05, .060, -.056, .05)], shirt, par, p=1, n=28, cap=False, solid=.012); co.rotation_euler = (0, -P2 + .15, 0); co.location = (x, 0, z + .485); ob.append(co)
    ob.append(cyl(.047, .14, (x + .005, 0, z + .54), 'skin', (0, .12, 0), par)); hd = loft([(-.125, .035, -.03, .045), (-.105, .052, -.055, .072), (-.05, .067, -.082, .085), (.02, .074, -.095, .088), (.08, .068, -.088, .078), (.118, .04, -.05, .045)], 'skin', par, p=1, n=32); hd.rotation_euler = Y; hd.location = (x + .022, 0, z + .665); ob.append(hd)
    hr = loft([(-.075, .055, -.012, .052), (-.03, .073, -.008, .097), (.03, .081, -.055, .104), (.09, .074, -.088, .094), (.132, .044, -.055, .055)], 'hair', par, p=1, n=32); hr.rotation_euler = Y; hr.location = (x + .015, 0, z + .668); ob.append(hr); ob.append(ball((x + .118, 0, z + .655), (.02, .014, .022), 'skin', par)); ob.append(ball((x + .108, 0, z + .622), (.014, .034, .009), 'hair', par))
    for s in (1, -1):
        ob.append(ball((x + .015, s * .078, z + .655), (.018, .01, .028), 'skin', par)); ob.append(ball((x + .003, s * .178, z + .39), (.060, .052, .060), shirt, par))
        el = (x + .15, s * .255, z + .20); hand = (x + .43, s * .335, 1.02) if driving else (x + .34, s * .12, z + .06)
        ob.append(tube([(x - .005, s * .10, z + .425), (x + .005, s * .185, z + .405), (x + .045, s * .238, z + .32), (x + .115, s * .252, z + .225)], .062, shirt, par, .88)); ob.append(tube([(x + .09, s * .245, z + .25), el, (x + .24, s * (.29 if driving else .2), z + (.24 if driving else .12)), hand], .038, 'skin', par, .68)); ob.append(ball(hand, (.045, .034, .034), 'skin', par))
        ob.append(tube([(x - .02, s * .09, z + .02), (x + .32, s * .12, z + .05), (x + .385, s * .13, z - .06), (x + .36, s * .13, z - .32)], .064, 'khaki' if driving else 'black', par)); ob.append(ball((x + .40, s * .13, z - .325), (.10, .04, .03), 'hair', par))
    return ob
DRIVER = person('khaki', .03, .70, AUTO, True); PASS = person('shirt', -.80, .66, AUTO, False)
# fare meter on the left of the dash: LED digits are swapped 30 / 40
box((.10, .20, .13), (.55, .30, 1.17), 'black', .014, AUTO); box((.004, .165, .088), (.499, .30, 1.175), mat('scr', (.02, .003, .003), 0, .15, .6), .002, AUTO)
led = mat('led', (1, .07, .02), 0, .3, emit=2.6); D30 = label('₹30', .075, (.496, .30, 1.172), (P2, 0, -P2), led, AUTO, .001); D40 = label('₹40', .075, (.496, .30, 1.172), (P2, 0, -P2), led, AUTO, .001)
AO = [o for o in list(sc.collection.objects)[n0:]]; ACOL = bpy.data.collections.new('auto'); sc.collection.children.link(ACOL)
for o in AO: sc.collection.objects.unlink(o); ACOL.objects.link(o)
# ---------------------------------------------------------------- the road: x -90..90, two 3 m lanes, laterite wall, palms, bushes
def plane(sx, sy, loc, m): me = bpy.data.meshes.new('pl'); me.from_pydata([(-sx, -sy, 0), (sx, -sy, 0), (sx, sy, 0), (-sx, sy, 0)], [], [(0, 1, 2, 3)]); o = add(me, m, 'plane'); o.location = loc; return o
plane(700, 300, (0, 0, -.06), 'earth'); plane(120, 3.3, (0, 0, 0), 'asphalt'); LOT = 400.; plane(26, 26, (LOT, 0, 0), 'asphalt')
for i in range(-45, 45): box((1.1, .1, .004), (i * 2.6, 0, .004), 'white', 0)
for s in (1, -1): box((236, .09, .004), (0, s * 3.0, .004), 'white', 0)
box((236, .32, 1.15), (0, 6.6, .5), 'laterite', .03); box((236, .42, .1), (0, 6.6, 1.12), 'laterite', .02)
for i in range(-60, 60): box((.03, .335, 1.0), (i * 1.95, 6.6, .55), 'trunk', 0)
def palm_mesh():
    bm = bmesh.new()
    for k in range(17):
        a = k * 2.39996; el = .75 - .085 * k; L_ = 2.5; prev = None
        for i in range(22):
            u = (i + 1) / 22; r = L_ * u; z = r * math.sin(el) - 1.5 * u ** 2.2 * L_ * .42; r2 = r * math.cos(el); c0 = Vector((r2 * math.cos(a), r2 * math.sin(a), z)); side = Vector((-math.sin(a), math.cos(a), 0)); ln = .62 * math.sin(math.pi * min(1, u * .9 + .12)) + .05
            for s in (1, -1):
                tip = c0 + side * s * ln * .82 + Vector((math.cos(a), math.sin(a), 0)) * .25 * ln + Vector((0, 0, -.45 * ln)); w_ = Vector((math.cos(a), math.sin(a), 0)) * .042
                bm.faces.new([bm.verts.new(v) for v in (c0 - w_, c0 + w_, tip)])
    me = bpy.data.meshes.new('palm'); bm.to_mesh(me); bm.free(); return me
PM = palm_mesh(); PM.materials.append(M['leaf'])
def palm(x, y, h):
    lean = random.uniform(-.8, .8); tube([(x, y, -.1), (x + lean * .2, y, h * .4), (x + lean, y, h)], .13, 'trunk'); o = bpy.data.objects.new('fr', PM); sc.collection.objects.link(o); o.location = (x + lean, y, h - .05); s = random.uniform(1.0, 1.35); o.scale = (s, s, s); o.rotation_euler.z = random.random() * 6.28
for i in range(-13, 14): palm(i * 6.6 + random.uniform(-2, 2), random.uniform(8, 13), random.uniform(5, 8.5))
for i in range(-9, 10): palm(i * 10 + random.uniform(-3, 3), -random.uniform(7, 11), random.uniform(5, 8))
def crown(seed, n=3600):
    rr = random.Random(seed); bm = bmesh.new(); lobes = [(Vector((rr.uniform(-.55, .55), rr.uniform(-.5, .5), rr.uniform(-.2, .55))), rr.uniform(.42, .66)) for _ in range(9)]
    for k in range(n):
        c_, r_ = rr.choice(lobes); d = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1))).normalized(); q = c_ + d * r_ * rr.uniform(.82, 1.06); a1 = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, .6))).normalized() * .075; b1 = a1.cross(d).normalized() * .036
        bm.faces.new([bm.verts.new(v) for v in (q - a1, q + b1, q + a1, q - b1)])
    me = bpy.data.meshes.new('crown'); bm.to_mesh(me); bm.free(); me.materials.append(M['leaf']); return me
CR = [crown(i) for i in range(4)]; core = bpy.data.meshes.new('core'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=.62); bm.to_mesh(core); bm.free(); core.materials.append(mat('dark', (.008, .02, .005), 0, 1.)); [setattr(q, 'use_smooth', True) for q in core.polygons]
def bush(x, y, s):
    sx, sz, rz = s * random.uniform(1, 1.4), s * random.uniform(.85, 1.2), random.random() * 6
    for me in (random.choice(CR), core): o = bpy.data.objects.new('bush', me); sc.collection.objects.link(o); o.location = (x, y, s * .45); o.scale = (sx, s, sz); o.rotation_euler.z = rz
for i in range(70): bush(random.uniform(-110, 110), random.uniform(14, 26), random.uniform(1.6, 4.2)); bush(random.uniform(-110, 110), -random.uniform(13, 26), random.uniform(1.2, 3.4))
for i in range(120): a = i * 6.283 / 120 + random.uniform(-.03, .03); r_ = random.uniform(29, 37); bush(LOT + r_ * math.cos(a), r_ * math.sin(a), random.uniform(1.5, 4)); (i % 4 == 0) and palm(LOT + (r_ - 2) * math.cos(a), (r_ - 2) * math.sin(a), random.uniform(6, 9))
for i in range(520):
    a = random.random() * 6.283; r_ = random.uniform(38, 190) if i > 200 else random.uniform(37, 70)
    if LOT + r_ * math.cos(a) > 215: bush(LOT + r_ * math.cos(a), r_ * math.sin(a), random.uniform(2.6, 6)); (i % 5 == 0) and palm(LOT + r_ * math.cos(a), r_ * math.sin(a), random.uniform(7, 11))
M['ghat'] = mat('ghat', (.035, .085, .06), 0, 1., 0, 1., .08, (.06, .12, .075))
for (y, wy, h) in ((-150, 120, 44), (-40, 90, 30), (60, 110, 40), (190, 130, 56), (-260, 120, 50)): ball((195, y, -6), (34, wy, h), 'ghat', None, 64)
gm = bpy.data.meshes.new('tuft'); bm = bmesh.new()
for k in range(26): a = random.random() * 6.28; r_ = random.random() * .13; q = Vector((r_ * math.cos(a), r_ * math.sin(a), 0)); d = Vector((math.cos(a), math.sin(a), 0)); s_ = Vector((-d.y, d.x, 0)) * .009; bm.faces.new([bm.verts.new(v) for v in (q - s_, q + s_, q + d * random.uniform(.03, .16) + Vector((0, 0, random.uniform(.12, .32))))])
bm.to_mesh(gm); bm.free(); gm.materials.append(M['leaf'])
for i in range(2600):
    o = bpy.data.objects.new('g', gm); sc.collection.objects.link(o); s = random.choice((1, -1)); o.location = (random.uniform(-75, 75), s * (3.4 + abs(random.gauss(0, 1.1))), -.05); o.scale = [random.uniform(.6, 1.5)] * 3; o.rotation_euler.z = random.random() * 6.28
# painted lanes: lime = the paid way out (y = +1.5), red = the unpaid way back (y = -1.5)
LIME = box((1, 1.7, .006), (0, 1.5, .007), 'lime', 0); REDL = box((1, 1.7, .006), (0, -1.5, .007), 'grey', 0)
def strip(o, x0, x1): o.hide_render = x1 - x0 < .05; o.scale.x = max(.01, x1 - x0); o.location.x = (x0 + x1) / 2
# coins: big rupee-ten coins standing beside the auto
COINS = []
for k in range(4):
    e = bpy.data.objects.new('coin', None); sc.collection.objects.link(e); r = cyl(.40, .085, (0, 0, 0), 'gold', (P2, 0, 0), e, 72, .014); s_ = cyl(.285, .097, (0, 0, 0), 'silver', (P2, 0, 0), e, 64, .01)
    for q in (-1, 1): label('₹10', .27, (0, q * .05, 0), (P2, 0, 0 if q < 0 else math.pi), 'ink', e, .009)
    COINS.append(e)
def show(e, on): 
    for ch in e.children: ch.hide_render = not on
# 50 autos in the lot (the original is number 0, the rest are instances)
GR = [(4.2 * (r - 4.5) * .82, (q - 2) * 2.05) for r in range(10) for q in range(5)]; INST = []
for i in range(1, 50): e = bpy.data.objects.new('i%d' % i, None); sc.collection.objects.link(e); e.instance_type = 'COLLECTION'; e.instance_collection = ACOL; INST.append(e)
# ---------------------------------------------------------------- light: low evening sun + sky
w = sc.world = bpy.data.worlds.new('w'); w.use_nodes = True; bg = w.node_tree.nodes['Background']; sky = w.node_tree.nodes.new('ShaderNodeTexSky')
try: sky.sky_type = 'MULTIPLE_SCATTERING'
except Exception: pass
sky.sun_elevation = math.radians(17); sky.sun_rotation = math.radians(215); sky.sun_disc = False; w.node_tree.links.new(sky.outputs[0], bg.inputs['Color']); bg.inputs['Strength'].default_value = float(os.environ.get('SKY', .11))
bpy.ops.object.light_add(type='SUN'); SUN = bpy.context.object; SUN.data.energy = float(os.environ.get('SUN', 7.5)); SUN.data.angle = math.radians(1.6); SUN.data.color = (1, .76, .50); SUN.rotation_euler = Vector((-.50, .66, -.50)).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA'); FILL = bpy.context.object; FILL.data.size = 1.6; FILL.data.energy = 26; FILL.data.color = (1, .85, .7); FILL.visible_glossy = False
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.dof.use_dof = True; cam.data.clip_start = .02; cam.data.clip_end = 900
def look(pos, tgt, lens, f=2.8, focus=None):
    p, q = Vector(pos), Vector(tgt); cam.location = p; cam.rotation_euler = (q - p).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.focus_distance = ((Vector(focus) if focus else q) - p).length; cam.data.dof.aperture_fstop = f
def drive(x, y, back=False):
    AUTO.location = (x, y, .004 * math.sin(x * 9)); AUTO.rotation_euler = (.004 * math.sin(x * 5), .003 * math.sin(x * 7), math.pi if back else 0)
    for e in WHEELS: e.rotation_euler.y = (x if not back else -x) / .205
S = json.load(open(os.path.join(ROOT, 'build', 'split31', 'shots.json')))   # shot start times
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else 53.0; u = (t - a) / (b - a); e = sm(u); v = t - a
    lot = n in (9, 12); passenger = n in (1, 2, 4, 6); [setattr(o, 'hide_render', not passenger) for o in PASS]
    d40 = (n == 4 and t >= S[3] + 1.35) or n in (10, 11, 12, 13); D30.hide_render = d40; D40.hide_render = not d40
    for i_ in INST: i_.hide_render = not lot; i_.instance_type = 'COLLECTION' if lot else 'NONE'
    [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; AUTO.scale = (1, 1, 1); info = dict(n=n)
    if n == 1:   # low hero, the auto comes toward us
        x = -14 + 5.5 * v; drive(x, 1.5); look((x + 3.9 - .3 * v, -1.35 - .15 * v, .72 + .05 * v), (x + .12, 1.45, 1.0), 33, 3.2, (x + 1.1, 1.4, .8)); strip(LIME, -60, x)
    elif n == 2: # wheel close-up, road rushing by
        x = 0 + 5.5 * v; drive(x, 1.5); strip(LIME, -60, 60); look((x + .55 + .3 * u, .02, .24), (x - .72, 1.0, .30), 38, 2.2, (x - .86, 1.0, .25))
    elif n == 3: # from above: lime out, red back
        x = lerp(6, -2.2, e); drive(x, -1.5, True); PASSX = 0; strip(LIME, -40, 40); strip(REDL, x, 40); look((lerp(-7.5, -6.5, e), 0, lerp(7.5, 9.0, e)), (2.6, 0, 0), 30, 8)
    elif n == 4: # the meter
        x = -30 + 4 * v; drive(x, 1.5); AUTO.location.z *= .10; AUTO.rotation_euler = [q * .10 for q in AUTO.rotation_euler];   # so close, full vibration would shake the picture
        FILL.hide_render = False; FILL.location = (x + .0, 1.5 + .1, 1.38); FILL.data.energy = 5; FILL.data.size = .4; FILL.rotation_euler = (Vector((.55, .3, 1.17)) - Vector((0, .1, 1.38))).to_track_quat('-Z', 'Y').to_euler(); look((x + lerp(.10, .16, e), 1.5 + lerp(.13, .17, e), 1.235), (x + .55, 1.5 + .29, 1.165), 38, 3.5, (x + .5, 1.8, 1.172))
    elif n == 5: # over the driver's shoulder, his road ahead
        x = -20 + 4.2 * v; drive(x, 1.5); FILL.hide_render = False; FILL.location = (x - .5, 1.5 - .1, 1.5); FILL.data.energy = 9; FILL.data.size = .5; FILL.rotation_euler = Vector((1, .1, -.5)).to_track_quat('-Z', 'Y').to_euler(); look((x - lerp(.78, .62, e), 1.5 - .20, 1.44), (x + 1.2, 1.5 + .12, 1.08), 24, 3.2, (x + .05, 1.5, 1.2))
    elif n == 6: # paid way out
        x = lerp(-10, 6, u); drive(x, 1.5); strip(LIME, -12, x); look((x + lerp(3.6, 2.6, u), -4.4, lerp(2.0, 2.5, u)), (x - .05, 1.45, .72), 38, 4); info['km'] = 1.5 * min(1, u * 1.08)
    elif n == 7: # empty way back
        x = lerp(6, -10, u); drive(x, -1.5, True); strip(LIME, -40, 8); strip(REDL, x, 8); look((x + lerp(-2.9, -1.2, e), -5.9 + .5 * u, lerp(1.75, 1.45, u)), (x + lerp(-.12, .3, e), -1.5, .84), lerp(34, 44, e), 3, (x + .6, -1.8, .9)); info['km'] = 1.5 + 1.5 * min(1, u * 1.02)
    elif n == 8: # three ten-rupee coins: one is diesel
        drive(0, 1.5); g = lerp(-1, 1, u); td = v - (S_DIESEL - a)
        for k in range(3):
            show(COINS[k], True); drop = ramp(t, a + .1 + .14 * k, .4); x0 = -.95 + .95 * k; roll = 0
            if k == 2 and td > 0: roll = 4.6 * min(1.6, td / 1.5) ** 2 / (1 if td < 1.5 else 1)
            COINS[k].location = (x0 + roll, -.55, .40 + (1 - drop) * 2.2); COINS[k].rotation_euler = (0, roll / .40, 0) if roll else (0, 0, (1 - drop) * 3 + .10 * math.sin(v * 1.1 + k))
        look((lerp(-1.7, 1.0, e), lerp(-5.6, -4.9, e), lerp(1.05, 1.35, e)), (lerp(.05, -.3, ramp(t, S_DIESEL + 1.5, 1.6)), .3, lerp(.86, .9, e)), 40, 3.5, (0, -.55, .5))
    elif lot:
        for i, (gx, gy) in enumerate(GR):
            o = AUTO if i == 0 else INST[i - 1]
            if n == 9: k = ramp(t, a + .15 + (49 - i) * .052, .28); o_z = (1 - k) * .0; sc_ = max(.001, k); dx = 0
            else: j = i - 34; k = 1; sc_ = 1; dx = 0 if j < 0 else 11 * max(0, t - (S_34 + .05 * (15 - j) * .8)) ** 1.7
            if i == 0: AUTO.location = (0, 0, 0); AUTO.rotation_euler = (0, 0, 0); [setattr(q, 'rotation_euler', (0, 0, 0)) for q in WHEELS]
            else: o.location = (LOT + gx + dx, gy, 0); o.scale = (sc_,) * 3; o.hide_render = sc_ < .02 or dx > 40
        # number 0 stands in the lot as an instance too: the source stays out of view at the origin
        k0 = ramp(t, a + .15 + 49 * .052, .28) if n == 9 else 1; INST0.scale = (max(.001, k0),) * 3; INST0.instance_type = 'COLLECTION'; INST0.location = (LOT + GR[0][0], GR[0][1], 0)
        if n == 9: look((LOT + lerp(24, 31, e), lerp(-7, -4.5, e), lerp(6, 17.5, e)), (LOT + lerp(9, .6, e), 1.0, 0), 31, 11)
        else: look((LOT + lerp(31, 26, e), lerp(-4.5, 4.5, e), lerp(17.5, 15.5, e)), (LOT + lerp(.6, -1.4, e), lerp(1.0, -.6, e), 0), 31, 11)
        info['count'] = min(50, sum(1 for i in range(50) if t > a + .15 + i * .052 + .1)) if n == 9 else round(50 - 16 * ramp(t, S_34, 1.3))
    elif n == 10: # the recommendation: calm hero at the stand
        drive(-24, 1.5); look((-24 + lerp(4.6, 4.2, e), lerp(-1.9, -.5, e), lerp(.95, 1.15, e)), (-24 + .1, 1.4, 1.02), 35, 3.2, (-22.9, 1.4, .85))
    elif n == 11: # one more coin joins
        drive(0, 1.5)
        for k in range(3): show(COINS[k], True); dr = 1 if k < 2 else ramp(t, S_PLUS - .25, .35); COINS[k].location = (-.95 + .95 * k, -.55, .40 + (1 - dr) * 2.6); COINS[k].rotation_euler = (0, 0, .08 * math.sin(v * 1.3 + k)); (k == 2 and dr < .01) and show(COINS[k], False)
        look((lerp(1.3, .2, e), -5.6, 1.25), (0, .3, .9), 39, 3.5, (0, -.55, .5))
    elif n == 13: # callback: empty, driving back alone
        x = -6 - 4.0 * v; drive(x, -1.5, True); strip(REDL, x, 60); look((x + 4.0 + .6 * v, -1.0 + .15 * v, 1.0 + .22 * v), (x - .2, -1.5, .95), 34, 3.5, (x + 1.2, -1.5, .9))
    INST0.hide_render = not lot
    if not lot: INST0.instance_type = 'NONE'
    return info
INST0 = bpy.data.objects.new('i0', None); sc.collection.objects.link(INST0); INST0.instance_collection = ACOL
S_DIESEL, S_34, S_PLUS = 23.75, 46.75, 43.15
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = {'c%d' % k: COINS[k].matrix_world.translation + Vector((0, 0, .45)) for k in range(3)}; P['driver'] = AUTO.matrix_world @ Vector((.05, 0, 1.36)); P['seat'] = AUTO.matrix_world @ Vector((-.8, 0, .7)); P['limeP'] = Vector((-2, 1.5, 0)); P['redP'] = Vector((4, -1.5, 0))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
L_ = [int(x) for x in os.environ['LIST'].split(',')] if os.environ.get('LIST') else range(F0, F1 + 1, ST)
import time
for f in L_:
    j = os.path.join(OUT, 'a%05d.json' % f)
    if os.path.exists(j) and not os.environ.get('FORCE'): continue
    t0 = time.time(); inf = state(f / FPS); sc.render.filepath = os.path.join(OUT, 'f%05d.jpg' % f); bpy.ops.render.render(write_still=True); json.dump(anchors(inf), open(j, 'w')); print('frame', f, round(time.time() - t0, 1), flush=True)
