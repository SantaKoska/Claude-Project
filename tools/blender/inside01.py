# അകത്ത് (Inside) EP1: the pressure cooker. Path-traced (Cycles) film, rendered frame by frame from a time-based state.
# python3 tools/blender/inside01.py <out_dir> <first_frame> <last_frame> [stride] [W H SPP]
# Writes JPEG frames f%05d.jpg and anchors a%05d.json (screen positions of labelled parts, for the post overlay).
import bpy, bmesh, math, sys, os, json, random
from mathutils import Vector
OUT = sys.argv[1]; F0 = int(sys.argv[2]); F1 = int(sys.argv[3]); ST = int(sys.argv[4]) if len(sys.argv) > 4 else 1
W = int(sys.argv[5]) if len(sys.argv) > 5 else 576; H = int(sys.argv[6]) if len(sys.argv) > 6 else 1024; SPP = int(sys.argv[7]) if len(sys.argv) > 7 else 16
FPS = 24; os.makedirs(OUT, exist_ok=True); random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .04
c.use_denoising = True; c.max_bounces = 6; c.glossy_bounces = 3; c.transmission_bounces = 4; c.volume_bounces = 0; c.diffuse_bounces = 2
c.volume_step_rate = 4; c.sample_clamp_indirect = 8; c.caustics_reflective = False; c.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95
sc.render.use_motion_blur = False; sc.render.motion_blur_shutter = .35

# ------------------------------------------------------------------ timeline (seconds, from the joined voice)
T = dict(hook=0, b=9.0, cut=14.3, gasket=15.4, press=21.7, b120=25.0, whist=27.0, lift1=29.1, jet=30.4, fall=34.6, y1679=39.25,
         papin=43.7, bone=48.5, boom=53.0, valve=55.2, engine=99.0, back=62.1, end=71.59)
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u)))
def ramp(t, a, d=1.): return sm((t - a) / d)
def win(t, a, b, f=.4): return min(ramp(t, a, f), 1 - ramp(t, b - f, f))
lerp = lambda a, b, u: a + (b - a) * u

# ------------------------------------------------------------------ materials
def mat(name, base, metal=0., rough=.5, aniso=0., coat=0., noise=0., nscale=6., stretch=180., emit=None, trans=0., ior=1.45, alpha=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if aniso: b.inputs['Anisotropic'].default_value = aniso
    if coat: b.inputs['Coat Weight'].default_value = coat
    if trans: b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = 0.
    if noise:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, stretch)
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = nscale; n.inputs['Detail'].default_value = 12
        r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough * .6; r.inputs['To Max'].default_value = rough * 1.6
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs['Value']); nt.links.new(r.outputs['Result'], b.inputs['Roughness'])
        bm_ = nt.nodes.new('ShaderNodeBump'); bm_.inputs['Strength'].default_value = noise; nt.links.new(n.outputs['Fac'], bm_.inputs['Height']); nt.links.new(bm_.outputs['Normal'], b.inputs['Normal'])
    return m
def emis(name, col, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*col, 1); e.inputs['Strength'].default_value = strength
    nt.links.new(e.outputs[0], o.inputs[0]); return m
def steam_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); v = nt.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value = (.95, .96, 1, 1); v.inputs['Anisotropy'].default_value = .3
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .65
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .45; cr.color_ramp.elements[1].position = .75
    gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul2 = nt.nodes.new('ShaderNodeMath'); mul2.operation = 'MULTIPLY'; mul2.inputs[1].default_value = 0.
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], cr.inputs['Fac'])
    nt.links.new(tc.outputs['Object'], gr.inputs['Vector']); nt.links.new(cr.outputs['Color'], mul.inputs[0]); nt.links.new(gr.outputs['Fac'], mul.inputs[1]); nt.links.new(mul.outputs[0], mul2.inputs[0])
    nt.links.new(mul2.outputs[0], v.inputs['Density']); nt.links.new(v.outputs[0], o.inputs['Volume'])
    m['dens'] = mul2.name; m['map'] = mp.name; return m

alu = mat('alu', (.86, .87, .89), 1, .2, aniso=.6, noise=.04)
alu_in = mat('alu_in', (.45, .46, .48), 1, .45, noise=.06)
blk = mat('bakelite', (.012, .011, .01), 0, .3, coat=.7, noise=.02, stretch=1)
gask = mat('gasket', (.05, .05, .055), 0, .65, emit=(1., .45, .1))
steel = mat('steel', (.8, .8, .82), 1, .28, noise=.05)
brass = mat('brass', (.95, .72, .38), 1, .25, noise=.04)
slate = mat('slate', (.018, .02, .024), 0, .3, noise=.12, nscale=3, stretch=1)
water = mat('water', (.3, .58, .95), 0, .04, trans=.85, ior=1.06)
rice = mat('rice', (.93, .92, .86), 0, .45)
iron = mat('iron', (.09, .075, .065), 1., .42, noise=.3, nscale=14, stretch=1)
wood = mat('wood', (.06, .032, .016), 0, .62, coat=.0, noise=.25, nscale=3, stretch=14)
glass = mat('glass', (.95, .97, 1.), 0, .03, trans=1., ior=1.5)
flame = emis('flame', (.25, .45, 1.), 0.); bok = emis('bokeh', (1., .62, .3), 6.); candle = emis('candle', (1., .55, .2), 40.)
STEAM = steam_mat('steam'); STEAM2 = steam_mat('steam2')
if os.environ.get('WISPY'):
    _cr = [n for n in STEAM2.node_tree.nodes if n.type == 'VALTORGB'][0]; _cr.color_ramp.elements[0].position = .55; _cr.color_ramp.elements[1].position = .95

coll = {k: bpy.data.collections.new(k) for k in ('modern', 'papin')}
for cl in coll.values(): sc.collection.children.link(cl)
def link(o, k):
    for cl in o.users_collection: cl.objects.unlink(o)
    coll[k].objects.link(o); return o

def build_lathe(me, pts, seg=128, a1=2 * math.pi, cap=False):
    bm = bmesh.new(); full = a1 >= 2 * math.pi - 1e-6; n = seg if full else max(8, int(seg * a1 / (2 * math.pi)))
    cols = n if full else n + 1; rings = []
    for (r, y) in pts: rings.append([bm.verts.new((r * math.cos(a1 * j / n), r * math.sin(a1 * j / n), y)) for j in range(cols)])
    for a, b in zip(rings, rings[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j + 1) % cols], b[(j + 1) % cols], b[j]))
    if cap and not full:
        for j in (0, n):
            vs = [rg[j] for rg in rings]; uniq = []
            for v in vs:
                if all((v.co - u.co).length > 1e-5 for u in uniq): uniq.append(v)
            if len(uniq) >= 3:
                try: bm.faces.new(uniq if j == n else uniq[::-1])
                except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(me); bm.free()
    for p_ in me.polygons: p_.use_smooth = True
def lathe(name, pts, m, seg=128, z=0., k='modern', solid=0., subs=1, cap=False):
    me = bpy.data.meshes.new(name); build_lathe(me, pts, seg, cap=cap); o = bpy.data.objects.new(name, me); coll[k].objects.link(o); o.data.materials.append(m)
    o['pts'] = [list(p) for p in pts]; o['seg'] = seg; o['cap'] = cap; o['a1'] = 2 * math.pi
    o.location.z = z
    if subs: s_ = o.modifiers.new('s', 'SUBSURF'); s_.levels = s_.render_levels = subs
    if solid: so = o.modifiers.new('so', 'SOLIDIFY'); so.thickness = solid
    return o
def resweep(o, a1):
    if abs(o['a1'] - a1) < 1e-4: return
    o['a1'] = a1; me = o.data; mats = list(me.materials); build_lathe(me, [tuple(p) for p in o['pts']], o['seg'], a1, o['cap'])

def box(name, size, loc, m, k='modern', bev=.25):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = size; o.data.materials.append(m)
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 5
    bpy.ops.object.shade_smooth(); return link(o, k)
def cyl(name, r, h, loc, m, k='modern', v=48, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=v, rotation=rot); o = bpy.context.object; o.data.materials.append(m)
    b = o.modifiers.new('b', 'BEVEL'); b.width = min(.08, r * .3); b.segments = 3; bpy.ops.object.shade_smooth(); return link(o, k)

# ------------------------------------------------------------------ the modern cooker on a gas burner (cooker base at z = 2.2 on the burner grid)
Z0 = 2.2
body = lathe('body', [(0, 0), (5.6, 0), (6.0, .3), (6.05, 1), (6.05, 7.2), (6.3, 7.4), (6.3, 7.65), (5.9, 7.7), (5.75, 7.6), (5.75, .5), (0, .5)], alu, z=Z0, solid=.12)
inner = lathe('inner', [(0, .55), (5.7, .55), (5.7, 7.5)], alu_in, z=Z0, subs=0)
lid = lathe('lid', [(0, 8.4), (2.2, 8.35), (4.8, 8.0), (5.8, 7.75), (5.85, 7.55), (5.6, 7.5), (4.7, 7.8), (2.1, 8.15), (0, 8.2)], alu, z=Z0, solid=.1)
gasket = lathe('gasket', [(5.66 + .13 * math.cos(2 * math.pi * i / 16), .13 * math.sin(2 * math.pi * i / 16)) for i in range(17)], gask, z=Z0 + 7.56, cap=True)
vent = lathe('vent', [(0, 0), (.4, 0), (.4, .95), (.28, 1.05), (0, 1.05)], steel, z=Z0 + 8.3)
whistle = lathe('whistle', [(0, 0), (.72, 0), (.82, .3), (.78, 1.1), (.52, 1.5), (.62, 1.66), (.62, 1.92), (0, 2.02)], blk, z=Z0 + 9.2)
sv = cyl('safety_valve', .38, .55, (-2.6, 1.4, Z0 + 8.35), blk); svm = cyl('sv_metal', .22, .25, (-2.6, 1.4, Z0 + 8.72), steel)
h1 = box('handle', (7.5, 1.2, 1.1), (9.6, 0, Z0 + 6.6), blk); h2 = box('lidhandle', (6.8, 1.0, .8), (9.4, 0, Z0 + 8.4), blk)
br = box('bracket', (1.6, 1.4, .5), (6.6, 0, Z0 + 6.8), brass, bev=.15)
water_o = lathe('water', [(0, .6), (5.65, .6), (5.65, 3.4), (0, 3.4)], water, z=Z0, subs=0, cap=True)
pan = lathe('rice_pan', [(0, 0), (3.6, 0), (3.7, .2), (3.7, 3.0), (3.55, 3.05), (3.55, .25), (0, .25)], steel, z=Z0 + 2.2, solid=.08)
# rice: a solid half bed with a lumpy top (inside the back half of the pan)
rice_o = lathe('rice', [(0, .25), (3.5, .25), (3.5, 2.0), (2.5, 2.3), (1.2, 2.45), (0, 2.5)], rice, seg=96, z=Z0 + 2.2, subs=1, cap=True)
tx = bpy.data.textures.new('ricebump', 'VORONOI'); tx.noise_scale = .12
dp = rice_o.modifiers.new('d', 'DISPLACE'); dp.texture = tx; dp.strength = .08; dp.mid_level = .5
rs = rice_o.modifiers.new('s2', 'SUBSURF'); rs.levels = rs.render_levels = 2
rice_o.modifiers.move(rice_o.modifiers.find('s2'), 0)
# bubbles
bubbles = []
for i in range(60):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.08 + random.random() * .12, segments=12, ring_count=8, location=(0, 0, 0)); b = link(bpy.context.object, 'modern'); b.data.materials.append(glass)
    b['a'] = random.random() * 6.283; b['r'] = 3.9 + random.random() * 1.6; b['ph'] = random.random(); b['sp'] = .6 + random.random() * .8; bubbles.append(b)
CUT = (body, inner, lid, gasket, water_o, pan, rice_o)
# burner: steel cap, grid, ring of blue flame tongues
cyl('burner', 2.2, .8, (0, 0, .4), iron); cyl('burner_cap', 1.6, .3, (0, 0, .95), iron)
for k in range(4):
    a = k * math.pi / 2; box(f'grid{k}', (6.5, .35, .35), (math.cos(a) * 4.6, math.sin(a) * 4.6, 2.0), iron, bev=.08).rotation_euler.z = a
flames = []
for k in range(40):
    a = k * 2 * math.pi / 40; bpy.ops.mesh.primitive_cone_add(radius1=.12, radius2=.02, depth=.55, location=(math.cos(a) * 1.7, math.sin(a) * 1.7, 1.35)); f = link(bpy.context.object, 'modern'); f.data.materials.append(flame); flames.append(f)
counter = box('counter', (90, 60, 2), (0, 10, -1), slate, bev=0)
for i in range(10):   # warm out-of-focus kitchen lights far behind -> bokeh
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.25 + random.random() * .25, location=(-40 + random.random() * 80, 60 + random.random() * 30, 6 + random.random() * 28)); s_ = link(bpy.context.object, 'modern'); s_.data.materials.append(bok)
steam = []
for i, mm in enumerate((STEAM, STEAM2)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0, 0)); s_ = link(bpy.context.object, 'modern'); s_.data.materials.append(mm); steam.append(s_)

# ------------------------------------------------------------------ 1679: Papin's steam digester on a wooden table, candle light (placed far away at x = 200)
PX = 200.
link_k = 'papin'
cyl('table', 30, 1.5, (PX, 0, -.75), wood, k='papin', v=64)
dig = lathe('digester', [(0, 0), (5.0, 0), (5.3, .4), (5.3, 9.0), (5.9, 9.2), (5.9, 9.9), (0, 9.9)], iron, z=0, k='papin', subs=1); dig.location.x = PX
dlid = lathe('dig_lid', [(0, 0), (6.0, 0), (6.0, .8), (2.5, 1.2), (0, 1.25)], iron, z=9.9, k='papin'); dlid.location.x = PX
post1 = box('yoke_l', (.8, .8, 14), (PX - 6.8, 0, 7), iron, k='papin', bev=.1); post2 = box('yoke_r', (.8, .8, 14), (PX + 6.8, 0, 7), iron, k='papin', bev=.1)
yoke = box('yoke', (14.4, 1.0, 1.0), (PX, 0, 14.2), iron, k='papin', bev=.12); screw = cyl('screw', .35, 3.4, (PX, 0, 12.4), brass, k='papin')
valve_post = cyl('valve_post', .3, 2.2, (PX + 3.2, 0, 11.6), brass, k='papin')
lever = box('lever', (9.0, .35, .35), (PX + 7.4, 0, 12.6), iron, k='papin', bev=.08); lw = cyl('lever_weight', 1.0, 1.6, (PX + 11.3, 0, 11.6), iron, k='papin')
for i in range(8):
    a = i * math.pi / 4; cyl(f'bolt{i}', .3, .6, (PX + math.cos(a) * 5.55, math.sin(a) * 5.55, 10.2), brass, k='papin', v=6)
# piston idea: a glass cylinder with a brass piston that rises (the steam engine)
pcyl = lathe('p_cyl', [(2.0, 0), (2.0, 12), (1.85, 12), (1.85, .2)], glass, z=0, k='papin', subs=0); pcyl.location.x = PX - 13
piston = cyl('piston', 1.82, .9, (PX - 13, 0, 1.5), brass, k='papin'); prod = cyl('p_rod', .25, 10, (PX - 13, 0, 6.5), steel, k='papin')
bpy.ops.mesh.primitive_uv_sphere_add(radius=.35, location=(PX - 14, -9, 7)); cnd = link(bpy.context.object, 'papin'); cnd.data.materials.append(candle)
cyl('candle_body', .45, 4.5, (PX - 14, -9, 4.5), mat('wax', (.9, .85, .7), 0, .5), k='papin')
bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(PX, 0, 0)); dsteam = link(bpy.context.object, 'papin'); dsteam.data.materials.append(STEAM2)

# ------------------------------------------------------------------ lights
def area(name, loc, size, power, col, look):
    bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.shape = 'RECTANGLE'; l.data.size, l.data.size_y = size; l.data.energy = power; l.data.color = col
    l.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return l
L = dict(key=area('key', (-14, -16, 26), (14, 10), 9000, (1, .95, .88), (0, 0, 7)), rimL=area('rimL', (-16, 14, 12), (2, 18), 6500, (.75, .85, 1), (0, 0, 7)),
         rimR=area('rimR', (17, 12, 13), (2, 18), 6500, (1, .8, .6), (0, 0, 7)), top=area('top', (0, 0, 36), (30, 30), 1400, (1, 1, 1), (0, 0, 0)),
         flame=area('flame_bounce', (0, 0, 1.2), (3, 3), 0, (.3, .5, 1), (0, 0, 10)),
         pkey=area('p_key', (PX - 14, -9, 9), (1, 1), 3500, (1, .6, .3), (PX, 0, 8)), prim=area('p_rim', (PX + 18, 14, 16), (2, 14), 5500, (1, .7, .4), (PX, 0, 8)), prim2=area('p_rim2', (PX - 26, 10, 12), (2, 12), 11000, (.8, .85, 1), (PX - 13, 0, 6)),
         pfill=area('p_fill', (PX + 10, -30, 20), (20, 20), 900, (.6, .7, 1), (PX, 0, 6)), pflash=area('p_flash', (PX, -6, 14), (6, 6), 0, (1, .8, .5), (PX, 0, 10)))
[setattr(L[k], 'visible_glossy', False) for k in ('pfill', 'pflash')]
w = sc.world = bpy.data.worlds.new('w'); w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs['Strength'].default_value = .22
gr = w.node_tree.nodes.new('ShaderNodeTexGradient'); cr = w.node_tree.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (.004, .005, .008, 1); cr.color_ramp.elements[1].color = (.32, .36, .45, 1)
tc = w.node_tree.nodes.new('ShaderNodeTexCoord'); mp = w.node_tree.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, -math.pi / 2, 0)
for a, b in ((tc.outputs['Generated'], mp.inputs['Vector']), (mp.outputs['Vector'], gr.inputs['Vector']), (gr.outputs['Fac'], cr.inputs['Fac']), (cr.outputs['Color'], bg.inputs['Color'])): w.node_tree.links.new(a, b)

bpy.ops.object.camera_add(location=(0, -40, 10)); cam = bpy.context.object; sc.camera = cam; cam.data.dof.use_dof = True; cam.data.sensor_width = 36

def look(pos, tgt, lens, f=2.8):
    cam.location = Vector(pos); cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
    cam.data.dof.focus_distance = (Vector(tgt) - Vector(pos)).length; cam.data.dof.aperture_fstop = f
def orbit(tgt, dist, az, el, lens, f=2.8):
    a, e = math.radians(az), math.radians(el); tgt = Vector(tgt)
    look(tgt + Vector((dist * math.cos(e) * math.sin(a), -dist * math.cos(e) * math.cos(a), dist * math.sin(e))), tgt, lens, f)
def blend_cam(t, a, b, d, ca, cb):   # cross from camera state ca to cb over [a, a+d]
    u = ramp(t, a, d); P = [lerp(x, y, u) for x, y in zip(ca, cb)]; orbit(P[0:3], P[3], P[4], P[5], P[6], P[7])

WT = Vector((0, 0, Z0 + 10.2))   # whistle point
def camera(t):
    if t < T['b']:          # hook: macro of the whistle, slow push-in, steam wisps
        u = t / T['b']; orbit((0, 0, Z0 + 9.9), lerp(17, 12, sm(u)), lerp(-28, -12, u), lerp(14, 9, u), 85, 2.0)
    elif t < T['cut']:      # pull back: whole cooker on the burner, slow orbit
        u = (t - T['b']) / (T['cut'] - T['b']); blend_cam(t, T['b'] - .01, T['b'], 1.4, (0, 0, Z0 + 9.9, 12, -12, 9, 85, 2.0), (1.5, 0, Z0 + 5, 46, -24 + 10 * u, 12, 50, 4.0)) if t < T['b'] + 1.4 else orbit((1.5, 0, Z0 + 5), 46, -24 + 10 * u, 12, 50, 4.0)
    elif t < T['whist']:    # cutaway: rise to a 3/4 view looking into the section
        u = (t - T['cut']) / (T['whist'] - T['cut']); orbit((0, 0, Z0 + 4.5), lerp(46, 38, sm(u)), lerp(-14, 8, u), lerp(12, 26, sm(min(1, u * 1.6))), 50, 5.6)
    elif t < T['y1679']:    # whistle close-up, side view
        u = (t - T['whist']) / (T['y1679'] - T['whist']); orbit((0, 0, Z0 + 10.6), lerp(20, 16, sm(u)), lerp(-30, -18, u), lerp(6, 10, u), 85, 2.4)
    elif t < T['back']:     # 1679
        u = (t - T['y1679']) / (T['back'] - T['y1679'])
        if t < T['engine']: orbit((PX + 3.5, 0, 8.0), lerp(60, 54, sm(u * 1.3)), lerp(-35, 5, u), lerp(14, 18, u), 50, 4.0)
        else: blend_cam(t, T['engine'], T['engine'], 1.6, (PX + 3.5, 0, 8.0, 54, -35 + 40 * ((T['engine'] - T['y1679']) / (T['back'] - T['y1679'])), 17, 50, 4.0), (PX - 4, 0, 7.5, 64, -8 + 6 * u, 13, 50, 5.6))
    else:                   # back to the kitchen: hero orbit, the whistle sings
        u = (t - T['back']) / (T['end'] - T['back']); orbit((1, 0, Z0 + 6), lerp(44, 40, sm(u)), lerp(-40, -8, u), lerp(10, 14, u), 55, 3.2)

def set_steam(o, m, pos, sx, sy, sz, dens, t, rise):
    o.location = Vector(pos) + Vector((0, 0, sz)); o.scale = (sx, sy, sz); nt = m.node_tree
    nt.nodes[m['dens']].inputs[1].default_value = dens; nt.nodes[m['map']].inputs['Location'].default_value = (0, 0, -t * rise); o.hide_render = dens <= .001

def state(t):
    modern = not (T['y1679'] <= t < T['back'])
    for o in coll['modern'].objects: o.hide_render = not modern
    for o in coll['papin'].objects: o.hide_render = modern
    for k in ('key', 'rimL', 'rimR', 'top', 'flame'): L[k].hide_render = not modern
    for k in ('pkey', 'prim', 'prim2', 'pfill', 'pflash'): L[k].hide_render = modern
    bg.inputs['Strength'].default_value = .22 if modern else .05
    # cutaway
    cu = ramp(t, T['cut'], 1.1) * (1 - ramp(t, T['whist'] - .6, .6)); [resweep(o, 2 * math.pi - math.pi * round(cu, 3)) for o in CUT]
    inside = cu > .01
    for o in (water_o, pan, rice_o): o.hide_render = o.hide_render or not inside
    # flame: always lit; stronger while "however much fire you add"
    fl = .6 + 1.4 * win(t, 12.4, T['cut'] + .6, .5); flicker = 1 + .12 * math.sin(t * 31) + .08 * math.sin(t * 57)
    flame.node_tree.nodes['Emission'].inputs['Strength'].default_value = 7 * fl * flicker; L['flame'].data.energy = 220 * fl * flicker
    for i, f in enumerate(flames): f.scale = (1, 1, (.8 + .5 * fl) * (1 + .15 * math.sin(t * 23 + i * 1.7)))
    # gasket glows while it is named
    gask.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6 * win(t, T['gasket'], 19.8, .4)
    # bubbles: few at 100 degrees, a rolling boil once the pressure climbs
    boil = .25 + .75 * ramp(t, T['press'], 2)
    for i, b in enumerate(bubbles):
        f = (t * b['sp'] * .5 + b['ph']) % 1; on = inside and (i / len(bubbles)) < boil
        b.hide_render = not on or not modern; a = b['a'] + t * .2; b.location = (b['r'] * math.cos(a) * .98, abs(b['r'] * math.sin(a)) + .3, Z0 + .8 + f * 2.5)
    # whistle lift: two lifts in the close-up, one in the hook (tiny), more in the final shot
    hold = win(t, T['lift1'], T['fall'], .3); rattle = .06 * math.sin(t * 47) * win(t, T['jet'], T['fall'], .2)
    lift = .5 * hold + rattle * hold + .45 * win(t, 64.0, 65.6, .25) + .4 * win(t, 68.4, 70.6, .25)
    whistle.location.z = Z0 + 9.2 + lift
    jet = max(win(t, T['jet'], T['fall'] + .2, .25), win(t, 64.1, 65.6, .2), .85 * win(t, 68.5, 70.6, .2))
    wisp = .25 * (t < T['b']) + .15 * (t >= T['back'])
    set_steam(steam[0], STEAM, (0, 0, Z0 + 10.3 + lift), .9 + 1.8 * jet, .9 + 1.8 * jet, 1.2 + 4.5 * jet, 6 * jet + 1.2 * wisp, t, 1.8 + 3 * jet)
    set_steam(steam[1], STEAM2, (.6, .3, Z0 + 12 + lift), 2.5 + 2 * jet, 2.5 + 2 * jet, 3 + 4 * jet, 1.8 * jet + .6 * wisp, t, 1.2)
    # 1679: the early digester bursts (lid jumps, flash, steam), then the lever valve lifts and vents
    boom = win(t, T['boom'], T['boom'] + .7, .12); dlid.location.z = 9.9 + 1.6 * boom; dlid.rotation_euler = (.25 * boom, .1 * boom, 0)
    L['pflash'].data.energy = 30000 * win(t, T['boom'], T['boom'] + .5, .06)
    vl = win(t, T['valve'] + .8, 61.9, .4); lever.rotation_euler.y = -.08 * vl; lw.location.z = 11.6 + .9 * vl
    dst = max(1.6 * boom, .9 * vl)
    dsteam.hide_render = modern or dst < .01
    if not modern: set_steam(dsteam, STEAM2, (PX + 3.2 + 1.2 * (boom > .01), 0, 12.4), 1.2 + 2.2 * boom, 1.2 + 2.2 * boom, 2.5 + 5 * dst, 2.6 * dst, t, 3.0)
    # piston rises: the steam-engine idea
    pu = ramp(t, 59.5, 2.4); piston.location.z = 1.5 + 8.5 * pu; prod.location.z = 6.5 + 8.5 * pu
    for o in (pcyl, piston, prod): o.hide_render = modern or t < T['engine'] - .2
    L['pkey'].data.energy = 3500 * (1 + .06 * math.sin(t * 9) + .04 * math.sin(t * 23))
    camera(t)

def anchors():
    from bpy_extras.object_utils import world_to_camera_view
    pts = dict(whistle=(0, 0, whistle.location.z + 1.0), gasket=(5.0, -.2, Z0 + 7.56), water=(-2.5, -.5, Z0 + 2.0), lid=(0, 0, Z0 + 8.4), flame=(1.7, -1, 1.5),
               valve=(PX + 7.4, 0, 12.8), digester=(PX, 0, 6), piston=(PX - 13, 0, piston.location.z), safety=(-2.6, 1.4, Z0 + 8.8))
    out = {}
    for k, p in pts.items():
        v = world_to_camera_view(sc, cam, Vector(p)); out[k] = [round(v.x, 4), round(1 - v.y, 4), round(v.z, 2)]
    return out

for f in range(F0, F1 + 1, ST):
    if os.path.exists(os.path.join(OUT, 'a%05d.json' % f)): continue
    t = f / FPS; state(t); sc.frame_set(f) if False else None
    sc.render.filepath = os.path.join(OUT, 'f%05d.jpg' % f); bpy.ops.render.render(write_still=True)
    json.dump(anchors(), open(os.path.join(OUT, 'a%05d.json' % f), 'w')); print('frame', f, flush=True)
