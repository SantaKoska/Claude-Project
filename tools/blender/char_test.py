import sys, os, math; sys.path.insert(0, os.path.dirname(__file__))
import bpy; from bkit import *
sc = new_scene(); film(sc, 720, 1280, 16)
hero = Character(dict(name='hero', scale=2, shirt='#1d1d24', pants='#3a3d48', hair='#120e0c', belt='#2a1c12', scarf='#d8262c', cloak='#2a2238', mood='determined', long_sleeves=True))
monk = Character(dict(name='monk', scale=2.05, shirt='#8a8478', pants='#5a554c', robe='#8a8a84', sash='#8a2a20', hair='#e8e4dc', hair_style='bald', topknot=True, beard='#eeeae4', brow='#f2eee8', skin='#d9a77c', mood='stern'))
hero.place(-1.2, 0, 0, math.radians(20)); hero.pose('Walk_Loop', .3); hero.wind(1.0, 1)
monk.place(1.2, 0, 0, math.radians(-20)); monk.pose('Idle_Loop', .5); monk.face(look=(-.8, .3))
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; g.data.materials.append(mat('snow', '#dfe8f5', .6, sss=.1))
bpy.ops.object.light_add(type='SUN'); s = bpy.context.object; s.data.energy = 3.2; s.rotation_euler = (math.radians(55), 0, math.radians(-35)); s.data.angle = math.radians(3); s.data.color = (1, .9, .82)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes['Background'].inputs[0].default_value = (.45, .55, .75, 1); nt.nodes['Background'].inputs[1].default_value = .9
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam_at(cam, (0, -9, 2.6), (0, 0, 2.2), 45, fstop=2.8)
sc.render.filepath = sys.argv[-1]; bpy.ops.render.render(write_still=True); print('OK')
