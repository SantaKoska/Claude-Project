import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buttonworld import *; import buttonworld as b; globals().update({k: v for k, v in vars(b).items() if not k.startswith('__')})
import traceback
D = sys.argv[1]; want = sys.argv[2].split(','); os.makedirs(D, exist_ok=True)
def t_bed(): bedroom(1.); toby(-1.1, -2.2, .1, mouth='grin'); m8(1.1, -2.2, -.1, mouth='laugh'); light(0, (-3, -8, 7), (0, 0, 2), 500, '#fff0dc', 4); cam_at(cam, (0, -15, 4.4), (0, 0, 4.2), 24)
def t_night(): bedroom(1., True, empty=False); light(0, (1, -6, 8), (0, 0, 2), 260, '#8ab0ff', 4); light(1, (-1.9, 1.4, 3.4), (-4, 0, 1.5), 90, '#ffc870', .6); lie(who('max8'), 4.7, 2.3, 1.45, mood='closed', mouth='o'); cam_at(cam, (0, -14.5, 6.0), (0, 0, 3.0), 24)
def t_kit(): kitchen(); plates([(-1.5, .2, 1), (1.5, .2, 1)]); k = toby(-1.65, 1.25, 0); seat(k, 1.5); k = m8(1.65, 1.25, 0); seat(k, 1.5); cam_at(cam, (0, -13, 5.6), (0, 0, 3.2), 24); light(0, (-3, -6, 8), (0, 0, 2), 500, '#fff0dc', 4)
def t_door(): doorway(); marks8(); marksT(); m8(-2.5, -.9, 0); toby(2.5, -1.0, 0); light(0, (-3, -8, 6), (0, 0, 3), 600, '#fff0dc', 4); cam_at(cam, (0, -13, 4.2), (0, 0, 3.6), 26)
def t_gard(): garden(tree=1); swing(.3); toby(-1.6, -2, .1); m8(.4, -2, -.1); icecream((-.4, -3, 1)); light(0, (-3, -8, 7), (0, 0, 2), 500, '#fff0dc', 4); cam_at(cam, (0, -14, 3.6), (1, 2, 5.0), 24)
def t_gard0(): garden(tree=0); swing(0); bucket((0, -3, 0)); m19(2.5, -2, 0); who('lily'); stand(who('lily'), -2.4, -2, 0); cam_at(cam, (0, -16, 3.6), (1, 2, 5.0), 22)
def t_roof(): roof(); backtoback(1.); light(0, (-3, -6, 4), (0, 0, 1.5), 220, '#a8c0ff', 3); light(1, (3, 4, 4), (0, 0, 1.5), 420, '#fff0c0', 2); cam_at(cam, (0, -9.5, 2.8), (0, 0, 2.5), 30)
def t_roof19(): roof(); backtoback(1., b='max19', glow_=.6, fb=dict(mood='teary')); light(0, (-3, -6, 4), (0, 0, 1.5), 220, '#a8c0ff', 3); light(1, (3, 4, 4), (0, 0, 1.5), 420, '#fff0c0', 2); cam_at(cam, (0, -9.5, 2.8), (0, 0, 2.9), 30)
def t_ws(): workshop(); armchair((3.9, -1.6, 0), -.5); k = stand(who('grandad'), 3.9, -2.0, -.5); seat(k, 1.75); light(0, (-3, -7, 7), (1, 0, 2), 500, '#ffe0b0', 4); cam_at(cam, (0, -14.5, 5), (.3, 0, 4.2), 24)
def t_hatch(): garden(); k = toby(0, 0, 0, hatch=True, mood='shock'); h = H(k); light(0, h + V3(-2, -5, 1), h, 300, '#fff0dc', 3); cam_at(cam, h + V3(.6, -5.4, -.6), h + V3(0, 0, -.55), 35)
def t_back(): garden(); k = m8(0, 0, PI); h = H(k); light(0, h + V3(-2, -5, 1), h, 300, '#fff0dc', 3); cam_at(cam, h + V3(.6, -5.0, -.6), h + V3(0, 0, -.55), 35)
def t_back19(): garden(); k = m19(0, 0, PI - .3); h = H(k); light(0, h + V3(-2, -5, 1), h, 300, '#fff0dc', 3); cam_at(cam, h + V3(.6, -6.0, -.6), h + V3(0, 0, -.65), 33)
def t_faces():
    look('bday'); k = toby(-1.1, 0, .1, mood='off'); m8(1.0, 0, -.1, mood='cry', mouth='scream'); m19(0, 2.5, 0, mood='teary', mouth='grin'); light(0, (-2, -6, 5), (0, 0, 3), 400, '#fff0dc', 3); cam_at(cam, (0, -9, 3.6), (0, 0, 3.2), 30)
def t_ears(): garden(); k = toby(0, 0, .5, mouth='laugh'); ear_off(k, 1); earprop(H(k) + V3(1.0, -.5, .3), (0, .5, 0), .7); h = H(k); light(0, h + V3(-2, -5, 1), h, 300, '#fff0dc', 3); cam_at(cam, h + V3(.6, -4.4, 0), h + V3(.2, 0, -.15), 35); magnifier(h + V3(-.9, -1, -.4), s=.5); drops(h + V3(0, -.5, 0), 1.)
def t_draw(): bedroom(); drawing((0, -1, 4)); cam_at(cam, (0, -9, 4), (0, 0, 4), 35); bigheart((-1.6, -2, 2), 1., True); bigheart((1.6, -2, 2), 1., False); light(0, (-3, -8, 7), (0, 0, 2), 500, '#fff0dc', 4)
for n in want:
    try:
        for _ in (0, 1): clear(); globals()['t_' + n]()
        sc.render.filepath = os.path.join(D, n + '.jpg'); bpy.ops.render.render(write_still=True); print('OK', n, flush=True)
    except Exception: print('ERR', n, traceback.format_exc()[-900:], flush=True)
if 'measure' in sys.argv: [print(n, 'head centre', round(H(stand(who(n), 0, 0, 0)).z, 2), 'top', round(H(who(n)).z + .21 * who(n).root.scale.z, 2)) for n in ('toby', 'max8', 'max19', 'grandad', 'lily')]
