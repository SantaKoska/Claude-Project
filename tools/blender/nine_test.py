# look tests of the Nine People world: python3 tools/blender/nine_test.py <name> <out.jpg>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import time; T0 = time.time()
from nineworld import *
def painting():
    hall(); glasspane(True, .10); inroom(); table_guards(0, still=True); g = who('ghost'); g.place(0, NINE[1] - .2, fz(NINE[1]), 0); g.pose('Idle_Loop', 0); g.face(blink=0.); cam_at(cam, (0, -17.5, 6.2), (0, 0, 6.0), 22.5)
def cast_a():
    look('mus'); f = need('tf', lambda: rbox('f', 60, 60, .2, .01, checker('tfl', '#f0e6d2', '#2f6f78', .42), 1)); f.location.z = -.1
    for i, n in enumerate(('sam', 'eight', 'guard', 'boss')): stand(who(n), -2.55 + i * 1.7, 0, 0, t=i)
    trio(V3(0, 0, 3), 900, 900, 700, s=1.6); cam_at(cam, (0, -13, 2.6), (0, 0, 2.2), 25)
def cast_b():
    cast_a()
    for i, n in enumerate(('sam', 'eight', 'guard', 'boss')): REG['p_' + n][1].hide_render = True
    for i, n in enumerate(NAMES[:4]): stand(who(n), -2.55 + i * 1.7, 0, 0, t=i)
def cast_c():
    cast_a()
    for i, n in enumerate(('sam', 'eight', 'guard', 'boss')): REG['p_' + n][1].hide_render = True
    for i, n in enumerate(('five', 'six', 'seven')): stand(who(n), -1.8 + i * 1.8, 0, 0, t=i)
def arm_(): armour(); trio(V3(0, 6, 3), 1500, 800, 600, s=2); cam_at(cam, (0, -9, 2.6), (0, 8, 3.2), 26)
def wh(): whale(); stand(who('sam'), 0, -1, 0); cam_at(cam, (3, -19, 3), (-1, 0, 4.6), 22)
def cor(): corridor(); k = stand(who('sam'), 0, -9, math.pi); hold_torch(k, (0, 1, .05)); cam_at(cam, (1.3, -15, 3.6), (0, 0, 3.6), 26)
def out(): outside(); cam_at(cam, (0, -34, 3), (0, 0, 11), 24)
if __name__ == '__main__':
    clear9(); globals()[sys.argv[1]](); bpy.context.view_layer.update(); a = time.time(); sc.render.filepath = os.path.abspath(sys.argv[2]); bpy.ops.render.render(write_still=True); print('OK', sys.argv[1], 'setup', round(a - T0, 1), 'render', round(time.time() - a, 1), 'objects', len(bpy.data.objects))
