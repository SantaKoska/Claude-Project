# Look test for the new "അകത്ത്" (Inside) series: a path-traced pressure cooker in a dark studio, then exploded into parts.
# python3 tools/blender/cooker_look.py <out_dir> [explode 0..1] [w h samples]
import bpy, math, sys, os
from mathutils import Vector
out = sys.argv[1]; ex = float(sys.argv[2]) if len(sys.argv) > 2 else 0; W = int(sys.argv[3]) if len(sys.argv) > 3 else 540; H = int(sys.argv[4]) if len(sys.argv) > 4 else 960; SPP = int(sys.argv[5]) if len(sys.argv) > 5 else 64
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = SPP; c.use_denoising = True; c.max_bounces = 6; c.glossy_bounces = 4
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.render.image_settings.file_format = 'PNG'

def mat(name, base, metal=0., rough=.5, aniso=0., coat=0., noise=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if aniso: b.inputs['Anisotropic'].default_value = aniso
    if coat: b.inputs['Coat Weight'].default_value = coat
    if noise:  # micro texture: brushed / scratched roughness variation
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 180)
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 6; n.inputs['Detail'].default_value = 12
        r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough * .6; r.inputs['To Max'].default_value = rough * 1.5
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], n.inputs['Vector']); nt.links.new(n.outputs['Fac'], r.inputs['Value']); nt.links.new(r.outputs['Result'], b.inputs['Roughness'])
        bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = noise; nt.links.new(n.outputs['Fac'], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    return m

def lathe(name, pts, m, seg=128, z=0):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rings = []
    for (r, y) in pts:
        ring = [bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), y)) for k in range(seg)]; rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for k in range(seg): bm.faces.new((a[k], a[(k + 1) % seg], b[(k + 1) % seg], b[k]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    o.location.z = z; sm = o.modifiers.new('s', 'SUBSURF'); sm.levels = sm.render_levels = 1; return o

alu = mat('alu', (.86, .87, .89), 1, .22, aniso=.6, noise=.05)
alu2 = mat('alu2', (.8, .81, .83), 1, .3, noise=.08)
blk = mat('bakelite', (.015, .013, .012), 0, .35, coat=.6, noise=.02)
rub = mat('gasket', (.05, .05, .055), 0, .7)
brass = mat('brass', (.95, .72, .38), 1, .25, noise=.05)
floor = mat('slate', (.02, .022, .025), 0, .32, noise=.15)

e = lambda k: ex * k
body = lathe('body', [(0, 0), (5.6, 0), (6.0, .3), (6.05, 1), (6.05, 7.2), (6.3, 7.4), (6.3, 7.65), (5.9, 7.7), (5.75, 7.6), (5.75, .5), (0, .5)], alu)
lid = lathe('lid', [(0, 8.4), (2.2, 8.35), (4.8, 8.0), (5.8, 7.75), (5.85, 7.55), (5.6, 7.5), (4.7, 7.8), (2.1, 8.15), (0, 8.2)], alu2, z=e(6))
gasket = bpy.data.objects.new('gasket', bpy.data.meshes.new('g')); bpy.ops.mesh.primitive_torus_add(major_radius=5.65, minor_radius=.12, location=(0, 0, 7.55 + e(3.2))); g = bpy.context.object; g.data.materials.append(rub)
for p in g.data.polygons: p.use_smooth = True
vent = lathe('vent', [(0, 0), (.42, 0), (.42, .9), (.3, 1.0), (0, 1.0)], alu2, z=8.3 + e(8.5))
whistle = lathe('whistle', [(0, 0), (.7, 0), (.8, .3), (.75, 1.1), (.5, 1.5), (.6, 1.65), (.6, 1.9), (0, 2.0)], blk, z=9.1 + e(11.5))
def box(name, size, loc, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size; o.data.materials.append(m)
    bv = o.modifiers.new('b', 'BEVEL'); bv.width = .25; bv.segments = 5; bpy.ops.object.shade_smooth(); return o
h1 = box('handle', (7.5, 1.2, 1.1), (9.6 + e(3), 0, 6.6), blk)
h2 = box('lidhandle', (6.8, 1.0, .8), (9.4 + e(3), 0, 8.3 + e(6)), blk)
br = box('bracket', (1.6, 1.4, .5), (6.6 + e(1.5), 0, 6.8), brass)
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, 0)); f = bpy.context.object; f.data.materials.append(floor)

# studio light: big soft key, two hard rims, warm kicker; world = dim gradient for reflections
def area(name, loc, size, power, col, look=(0, 0, 4)):
    bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.shape = 'RECTANGLE'; l.data.size, l.data.size_y = size; l.data.energy = power; l.data.color = col
    d = Vector(look) - Vector(loc); l.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); return l
area('key', (-14, -16, 22), (14, 10), 9000, (1, .96, .9))
area('rimL', (-16, 14, 9), (2, 18), 7000, (.75, .85, 1))
area('rimR', (17, 12, 10), (2, 18), 7000, (1, .8, .6))
area('top', (0, 0, 32), (30, 30), 1500, (1, 1, 1))
w = sc.world = bpy.data.worlds.new('w'); w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs['Strength'].default_value = .25
sky = w.node_tree.nodes.new('ShaderNodeTexGradient'); cr = w.node_tree.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (.005, .006, .01, 1); cr.color_ramp.elements[1].color = (.35, .4, .5, 1)
tc = w.node_tree.nodes.new('ShaderNodeTexCoord'); mp = w.node_tree.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, -math.pi / 2, 0)
w.node_tree.links.new(tc.outputs['Generated'], mp.inputs['Vector']); w.node_tree.links.new(mp.outputs['Vector'], sky.inputs['Vector']); w.node_tree.links.new(sky.outputs['Fac'], cr.inputs['Fac']); w.node_tree.links.new(cr.outputs['Color'], bg.inputs['Color'])

bpy.ops.object.camera_add(location=(16, -50, 19 + ex * 8)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 58
tgt = Vector((3.2, 0, 5.8 + ex * 5.5)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (tgt - cam.location).length; cam.data.dof.aperture_fstop = 2.8
sc.render.filepath = os.path.join(out, f'cooker_{ex:.1f}.png'); bpy.ops.render.render(write_still=True); print('wrote', sc.render.filepath)
