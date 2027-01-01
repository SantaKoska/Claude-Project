# NINE PEOPLE, Part 2 ("The fifth door"): every shot is timed to build/nine2/timing.json.
#   python3 tools/blender/nine02.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> | cover <out>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nineworld as nw; from nineworld import *
globals().update({k: v for k, v in vars(nw).items() if not k.startswith('__')}); import nine01 as n1; from nine01 import seats, parse
globals().update(nw.load_part(2)); PI = math.pi; X90 = PI / 2
sam = lambda: who('sam9'); eight = lambda: painted(who('eight')); SEVEN = NAMES[:7]
def g_(n, x, y, rz=0., clip='Idle_Loop', t=0., z=0., **f): return stand(painted(who(n)), x, y, rz, clip, t + len(n) * .31, z, **({'mood': 'determined'} | f))
def two_light(h, a=300, b=460, ca='#fff0dc', cb='#7a9cff'): light(0, h + V3(-2.4, -4.6, 2), h, a, ca, 3); light(1, h + V3(3.2, 3, 2), h, b, cb, 2)

# ---------------------------------------------------------------- 0..1: they are out
def climb(lt, D, t):         # Sam backs away from the painting, straight at us, while they step down behind him
    hall(1.1); inroom(); y = -10.4 - .9 * lt; k = stand(sam(), -.55, y, .05, 'Walk_Loop', 9 - t, mood='terror', mouth=talk(t, 'S', 'small'), look=(0, 0)); arm(k, 'R', (-.7, .5, -.4), (-.2, .8, .7)); arm(k, 'L', (.7, .5, -.4), (.2, .8, .7))
    for j, (n, x, t0) in enumerate((('three', -1.9, -.9), ('two', 2.2, -.7), ('five', .9, -.35), ('six', -3.0, .05), ('seven', 3.1, .35), ('four', -.4, .55))):
        u = max(0, min(1, (lt - t0) / .55)); yy = lerp(.6, -3.0, u) - max(0, lt - t0 - .55) * 1.6; g_(n, x, yy, 0, 'Walk_Loop' if u >= 1 else 'Jog_Fwd_Loop', t, (1.4 + .9 * math.sin(PI * u)) * (1 - u) + .3 * math.sin(PI * u) if u < 1 else 0)
    o = g_('one', 2.9, -.1, .3, 'Crouch_Idle_Loop', t, 1.4, mood='sad'); h = H(k); light(0, h + V3(-2.4, -4, 1.6), h, 330, '#fff0dc', 2.5); light(1, h + V3(3, 2.6, 2), h, 460, '#7a9cff', 2); light(2, (0, -5.5, 8), (0, -2.5, 2), 520, '#ffd8a0', 3); cam_at(cam, (.45, y - 6.6, 3.1), (.0, y + 3, 4.1), 24, .02)
def grip(lt, D, t):          # painted hands on the gold frame; boots land and leave wet, colourful prints
    hall(1.1); inroom()
    for j, (n, x, t0) in enumerate((('two', -1.5, -.1), ('seven', 1.6, .18), ('three', .1, .46))): u = max(0, min(1, (lt - t0) / .42)); g_(n, x, lerp(.4, -3.4, u) - max(0, lt - t0 - .42) * 2.4, 0, 'Jog_Fwd_Loop', t, (1.4 * (1 - u) + 1.2 * math.sin(PI * u)))
    prints([(x + (.2 if i % 2 else -.2), -4.0 - .95 * i, 0, min(1, max(0, (lt - t0 - .5 - i * .2) / .08))) for x, t0 in ((-1.5, -.1), (1.6, .18), (.1, .46)) for i in range(5)]); light(0, (-3, -9, 5), (0, -3, 2), 720, '#fff0dc', 3); light(1, (4, -1.5, 5), (0, -4, 1), 500, '#7a9cff', 2); cam_at(cam, V3(.9, -10.6, 1.0), (0, -2, 2.9), 21, -.04)
ROW = (('five', -2.5, .6), ('two', -1.55, .1), ('six', -.62, .5), ('three', .35, .0), ('four', 1.25, .5), ('seven', 2.15, .15))
def march(lt, D, t):         # they come: a row of painted guards
    hall(1.15); inroom(); y = -4.6 - 1.7 * lt
    for n, x, dy in ROW: g_(n, x, y + dy, 0, 'Walk_Loop', t * 1.1)
    prints([(x + (.18 if i % 2 else -.18), -1.2 - i * 1.0, 0, 1. if -1.2 - i * 1.0 > y + dy else 0) for n, x, dy in ROW for i in range(7)]); light(0, (-3, y - 6, 5), (0, y, 3), 700, '#fff0dc', 3); light(1, (4, y + 3, 5), (0, y, 3), 520, '#7a9cff', 2); cam_at(cam, (.2, y - 7.6, 2.1), (0, y, 3.05), 22)
def boss_says(lt, D, t):     # First one to sit him down...
    hall(.8); k = stand(sam(), 0, -13, 0, t=t, mood='terror', mouth='o', look=(-.3, -.6)); k.extra_on('radio', False); arm(k, 'R', (-.15, .55, -.8), (.55, .75, .55)); on = .15 if (lt % .36) > .24 else 1.; sh = .03 + .16 * venv(t); h = H(k); q = h + V3(-.36, -1.75, -.62) + shake(t, sh, 26); radio(q, (0, .10, .22), on, .50); two_light(h, 170, 380, '#c8d8ff', '#5a8cff'); light(2, h + V3(-1.6, -2.6, -.9), h, 34 * on, '#ff3a28', .6); light(3, q + V3(-1.0, -2.0, 1.2), q, 60, '#fff0dc', 1.); cam_at(cam, h + V3(.02, -5.3 + .4 * lt, -.22) + shake(t, sh * .6, 20), h + V3(-.03, 0, -.34), 40, 0, focus=3.9, fstop=3.2)
def all_turn(lt, D, t):      # ...goes free! They look at each other. Then at him
    hall(1.15); inroom(); a = ease((lt - .62) / .16)
    for i, (n, x, dy) in enumerate(ROW[1:6]): s = 1 if i % 2 else -1; k = g_(n, x * 1.05 - .35, -5.6 + dy * .8, 0, 'Idle_Loop', t, mood='shock' if a < .5 else 'cocky', mouth='o' if a < .5 else 'grin', look=(round(.8 * s * (1 - a), 1), 0)); k.add_rot('head', y=.62 * s * (1 - a))
    light(0, (-2.5, -11.5, 5), (0, -5.5, 3.2), 560, '#fff0dc', 3); light(1, (3.5, -2.5, 5), (0, -5.5, 3.2), 520, '#7a9cff', 2); cam_at(cam, (0, -11.6 + .9 * ease((lt - .6) / .6), 3.1), (-.05, -5.5, 3.15), 25)
def run_hall(lt, D, t):      # Okay, I only broke the glass
    hall(1.15); inroom(); y = -10.5 - 5.0 * lt; k = stand(sam(), .15, y, 0, 'Sprint_Loop', t, mood='terror', mouth=talk(t, 'S', 'open'), look=(0, 0))
    for n, x, dy in ROW: g_(n, x * 1.15, y + 3.6 + dy * 1.6, 0, 'Sprint_Loop', t, mood='cocky', mouth='laugh')
    h = H(k); two_light(h, 380, 500); cam_at(cam, V3(.35, y - 6.6, 2.3) + shake(t, .06, 3), (0, y + 1, 2.95), 24)
def crash_(lt, D, t):           # half a second of Part 1: the helmet, the glass
    hall(); inroom(); table_guards(0, still=True); a = .06; glasspane(lt < a, .10); s = max(0, lt - a); p = V3(.6, -1.2 - 1.6 * s, 6.4 - 1.5 * s * s); helm(p if lt >= a else V3(.6, -1.2 - 5 * (a - lt), 6.4), (-3 * lt, 1.4 * s, 0), 1.2); shards(s * .7 if lt >= a else -1); light(0, (2, -9, 9), (.5, 0, 6), 1300, '#e8f4ff', 3); light(1, (-5, -5, 3), (0, 0, 6), 500, '#7ad0ff', 2); cam_at(cam, V3(-.5, -11.8 - .5 * lt, 4.2) + hit(t, t - lt + a, .55, 5), (.1, 0, 6.3), 25)
def boots_run(lt, D, t):     # it was keeping them in: painted boots over broken glass
    hall(1.15); inroom(); shards(9.); F_ = (('three', -1.3, 0), ('six', .4, .16), ('seven', 1.6, .30), ('two', -.4, .48), ('five', 1.0, .66), ('four', -1.6, .80))
    for n, x, t0 in F_: y = 1.0 - 9.0 * (lt - t0 + .45); g_(n, lerp(x, dict(three=-1.9, six=-1.35, two=-1.35, four=-1.9, seven=2.75, five=2.75)[n], ease(min(1, max(0, (-4.5 - y) / 5.5)))), y, 0, 'Sprint_Loop', t, max(0, 1.4 * min(1, (y + 2.2) / 2.0)))
    prints([(x + (.18 if i % 2 else -.18), -2.4 - 1.5 * i, 0, 1. if -2.4 - 1.5 * i > 1.0 - 9.0 * (lt - t0 + .45) else 0) for n, x, t0 in F_ for i in range(8)]); light(0, (-3, -10, 4), (0, -5, 1), 760, '#fff0dc', 3); light(1, (4, -2, 4), (0, -5, 1), 560, '#7a9cff', 2); cam_at(cam, (.7, -12.4, .62), (0, -3, 2.0), 20, .05)
# ---------------------------------------------------------------- 3: four doors
def _rattle(i, lt, t, x=0., cz=3.2):
    look('mus', 1.1); r = gate(i, 0, 1); q = math.sin(lt * 46) * math.exp(-lt * 1.2); r.location = (0, .03 * q, 0); k = stand(sam(), x, -1.75, PI, t=t, mood='terror'); arm(k, 'R', (-.25, .85, .1 + .12 * q), (.1, 1, .25)); arm(k, 'L', (.25, .85, .1 - .12 * q), (-.1, 1, .25)); k.add_rot('chest', x=.10 * q); h = H(k); light(0, h + V3(-3, -5, 3), h, 700, '#ffe6c0', 3); light(1, h + V3(4, -3, 1), h, 420, '#7a9cff', 2); cam_at(cam, V3((1.6, -1.8, 1.2, -1.0)[i], (-9.8, -9.0, -8.6, -8.0)[i], cz) + shake(t, .05, 9), (0, 0, 4.2), 23, (.04, -.05, .05, -.06)[i])
def rat1(lt, D, t): _rattle(0, lt, t)
def rat2(lt, D, t): _rattle(1, lt, t, .1, 2.2)
def rat3(lt, D, t): _rattle(2, lt, t, -.1, 4.6)
def rat4(lt, D, t): _rattle(3, lt, t, 0, 2.6)
def by_me(lt, D, t):         # By me.
    look('mus', 1.05); gate(3, 0, 1); clockface((6.35, -.52, 5.15), 3, 10, .62); k = stand(sam(), 5.05, -4.2, 0, t=t, mood='sad', mouth=talk(t, 'S', 'closed'), look=(0, 0)); keyrim(k, 250, 440); cu(k, 6.0 - .2 * lt, .38, .0, 35, .18, 4.)
# ---------------------------------------------------------------- 4..5: through the other paintings
def _chase(t0, t, x0, v, gap, names, dz=0.):
    gallery(1.1); x = x0 + v * t0; k = stand(sam(), x, -3.2, X90, 'Sprint_Loop', t, mood='terror', mouth='scream' if (t * 1.3) % 1 < .5 else 'open', look=(-.6, .1)); k.add_rot('head', y=.30)
    for j, n in enumerate(names): g_(n, x - .9 - gap * j, 1.75 + .5 * (j % 2), X90, 'Sprint_Loop', t, 1.0 + dz, mood='cocky', mouth='laugh')
    h = H(k); light(0, h + V3(1.5, -5, 2.5), h, 460, '#fff0dc', 3); light(1, h + V3(-3, 2, 2), h, 420, '#7a9cff', 2); return x, h
def gal_wide(lt, D, t):      # Sam sprints down the gallery; beside him they run from frame to frame
    x, h = _chase(lt, t, -7.4, 7.4, 1.55, ('three', 'seven', 'two', 'six', 'five', 'four')); cam_at(cam, V3(x - .3, -16.4, 3.7) + shake(t, .05, 3), (x - .2, 0, 4.35), 19, .02)
def gal_close(lt, D, t):     # closer: desert, wheat field, a city at night
    x, h = _chase(lt, t, 1.2, 7.4, 1.5, ('seven', 'three', 'five', 'two', 'four', 'six')); cam_at(cam, V3(x + 1.8, -9.6, 3.0) + shake(t, .06, 3), (x - .9, 0, 3.55), 20, -.03)
def _jump(n, x, t0, lt, t, y0=1.4, y1=-3.2, dur=.5, **f): u = max(0, min(1, (lt - t0) / dur)); return g_(n, x, lerp(y0, y1, u) - 2.6 * max(0, lt - t0 - dur), 0, 'Jog_Fwd_Loop', t, 1.2 * (1 - u) + 1.5 * math.sin(PI * u), **f)
def snow3(lt, D, t):         # three came out of a snowstorm
    _bigpic('snow', pic_snow, '#3a6a9a', '#3f6f9f'); look('mus', 1.15); snowfall(t)
    for i, (n, x, t0) in enumerate((('two', -1.7, -.30), ('four', .1, -.05), ('three', 1.8, .20))): k = _jump(n, x, t0, lt, t, mood='shock', mouth='o'); snowcap(k, i)
    light(0, (-3, -11, 6), (0, -3, 3), 900, '#e8f4ff', 3); light(1, (4, -3, 6), (0, -3, 3), 520, '#8ab8ff', 2); cam_at(cam, (.6, -14.0, 2.4), (0, 0, 4.35), 21, .03)
def sea2(lt, D, t):          # two came out of the sea
    _bigpic('sea', pic_sea, '#a8623a', '#8a5a3a'); look('mus', 1.15); w = need('wave', _wave); a = ease((lt + .12) / .45); w.scale = (1, .35 + 1.15 * a, .55 + .75 * math.sin(PI * min(1, .18 + a * .62))); w.location = (0, .8 - .8 * a, 1.0 - 1.3 * ease((lt - .45) / .5)); w.rotation_euler = (.25 * a, 0, 0)
    for n, x, t0 in (('five', -1.3, -.16), ('seven', 1.25, .02)): _jump(n, x, t0, lt, t, dur=.6, mood='shock', mouth='scream')
    need('bs_sea', lambda: Burst(mat('drop', '#bff0ff', .08), 46, 9, (.08, .26))).set((0, -1.4, 4.0), lt + .10, 7.5, 13.); light(0, (-3, -11, 6), (0, -3, 3), 900, '#fff0dc', 3); light(1, (4, -3, 6), (0, -3, 3), 560, '#7ad0ff', 2); cam_at(cam, V3(-.6, -14.0, 2.2) + hit(t, t - lt + .05, .25), (0, 0, 4.2), 21, -.03)
def lunch(lt, D, t):         # and one stopped for lunch
    _bigpic('fruit', pic_fruit, '#3a7a6a', '#3f7a6a'); need('fruit', _fruit); look('mus', 1.1); k = painted(who('six')); k.place(-.2, .55, 0, -.1); k.pose('Sitting_Idle_Loop', t); ch = (t * 3.6) % 1 < .5; k.face(blink=blink(t, 2), look=(.0, .0), mouth='wide' if ch else 'small', mood='calm'); seat(k, 2.15); arm(k, 'R', (-.15, .75, -.4), (.45, .55, .8)); h = H(k); pear(h + V3(-.34, -.78, -.74 + .03 * ch), 1.15, (-.5, 0, .2)); light(0, h + V3(-2.6, -5, 2.4), h, 520, '#fff0dc', 3); light(1, h + V3(3, -1.5, 2), h, 260, '#ffc070', 2); cam_at(cam, (.45, -9.2 + .7 * ease(lt / D), 3.7), (.0, 0, 3.75), 26)
def old_one(lt, D, t):       # behind them, Number One is still climbing down
    hall(1.1); inroom(); k = painted(who('one')); k.place(.1, -.35, 0, .15); k.pose('Sitting_Idle_Loop', t * .5); k.face(blink=blink(t, 3), mood='sad', mouth='small', look=(0, -.6)); seat(k, 1.62); arm(k, 'R', (-.8, .2, -.35), (-.3, .1, -.95)); arm(k, 'L', (.8, .2, -.35), (.3, .1, -.95)); aim(k, 'thR', (-.1, -.7, -.7 + .12 * math.sin(t * 5))); h = H(k); light(0, h + V3(-2.4, -5, 2), h, 420, '#fff0dc', 3); light(1, h + V3(3, 2, 2), h, 360, '#ffc070', 2); cam_at(cam, h + V3(.5, -7.4, -.5), h + V3(0, 0, -.95), 33)
# ---------------------------------------------------------------- 6..11: inside the whale
def _inside(t, k=1.25, front=False): whale(k, front); light(2, (-1, 6, 7), (-1, 0, 2), 900, '#5a9cff', 3)
def hide(lt, D, t):          # I hid inside the whale
    _inside(t, front=True); u = ease(lt / .55); k = stand(sam(), lerp(-3.6, -.98, u), .2, X90 - 1.35 * ease((lt - .42) / .3), 'Crouch_Fwd_Loop', t * 1.4, mood='terror', mouth='open' if lt < .7 else 'closed', look=(round(.7 * math.sin(max(0, lt - .8) * 6), 1), 0))
    if lt >= .5: crouch(k, t)
    h = H(k); light(0, h + V3(-1.5, -5, 3), h, 420, '#d8e6ff', 3); light(1, h + V3(3, 2.4, 1), h, 420, '#5ad0ff', 2); cam_at(cam, (-1.2, -11.2 + 2.0 * ease(lt / D), 2.1), (-.9, 0, 2.55), 25)
def _sit2(t, mood='calm', mouth='closed', lk=(0, 0), arms=True):
    e = eight(); e.place(1.05, .35, 0, -.42); e.pose('Sitting_Idle_Loop', t); e.face(blink=blink(t, 8), mood=mood, mouth=mouth, look=lk); seat(e, .82); need('crate', lambda: P(rbox('cr', 1.1, 1.0, .72, .05, wood()), joint('cj', None, (0, 0, 0)), (1.05, .45, .36))); return e
def shh(lt, D, t):           # Shh. (somebody is already in here)
    _inside(t); e = _sit2(t, 'calm', 'small' if venv(t) > .03 else 'closed'); arm(e, 'R', (-.05, .72, -.45), (.32, .50, .95)); h = H(e); light(0, h + V3(-2, -4.4, 1.6), h, 300, '#fff0dc', 2.5); light(1, h + V3(2.8, 2.4, 1.5), h, 460, '#5ad0ff', 2); z = e.root.rotation_euler.z; cam_at(cam, h + fwd(z) * (4.3 - .3 * lt) + V3(-.25, 0, -.05), h - UP * .22, 38, .02)
def last_tuesday(lt, D, t):  # I was you last Tuesday: the same cap, the same jacket, his sandwich
    _inside(t); e = _sit2(t, 'cocky', talk(t, 'E', 'grin'), (-.4, 0)); arm(e, 'R', (-.1, .7, -.6), (.25, .75, .35)); arm(e, 'L', (.15, .6, -.75), (-.15, .9, .2)); k = stand(sam(), -.95, .1, .35, t=t, mood='shock', mouth='o', look=(.7, 0)); crouch(k, t); k.add_rot('head', y=.35); h = H(e); f = fwd(-.42); sandwich(hand(e) + f * .12 + UP * .12, .95, (.2, 0, .2)); m = (h + H(k)) / 2; light(0, m + V3(-1.5, -5, 2.4), m, 420, '#fff0dc', 3); light(1, m + V3(3, 2.6, 1.5), m, 460, '#5ad0ff', 2); cam_at(cam, m + V3(.15, -7.6 + .4 * lt, .1), m - UP * .38, 31)
def _count_flash(lt, D, t, t0, dt, push=0.):
    hall(); glasspane(True, .08); inroom(); table_guards(0, still=True); g = n1.ghost(0, t); S = seats(); u = ease(lt / D); cam_at(cam, (0, lerp(-13.6, -11.6, u) + push * u, 6.4), (0, 2.5 + 3 * bool(push), 5.75 + .45 * bool(push) * u), 22.5 + (push > 0) * 9 * u); return S
def keeps(lt, D, t):         # The painting keeps everyone you count
    S = _count_flash(lt, D, t, 0, 0)
    for j, i in enumerate((0, 1, 2, 3, 7, 6, 5, 4)): numpop(j + 1, S[i], (lt - .12 - j * .17) / .16)
def yourself(lt, D, t):      # And you counted yourself
    S = _count_flash(lt, D, t, 0, 0, 5.0)
    for j, i in enumerate((0, 1, 2, 3, 7, 6, 5, 4)): numpop(j + 1, S[i], 1)
    numpop(9, S[8], (lt - .72) / .16, 1.8, '#ff5a3a')
def belong(lt, D, t):        # At sunrise, you belong to it: her fingertips are still paint, and it runs
    _inside(t); e = _sit2(t, 'sad', talk(t, 'E', 'closed'), (-.2, -.3)); arm(e, 'R', (-.50, .62, -.30), (-.06, .52, .90)); h = H(e); drips(e, ease((lt - .3) / 1.3)); q = hand(e); light(0, h + V3(-2, -4.4, 1.6), h, 300, '#fff0dc', 2.5); light(1, h + V3(2.8, 2.4, 1.5), h, 420, '#5ad0ff', 2); z = -.42; c = (q * .5 + h * .5); cam_at(cam, c + fwd(z) * (4.3 - .35 * lt) + V3(-.05, 0, .0), c - UP * .10 + V3(.10, 0, 0), 38, 0)
def too_loud(lt, D, t):      # The doors only open at sunrise!
    _inside(t); k = stand(sam(), -.6, .1, .10, t=t, mood='terror', mouth='scream' if venv(t) > .03 else 'o', look=(.2, 0)); crouch(k, t, .15); arm(k, 'R', (-.8, .3, -.1), (-.2, .5, .85)); arm(k, 'L', (.8, .3, -.1), (.2, .5, .85)); h = H(k); light(0, h + V3(-2, -4.4, 1.6), h, 330, '#fff0dc', 2.5); light(1, h + V3(2.8, 2.4, 1.5), h, 460, '#5ad0ff', 2); cam_at(cam, h + V3(.1, -4.9 + .5 * lt, .0) + shake(t, .10 * venv(t) * 4, 14), h - UP * .22, 36, .03)
def six_heads(lt, D, t):     # six heads turn
    whale(1.25, None); a = ease((lt - .12) / .18)
    for i, (n, x, dy) in enumerate(ROW): k = g_(n, x * .95 + .1, 7.0 + dy * 1.5, 0, 'Idle_Loop', t, mood='shock' if a < .5 else 'cocky', mouth='closed' if a < .5 else 'grin'); k.add_rot('head', y=(1.0 if i % 2 else -1.0) * (1 - a))
    light(0, (-2.5, .5, 5.5), (0, 7, 3), 620, '#fff0dc', 3); light(1, (4, 10, 6), (0, 7, 3), 700, '#5ad0ff', 2); cam_at(cam, (0, -.3 + .8 * lt, 3.0), (0, 7.5, 2.95), 20)
def _pair(lt, t, y, v=5.2, mood='determined'):
    yy = y - v * lt; e = stand(eight(), .75, yy - .5, .05, 'Sprint_Loop', t, mood=mood, mouth='open', look=(0, 0)); aim(e, 'uaR', (-.35, .85, -.35)); aim(e, 'faR', (-.25, .95, -.1)); k = stand(sam(), -.55, yy + .55, .05, 'Sprint_Loop', t + .22, mood='terror', mouth='o', look=(.2, 0)); aim(k, 'uaL', (.45, -.85, -.25)); aim(k, 'faL', (.35, -.95, .05)); return e, k, yy
def another(lt, D, t):       # I know another door: she takes his hand and pulls
    whale(1.2); e, k, y = _pair(lt, t, -5.5, 4.6); e.face(blink=0, look=(0, 0), mouth=talk(t, 'E', 'grin'), mood='determined'); h = H(e); two_light(h, 420, 480, '#fff0dc', '#5ad0ff'); cam_at(cam, V3(.35, y - 6.6, 2.3) + shake(t, .05, 3), (.1, y + .5, 2.75), 27)
# ---------------------------------------------------------------- 12: dominoes
def six_behind(lt, D, t):    # six guards right behind us
    armour(1.15); e, k, y = _pair(lt, t, 17.5, 5.6); e.root.location.x, k.root.location.x = 1.62, -1.5
    for n, x, dy in ROW: g_(n, x * .92, y + 3.3 + dy * 1.8 + .3 * abs(x), 0, 'Sprint_Loop', t, mood='cocky', mouth='laugh')
    h = H(k); two_light(h, 460, 500); light(2, (0, y + 2, 8), (0, y + 5, 3), 700, '#ffe0b0', 3); cam_at(cam, V3(.10, y - 7.8, 2.2) + shake(t, .06, 3), (.05, y + 2, 3.25), 18)
def the_kick(lt, D, t):      # the one thing I'm good at
    L = armour(1.15); a = .92; y = 5.4 - 3.0 * min(lt, a); w = math.sin(PI * min(1, max(0, (lt - a + .30) / .46))); k = stand(sam(), -.25, y, .0, 'Sprint_Loop' if lt < a - .2 else 'Idle_Loop', t, mood='cocky' if lt < a - .15 else 'determined', mouth=talk(t, 'S', 'grin') if lt < a else 'scream', look=(0, -.5 if lt < a else 0)); f = lt > a - .10
    if w > 0: aim(k, 'thR', V3(.05, .9 - 2.0 * f, -.5 + .15 * f), .95 * w); aim(k, 'shR', V3(0, .9 - 1.8 * f, -.35), .9 * w); k.add_rot('chest', x=-.18 * w)
    z = max(0, lt - a); helm((-.12 - 5.8 * z, 1.6 - 5.6 * z, .42 + 7.5 * z - 3 * z * z), (-20 * z - .2, 4 * z, .5)); h = H(k); two_light(h, 460, 500); cam_at(cam, V3(.9, -4.6, 1.15) + hit(t, t - lt + a, .22), (-.15, 5, 2.35), 23, -.03)
def _domino(T, L, lo=(1, 3, 5, 7, 9, 0, 2, 4, 6, 8)):
    """knights fall toward +y and a little inwards, one knocking over the next; T = seconds since the first was hit"""
    for j, i in enumerate(lo):
        r, h, v = L[i]; s = 1 if i % 2 == 0 else -1; d = V3(-s * .42, .90, 0).normalized(); u = max(0, min(1, (T - .15 * j) / .40)); a = 1.38 * u ** 2.2 - .10 * math.sin(PI * min(1, max(0, (T - .15 * j - .40) / .16))) * (u >= 1); M = Matrix.Rotation(a, 3, UP.cross(d)) @ Euler((0, 0, -s * X90)).to_matrix(); r.rotation_euler = M.to_euler(); r.location.z = .5 * (1 - .8 * u ** 2)
def domino1(lt, D, t):       # ten knights go down
    L = armour(1.15); _domino(lt + .08, L); y = 13.2 - 1.2 * lt
    for n, x, dy in ROW: k = g_(n, x * .62, y + dy * 2.2, 0, 'Jog_Fwd_Loop' if lt < .3 else 'Idle_Loop', t, mood='shock', mouth='o', look=(0, .7)); k.add_rot('head', x=-.25 * ease((lt - .2) / .2))
    light(0, (2, -7, 7), (0, 4, 3), 1300, '#fff0dc', 3); light(1, (-3, 9, 9), (0, 9, 3), 900, '#ffe0b0', 3); cam_at(cam, V3(.6, -8.0, 4.6) + shake(t, .10, 9), (-.2, 8, 2.8), 21, .04)
def domino2(lt, D, t):       # right across the six guards
    L = armour(1.15); _domino(lt + .92, L); q = ease((lt - .05) / .22); y = 11.4
    for i, (n, x, dy) in enumerate(ROW): k = g_(n, x * .66, y + dy * 2.4, 0, 'Crouch_Idle_Loop' if lt > .08 else 'Idle_Loop', t, mood='terror', mouth='scream' if lt < .5 else 'small', look=(0, .7 if lt < .3 else 0)); arm(k, 'R', (-.55, .2, .8), (.5, .2, .85), q); arm(k, 'L', (.55, .2, .8), (-.5, .2, .85), q)
    b = need('bs_dust', lambda: Burst(mat('dust', '#e8d8c0', .9), 40, 7, (.05, .22))); b.set((0, y - 1.5, .8), max(-1, lt - .20), 7., 11.); [helm((-.9 + 1.2 * lt, y - 4.4 + 1.3 * lt, .40 + .5 * abs(math.sin(lt * 9)) * math.exp(-lt * 3)), (-3 * lt, 1.2 * lt, .7))]; light(0, (2, y - 8, 7), (0, y, 2.5), 1100, '#fff0dc', 3); light(1, (-3, y + 5, 7), (0, y, 3), 800, '#7a9cff', 3); cam_at(cam, V3(-.3, y - 9.4, 3.9) + hit(t, t - lt + .20, .40, 6), (0, y, 2.2), 23, -.03)
# ---------------------------------------------------------------- 13..14: the fifth door
def door5(lt, D, t):         # a fifth door, sunrise pouring out
    fifth(ease((lt + .12) / .55)); k = stand(sam(), -1.0, -6.6, PI + .1, t=t); e = stand(eight(), 1.35, -5.6, PI - .35, t=t); light(0, (0, -1.0, 6.5), (0, -8, 1), 2300, '#ffd890', 4); light(1, (-5, -11, 6), (0, -5, 3), 420, '#7a9cff', 3); cam_at(cam, (.2, -18.2 + .7 * lt, 3.5), (0, 0, 4.4), 21.5)
def funny(lt, D, t):         # Funny.
    fifth(1); k = stand(sam(), -.4, -5.2, PI, t=t, mood='calm', mouth=talk(t, 'S', 'closed'), look=(.5, .4)); k.add_rot('head', z=.12, y=-.12); h = H(k); light(0, h + V3(-1.6, 4.4, 1.2), h, 430, '#ffd890', 2.6); light(1, h + V3(3, -3, 2), h, 380, '#7a9cff', 2); cu(k, 4.8, .15, -.05, 40, .30, 2.6)
def only_four(lt, D, t):     # I had only locked four (the clock says four; there is a moon in the window)
    fifth(1); u = ease(lt / D); e = stand(eight(), 2.1, -2.0, PI - 1.5, t=t); light(0, (0, -1.0, 6.5), (0, -8, 1), 2000, '#ffd890', 4); light(1, (0, -12, 7), (0, 0, 5), 760, '#8aa8ff', 4); cam_at(cam, (lerp(-.35, .35, u), lerp(-16.8, -15.6, u), 4.6), (lerp(-.2, .2, u), 0, 4.75), 20.5)
def you_first(lt, D, t):     # You first: very polite
    fifth(1); e = stand(eight(), 1.5, -2.6, -.25, t=t, mood='calm', mouth=talk(t, 'E', 'grin'), look=(-.3, 0)); arm(e, 'R', (-.75, .3, -.35), (-.75, .05, .15)); e.add_rot('chest', x=.12); e.add_rot('head', z=-.10); h = H(e); light(0, h + V3(-1.5, -4.6, 1.6), h, 230, '#fff0dc', 2.6); light(1, h + V3(-3.2, 1.6, 1.0), h, 640, '#ffd070', 2); cam_at(cam, h + V3(-.85, -5.6 + .3 * lt, .0), h + V3(-.55, 0, -.45), 34)
# ---------------------------------------------------------------- 15..17: the street
def _mday(h, a=300, b=420): light(0, h + V3(-2.4, -4.6, 2), h, a, '#fff4dc', 3); light(1, h + V3(3.2, 3, 2), h, b, '#ffc870', 2)
def sunrise(lt, D, t):       # Sunrise.
    street(1.1, .0); k = stand(sam(), 0, -9, 0, t=t, mood='calm', mouth=talk(t, 'S', 'grin'), look=(0, .4)); k.add_rot('head', x=-.10); h = H(k); u = ease((lt + .1) / .4); light(0, h + V3(-1.8, -4.4, 2.2), h, 140 + 330 * u, '#ffd890', 3); light(1, h + V3(3, 2.4, 2), h, 420, '#ff9a50', 2); cu(k, 5.0 - .3 * lt, .1, -.05, 38, .3, 3.)
def a_street(lt, D, t):      # A street.
    street(1.1, .35, .4); cam_at(cam, (1.4 - .5 * lt, -19, 2.4 + .8 * lt), (0, 6, 5.6), 20); k = stand(sam(), -.4, -11.5 + 1.6 * lt, PI, 'Walk_Loop', t); d = dog((2.9, -3.6, 1.7), -1.2, -.30); pigeon((-1.4, -3.5, 4.6), .8, .9)
def flowers(lt, D, t):       # Fresh air: his nose in a bunch of flowers
    street(1.1, .35, .4); k = stand(sam(), 1.6, -5.2, .28, t=t, mood='closed', mouth='grin'); w = .05 * math.sin(lt * 6); k.add_rot('chest', x=.06 + w); arm(k, 'R', (-.30, .70, -.60), (.42, .70, .42)); arm(k, 'L', (.30, .70, -.60), (-.42, .70, .42)); h = H(k); posy(h + fwd(.28) * .92 + V3(0, 0, -.86 + w), 1.25, (.15, 0, .28)); _mday(h); cam_at(cam, h + V3(.25, -5.5 + .3 * lt, .15), h + V3(.05, 0, -.36), 33)
def out_(lt, D, t):          # I was out!
    street(1.1, .35, .4); a = -.6 + 4.6 * lt; k = stand(sam(), 0, -6, a, 'Idle_Loop', t, mood='closed', mouth='laugh'); k.root.location.z = .28 * abs(math.sin(lt * 7)); arm(k, 'R', (-.95, .05, .25), (-.95, .05, .35)); arm(k, 'L', (.95, .05, .25), (.95, .05, .35)); k.add_rot('head', x=-.18); h = H(k); _mday(h, 380, 460); dog((2.9, 1.6, 1.7), -1.2, -.30); u = ease(lt / D); cam_at(cam, (lerp(-1.6, 1.4, u), -14.0, lerp(1.5, 2.6, u)), (0, -5, 3.3), 24)
def nobody(lt, D, t):        # But nobody was moving
    street(1.1, .7, .6); b = who('baker'); b.place(-1.75, 1.0, 0, .35); b.pose('Idle_Loop', .3); b.face(blink=0, look=(0, 0), mouth='grin', mood='calm'); arm(b, 'R', (-.55, .55, .45), (-.1, .45, .95)); o = need('loaf', lambda: rbox('lf', .95, .45, .42, .18, mat('bread', '#d8954a', .7))); o.location = hand(b) + V3(0, 0, .28); dog((2.05, 1.6, 1.75), -1.0, -.32); k = stand(sam(), .55, -3.6 + .7 * lt, PI, 'Walk_Loop' if lt < .5 else 'Idle_Loop', t, mood='calm'); k.add_rot('head', y=.5 * math.sin(lt * 3.2)); light(0, (-3, -7, 6), (0, 0, 2.6), 720, '#fff4dc', 3); cam_at(cam, (.5 - .4 * lt, -10.4 + .5 * lt, 3.1), (0, 0, 2.95), 24)
def pigeon_(lt, D, t):       # Not even the pigeon
    street(1.1, .7, .6); k = stand(sam(), .75, -4.0, -X90 + .55, t=t, mood='calm' if lt < .45 else 'shock', mouth='closed' if lt < .45 else 'o', look=(-.3, 0)); h = H(k); pigeon(h + V3(-1.45, -.10, .02), X90 + .35, .55, .82); _mday(h); w = ease((lt - .30) / .2); arm(k, 'R', (-.1, .85, -.1), (.1, .95, .25), w); cam_at(cam, h + V3(-.95, -6.6 + .35 * lt, .05), h + V3(-.72, 0, -.18), 33)
SKY = 26.9
def touch(lt, D, t):         # I touched the sky: his hand stops
    street(1.05, 1., 1.); u = ease((lt - .10) / .45); k = stand(sam(), -.75, SKY - 1.35, 2.25, t=t, mood='shock', mouth='o', look=(.2, .3)); arm(k, 'R', V3(-.3, .5, -.6).lerp(V3(-.30, .95, -.02), u), V3(-.2, .7, -.4).lerp(V3(-.05, 1, .16), u)); q = hand(k); b = need('blot', lambda: [cyl('blot', .5, .03, mat('wetblue', '#1f6fe0', .12), 9), cyl('blot2', .36, .05, mat('wetb2', '#5ab0f0', .15), 7)]); [(setattr(o, 'location', (q.x, SKY - .02, q.z)), setattr(o, 'rotation_euler', (math.pi / 2, .4, 0)), setattr(o, 'scale', (v, v, 1)), setattr(o, 'hide_render', v < .05)) for o in b for v in [ease((lt - .50) / .18)]]; k.add_rot('head', x=-.08); h = H(k); light(0, h + V3(3.4, -4.4, 2.2), h, 520, '#fff4dc', 3); light(1, h + V3(-3, -3, 2), h, 300, '#ffd8a0', 2); cam_at(cam, h + V3(1.9, -5.9 + .35 * lt, .15), h + V3(.62, 0, -.02), 31)
def fingers(lt, D, t):       # It came off on my fingers: three wet blue fingertips
    street(1.05, 1., .8); k = stand(sam(), 0, SKY - 5, .12, t=t, mood='shock' if lt < 1.1 else 'terror', mouth=talk(t, 'S', 'small'), look=(-.25, -.1) if lt < 1.35 else (0, 0)); arm(k, 'R', (-.52, .62, -.30), (-.08, .50, .90)); m = mat('wetblue', '#1f6fe0', .12); L = need('fpaint', lambda: [rbox('fp', .30, .28, .13, .05, m)]); bpy.context.view_layer.update(); A = k.cur.arm.matrix_world; b = k.cur.bone('hR'); p, q = A @ b.head, A @ b.tail; L[0].location = q; L[0].rotation_euler = (q - p).to_track_quat('Z', 'Y').to_euler(); drips(k, .8 * ease(lt / 1.4)); h = H(k); c = q * .45 + h * .55; light(0, h + V3(-2, -4.6, 2), h, 330, '#fff4dc', 3); light(1, h + V3(3, 2.6, 2), h, 380, '#7ab8ff', 2); cam_at(cam, c + V3(.0, -4.4 + .35 * ease(lt / D), .02), c - UP * .06, 38)
# ---------------------------------------------------------------- 18..20: she is out, he is in
def sorry(lt, D, t):         # Sorry, Nine: the door is a gold frame now, and the museum is on the other side
    hall(1.15, door=True); r = gate(4, 1); r.scale = (.78, 1, .78); need('sofl', lambda: setattr(rbox('sof', 30, 16, .2, .01, mat('pfloor', '#c07a44', .55), 1), 'location', (0, 8.3, -.09))); paint(1., 0., 1.); e = stand(who('eight'), .12, -5.4, PI, t=t, mood='sad', mouth=talk(t, 'E')); painted(e, False); k = stand(sam(), -1.35, 2.6, PI * 0, t=t); k.root.rotation_euler.z = .25; h = H(e); light(0, (0, 2.0, 6.5), (0, -5.4, 3), 760, '#ffe6c0', 3); light(1, (0, -20, 8), (0, -27, 5), 900, '#ffd8a0', 4); cam_at(cam, (.85 - .25 * lt, 9.2, 3.9), (.05, -3, 3.5), 23)
def goes_free(lt, D, t):     # First one to sit you down goes free: the paint runs off her hands
    hall(1.2, door=True); e = stand(who('eight'), 0, -8.6, PI, t=t, mood='sad', mouth=talk(t, 'E', 'closed'), look=(0, -.5 if lt < .7 else 0)); painted(e, False); arm(e, 'R', (-.30, .62, -.55), (.22, .72, .55)); arm(e, 'L', (.30, .62, -.55), (-.22, .72, .55)); wetgone(e, (lt - .25) / .7); h = H(e); light(0, h + V3(-2, 4.6, 1.8), h, 360, '#fff0dc', 3); light(1, h + V3(3, -2.6, 2), h, 460, '#7a9cff', 2); light(2, (0, -20, 8), (0, -27, 5), 900, '#ffd8a0', 4); cam_at(cam, h + V3(.1, 5.7 - .45 * ease(lt / D), .0), h - UP * .52, 36)
def _table2(t, names=SEVEN, mood='sad', **f): inroom(); return table_guards(t, names, 0., False, mood=mood, **f)
def behind_me(lt, D, t):     # Behind me, a long table
    hall(1.05); L = _table2(t); k = stand(sam(), .0, .75, 0, t=t, z=fz(.75), mood='terror', mouth=talk(t, 'S', 'small'), look=(.7 if lt > .3 else 0, 0)); k.add_rot('head', y=.5 * ease((lt - .3) / .3)); h = H(k); light(0, h + V3(-2, -4.4, 1.6), h, 300, '#fff0dc', 3); u = ease(lt / D); cam_at(cam, (lerp(-.9, -1.5, u), lerp(-6.4, -7.4, u), 5.2), (lerp(.1, .3, u), 4, 5.2), 25)
def two_chairs(lt, D, t):    # Two empty chairs; one slides in behind his knees, he sits, new glass drops
    hall(1.05); L = _table2(t); a = .62; u = min(1, lt / a); c = REG['chair9'][0]; s = ease((lt - a + .06) / .16); x, y = SEAT[7]; rz = -(X90 - .62); c.location = (2.0 + 1.5 * (1 - u) ** 2, 1.55 + 2.2 * (1 - u) ** 2, fz(1.6)); c.rotation_euler = (0, 0, -.25); k = who('sam9'); k.place(1.95, 1.35, fz(1.35), -.25)
    if lt < a - .06: k.pose('Idle_Loop', t)
    else: k.pose('Sitting_Idle_Loop', t)
    k.face(blink=0, mood='shock' if lt < a else 'terror', mouth='o', look=(.5 if lt < a else 0, 0))
    if lt >= a - .06: seat(k, fz(1.5) + 2.6 - 1.05 * s)
    b = 1.18; g = max(0, 1 - (lt - b + .22) / .22); o = glasspane(lt > b - .22, .14); o.location = (0, 0, 9.6 * g); h = V3(1.95, 1.35, fz(1.35) + 2.6); light(0, h + V3(-2.4, -4.6, 2.5), h, 420, '#fff0dc', 3); cam_at(cam, V3(1.1, -7.4 - .5 * ease((lt - .9) / .4), 5.0) + hit(t, t - lt + b, .30, 8), (1.35, 1.5, 4.2), 24)
def nine8(lt, D, t):         # My badge said nine. Then it said eight
    look('mus', .9); need('coatbg', lambda: [rbox('cbg', 9, .5, 14, .2, fabric('sam9_coat', '#2b58c8', .7, 130, .2)), P(rbox('cst', .7, .1, 14, .05, mat('sam9_leather', '#5a3420', .5)), joint('cj2', None, (0, 0, 0)), (-1.6, -.30, 0), (0, -.62, 0))][0]); u = ease((lt - (S_(39) + .28 - t + lt)) / .42); bigbadge((.12, -.75, .1), u, 1.0, (0, 0, .03 * math.sin(t * 3))); light(0, (-3, -6, 3), (0, 0, 0), 420, '#fff0dc', 2.5); light(1, (4, -2, 3), (0, 0, 0), 260, '#7a9cff', 2); light(2, (-1.5 + 2.4 * lt / D, -4, .8), (0, -.8, 0), 60, '#ffffff', .6); cam_at(cam, (.0, -6.6 + .9 * ease(lt / D), .15), (.05, 0, 0), 34); GL.inputs['Strength'].default_value = .15
# ---------------------------------------------------------------- 21..23: the next night
def gghost(t, x=0., **f): g = who('gghost'); g.place(x, NINE[1] - .3, fz(NINE[1]) - .55, 0); g.pose('Idle_Loop', t); g.face(**({'blink': 0., 'look': (0, 0), 'mouth': 'closed', 'mood': 'calm'} | f)); return g
def _samseat(t, up=0., **f):   # Sam in the eighth chair
    k = painted(who('sam8')); x, y = SEAT[7]; k.place(x, y, 0, -(X90 - .62)); k.pose('Sitting_Idle_Loop', t); k.face(**({'blink': blink(t, 4), 'look': (0, 0), 'mouth': 'small', 'mood': 'terror'} | f)); seat(k, fz(y) + 1.5); return k
def new_guard(lt, D, t):     # out through the glass, from Sam's chair: a big cheerful man on the star
    hall(1.2, door=True); glasspane(True, .05); inroom(); k = painted(who('sam8')); k.place(-1.0, 1.0, fz(1.0) - .1, -.05); k.pose('Idle_Loop', t); k.face(mood='shock', mouth='small', blink=0, look=(0, 0)); g = stand(who('guard'), 0, -10.6 + 1.6 * ease(lt / .9), PI, 'Walk_Loop' if lt < .8 else 'Idle_Loop', t, mood='calm', mouth='grin'); light(0, (-1, -4.0, 7), (0, -9, 3), 1000, '#ffe6c0', 3); light(1, (0, -20, 8), (0, -27, 5), 900, '#ffd8a0', 4); cam_at(cam, (.45, 5.6, 7.0), (.05, -6, 3.7), 22 + 3 * ease(lt / D))
def nine_people(lt, D, t):   # Nine people. Nine chairs: he points along the table
    hall(1.2, door=True); k = stand(who('guard'), 0, -8.8, PI, t=t, mood='calm', mouth=talk(t, 'G', 'grin'), look=(round(-.7 + 1.4 * min(1, lt / D), 1), 0)); a = -.8 + 1.6 * lt / D; arm(k, 'R', (-.25 + .1 * a, .85, -.1), (.30 + .55 * a, .9, .22 + .10 * math.sin(lt * 18))); k.add_rot('head', y=-.25 * a); h = H(k); light(0, h + V3(-2, 4.6, 1.8), h, 420, '#fff0dc', 3); light(1, h + V3(3, -2.6, 2), h, 460, '#7a9cff', 2); light(2, (0, -20, 8), (0, -27, 5), 900, '#ffd8a0', 4); cam_at(cam, h + V3(.1, 6.4 - .2 * lt, -.05), h - UP * .50, 33)
def nine_chairs(lt, D, t):   # numbers over the heads; Sam is number eight
    hall(1.05); glasspane(True, .08); _table2(t); w = math.sin(t * 24); k = _samseat(t, mouth='scream', mood='terror'); k.root.location.z += .55; arm(k, 'R', (-.55, .3, .75), (.1 + .2 * w, .3, .95)); arm(k, 'L', (.55, .3, .75), (-.1 + .2 * w, .3, .95)); gghost(t, mouth='grin'); u = ease(lt / D); cam_at(cam, (lerp(-.8, .8, u), -12.6, 6.4), (0, 2.5, 5.75), 22.5); S = seats()
    for j, i in enumerate((0, 1, 2, 3, 7, 6, 5, 4, 8)): numpop(j + 1, S[i] + (UP * .75 if i == 7 else V3(0, 0, 0)), (lt - .04 - j * .085) / .14)
def g_easy(lt, D, t):        # Easy.
    hall(1.2, door=True); k = stand(who('guard'), 0, -8.8, PI, t=t, mood='closed', mouth=talk(t, 'G', 'grin')); arm(k, 'R', (-.75, .15, -.62), (.85, .25, -.35)); arm(k, 'L', (.75, .15, -.62), (-.85, .25, -.35)); k.add_rot('head', x=-.08, z=.06); h = H(k); light(0, h + V3(-2, 4.6, 1.8), h, 400, '#fff0dc', 3); light(1, h + V3(3, -2.6, 2), h, 460, '#7a9cff', 2); cam_at(cam, h + V3(-.1, 5.6 - .3 * lt, -.05), h - UP * .34, 34)
def bang(lt, D, t):          # Sam bangs on the inside of the glass. No sound comes out
    hall(1.05); glasspane(True, .12); _table2(t, SEVEN); q = math.sin(lt * 17); k = painted(who('sam8')); k.place(0, .62, fz(.6) - .1, 0); k.pose('Idle_Loop', t); k.face(blink=0, mood='terror', mouth='scream' if (lt * 2.7) % 1 < .7 else 'open', look=(0, 0)); arm(k, 'R', (-.5, .55, .35 + .15 * q), (.05, .55 + .25 * max(0, q), .85)); arm(k, 'L', (.5, .55, .35 - .15 * q), (-.05, .55 + .25 * max(0, -q), .85)); h = H(k); light(0, h + V3(-2.2, -5, 2), h, 420, '#fff0dc', 3); cam_at(cam, h + V3(.2, -7.4 + .5 * lt, .0) + V3(0, 0, .01 * q), h - UP * .35, 30)
def eight_of_us(lt, D, t):   # the guard's own reflection settles on the ninth chair: 9
    hall(1.05); glasspane(True, .05); _table2(t); _samseat(t, mouth='o'); u = ease(lt / D); x = 1.7 * (1 - ease(lt / .45)); g = gghost(t, x, mouth='grin', mood='closed' if lt > 1.0 else 'calm'); light(3, (0, 6.5, 10.2), (0, 11, 7), 200, '#fff0c0', 1.2); cam_at(cam, (0, lerp(-7.5, -3.4, u), 6.9), (0, 10.6, 7.15), 32); numpop(9, H(g) - UP * .25, (lt - .55) / .16, 1.1, '#ff5a3a', 1.35)
def cover_shot(lt=0, D=1, t=1.):   # they got out: the row of guards behind a terrified Sam
    hall(1.15); inroom(); k = stand(sam(), 0, -11.2, .04, 'Sprint_Loop', .3, mood='terror', mouth='scream', look=(0, 0)); arm(k, 'R', (-.75, .35, .1), (.35, .35, .9)); arm(k, 'L', (.75, .35, .1), (-.35, .35, .9))
    for n, x, dy in ROW: g_(n, x * 1.12, -7.4 + dy, 0, 'Sprint_Loop', t, mood='cocky', mouth='laugh')
    h = H(k); two_light(h, 460, 560); light(2, (0, -11, 7), (0, -7, 3), 560, '#ffd8a0', 3); cam_at(cam, (0, -17.6, 2.9), (0, -6, 4.5), 25); cam.data.shift_y = -.085   # the faces sit above the title

SH = [(0, climb), (W0(1), grip), (S_(1) + 1.02, march), (W0(2), boss_says), (S_(2) + 1.16, all_turn), (W0(3) - .05, run_hall), (W0(4), crash_), (S_(4) + .62, boots_run), (W0(5), rat1), (S_(5) + .46, rat2), (S_(5) + .98, rat3), (S_(5) + 1.46, rat4), (W0(7), by_me), (W0(8), gal_wide), (S_(8) + 1.55, gal_close), (W0(9), snow3), (W0(10), sea2), (W0(11), lunch), (S_(11) + 1.22, old_one),
      (W0(12), hide), (W0(13), shh), (W0(14), last_tuesday), (W0(15), keeps), (W0(16), yourself), (W0(17), belong), (W0(18), too_loud), (S_(18) + .98, six_heads), (W0(19), another), (W0(20), six_behind), (W0(21), the_kick), (S_(21) + 1.28, domino1), (S_(21) + 2.14, domino2), (W0(22), door5), (W0(23), funny), (W0(24), only_four), (W0(25), you_first),
      (W0(26), sunrise), (W0(27), a_street), (W0(28), flowers), (W0(29), out_), (W0(30), nobody), (W0(31), pigeon_), (W0(32), touch), (W0(33), fingers), (W0(34), sorry), (W0(35), goes_free), (W0(36), behind_me), (W0(37), two_chairs), (W0(38), nine8), (W0(40), new_guard), (W0(41), nine_people), (W0(42), nine_chairs), (W0(43), g_easy), (W0(44) - .05, bang), (E_(44) + .06, eight_of_us)]
SH = [(round(s * FPS) / FPS, f) for s, f in SH]
clear = nw.clear9
def shot_at(t):
    k = max(i for i in range(len(SH)) if SH[i][0] <= t + 1e-6); return k, SH[k][0], SH[k + 1][0] if k + 1 < len(SH) else DUR
def frame(f):
    t = f / FPS; k, t0, t1 = shot_at(t); clear(); SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k
if __name__ == '__main__':
    import shrun; shrun.run(globals())
