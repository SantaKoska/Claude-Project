# THE HUNDRED-YEAR RACE, Part 1 ("Never look back"): every shot is timed to build/race1/timing.json.
#   python3 tools/blender/race01.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> | cover <out>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import raceworld as rw; from raceworld import *
globals().update({k: v for k, v in vars(rw).items() if not k.startswith('__')}); globals().update(load_story('race', 1))
K_ = lambda t, r='closed': talk(t, 'K', r)
N_ = lambda t, r='closed': talk(t, 'F', r)
def sun3(k, a=320, b=300, c=260): day(H(k), a, b, c)
# ---------------------------------------------------------------- 0..1
def hook(lt, D, t):          # straight at us; behind her it is far too bright
    place('meadow', t, 1.1, sky='rhaze'); skyfade(0, .9); ez(ink=0.); zone(back=16); u = ease(lt / D); k = kit(t, mouth=K_(t, 'small'), mood='determined', look=(0, 0)); k.add_rot('head', x=-.05); dust(t); sun3(k, 420, 420, 300); rcam(t, (lerp(1.5, .7, u), lerp(-5.0, -6.6, u), lerp(1.25, 2.2, u)), (.12, 0, lerp(2.75, 2.95, u)), lerp(27, 34, u), .07)
def hook2(lt, D, t):         # from the side: her eyes want to go back
    place('meadow', t, 1.1, sky='rhaze'); skyfade(0, .9); ez(ink=0.); zone(back=16); u = ease(lt / D); k = kit(t, mouth=K_(t, 'small'), mood='shock' if u > .5 else 'determined', look=(lerp(0, .9, ease(min(1, u * 1.6))), 0)); k.add_rot('head', y=.34 * u, x=-.12); h = hs(k); light(0, h + V3(4, -4, 2), h, 380, '#fff0dc', 3); light(1, h + V3(-3, 3, 2), h, 420, '#b8ccf0', 2); light(2, h + V3(3, 4, 2), h, 240, '#ffd8a0', 2); rcam(t, h + V3(lerp(4.6, 3.9, u), lerp(-3.3, -2.9, u), .05), h + V3(.05, .15, -.28), lerp(31, 36, u), .05)
def today(lt, D, t):         # Today I did
    place('meadow', t, 1.15, sky='rhaze'); skyfade(0, 1.); ez(ink=0.); zone(back=12); u = ease(min(1, lt / .42)); k = kit(t, rz=1.1 * u, mouth='open' if u > .6 else 'small', mood='terror' if u > .55 else 'shock', look=(.5 * u, 0)); k.add_rot('head', y=.60 * u, x=-.1); tails(k, t, 1., (-1.2, .5, .3)); h = hs(k); light(0, h + V3(4, 2.5, 2), h, 520, '#ffffff', 3); light(1, h + V3(-3, -3, 2), h, 200, '#b8ccf0', 2); rcam(t, h + V3(3.9, lerp(-1.2, 1.5, u), .1), h + V3(0, .1, -.2), 36 + 10 * ease(lt / D), .04)
# ---------------------------------------------------------------- 2..8
def morning(lt, D, t):       # THAT MORNING: a road at sunrise, one small dot
    place('meadow', lt, 1., v=3.); u = ease(lt / D); k = kit(t, n='finn', y=34 - 5 * u); light(0, (-9, -12, 8), (0, 6, 2), 900, '#ffc890', 6); cam_at(cam, V3(1.8, -11, lerp(1.0, 1.9, u)), V3(0, 20, 3.6), 30, 0, None, 5.6)
def longest(lt, D, t):       # the longest race in the world: a crane up over him
    place('meadow', t, 1.05); u = ease(lt / D); k = kit(t, n='finn'); dust(t); sun3(k, 360, 300, 300); rcam(t, (lerp(-3.2, -5.5, u), lerp(-7, -13, u), lerp(1.2, 11, u)), (0, lerp(0, 3, u), lerp(2.8, 1.4, u)), lerp(34, 27, u), .05)
def _gen(lt, D, t, n, pl, sky=None):       # one generation: the same picture every time
    place(pl, t, 1., sky=sky); u = lt / D; k = kit(t, n=n, mood='calm' if n != 'finn' else 'cocky', mouth='laugh' if n in ('finn', 'mum') else 'small'); k.add_rot('head', x=-.12, y=.12); dust(t); h = hs(k); light(0, h + V3(3, -5, 2), h, 420, '#fff0dc', 3); light(1, h + V3(-3, 3, 2.2), h, 340, '#b8ccf0', 2); light(2, h + V3(3, 3.5, 2), h, 260, '#ffd8a0', 2); rcam(t, h + V3(lerp(5.6, 5.1, u), lerp(-5.2, -4.8, u), -.55), h + V3(.25, .35, -.55), 30, .05)
def g1(lt, D, t): _gen(lt, D, t, 'ggma', 'meadow', 'rhaze')
def g2(lt, D, t): _gen(lt, D, t, 'grandpa', 'corn')
def g3(lt, D, t): _gen(lt, D, t, 'mum', 'wedding')
def g4(lt, D, t): _gen(lt, D, t, 'finn', 'meadow', 'rday')
def words_(lt, D, t, near=0):
    """the torch very close: something is scratched into the metal, but it shakes too much"""
    place('meadow', t, 1.0); bigtorch(t, V3(0, 0, 3) + shake(t, .05, 9), (.10 * math.sin(t * 13), .12 * math.sin(t * 11), 0), (1.5 if near else .9) * math.sin(t * (10 if near else 6))); light(0, (-3, -4, 5), (0, 0, 3.2), 170, '#fff0dc', 2); light(1, (3, 2, 4), (0, 0, 3.2), 200, '#a8c8ff', 1.5); light(2, (1.5, -2.5, 4.9), (0, 0, 3.4), 30, '#ffb040', .6)
def who_racing(lt, D, t): words_(lt, D, t); u = ease(lt / D); rcam(t, (.9, lerp(-3.9, -3.0, u), 3.15), (0, 0, lerp(3.75, 3.5, u)), 40, .03, 2.8)
def what_prize(lt, D, t): words_(lt, D, t, 1); u = ease(lt / D); rcam(t, (-.5, lerp(-2.0, -1.55, u), 3.35), (0, 0, 3.42), 44, .05, 2.8, .12)
# ---------------------------------------------------------------- 9..16
def roadside(lt, D, t):      # Kit ties her shoes on a milestone; a dot is coming
    place('meadow', 0, 1., y0=5.); u = ease(lt / D); need('stone', _stone); k = at('kit', 2.5, 0, .35, 'Sitting_Idle_Loop', t, mood='calm', look=(.3, -.5)); seat(k, 1.45); k.add_rot('head', x=.34); arm(k, 'L', (.1, .7, -.8), (-.1, .75, -.75)); arm(k, 'R', (-.1, .7, -.8), (.1, .75, -.75)); tails(k, t, .12); f = kit(t, n='finn', y=46 - 9 * lt, x=-.6); sun3(k, 340, 320, 300); cam_at(cam, V3(lerp(.2, .7, u), -7.8, 2.3), V3(1.75, 1, 2.35), 29, 0, None, 3.2)
def _stone(): r = grp('stone'); box(r, (1.7, 1.2, 1.25), (2.5, .15, .6), mat('r_stn', '#c8bca8', .9), .2); P(text('12', .8, mat('scrm', '#4a2a12', .8), .02), r, (2.5, -.46, .62), (X90, 0, 0)); return drawn(r)
def bday(lt, D, t):          # Happy birthday to me: she looks up, he is almost here
    place('meadow', 0, 1., y0=5.); u = ease(lt / D); k = at('kit', 1.2, 0, .10, 'Idle_Loop', t, mood='calm', mouth='laugh' if lt > .5 else 'small', look=(0, .1)); k.add_rot('head', y=-.1, z=.06); tails(k, t, .25); f = kit(t, n='finn', y=17 - 11 * lt, x=-1.5, mouth='laugh', mood='shock'); sun3(k, 340, 320, 300); cam_at(cam, V3(lerp(.9, .6, u), -6.2, 3.0), V3(.62, 0, 2.85), lerp(34, 37, u), 0, None, 2.6)
def _pair(t, gapx=1.05, one=1.5, **f):
    """side by side at full speed with one torch between them"""
    a = run('kit', t, gapx, 0, 0, mood='shock', mouth='open', look=(.5, .1), **{}); b = run('finn', t + .17, -gapx, .1, 0, mood='determined', mouth=N_(t, 'small'), look=(-.3, 0)); tails(a, t); tails(b, t + .4); arm(b, 'L', (.75, .55, -.1), (.7, .5, .45)); p = hand(b, 'L'); torch('finn', p + UP * .05, (.15, .1, 0), t); reach(a, 'R', p + V3(.10, 0, .32), (-.2, -.3, -1)); dust(t, .6, 0); return a, b, p
def lefthand(lt, D, t): place('meadow', t, 1.05); a, b, p = _pair(t); sun3(a, 420, 320, 300); u = lt / D; rcam(t, (lerp(-.6, .2, u), -8.2, 2.0), (0, 0, 2.9), 33, .07)
def hands(lt, D, t):         # two hands, one torch, sparks
    place('meadow', t, 1.05); a, b, p = _pair(t); spark(t, p + UP * .3, t - lt % .45, 'a'); light(0, p + V3(-2, -3.5, 1.5), p, 190, '#fff0dc', 2); light(1, p + V3(2.5, 2, 1.5), p, 200, '#a8c8ff', 1.5); rcam(t, p + V3(lerp(.5, -.2, lt / D), -4.3, .5), p + V3(.12, 0, .15), 36, .08)
def andkit(lt, D, t): place('meadow', t, 1.05); a, b, p = _pair(t); b.face(mood='sad', mouth=N_(t, 'small'), look=(-.7, -.1), blink=0); b.add_rot('head', y=.35); h = H(b); day(h, 380, 320, 300); rcam(t, h + V3(1.2, -3.9, .1), h + V3(.18, 0, -.28), 42, .05)
def never(lt, D, t):         # Never look back!
    place('meadow', t, 1.05); a, b, p = _pair(t); u = back(lt / .3); b.face(mood='angry' if lt < .9 else 'sad', mouth=N_(t, 'small'), look=(-.4, 0), blink=0); b.add_rot('head', y=.25, x=-.06); h = H(b); day(h, 420, 320, 300); rcam(t, h + V3(.9, lerp(-3.9, -2.9, u), -.15), h + V3(.08, 0, -.2), 40, .05 if lt > .9 else .10, 2.4, -.08)
def why(lt, D, t): place('meadow', t, 1.05); a, b, p = _pair(t); a.face(mood='shock', mouth=K_(t, 'small'), look=(.7, .1), blink=0); a.add_rot('head', y=-.38); h = H(a); day(h, 380, 320, 300); rcam(t, h + V3(-1.0, -3.7, .0), h + V3(0, 0, -.22), 42, .05)
def justrun(lt, D, t):       # he lets go and stays behind. She does not see it
    place('meadow', t, 1.05); u = ease(lt / D); fy = 1.5 + 9.5 * max(0, lt - .25) ** 1.4; k = kit(t, x=.9, y=-.2 - .8 * u, mood='determined', mouth='open'); f = at('finn', -1.0, fy, .12, 'Idle_Loop', t, mood='teary' if lt > .5 else 'shock', mouth=N_(t, 'laugh' if lt > .8 else 'small'), look=(-.2, 0)); tails(f, t, .6 * (1 - u)); f.add_rot('spine', x=.42 * u) if 0 else None; [arm(f, s, (q * .12, .55, -.8), (-q * .1, .4, -.9)) for s, q in (('L', 1), ('R', -1))]; sun3(k, 360, 320, 300); light(3, (-2.5, fy - 4, 5), (-1, fy, 3), 260, '#fff0dc', 2); rcam(t, (-1.0, -7.9, 2.5), (.05, 2, 2.85), 30, .05, 4.)
# ---------------------------------------------------------------- 17..21
def soiran(lt, D, t): place('meadow', t, 1.1, sky='rday'); u = back(lt / .4); k = kit(t, mouth='open'); dust(t, k=1.3); sun3(k, 420, 320, 300); rcam(t, (-.9, lerp(-9.5, -5.6, u), 1.1), (0, 0, 2.7), 27, .10)
def corn(lt, D, t):          # through the corn: the camera is inside it
    place('corn', t, 1.); u = lt / D; k = kit(t, mouth='laugh', mood='calm'); sun3(k, 420, 300, 300); rcam(t, (lerp(-5.2, -4.6, u), lerp(-4.4, -3.2, u), 2.3), (0, 0, 2.8), 30, .08, 2.)
def storm(lt, D, t):         # through a storm
    f = 1.9 if .18 < lt < .30 or .36 < lt < .42 else 0; place('storm', t, 1. + .5 * f); k = kit(t, mouth='open', mood='determined'); h = H(k); warmface(k, 90); light(0, h + V3(-3, -5, 3), h, 420 + 500 * f, '#c8d8ff', 3); light(1, h + V3(3, 3, 3), h, 420 + 900 * f, '#a0c0ff', 2); u = lt / D; rcam(t, (lerp(2.4, 1.7, u), -6.0, 1.3), (0, 0, 2.95), 29, .14, 2.8, .10)
def wedding(lt, D, t):       # through the middle of a wedding
    place('wedding', t, 1.05); u = lt / D; k = kit(t, mouth='open', mood='shock', look=(.3, 0)); j = ease(min(1, max(0, lt - .15) / .4)); folk(21, 1.9 + 1.5 * j, 1.8 + 7 * lt, .6, t, 'beg', mood='shock', mouth='open', kind='bride'); folk(22, -1.9 - 1.5 * j, 1.5 + 7 * lt, -.6, t, 'beg', mood='shock', mouth='open', kind='groom'); need('petal', lambda: Burst(mat('petm', '#ff9ac0', .8), 90, 4, (.06, .16))).set(V3(0, .5, 2.2), lt + .1, 7, 6, 0); sun3(k, 420, 320, 300); rcam(t, (lerp(-1.5, -.6, u), lerp(-6.0, -7.4, u), 2.2), (0, .6, 2.6), 29, .10)
def sorry(lt, D, t):         # she is wearing the veil
    place('wedding', t, 1.05); k = kit(t, mouth=K_(t, 'small'), mood='sad', look=(.2, .1)); h = H(k); veil(h, t); day(h, 400, 320, 300); rcam(t, h + V3(.5, -4.4, -.1), h + V3(-.15, 0, -.12), 34, .06)
def _veil(): r = grp('veil'); m = mat('veilw', '#ffffff', .9, alpha=.82); VL[:] = [P(rbox('vl', .035, 1.15 - .05 * i, .40, .015, m, 2), r, (0, 0, 0)) for i in range(7)]; [ball(r, (.34 * math.cos(a), .32 * math.sin(a), 0), .12, mat('vf%d' % (i % 2), ('#ffffff', '#ff8ab0')[i % 2], .8), 'wr') for i, a in enumerate(np.linspace(0, math.tau, 14, endpoint=False))]; VL.append(r); return r
VL = []
def veil(h, t):              # a white cloth streaming from the crown, and a ring of flowers
    need('veil', _veil); r = VL[-1]; q = h + V3(-.25, .25, .30); [setattr(o, 'location', (o.location.x, o.location.y, 0)) for o in r.children if o.name.startswith('wr')]
    for o in r.children:
        if o.name.startswith('wr'): a = o.location.xy; o.location = h + V3(a.x / 1., a.y, .52) if a.length < 2 and o.get('b') is None else h + V3(o['b'][0], o['b'][1], .52); o['b'] = o.get('b') or (a.x * 1.45, a.y * 1.45)
    for i, o in enumerate(VL[:-1]): d = V3(-.85, .55, .10 - .05 * i + .30 * math.sin(t * 10 - i * .8)).normalized(); q2 = q + d * .36; o.location = (q + q2) / 2; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); q = q2
# ---------------------------------------------------------------- 22..29
def town1(lt, D, t):         # every town was already cheering
    place('town', t, 1.05); u = ease(lt / D); k = kit(t, mood='shock', mouth='laugh'); crowd(t, 20, lambda i: ('cheer', 'wave', 'cheer', 'clap')[i % 4]); confetti(t); day(H(k), 420, 320, 320); rcam(t, (lerp(3.4, 1.2, u), lerp(-8.5, -10.5, u), lerp(6.4, 3.4, u)), (0, lerp(3, 1.2, u), lerp(2.4, 3.0, u)), 27, .05, 4)
def drums(lt, D, t): place('town', 4 + lt, 1.05, v=5); [folk(20 + i, (i - 1) * 2.1, 2 + .5 * (i % 2), 0, t + i * .05, 'drum', kind='drum', mouth='laugh') for i in range(3)]; confetti(t); day(V3(0, 1, 3), 480, 320, 300); cam_at(cam, V3(-.9, -4.4 + lt, 1.7) + hit(t, t - (lt % .21), .03), V3(0, 2, 2.3), 27, .05, None, 3)
def flags(lt, D, t): place('town', 8 + lt, 1.05, v=10); confetti(t, 1.2); cam_at(cam, V3(1.4, -3, 1.9), V3(0, 7, 9.4), 24, -.10 + .1 * lt, None, 5); light(0, (-3, -3, 9), (0, 6, 9), 700, '#fff0dc', 5)
def bcake(lt, D, t): place('town', 4, 1.05); u = ease(lt / D); cake(0, 0, t, 10, 1.); folk(3, -2.9, 2.0, .4, t, 'clap', mouth='laugh'); folk(4, 2.9, 2.2, -.4, t, 'cheer', mouth='laugh'); light(0, (-3, -5, 6), (0, 0, 3.4), 430, '#fff0dc', 3); light(1, (3, 3, 6), (0, 0, 3.4), 400, '#b8ccff', 2); light(2, (0, -1.2, 5.2), (0, 0, 3.4), 26, '#ffb040', .8); cam_at(cam, V3(lerp(1.6, -.4, u), lerp(-5.9, -5.0, u), 4.5), V3(0, 0, 3.72), 32, 0, None, 2.6)
def dontstop1(lt, D, t):     # her own eyes: arms on both sides
    place('town', t, 1.05); crowd(t, 22, 'cheer', 1.45, 1.15, mood='shock', mouth='open', face=-.55, shift=.10); confetti(t); day(V3(0, 2, 3), 420, 320, 300); rcam(t, (0, -6.8, 2.7), (0, 4, 2.7), 24, .10, 4)
def dontstop2(lt, D, t): place('town', t, 1.05); [folk(q, (i - 1.5) * 1.35, 1.4 + .8 * (i % 2), 0, t + i, 'beg', mood='shock', mouth='open' if venv(t) > .05 else 'small') for i, q in enumerate((6, 9, 2, 13))]; day(V3(0, 1, 3), 480, 320, 300); cam_at(cam, V3(.2, -5.4 + .8 * lt, 3.0) + shake(t, .04, 5), V3(0, 1.5, 2.75), 30, 0, None, 2.8)
def highfive(lt, D, t):      # a high five in passing
    place('town', t, 1.05); k = kit(t, mouth='laugh', mood='calm', look=(.5, .1)); crowd(t, 18, 'cheer', 4.2, mouth='laugh'); y = -3.4 + 7.5 * lt; f = folk(8, -2.25, y, PI - 1.1, t, 'wave', mouth='laugh'); arm(k, 'R', (-.75, .2, .35), (-.75, .2, .7)); p = hand(k, 'R'); spark(t, p, t - lt + .42, 'b', 4) if lt > .42 else None; confetti(t); sun3(k, 420, 320, 300); rcam(t, (-.9, -7.6, 2.6), (-.5, 0, 2.95), 31, .06)
def nice(lt, D, t): place('town', t, 1.05); k = kit(t, mouth='laugh', mood='calm', look=(-.3, .2)); k.add_rot('head', z=.08, x=-.06); crowd(t, 18, 'cheer', 3.9, mouth='laugh'); confetti(t, 1.2); h = H(k); day(h, 400, 320, 320); u = ease(lt / D); rcam(t, h + V3(lerp(-1.5, -.6, u), lerp(-4.4, -3.9, u), .1), h + V3(0, 0, -.3), 38, .05)
# ---------------------------------------------------------------- 30..37
def lace(lt, D, t):          # the shoelace
    place('town', t, 1.05, v=11); k = kit(t, tr=True); b = k.cur.arm.matrix_world @ k.cur.bone('ftL').tail; r = need('lace', _lace); bpy.context.view_layer.update(); p = k.cur.arm.matrix_world @ ((k.cur.bone('ftL').head + k.cur.bone('ftL').tail) / 2)
    for j, sg in enumerate(r['L'] if 0 else LC):
        q = p + V3(.10 * (j * 2 - 1), 0, .16)
        for i, o in enumerate(sg): d = V3((j * 2 - 1) * (.5 + .4 * math.sin(t * 14 + i)), .9, .5 * math.sin(t * 19 - i * .9 + j)).normalized(); q2 = q + d * .17; o.location = (q + q2) / 2; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); q = q2
    dust(t); light(0, (-2.5, -4, 3), (0, 0, .8), 330, '#fff0dc', 2.5); light(1, (3, 2, 2.5), (0, 0, .8), 260, '#b8ccff', 2); u = ease(lt / D); rcam(t, (lerp(-2.6, -1.9, u), lerp(-3.4, -2.9, u), .75), (.1, .2, .95), 34, .05, 2.6, 0, .03)
LC = []
def _lace(): r = grp('lace'); m = mat('lacem', '#ff4a5a', .7); LC[:] = [[P(rbox('lc', .055, .055, .20, .02, m, 2), r, (0, 0, 0)) for _ in range(6)] for _ in range(2)]; return r
def slowed(lt, D, t):        # I slowed down. Just a little: the flame gets small, the last house goes white
    u = ease(min(1, lt / 1.4)); place('town', t * .55, 1.05); w = lt * lerp(1., .55, u); k = kit(t - lt + w, flame=lerp(1., .34, u), mood='calm', mouth='small', look=(0, -.5), wind=lerp(1, .5, u), clip='Jog_Fwd_Loop'); k.add_rot('head', x=.18 * u); crowd(t, 14, 'cheer', 4.1, a=lambda i, y: 1 - .9 * u * smooth(max(0, min(1, (y - 2) / 6)))); ez(ink=.9); zone(back=lerp(34, 11, u)); skyfade(0, .8 * u); sun3(k, 380, 320, 300); rcam(t, (lerp(1.9, 1.2, u), lerp(-7.4, -6.6, u), 2.4), (.2, 1, 2.8), 31, .04, 5)
def quiet_(lt, D, t):        # a drummer looks at his hands
    place('town', 4, 1.05); u = ease(lt / D); zone(back=lerp(9, 2.2, u), amp=2.4); skyfade(.1, .9); a = lerp(.95, .48, u); f = folk(20, 0, 0, 0, t, 'look', 'sad', 'small', a=a, kind='drum'); folk(24, 2.4, 2.4, -.1, t, 'still', 'sad', 'small', a=a * .6, kind='drum'); folk(23, -2.3, 2.8, .1, t, 'still', 'sad', 'small', a=a * .4, kind='drum'); light(0, (-3, -5, 5), (0, 0, 2.6), 420, '#fff0dc', 3); light(1, (3, 3, 5), (0, 0, 2.6), 300, '#b8ccff', 2); cam_at(cam, V3(lerp(.9, .4, u), lerp(-5.9, -4.7, u), 3.1), V3(0, 0, 2.55), 33, 0, None, 2.6)
def _sleeve(lt, D, t, two=0):
    place('town', t * .25, 1.05); zone(back=6, amp=2.6); skyfade(0, .9); w = at('oldw', -1.15, .15, .95, 'Idle_Loop', t, mood='teary', mouth=talk(t, 'W', 'small'), look=(-.1, .2)); k = at('kit', .55, -.15, -.45, 'Idle_Loop', t, mood='shock', mouth='small', look=(-.5, .1)); k.add_rot('head', y=-.45); carry(k, t, 'L', .32, .6); p = V3(-.12, -.28, 2.02); reach(k, 'R', p + V3(.25, .05, .05), (-.3, -.4, -1)); reach(w, 'L', p, (.3, -.3, -1)); reach(w, 'R', p + V3(-.1, -.14, .05), (-.3, -.3, -1)); tails(k, t, .15); return w, k
def please(lt, D, t): w, k = _sleeve(lt, D, t); h = H(w); light(0, h + V3(1.5, -4.5, 1.6), h, 340, '#fff0dc', 2.5); light(1, h + V3(-3, 2.5, 2), h, 380, '#b8ccff', 2); cam_at(cam, h + V3(1.7, lerp(-3.4, -3.1, lt / D), .0), h + V3(.1, 0, -.25), 42, 0, None, 2.2)
def dontstopw(lt, D, t): w, k = _sleeve(lt, D, t, 1); day(V3(-.2, 0, 2.8), 400, 300, 300); cam_at(cam, V3(.1, lerp(-6.0, -5.2, lt / D), 2.7), V3(-.25, 0, 2.5), 33, 0, None, 2.6)
def notcheering(lt, D, t):   # every face, one after the other
    place('town', 4, 1.05); zone(back=5, amp=2.4); skyfade(.2, .9); F = (2, 7, 11, 4, 10); u = lt / D; [folk(q, i * 1.5, .25 * (i % 2), 0, t + i, 'still', 'sad', 'small', a=(1, .86, .8, .7, .62)[i]) for i, q in enumerate(F)]; x = lerp(-.2, 5.2, u); light(0, (x - 2, -4.5, 4.2), (x, 0, 2.9), 380, '#fff0dc', 2.5); light(1, (x + 3, 3, 5), (x, 0, 2.9), 300, '#b8ccff', 2); cam_at(cam, V3(x, -4.3, 2.7), V3(x + .25, 0, 2.5), 34, 0, None, 2.4)
def begging(lt, D, t):       # she was begging
    place('town', 4, 1.05); zone(back=7, amp=2.6); skyfade(.2, .95); u = ease(lt / D); [folk(q, (i % 4 - 1.5) * 1.55 + .4 * (i // 4), 1. + (i // 4) * 1.9, 0, t + i, 'beg', 'sad', 'open' if i % 2 else 'small', a=max(.15, .95 - .2 * (i // 4) - .07 * (i % 4) - .25 * u)) for i, q in enumerate((6, 1, 8, 3, 11, 14, 4, 9, 15, 12, 7, 10))]; day(V3(0, 0, 3), 460, 300, 300); cam_at(cam, V3(0, lerp(-5.0, -6.4, u), lerp(3.2, 4.6, u)), V3(0, 1.8, 2.6), 29, 0, None, 3.2)
# ---------------------------------------------------------------- 38..47
def faster(lt, D, t): place('town', t, 1.05); u = back(lt / .4); k = kit(t, flame=lerp(.4, 1.25, u), mood='determined', mouth='open', v=1.15); dust(t, k=1.4); crowd(t, 16, 'cheer', 4.1, mouth='laugh'); sun3(k, 440, 320, 300); rcam(t, (.9, lerp(-5.0, -6.6, u), 1.0), (0, 0, 2.7), 28, .12)
def nlights(k, a=150, b=420): h = H(k); light(0, h + V3(-3, -5, 2), h, a * 1.7, '#b8c8ff', 3); light(1, h + V3(3.2, 3, 2.4), h, b * 1.3, '#8aa4ff', 2); warmface(k, 70)
def thought(lt, D, t): place('night', t, 1.); k = kit(t, mood='sad', mouth='small', look=(.2, -.3)); k.add_rot('head', x=-.08, y=.1); nlights(k, 260); u = ease(lt / D); h = hs(k); rcam(t, h + V3(lerp(5.0, 4.4, u), -4.4, -.1), h + V3(.15, .2, -.35), 32, .05)
def nineyears(lt, D, t):     # very small in a very big night
    place('night', t, 1.); u = ease(lt / D); k = kit(t); nlights(k, 260, 500); moon(); cam_at(cam, V3(lerp(-15, -13, u), -7, lerp(2.2, 3.2, u)), V3(0, 2, 6.4), 26, 0, None, 8)
def moon(): r = need('moon', lambda: P(rbox('moon', 9, 1, 9, 2.6, glow('moonm', '#fff4d0', 1.25), 6), grp('mo'), (0, 0, 0)).parent); r.location = (62, 46, 47); r.rotation_euler = (.35, 0, -.55)
def thanks(lt, D, t): place('night', t, 1.); k = kit(t, mood='teary', mouth='small', look=(0, -.2)); nlights(k, 210, 460); h = H(k); u = ease(lt / D); rcam(t, h + V3(lerp(1.5, .8, u), lerp(-4.3, -3.6, u), -.05), h + V3(0, 0, -.22), 40, .04)
def wave_(lt, D, t):         # one little wave: her free hand comes up
    place('night', t, 1.05); k = kit(t, mood='calm', mouth='small', look=(-.5, 0)); u = ease(min(1, lt / .5)); arm(k, 'R', (lerp(-.2, -.75, u), -.25, lerp(-.8, .1, u)), (-.35, -.25, lerp(-.3, .95, u))); nlights(k, 200, 440); rcam(t, (-1.1, -5.6, 2.9), (-.25, 0, 2.95), 36, .05)
def what(lt, D, t): place('night', t, 1.05); k = kit(t, mood='calm', mouth='small', look=(-.95, 0)); k.add_rot('head', y=-.22 * ease(lt / D)); nlights(k, 210, 440); h = H(k); rcam(t, h + V3(-.5, lerp(-2.9, -2.5, lt / D), .05), h + V3(0, 0, -.02), 44, .03)
def lookback(lt, D, t):      # so I looked back: slow motion, and the white floods in
    u = ease(min(1, lt / (D * .72))); q = t - lt + lt * .32; place('night', q, 1. + .25 * u); skyfade(0, smooth(u)); zone(back=lerp(26, 9, u)); ez(ink=u); k = kit(q, rz=-1.9 * u, mood='shock' if u < .75 else 'terror', mouth='small' if u < .75 else 'open', look=(lerp(-.8, -.1, u), 0)); k.add_rot('head', y=-.55 * math.sin(PI * min(1, u * 1.1)) - .25 * u); tails(k, q * 2, 1., (math.sin(u * 2.4) * 1.3, 1.2 - 1.5 * u, .35 + .2 * math.sin(u * 3))); h = H(k); light(0, h + V3(-1, lerp(-5, 5, u), 2), h, lerp(200, 900, u), '#ffffff', 3); light(1, h + V3(3.2, -2, 2), h, 380, '#8aa4ff', 2); tlight('kit', 30); rcam(t, h + V3(lerp(-3.3, -4.0, u), lerp(-2.4, 1.1, u), .1), h + V3(0, 0, -.25), 38, .02, 2.2, 0, 0)
def _white(t, rz=PI, **f):
    place('void', 0, 1.); k = at('kit', 0, 0, rz, 'Jog_Fwd_Loop' if 0 else 'Idle_Loop', t, **({'mood': 'terror', 'mouth': 'open'} | f)); carry(k, t, 'L', .8, .7); tails(k, t, .25); return k
def notown(lt, D, t):        # behind her shoulder: paper, and footprints that stop ten steps away
    k = _white(t); prints(1.2, 12); u = ease(lt / D); light(0, (-3, -5, 6), (0, 0, 3), 200, '#fff0dc', 4); cam_at(cam, V3(lerp(1.9, 1.5, u), lerp(-5.4, -4.9, u), 4.4), V3(0, 7, .9), 27, 0, None, 5.6)
def noroad(lt, D, t):        # from high above: one girl, twelve footprints, nothing else
    k = _white(t); prints(1.2, 12); u = ease(lt / D); light(0, (-4, -4, 9), (0, 0, 2), 260, '#fff0dc', 4); cam_at(cam, V3(lerp(3.2, 4.0, u), lerp(-5, -4, u), lerp(17, 20, u)), V3(-.9, 4.4, 0), 28, .12, None, None)
def nosky(lt, D, t): k = _white(t, 0., look=(0, .6)); k.add_rot('head', x=-.35); day(H(k), 110, 110, 60); u = ease(lt / D); cam_at(cam, V3(.5, lerp(-4.6, -5.6, u), 1.0), V3(0, 0, 3.15), 34, 0, None, 2.4)
def nofinn(lt, D, t): k = _white(t, 0., mood='teary', mouth='small', look=(0, .1)); u = ease(min(1, lt / D)); day(H(k), 120, 120, 60); cam_at(cam, V3(0, lerp(-6.5, -25, u ** .8), lerp(3.0, 5.5, u)), V3(0, 0, lerp(2.7, 1.2, u)), 33, 0, None, 4)
def cover_shot(): hook2(1.0, 1.95, 2.4)
SH = [(0, hook), (1.42, hook2), (W0(1), today), (E_(1) + .12, morning), (W0(2), longest), (W0(3), g1), (W0(4), g2), (W0(5), g3), (W0(6), g4), (W0(7), who_racing), (W0(8), what_prize), (W0(9) - .1, roadside), (W0(10), bday), (W0(11), lefthand), (W0(12), hands), (W0(13), andkit), (W0(14), never), (W0(15), why), (W0(16), justrun), (W0(17), soiran), (W0(18), corn), (W0(19), storm), (W0(20), wedding), (W0(21), sorry), (W0(22), town1), (W0(23), drums), (W0(24), flags), (W0(25), bcake), (W0(26), dontstop1), (W0(27), dontstop2), (W0(28), highfive), (W0(29), nice), (W0(30), lace), (W0(31), slowed), (W0(33), quiet_), (W0(34), please), (W0(35), dontstopw), (W0(36), notcheering), (W0(37), begging), (W0(38), faster), (W0(39), thought), (W0(40), nineyears), (WD(40, 6) - .05, thanks), (W0(41), wave_), (W0(42), what), (W0(43), lookback), (W0(44), notown), (W0(45), noroad), (W0(46), nosky), (W0(47), nofinn)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
