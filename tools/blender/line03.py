# THE QUEUE, Part 3 ("One shoe"): every shot is timed to build/line3/timing.json.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lineworld as lw; from lineworld import *
globals().update({k: v for k, v in vars(lw).items() if not k.startswith('__')}); globals().update(load_story('line', 3))
B_ = lambda t, r='closed': talk(t, 'B', r)
def bo(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('bo', x, y, rz, clip, t, **({'mouth': B_(t), 'mood': 'calm'} | f))
def oldm(t, x=.15, y=-2.1, rz=.05, **f): k = at('oldy', x, y, rz, 'Sitting_Idle_Loop', t, **({'mood': 'calm', 'mouth': talk(t, 'O'), 'look': (0, 0)} | f)); seat(k, .62); return k
def gd(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('gdad', x, y, rz, clip, t, **({'mouth': talk(t, 'G'), 'mood': 'calm'} | f))
c_ = lambda d: V3(d[0], -d[1], d[2])
# ---------------------------------------------------------------- 0..1
def hook(lt, D, t):          # his face, and behind him, as thin as a thread, ten thousand people
    middle(t, 1.05, people=True); tall(); y = -26.; z = gz(0, y); u = ease(lt / D); k = bo(t, 0, y, 0, mood='shock', mouth=B_(t, 'small'), look=(0, .1), z=z); k.root.rotation_euler.z = PI; h = H(k); light(0, h + V3(-3, 5, 4), h, 420, '#fff0dc', 3); light(1, h + V3(4, -2, 4), h, 280, '#a8c8ff', 3); cam_at(cam, h + V3(lerp(.4, .1, u), lerp(7.6, 4.3, u), lerp(.6, .1, u)), h + V3(0, 0, lerp(.1, -.1, u)), 31, 0, None, 4)
def whatfor(lt, D, t):       # one shoe
    middle(t, 1.05); k = oldm(t, .55, -2.1, -.05, look=(-.3, -.7), mouth='closed'); k.add_rot('head', x=.2); b = bo(t, -1.0, -3.9, .25, mood='shock', mouth=B_(t, 'small')); [reach(k, s, V3(.45 + x * .14, -3.25, .55), (x, .1, .4)) for s, x in (('L', 1), ('R', -1))]; L1((0, -3, 2), 520, 340); u = ease(lt / D); cam_at(cam, V3(lerp(.3, 0, u), lerp(-9.6, -8.9, u), 2.9), V3(-.15, -2, 2.3), 29, 0, None, 4)
# ---------------------------------------------------------------- 2..4: a hundred years ago
def stopped(lt, D, t):       # a young man kneels down beside a green garden door
    gate(1.0, 0, 'qold', False); k = at('young', .05, 1.1, PI - .35, 'Fixing_Kneeling', t); L1((0, 1, 1.5), 560, 320, 3, '#ffe0a8', '#ffd8a0'); u = ease(lt / D); cam_at(cam, V3(lerp(-3.4, -2.6, u), lerp(-6.4, -5.2, u), 2.9), V3(.45, 2, 2.0), 27, 0, None, None)
def somebody(lt, D, t):      # somebody stands behind him
    gate(1.0, 0, 'qold', False); k = at('young', .05, 1.3, PI - .35, 'Fixing_Kneeling', t); q = ease(min(1, max(0, lt / .7))); w = folk(5, lerp(-3.2, .05, q), lerp(-1.2, -.35, q), lerp(-X90, -PI, q), t, 'still', mood='calm', mouth='small'); FW['folk5'].root.location.z = .10 * abs(math.sin(t * 10)) * (q < 1); L1((0, 1, 1.5), 560, 320, 3, '#ffe0a8', '#ffd8a0'); u = ease(lt / D); cam_at(cam, V3(-3.6, lerp(-6.4, -6.9, u), 3.1), V3(.1, 1, 1.9), 27, 0, None, None)
def growing(lt, D, t):       # two, five, fifty, a thousand
    gate(1.0, 0, 'qold', False); at('young', .05, 1.3, PI - .35, 'Fixing_Kneeling', t); folk(5, .05, -.35, PI, t, 'still', mood='calm', mouth='small'); n = int(2 ** (lt / D * 6.2)); need('oldpath', lambda: box(grp('oldpath_'), (3.4, 90, .05), (0, -60, .0), mat('gt_p', '#ecd29c', .9), .02)); line('gl', 64, 15).set(lambda s: V3(.3 * math.sin(s * .12) * min(1, s / 12), -.35 - s, 0), 1.15, 1.15, t, max(1, n)); u = ease(lt / D); L1((0, 0, 2), 900, 500, 5, '#ffe0a8', '#ffd8a0'); cam_at(cam, V3(lerp(-4.2, -6.4, u), lerp(-8.5, -25, u), lerp(3.6, 9.5, u)), V3(0, lerp(0, -5, u), lerp(1.9, 1.2, u)), 25, 0, None, None)
# ---------------------------------------------------------------- 5..8
def whynot(lt, D, t):
    middle(t, 1.05); k = bo(t, .0, -4.2, 0, mood='shock', mouth=B_(t, 'small'), look=(.1, -.3)); [arm(k, s, (x * .6, .3, -.5), (x * .7, .5, .35)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L1(h, 380, 300, 2.5); cam_at(cam, h + V3(.1, lerp(-4.9, -4.4, lt / D), -.15), h + V3(0, 0, -.2), 34, 0, None, 3)
def idid(lt, D, t):          # I did!
    middle(t, 1.05); k = oldm(t, .1, mood='shock', mouth=talk(t, 'O', 'wide')); [arm(k, s, (x * .8, .3, .5), (x * .3, .2, 1)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L1(h, 400, 300); cam_at(cam, h + V3(.1, -5.6, .0), h + V3(0, 0, -.12), 32, 0, None, 3)
def onlytying(lt, D, t):     # he shouts it over his shoulder. Everybody looks straight ahead
    hland(t, 1.0, 180, 3.4, 'qold', rp=False); k = at('young', -.25, -1.6, .35, 'Fixing_Kneeling', t, mood='shock', mouth=talk(t, 'O', 'wide'), look=(.9, .2)); k.add_rot('head', x=-.62, z=.75); [folk(i, x, y, 0, t, 'still', mood='calm', mouth='small') for i, x, y in ((5, .25, .1), (3, .05, 1.4), (10, .2, 2.5))]; L1((0, -1, 1.6), 560, 320, 3, '#ffe0a8', '#ffd8a0'); u = ease(lt / D); cam_at(cam, V3(lerp(-1.2, -.6, u), lerp(-8.0, -7.2, u), 2.5), V3(.0, 0, 1.95), 29, 0, None, 4)
def theysaid(lt, D, t):      # no pushing
    middle(t, 1.0); q = ease(min(1, max(0, (lt - .95) / .3))); k = oldm(t, .1, mood='sad', mouth=talk(t, 'O', 'small'), look=(0, -.5 * q)); k.add_rot('head', x=.12 * q); [arm(k, s, (x * (.45 + .3 * q), .2, -.9 + .35 * q), (x * (.2 + .7 * q), .6, .1)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L1(h, 360, 300); cam_at(cam, h + V3(.1, lerp(-5.2, -4.6, ease(lt / D)), -.05), h + V3(0, 0, -.16), 33, 0, None, 3)
# ---------------------------------------------------------------- 9..11
def sowhat(lt, D, t):        # So what are we waiting for?
    middle(t, 1.0); k = bo(t, 0, -4.2, 0, mood='calm', mouth=B_(t, 'closed'), look=(.05, -.3)); h = H(k); u = ease(lt / D); L1(h, 340, 300, 2); cam_at(cam, h + V3(.1, lerp(-4.4, -3.4, u), 0), h + V3(0, 0, -.08), 36, 0, None, 2.6)
def noidea(lt, D, t):        # cheerful
    middle(t, 1.05); q = back(min(1, lt / .2)); k = oldm(t, .1, mood='calm', mouth=talk(t, 'O', 'laugh'), look=(0, .1)); [arm(k, s, (x * .5, .25, -.75), (x * .9, .45, .35 * q)) for s, x in (('L', 1), ('R', -1))]; k.add_rot('head', y=.16 * q); h = H(k); L1(h, 400, 300); cam_at(cam, h + V3(.1, -5.5, -.05), h + V3(0, 0, -.18), 32, 0, None, 3)
def onmyway(lt, D, t):       # he remembers
    middle(t, 1.05); k = oldm(t, .1, mood='calm', mouth=talk(t, 'O', 'laugh'), look=(.5, .6)); arm(k, 'L', (.8, .3, .1), (.8, .25, .5)); h = H(k); L1(h, 400, 300); cam_at(cam, h + V3(-.2, lerp(-5.2, -4.8, lt / D), -.1), h + V3(.1, 0, -.12), 33, 0, None, 3)
def thesign(lt, D, t):       # it was there all the time, beside the door
    gate(1.05, 0, 'qold', False); u = ease(lt / D); L1((2.3, 2, 2.6), 420, 260, 3, '#ffe0a8', '#ffd8a0'); cam_at(cam, V3(lerp(1.3, 1.9, u), lerp(-2.6, -1.6, u), 2.6), V3(lerp(1.9, 2.2, u), 2.95, 2.55), 30, 0, None, None)
# ---------------------------------------------------------------- 12..15: It's for nothing!
def ranback(lt, D, t):       # all the way back
    ringland(t, 1.08); tall(); u = lt / D; y = lerp(-20, -29, u); z = gz(0, y); k = bo(t, 0, y, 0, 'Sprint_Loop', mood='shock', mouth=B_(t, 'laugh'), z=z); L1((0, y, z + 2), 480, 320); cam_at(cam, V3(.8, y - 7.6, z + 1.7) + shake(t, .05, 12), V3(0, y, z + 2.25), 27, .03 * math.sin(t * 5), None, 4)
def toldthem(lt, D, t):      # face after face
    hland(t, 1.05, 180, 6.4); u = lt / D; P_ = (('gdad', -1.0), ('tdad', .6), ('lady', 2.2), ('twa', 3.6), ('twb', 4.7)); [at(n, .05 * (-1) ** i, y, 0, 'Idle_Loop', t + i) for i, (n, y) in enumerate(P_)]; y = lerp(5.2, -1.8, u); k = bo(t, 1.45, y, -.15, 'Sprint_Loop', mood='shock', mouth='wide', look=(-.6, .2)); arm(k, 'R', (-.6, .3, .6), (-.5, .2, .9)); L1((.5, 0, 2), 620, 400, 4); cam_at(cam, V3(3.1, -8.4, 2.5), V3(.6, .5, 2.35), 27, 0, None, None)
def itsnothing(lt, D, t):    # It's nothing!
    hland(t, 1.05, 180, 3.8); [at(n, x, y, 0, 'Idle_Loop', t + i) for i, (n, x, y) in enumerate((('tdad', -.85, .8), ('lady', .9, 1.0)))]; k = bo(t, 0, -1.2, 0, mood='shock', mouth=B_(t, 'wide'), look=(0, .1)); [arm(k, s, (x * .8, .3, .35), (x * .5, .3, .85)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L1(h, 420, 300); cam_at(cam, h + V3(.15, lerp(-5.3, -4.8, lt / D), 0) + shake(t, .05 * venv(t) * 2, 12), h + V3(0, 0, -.02), 33, 0, None, 3)
def fornothing(lt, D, t):    # his voice goes over the hills
    hland(t, 1.05, 180, 3.); k = bo(t, 1.7, -1.2, PI - .3, mood='shock'); [arm(k, s, (x * .9, .1, .6), (x * .7, .1, 1)) for s, x in (('L', 1), ('R', -1))]; gd(t, .05, .6, 0, mouth='closed'); u = ease(lt / D); L1((1, -1, 2), 620, 400, 4); cam_at(cam, V3(lerp(2.4, 3.2, u), lerp(-6.4, -8.6, u), lerp(3.6, 5.2, u)), V3(1.0, 9, lerp(3.4, 4.2, u)), 24, 0, None, None)
def nobodymoved(lt, D, t):   # wind
    hland(t, .98, 180, 3.); gd(t, .05, .6, 0, mouth='closed'); k = bo(t, 1.7, -1.2, .0, mood='sad', mouth='small', look=(0, -.3)); petals((.6, -1.6, .1), t, .5); L1((1, -1, 2), 520, 360, 4); u = lt / D; cam_at(cam, V3(lerp(1.3, 1.1, u), -9.4, 2.7), V3(.85, 0, 2.6), 27, 0, None, None)
# ---------------------------------------------------------------- 16..23: Grandad
def sixtyyears(lt, D, t):    # Sixty years, Bo
    hland(t, .98, 180, 3.0); k = gd(t, 0, -.6, .06, mood='sad', mouth=talk(t, 'G', 'small'), look=(.2, -.35)); h = H(k); u = ease(lt / D); L1(h, 330, 300, 2); cam_at(cam, h + V3(.3, lerp(-4.6, -4.2, u), -.2), h + V3(0, 0, -.08), 35, 0, None, 2.8)
def cantbe(lt, D, t):        # his hand on the small suitcase
    hland(t, .98, 180, 3.0); fchair((.25, -.55, 0), 0, 1.12); k = gd(t, .25, -.75, 0, 'Sitting_Idle_Loop', mood='sad', look=(-.4, -.5)); seat(k, 1.25); suitcase((-1.02, -1.15, 0), .1, 0., 1.05, (X90 * 0, 0, .15)); reach(k, 'R', V3(-.78, -1.15, .66), (-1, .1, -.1)); k.add_rot('head', x=.12); L1((0, -1, 2), 400, 300); u = ease(lt / D); cam_at(cam, V3(lerp(-.5, -.75, u), lerp(-7.0, -5.9, u), lerp(2.4, 2.0, u)), V3(-.25, -.7, lerp(1.95, 1.6, u)), 30, 0, None, 4)
def grandad_(lt, D, t):      # Grandad? He kneels down beside the chair
    hland(t, 1.0, 180, 3.0); fchair((.65, -.55, 0), 0, 1.12); g = gd(t, .65, -.75, .12, 'Sitting_Idle_Loop', mood='sad', mouth='closed', look=(-.5, -.2)); seat(g, 1.25); k = bo(t, -.70, -1.15, .55, look=(.5, .35)); L1((0, -1, 2), 440, 300); u = ease(lt / D); cam_at(cam, V3(lerp(-.4, 0, u), lerp(-7.4, -6.8, u), 2.5), V3(-.05, -.6, 2.15), 30, 0, None, 4)
def wheremet(lt, D, t):      # Where did you meet Grandma?
    hland(t, 1.0, 180, 3.0); k = bo(t, 0, -1.1, .15, look=(.3, .35)); k.add_rot('head', y=-.08); h = H(k); u = ease(lt / D); L1(h, 340, 300, 2); cam_at(cam, h + V3(.1, lerp(-4.4, -3.8, u), -.05), h + V3(0, 0, -.1), 35, 0, None, 2.6)
def here_(lt, D, t):         # the photo
    hland(t, 1.0, 180, 3.0); p = V3(0, -1.3, 2.6); photo(p, (-.10, .03 * math.sin(t * 2), .06), 1.1); sk = mat('sh_skold', '#f0b890', .5); need('phh', lambda: (lambda g: ([box(g, (.34, .30, .42), (s * .60, -.06, -.50), sk, .12, (0, 0, -s * .2), seg=4) for s in (-1, 1)], [box(g, (.15, .14, .34), (s * .50, -.16, -.34), sk, .06, (0, s * .25, 0), seg=4) for s in (-1, 1)], [box(g, (.50, .5, .7), (s * .76, .0, -1.0), L_('gsl', '#6a7a3e', .9, 50, .5), .12, (0, -s * .4, 0), seg=3) for s in (-1, 1)], g)[3])(grp('phh'))).location = p; L1(p, 200, 130, 2); cam_at(cam, p + V3(.1, lerp(-3.9, -3.5, lt / D), .05), p + V3(0, 0, -.08), 37, 0, None, 3)
def behindme(lt, D, t):      # She was behind me
    hland(t, 1.0, 180, 3.8, 'qold'); g = at('gyou', -.38, -1.5, .05, 'Idle_Loop', t, mood='calm', mouth='laugh', look=(.5, .1)); m = at('gma', .55, -.3, 0, 'Idle_Loop', t, mood='calm', mouth='laugh', look=(-.3, .1)); L1((0, -1, 2), 480, 320, 3, '#ffe0a8', '#ffd8a0'); u = ease(lt / D); cam_at(cam, V3(lerp(.9, .4, u), lerp(-7.6, -6.8, u), 2.7), V3(.02, 0, 2.55), 30, 0, None, 4)
def wasnt(lt, D, t):         # Then it wasn't for nothing
    hland(t, 1.0, 180, 3.0); k = bo(t, 0, -1.1, .12, mouth=B_(t, 'laugh'), look=(.3, .3)); h = H(k); u = ease(lt / D); L1(h, 360, 300, 2); cam_at(cam, h + V3(.15, lerp(-4.6, -4.0, u), -.05), h + V3(0, 0, -.1), 35, 0, None, 2.8)
def pushing(lt, D, t):       # two hands on his back
    hland(t, 1.0, 180, 3.8, 'qold'); q = max(0, math.sin(lt * 7.5)) if lt < 1.3 else 0; g = at('gyou', -.55, -1.5 - .28 * q, .55, 'Idle_Loop', t, mood='shock' if q > .3 else 'calm', mouth='laugh', look=(.6, .2)); g.add_rot('chest', x=.16 * q); m = at('gma', .55, -.45 - .20 * q, -.55, 'Idle_Loop', t, mood='calm', mouth='laugh', look=(-.5, .2)); [arm(m, s, (x * .2, 1, lerp(-.5, -.1, q)), (x * .05, 1, .05)) for s, x in (('L', 1), ('R', -1))]; L1((0, -1, 2), 480, 320, 3, '#ffe0a8', '#ffd8a0'); cam_at(cam, V3(1.1, -7.4, 2.7), V3(.02, -.5, 2.45), 30, 0, None, 4)
def wipes(lt, D, t):         # he laughs, and wipes his eyes
    hland(t, 1.0, 180, 3.0); k = gd(t, 0, -.6, .04, mood='teary', mouth='laugh', look=(0, .1), blink=1. if lt > .45 else 0.); h = hs(k); p = h + V3(-.22 + .05 * math.sin(t * 9), -.52, .06); reach(k, 'R', p, (-1, .2, -.3)); k.add_rot('chest', y=.03 * math.sin(t * 14)); L1(h, 340, 300, 2); cam_at(cam, h + V3(.2, -4.5, -.1), h + V3(0, 0, -.1), 35, 0, None, 2.8)
# ---------------------------------------------------------------- 24..28: he tied his shoe
def didnttell(lt, D, t):     # he walks out on the grass
    hland(t, 1.05, 180, 2.8); gd(t, .05, .5, .0, mouth='closed', look=(-.6, -.2)); u = lt / D; k = bo(t, lerp(-1.9, -4.6, u), lerp(-1.1, -2.0, u), -X90 + .55, 'Walk_Loop', look=(0, 0)); L1((-3, -1.5, 2), 560, 360, 4); cam_at(cam, V3(lerp(-2.2, -3.2, u), -9.4, 2.9), V3(lerp(-1.6, -2.8, u), 0, 2.45), 26, 0, None, None)
def tied(lt, D, t):          # stopped. And kneels: the same picture as a hundred years ago
    hland(t, 1.05, 180, 2.8); gd(t, .05, .5, .0, mouth='closed', look=(-.6, -.2)); q = lt > .62; k = bo(t, -4.6, -2.0, -.35 + .0, 'Fixing_Kneeling' if q else 'Idle_Loop', look=(0, -.7) if q else (0, -.2)); u = ease(lt / D); L1((-4.4, -2, 1.5), 480, 340); cam_at(cam, V3(lerp(-4.0, -4.3, u), lerp(-9.0, -7.6, u), 2.5), V3(-4.1, 0, lerp(2.2, 1.9, u)), 28, 0, None, None)
def myshoe(lt, D, t):        # the knot
    hland(t, 1.0); u = ease(min(1, max(0, (lt - .1) / .9))); shoe('bo', u, True, (-5.0, -2.5, .03), .25, 1.1, t); L1((-5, -2.5, 1), 300, 220, 2); cam_at(cam, V3(-5.5, lerp(-7.6, -7.2, lt / D), 2.2), V3(-4.95, -2.5, 1.0), 33, 0, None, 3.2)
def stood(lt, D, t):         # an old shoe on the grass, beside his
    hland(t, 1.0); shoe('bo', 1., False, (-5.45, -2.5, .03), .10, 1.0, t); q = ease(min(1, max(0, (lt - .55) / .55))); shoe('old', 1., False, (-3.95, lerp(.9, -2.5, q), .03 + .7 * math.sin(PI * q)), -.10, 1.15, t); L1((-4.7, -2.5, 1), 340, 240, 2); u = ease(lt / D); cam_at(cam, V3(-4.9, lerp(-8.0, -8.6, u), 2.3), V3(-4.7, -2.3, 1.05), 31, 0, None, 3.6)
def notbehind(lt, D, t):     # Not behind me
    hland(t, 1.05, 180, 2.8); g = gd(t, -3.55, -1.9, .05, mouth='closed', look=(0, .1)); k = bo(t, -5.0, -2.0, .2, 'Fixing_Kneeling', look=(.6, lerp(-.5, .8, ease(min(1, lt / .5))))); k.add_rot('head', x=-.25 * ease(min(1, lt / .5)), z=.2); L1((-4.3, -2, 1.8), 480, 340); cam_at(cam, V3(-4.3, lerp(-8.6, -8.2, lt / D), 2.1), V3(-4.25, 0, 2.2), 28, 0, None, 4)
def nexttome(lt, D, t):      # Next to me
    hland(t, 1.05, 180, 2.8); g = gd(t, -3.55, -2.0, -.12, mood='calm', mouth='laugh', look=(-.4, -.4)); k = bo(t, -4.85, -2.1, .15, mouth=B_(t, 'laugh'), look=(.5, .5)); L1((-4.2, -2, 2), 480, 340); u = ease(lt / D); cam_at(cam, V3(-4.1, lerp(-7.6, -7.0, u), 2.5), V3(-4.18, 0, 2.6), 30, 0, None, 4)
# ---------------------------------------------------------------- 29..32: everybody
def onemore(lt, D, t):       # Then one more
    hland(t, 1.05, 180, 4.); u = ease(min(1, lt / .9)); gd(t, -3.55, -2.0, 0, mouth='laugh'); bo(t, -4.85, -2.2, 0, mouth=B_(t, 'laugh')); at('lady', lerp(.2, -2.1, u), lerp(-.8, -2.1, u), -X90 * (1 - u), 'Walk_Loop' if u < 1 else 'Idle_Loop', t, mood='calm', mouth='laugh'); at('tdad', lerp(1.6, -5.0, max(0, u * 1.0)), lerp(1.0, -.6, u), -X90 * (1 - u), 'Jog_Fwd_Loop' if u < 1 else 'Idle_Loop', t, mood='calm', mouth='laugh'); L1((-3.5, -2, 2), 620, 400, 4); cam_at(cam, V3(-3.3, lerp(-9.0, -10.4, lt / D), 2.7), V3(-3.4, 0, 2.5), 26, 0, None, None)
RJ = [(random.Random(i * 7 + 3).random(), random.Random(i * 5 + 1).random(), random.Random(i * 3 + 2).random()) for i in range(RN)]
def runin(t0, hop=.35):      # the ring opens like a flower
    def fn(j, u):
        a = -PI / 2 + math.tau * u; r1, r2, r3 = RJ[j]; q = ease(min(1, max(0, (t0 - .55 * min(u, 1 - u) * 2 - .25 * r1) / (1.9 + .5 * r3)))); R1 = 6.5 + 17 * math.sqrt(r2); a1 = a + .5 * (r1 - .5); R_ = lerp(RR, R1, q); an = lerp(a, a1, q); x, y = R_ * math.cos(an), R_ * math.sin(an); mv = 0 < q < 1; return x, y, gz(x, y) + (hop * abs(math.sin(t0 * 11 + r1 * 9)) if mv else 0), lerp(a - PI / 2 + PI, an + PI / 2 + PI, min(1, q * 6)) if 0 else (an - PI / 2 if q > .02 else a + PI)
    return fn
def everybody(lt, D, t):     # from above
    u = lt / D; ringland(t, 1.08, 'qtop', runin(lt * 1.25)); need('midtree', _midtree); cam_at(cam, V3(0, lerp(-28, -40, u), lerp(190, 118, ease(u))), V3(0, lerp(0, -3, u), 0), 33, lerp(.0, .22, u), None, None)
def onestopped(lt, D, t):    # One man stopped, and it started
    gate(1.0, 0, 'qold', False); k = at('young', .05, 1.1, PI - .35, 'Fixing_Kneeling', t); line('b', 26, 5).set(backs, 1.15, 1.6, t, 20); L1((0, 1, 1.5), 620, 360, 3, '#ffe0a8', '#ffd8a0'); u = ease(lt / D); cam_at(cam, V3(lerp(-3.0, -3.6, u), lerp(-6.0, -8.2, u), lerp(3.2, 4.4, u)), V3(.3, 1, 1.9), 27, 0, None, None)
def wasover(lt, D, t):       # Grandad goes. The suitcase stays
    hland(t, 1.05, 0, 0., 'qeve'); u = lt / D; suitcase((.45, -2.6, 0), .25, 0., 1.0); fchair((1.35, -1.0, 0), -.4, 1.05); g = gd(t, lerp(-1.9, -3.4, u), lerp(-.2, 3.2, u), PI - .35, 'Walk_Loop'); k = bo(t, lerp(-3.0, -4.5, u), lerp(-.4, 3.0, u), PI - .35, 'Walk_Loop'); reach(g, 'L', V3(lerp(-2.45, -3.95, u), lerp(-.3, 3.1, u), 1.35), (0, 0, -1)); reach(k, 'R', V3(lerp(-2.45, -3.95, u), lerp(-.3, 3.1, u), 1.35), (0, 0, -1)); L1((0, -1, 2), 560, 380, 4); cam_at(cam, V3(lerp(.9, .5, u), lerp(-7.6, -8.6, u), lerp(1.5, 1.9, u)), V3(-.95, 0, 1.95), 25, 0, None, None)
# ---------------------------------------------------------------- 33..35: one very small van
def icecreams(lt, D, t):     # the sea
    seaset(t, 1.08); u = ease(lt / D); at('icel', .55, 3.75, 0, 'Idle_Loop', t, mood='calm', mouth='laugh', z=.45); P_ = (('bo', -.2, .6, PI - .1), ('gdad', 1.5, .0, PI + .2), ('oldy', -1.9, .2, PI - .3), ('lady', 2.9, -.9, PI + .3), ('tdad', -3.3, -1.0, PI - .3)); [at(n, x, lerp(y - 1.6, y, u), rz, 'Walk_Loop' if u < .97 else 'Idle_Loop', t + i) for i, (n, x, y, rz) in enumerate(P_)]; [folk(i, x, lerp(y - 2, y, u), PI + .1 * (i % 3 - 1), t, 'cheer') for i, x, y in ((1, -4.3, -2.6), (3, -2.3, -2.9), (5, 2.0, -3.0), (7, 4.2, -2.4))]; L1((0, 1, 2.5), 900, 500, 5); cam_at(cam, V3(lerp(-1.6, -.5, u), lerp(-13.5, -11.5, u), lerp(5.4, 4.3, u)), V3(.1, 3, 2.9), 24, 0, None, None)
def oneatatime(lt, D, t):    # One at a time, please
    seaset(t, 1.05); k = at('icel', .55, 3.62, 0, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'C', 'laugh'), z=.45, look=(0, -.1)); h = H(k); p = h + V3(-.72, -1.05, -.55); reach(k, 'R', p, (-1, .1, -.3)); icecream(p + V3(0, -.05, .15), .85, (.1, 0, 0)); L1(h + V3(0, -1, 0), 420, 300); u = ease(lt / D); cam_at(cam, h + V3(.25, lerp(-6.6, -5.9, u), .05), h + V3(-.05, 0, -.12), 31, 0, None, 4)
def ohno(lt, D, t):          # behind him, somebody stands behind somebody
    seaset(t, 1.0, 'qeve', None); q = lambda a: ease(min(1, max(0, (lt - a) / .55))); k = bo(t, .0, .0, 0, mood='calm' if lt < .2 else 'shock', mouth=B_(t, 'small'), look=(0, 0) if lt < .25 else (.9, 0) if lt < 1.0 else (0, 0)); P_ = (('gdad', -.75, 1.9, -.1), ('oldy', .85, 3.2, .25), ('lady', -.9, 4.6, .6), ('tdad', .9, 6.0, .95)); [at(n, lerp(x + (2.2 if x > 0 else -2.2), x * .55, q(a)), y, 0, 'Walk_Loop' if 0 < q(a) < 1 else 'Idle_Loop', t + i, mood='calm', mouth='small') for i, (n, x, y, a) in enumerate(P_)]; line('sea', 40, 21).set(lambda s: V3(.25 * math.sin(s * .2), 7.4 + s, 0), 1.2, 0, t, int(40 * min(1, max(0, lt - .9) / 1.6))); h = H(k); u = ease(min(1, lt / max(D, 2.4))); L1(h, 400, 320, 3); cam_at(cam, V3(.15, lerp(-4.6, -7.4, u), lerp(2.9, 3.5, u)), V3(0, 2, lerp(2.75, 2.6, u)), 29, 0, None, None)
def cover_shot(): notbehind(.9, 1.2, 55.)
def _mid(i, k=.5): return S_(i) + k * (E_(i) - S_(i))
SH = [(0, hook), (W0(1), whatfor), (W0(2), stopped), (W0(3), somebody), (W0(4), growing), (W0(5), whynot), (W0(6), idid), (W0(7), onlytying), (W0(8), theysaid), (W0(9), sowhat), (W0(10), noidea), (W0(11), onmyway), (_mid(11, .52), thesign), (W0(12), ranback), (_mid(12, .5), toldthem), (W0(13), itsnothing), (W0(14), fornothing), (W0(15), nobodymoved), (W0(16), sixtyyears), (W0(17), cantbe), (W0(18), grandad_), (W0(19), wheremet), (W0(20), here_), (W0(21), behindme), (W0(22), wasnt), (W0(23), pushing), (E_(23) - .10, wipes), (W0(24), didnttell), (W0(25), tied), (_mid(25, .62), myshoe), (W0(26), stood), (W0(27), notbehind), (W0(28), nexttome), (W0(29), onemore), (W0(30), everybody), (W0(31), onestopped), (W0(32), wasover), (W0(33), icecreams), (W0(34), oneatatime), (W0(35), ohno)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
