# Look test for "The Boy With No Shadow": python3 tools/blender/shadow_look.py <hero|dragon|eyes|wick> <out.png>   (env RW RH SPP)
import sys, os, math, time; sys.path.insert(0, os.path.dirname(__file__)); import bpy
from shadowkit import *
shot, out = sys.argv[1], os.path.abspath(sys.argv[2]); t0 = time.time()
sc = new_scene(24); film(sc, int(os.environ.get('RW', 540)), int(os.environ.get('RH', 960)), int(os.environ.get('SPP', 24))); sc.render.image_settings.file_format = 'PNG'
sc.cycles.max_bounces = 4; sc.view_settings.look = 'None'; sc.view_settings.view_transform = 'Khronos PBR Neutral'
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 24; cam.data.clip_end = 900
def sunl(e, col, el, az, ang=2.): o = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sc.collection.objects.link(o); o.data.energy = e; o.data.color = hexrgb(col); o.data.angle = math.radians(ang); o.rotation_euler = Euler((math.pi / 2 - math.radians(el), 0, math.radians(az))); return o
def area(loc, tgt, e, col, size): o = bpy.data.objects.new('area', bpy.data.lights.new('area', 'AREA')); sc.collection.objects.link(o); o.data.energy = e; o.data.color = hexrgb(col); o.data.size = size; o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
HERO = dict(name='milo', scale=2, coat='#ffc21f', coat_rough=.5, weave=90, weave_k=.12, trim='#1f7f8c', inner='#f4ead6', pants='#3b4a6b', shoes='#b5432e', hair2=('#8d93a8', '#f6f8ff'), hair_kind='messy', eye='#f08a12', brow='#8f94aa', jacket='rain', mood='calm', seed=3, per=60)
DAX = dict(name='dax', scale=2.08, coat='#3a2a6e', trim='#15101f', inner='#e9e2f4', pants='#1d1830', shoes='#15121c', hair2=('#120d1c', '#3a2c58'), streak=('#6a2cff', '#c58bff'), hair_kind='flame', eye='#9a4dff', brow='#1a1226', skin='#f3cdb0', jacket='uniform', mood='cocky', freckles=False, gloves='#14101e', seed=6, per=60)
WICK = dict(name='wick', scale=2.1, coat='#7a4a2c', trim='#2c4a4a', inner='#e8dcc0', pants='#4a4038', shoes='#2c211c', hair2=('#8a8078', '#e8e0d4'), beard2=('#a08a78', '#fff6ea'), hair_kind='old', eye='#3c8fa8', brow='#e6ded2', skin='#d79c74', jacket='keeper', mood='shock', freckles=False, old=True, seed=4, per=80, hrad=.0015)
ar = Arena()
if shot in ('hero', 'dragon', 'wick'):
    sky(sc, '#ffd9a0', '#7cc4f2', '#1f6fd0', '#fff4e6', .85, 1.0); lanterns(40, e=3.2)
if shot == 'hero':
    sunl(2.8, '#ffd9a0', 34, 208); k = Kid(HERO); k.place(0, 0, 0, 0); k.pose('Idle_Loop', .6); k.add_rot('head', z=.05); k.face(mood='sad', look=(.0, .1)); k.adopt(); k.no_shadow()
    h = k.head_world(); area((-3.4, -5, 5.6), h, 190, '#fff3e2', 3.5); area((3.6, 2.6, 5), h, 420, '#ffc46a', 1.6); cam_at(cam, h + Vector((.4, -4.9, -.2)), h + Vector((0, 0, -.12)), 44, fstop=1.6, focus=4.15); compositor(sc, 1.2, .35)
elif shot == 'wick':
    sunl(3.2, '#ffd9a0', 24, 208); k = Kid(WICK); k.pose('Idle_Loop', .3); k.face(mood='shock', look=(0, .05), mouth='o'); k.adopt(); h = k.head_world(); area((-3, -5, 5.6), h, 190, '#fff0dc', 3); area((3, 2.4, 5), h, 380, '#ffb85a', 1.5); cam_at(cam, h + Vector((-.4, -4.4, 0)), h + Vector((0, 0, -.14)), 46, fstop=1.8, focus=4.); compositor(sc, 1.2, .35)
elif shot == 'dragon':
    sky(sc, '#ff9f8a', '#9a5ae0', '#2c1a78', '#ffc4d8', .7, .85); sunl(2.6, '#ffc9a0', 30, 35, 1.); [h.parent for h in ar.towers]; ar.towers[1].location.z -= 40
    d = Kid(DAX); d.place(.35, 1.6, 0, .05); d.pose(os.environ.get('CLIP', 'Idle_FoldArms_Loop'), .2); d.face(mood='cocky', mouth='grin'); d.adopt()
    k = Kid(HERO); k.place(-1.5, -5.6, 0, math.pi + .12); k.pose('Idle_Loop', .6); k.adopt(); k.no_shadow()
    dr = dragon(s=1.28); dr.location = (.3, 7.2, 0); dm = shadow_mat('dr_body', '#9a4dff', 2.6); rm = glow('poolrim', '#a45cff', 5.); pm = mat('poolm', '#050308', .25); shadow_pool([(.35, 1.4, .3), (.4, 3.0, .9), (.1, 5.0, 2.2), (.3, 7.4, 4.0), (.3, 11, 1.4)], pm, rm); motes((.3, 7.0, 0), (6, 3.6, 10), 230, [dm, glow('motev', '#a55cff', 2.6)], size=(.06, .26))
    area((-7, -4, 9), (0, 5, 5), 900, '#ffe6d0', 5); area((9, 10, 10), (0, 6, 7), 3000, '#b070ff', 4); area((-9, 12, 11), (0, 6, 8), 3000, '#ff7ac0', 4); area((.4, -2.6, 4.6), (.35, 1.6, 2.6), 420, '#ffe9d4', 2); area((-5, -7, 4), (-1.5, -5.6, 2.5), 120, '#ffd0a0', 2)
    cam_at(cam, Vector((-.55, -12.6, 1.35)), Vector((.05, 4, 5.0)), 22, fstop=4., focus=14.2); compositor(sc, 1.2, .4)
elif shot == 'eyes':
    ar.bulb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .0; sky(sc, '#141038', '#0a0820', '#030209', '#2a2060', .6, .3, .5); [setattr(h.location, 'z', -40) for h in ar.towers]
    k = Kid(HERO); k.place(0, 0, 0, 0); k.pose('Idle_Loop', .6); k.face(mood='determined', look=(0, 0)); k.adopt()
    dk = shadow_mat('giant', '#ff9a1c', .3, '#020103'); rgb = bpy.data.materials.new('iris'); rgb.use_nodes = True; nt = rgb.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (0, 0, 0, 1); tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeVectorMath'); gr.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], gr.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value = 6.4; nt.links.new(gr.outputs['Value'], mr.inputs[0]); cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (*hexrgb('#fff0a0'), 1); e[1].color = (*hexrgb('#ff5a00'), 1); x = e.new(.42); x.color = (*hexrgb('#ffb000'), 1); nt.links.new(mr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 1.7
    hd = rbox('giant', 50, 14, 44, 7., dk); hd.location = (0, 50, 30); sl = mat('slit', '#000000', .9)
    def eye(cx, sx):
        for (kx, kz, y, m) in ((6.6, 2.9, 42.6, rgb), (.95, 2.45, 42.3, sl)):
            vs = []; n = 48
            for i in range(n):
                a = i / n * math.tau; x = math.cos(a); z = math.sin(a); vs.append((x * kx, 0, (z * kz * (1 - .5 * x * x) + x * sx * 1.9) if m is rgb else z * kz * (1 - .75 * x * x)))
            me = bpy.data.meshes.new('ge'); me.from_pydata(vs, [], [list(range(n))]); me.materials.append(m); o = bpy.data.objects.new('ge', me); sc.collection.objects.link(o); o.location = (cx, y, 29.5)
    for sx in (-1, 1): eye(sx * 10.4, sx); area((sx * 9, 36, 30), (0, 0, 1), 9000, '#ff9a2a', 7)
    for i in range(7): c = cone('hornc', 3.4, 13 + (i % 2) * 6, dk, 4); c.location = ((i - 3) * 7.2, 50, 55); c.rotation_euler = (0, (i - 3) * .16, 0)
    h = k.head_world(); area((-3.2, -5, 4.2), h, 95, '#9fb0ff', 2.5); area((3, 3.5, 5.5), h, 420, '#ffa030', 2)
    cam_at(cam, Vector((.0, -8.6, .8)), Vector((0, 6, 6.2)), 20, fstop=5.6, focus=8.7); compositor(sc, 1.0, .35, .7)
t1 = time.time(); sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('LOOK', shot, 'build', round(t1 - t0, 1), 'render', round(time.time() - t1, 1), 's')
