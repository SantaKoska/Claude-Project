# LOST AND FOUND, Part 1 ("One girl"): every shot is timed to build/lost1/timing.json.
#   python3 tools/blender/lost01.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> | cover <out>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lostworld as lw; from lostworld import *
globals().update({k: v for k, v in vars(lw).items() if not k.startswith('__')}); globals().update(load_story('lost', 1))
I_ = lambda t, r='closed': talk(t, 'I', r)
P_ = lambda t, r='closed': talk(t, 'P', r)
TOP = CZ + .115; IY = -1.72      # the counter, and where she stands behind it
def front(h, a=560, b=300, c=0): light(0, V3(-2.6, -8.5, 6.2), h, a, '#fff0dc', 3); light(1, V3(2.6, .4, 6.0), h, b, '#a8c8ff', 2); c and light(2, V3(3.5, -7, 4), h, c, '#ffd8a0', 2)
def ivy(t, x=0., y=IY, rz=0., clip='Idle_Loop', **f): return at('ivy', x, y, rz, clip, t, **({'mouth': I_(t), 'mood': 'calm'} | f))
def pym(t, x=0., y=-1.6, rz=0., clip='Idle_Loop', **f): return at('pym', x, y, rz, clip, t, **({'mouth': P_(t), 'mood': 'calm'} | f))
def inside(h, a=420, b=280): light(0, V3(-3, .5, 5.5), h, a, '#fff0dc', 3); light(1, V3(3, -8, 6.5), h, b, '#a8c8ff', 3)
# ---------------------------------------------------------------- 0..1: somebody handed in me
def hook(lt, D, t):          # through the dark room to the one bright window
    office(1.25, clock=8.3, glass=.97); u = ease(min(1, lt / D)); k = ivy(t, mouth=I_(t, 'small')); arm(k, 'L', (.5, .45, -.55), (-.15, .9, -.15)); arm(k, 'R', (-.5, .45, -.55), (.15, .9, -.15)); h = H(k); front(h, 760, 340, 160); cam_at(cam, V3(lerp(1.5, .35, u), lerp(-14.5, -8.9, u), lerp(2.4, 3.3, u)), V3(0, -3, lerp(4.9, 3.75, u)), 29, 0, None, 5)
def handed(lt, D, t):        # somebody handed in me: a thumb at her own chest
    office(1.15, glass=.97); u = ease(min(1, lt / D)); k = ivy(t, mood='shock' if lt > .75 else 'calm', look=(0, 0) if lt > .7 else (.3, .1)); q = ease(max(0, min(1, (lt - .55) / .3))); arm(k, 'R', (-.45, .35, lerp(-.9, -.55, q)), (lerp(-.1, .75, q), .55, lerp(-.3, .38, q))); k.add_rot('head', y=.10 * math.sin(t * 2), z=.06); h = H(k); front(h, 480, 300); cam_at(cam, V3(lerp(.9, .4, u), lerp(-5.9, -5.0, u), 3.1), h + V3(.05, 0, -.30), 36, 0, None, 3.2)
def endless(lt, D, t):       # and behind her it never ends
    hall(1.05); u = ease(lt / D); k = at('ivy', 0, 0, .1, 'Idle_Loop', t, mood='calm', mouth='small'); day(H(k), 420, 300, 300); cam_at(cam, V3(lerp(.4, .9, u), lerp(-5.0, -15, u), lerp(3.0, 8.4, u)), V3(0, lerp(0, 9, u), lerp(2.7, 4.0, u)), lerp(33, 21, u), 0, None, 6)
# ---------------------------------------------------------------- 2..5: the night train
def trainin(lt, D, t):       # out of the dark, straight at us
    hall(1.); rails(); u = lt / D; train(0, lerp(46, 7.5, u ** .85), 0, 0, t); umbrellas(t, lt * .5, 14, 9.5); light(0, (-3, -5, 6), (0, 3, 3), 420, '#fff0dc', 3); cam_at(cam, V3(-1.5, -7.0, 1.0) + shake(t, .02 + .07 * u, 8), V3(.15, 4, 3.7), 22, .03, None, 5)
def trainover(lt, D, t):     # it thunders past, and it rains lost things
    hall(1.); rails(); train(0, lerp(1.5, -26, lt / D), 0, 0, t); umbrellas(t, .25 + lt, 2., 9.5); light(0, (-3, -7, 6.5), (0, 2, 4), 460, '#fff0dc', 3); cam_at(cam, V3(-2.5, -6.2, 1.3) + shake(t, .06, 9), V3(.8, 5, 4.9), 22, -.05, None, 6)
def umbr(lt, D, t):          # Umbrellas.
    hall(1.05); umbrellas(t, .9 + lt, -5.5, 8.5, .8); k = at('ivy', 0, 0, .15, 'Idle_Loop', t, mood='calm', mouth=I_(t, 'laugh'), look=(0, .6)); k.add_rot('head', x=-.22); [arm(k, s, (x * .75, .35, .35), (x * .35, .5, .9)) for s, x in (('L', 1), ('R', -1))]; h = H(k); day(h, 420, 320, 300); cam_at(cam, V3(.6, -6.0, 1.5), V3(0, 0, 3.15), 27, .03, None, 3.6)
def teeth_(lt, D, t):        # Teeth.
    hall(1.); plank(1.0, 1., 5.); teeth((0, .2, 1.0), t, .98); light(0, (-3, -4, 4.5), (0, .5, 1.3), 260, '#fff0dc', 2); light(1, (3, 3, 4), (0, .5, 1.3), 260, '#a8c8ff', 2); cam_at(cam, V3(lerp(.7, .3, lt / D), -3.9, 2.75), V3(0, .7, 1.35), 31, 0, None, 3)
def onesock(lt, D, t):       # One sock, never two: a wall of singles
    look('lhall', 1.3); socks(t); need('ofl', lambda: P(_plane(checker('lw_floor', '#e8d8b4', '#a85a3a', .62, .14), 60), grp('ofl'), (0, 0, 0)).parent); u = ease(lt / D); k = at('ivy', .35, -1.7, 2.75, 'Idle_Loop', t, mood='calm', mouth=I_(t)); k.add_rot('head', x=-.18, z=.12); light(0, (-4, -7, 7), (0, 0, 3.5), 620, '#fff0dc', 3); light(1, (4, -4, 7), (0, 0, 4), 300, '#a8c8ff', 2); cam_at(cam, V3(lerp(-1.4, -.6, u), lerp(-6.6, -8.6, u), lerp(2.6, 3.4, u)), V3(.1, 0, lerp(3.3, 4.0, u)), 27, 0, None, 5)
# ---------------------------------------------------------------- 6..8: the rule
def _client(i, lt, t, x, **k): return folk(i, x, -4.95, PI, t, kind='win', **k)
def towindow(lt, D, t):      # you come to the window
    office(1.15, glass=.97); u = ease(min(1, lt / .6)); _client(3, lt, t, lerp(2.2, .85, u), act='still', mood='calm'); k = ivy(t, -.45, mouth=I_(t, 'laugh'), mood='calm', look=(.35, 0), rz=.15); k.add_rot('head', x=-.06); front(H(k), 560, 300); cam_at(cam, V3(lerp(.1, -.1, lt / D), -9.0, 3.4), V3(.05, -3, 3.3), 29, 0, None, 4.4)
def sayit(lt, D, t):         # you say what it looks like: this big
    office(1.15, glass=.97, lobby=True); f = folk(3, .15, -4.75, 0 + PI, t, kind='win', act='look', mood='calm', mouth='laugh' if math.sin(t * 9) > 0 else 'small'); w = .25 * math.sin(t * 5); [setattr(a, 'rotation_euler', (1.35, s * (.55 + w), 0)) for a, s in zip(f.a, (-1, 1))]; inside(V3(0, -5, 2.8), 480, 300); cam_at(cam, V3(lerp(.9, .6, lt / D), .6, 3.3), V3(.05, -4.7, 2.75), 30, 0, None, 4)
def _stampit(lt, D, t, tg, t0=.16, y0=0.):      # a stamp comes down: FOUND
    plank(1.0, 0, 7.0); hall(1.); q = lt - t0; z = 1.06 + (1.9 * (1 - min(1, max(0, lt / t0)) ** 3) if q < 0 else 1.7 * ease(min(1, max(0, q - .12) / .30))); tag(tg if q >= 0 else tg + '0', (0, .30, 1.05), (-X90, 0, .05), .48); stamper((.02, -.12 - .5 * (z - 1.06), z + .02), (0, 0, .05), 1.25); light(0, (-3, -4, 6), (0, 0, 1.2), 380, '#fff0dc', 2); light(1, (3, 3, 5), (0, 0, 1.2), 260, '#a8c8ff', 2); cam_at(cam, V3(.15, -3.9, 5.1) + shake(t, .09 * math.exp(-max(0, q) * 9) * (q > 0), 15), V3(0, .10, 1.25), 30, .04, None, None)
for _n in ('hat_', 'umb', 'shelf', 'tooth'): TAGS[_n + '0'] = TAGS[_n][:4] + (('', (0, 0, 0)),)      # the same tags before the stamp
def stamp1(lt, D, t): _stampit(lt, D, t, 'umb')
def stamp2(lt, D, t): _stampit(lt, D, t, 'hat_', .12)
# ---------------------------------------------------------------- 9..11: three customers
def knight1(lt, D, t):       # a knight without a head, very polite
    office(1.15, glass=.97); u = ease(min(1, lt / .55)); knight(lerp(2.4, .55, u), -4.9, PI - .25, ((.35, .9), (.25, .4)), t); k = ivy(t, -.75, mood='shock', mouth=I_(t, 'open'), look=(.6, .2), rz=.2); front(V3(0, -3, 3), 600, 300, 120); cam_at(cam, V3(-.3, -9.3, 3.4), V3(.1, -3, 3.3), 30, 0, None, 4.4)
def knight2(lt, D, t):       # he puts it on: backwards. Then right.
    office(1.15, glass=.97, lobby=True); q = ease(min(1, lt / .30)); r = ease(max(0, min(1, (lt - .42) / .28))); knight(0, -5.1, PI, ((lerp(1.6, 2.5, q), 1.5), (lerp(1.6, 2.5, q), 1.5)), t); helm((0, -5.1, lerp(3.7, 2.92, q)), (0, .05 * math.sin(t * 20) * (r < 1), lerp(0, PI, r))); inside(V3(0, -5, 3), 520, 320); cam_at(cam, V3(lerp(.6, .3, lt / D), -.4, 3.3), V3(0, -5, 3.0), 31, 0, None, 4)
def king1(lt, D, t):         # his marbles, counted one by one
    office(1.1, glass=.97, lobby=True); k = at('king', .0, -5.0, PI, 'Idle_Loop', t, mood='calm', mouth='small' if math.sin(t * 8) > 0 else 'closed', look=(0, -.8)); marbles((0, -3.75, TOP), t); p = V3(-.25 + .45 * (lt / D), -3.85, TOP + .28 + .08 * abs(math.sin(t * 8))); reach(k, 'R', p); k.add_rot('head', x=.22); inside(H(k), 480, 320); cam_at(cam, V3(.9, -.1, 3.9), V3(.0, -4.6, 2.75), 30, 0, None, 3.6)
def king2(lt, D, t):         # macro: glass and light
    office(1.1, glass=.97, lobby=True); marbles((0, -3.75, TOP), t, 26, .62, .02); k = at('king', .0, -5.0, PI, 'Idle_Loop', t, mood='calm', mouth='small'); inside(V3(0, -3.8, 2), 300, 260); cam_at(cam, V3(lerp(-1.1, -.5, lt / D), -1.9, 2.35), V3(.0, -3.8, 1.85), 34, 0, 2.0, 2.2)
def singer1(lt, D, t):       # a singer came for her voice
    office(1.15, glass=.97, lobby=True); k = at('singer', .0, -5.0, PI, 'Idle_Loop', t, mood='calm', mouth='small', look=(0, -.5)); voicejar((0, -3.85, TOP), t, ease(max(0, min(1, (lt - .35) / .3))), 1.05); reach(k, 'R', V3(.35, -4.0, 2.75)); reach(k, 'L', V3(-.35, -4.0, 2.2)); notes((0, -3.85, TOP + .9), t, max(0, lt - .5), 12, 1.1, 1.2); inside(H(k), 520, 320); cam_at(cam, V3(.8, -.1, 3.5), V3(0, -4.7, 2.8), 29, 0, None, 4)
def singer2(lt, D, t):       # one high note; a lamp gives up
    office(1.15, glass=.97, lobby=True); k = at('singer', .0, -5.3, PI, 'Idle_Loop', t, mood='closed', mouth='wide'); k.add_rot('head', x=-.25); [arm(k, s, (x * .9, .25, .25), (x * .75, .2, .65)) for s, x in (('L', 1), ('R', -1))]; notes((0, -5.4, 2.9), t, lt + .35, 16, 1.5, 2.0); shards((-.85, -2.9, 4.5), lt - .40); lt > .4 and light(3, (-.85, -2.9, 4.4), (0, -5, 3), 120 * math.exp(-(lt - .4) * 9), '#ffe0a0', .4); inside(H(k), 520, 320); cam_at(cam, V3(.5, -.1, 2.9) + shake(t, .05, 11), V3(0, -5, 3.35), 27, .03, None, 4)
# ---------------------------------------------------------------- 12..16: Mr Pym
def seven(lt, D, t): _stampit(lt, D, t, 'shelf', .22)
def pymface(lt, D, t):       # if nobody comes, it stays for ever
    office(1.0, glass=.97, clock=8.3); u = ease(lt / D); k = pym(t, 0, -1.55); k.add_rot('head', x=.03); h = H(k); light(0, h + V3(-3, -4.5, .6), h, 300, '#dfe8ff', 2); light(1, h + V3(3, 2.5, 2), h, 320, '#a8c8ff', 2); light(2, h + V3(0, -3.5, -2.4), h, 16, '#8affc0', 1.); cam_at(cam, h + V3(lerp(.5, .2, u), lerp(-5.2, -4.0, u), -.45), h + V3(0, 0, -.22), 36, 0, None, 3)
def forever(lt, D, t):       # on to the shelf: the kite, and all the others
    hall(.95); u = ease(lt / D); k = pym(t, lerp(.2, .9, u), 2.2, -2.2, 'Walk_Formal_Loop'); kites(t, 4.); day(H(k), 320, 280, 220); cam_at(cam, V3(lerp(-.9, -.3, u), lerp(-5.5, -7.5, u), lerp(2.6, 5.2, u)), V3(.3, 4, 3.9), 23, 0, None, 5)
def pymup(lt, D, t):         # the keys, the buttons, the face
    hall(1.05); u = ease(min(1, lt / D)); k = pym(t, 0, 0, .12); h = H(k); day(h + V3(0, 0, -.8), 380, 300, 260); z = lerp(1.45, h.z - .25, u); cam_at(cam, V3(lerp(-.9, .25, u), -4.4, z + .1), V3(lerp(-.25, 0, u), 0, z), 34, 0, None, 2.8)
def neverlost(lt, D, t):     # Ivy tells us behind her hand; he is right behind her
    office(1.1, glass=.97); k = ivy(t, .35, -2.0, -.1, mood='cocky', look=(-.2, 0)); arm(k, 'L', (.55, .5, -.2), (-.35, .5, .75)); k.add_rot('head', z=-.10, x=.03); p = pym(t, -.95, .6, .5, look=(0, -.5), mood='calm'); h = H(k); front(h, 480, 300); cam_at(cam, V3(-.35, lerp(-6.5, -6.0, lt / D), 3.2), V3(-.12, -1.8, 3.0), 32, 0, 4.2, 3)
def nevergone(lt, D, t):     # a folding bed behind the counter
    hall(.55, bulb=2.2); u = ease(lt / D); fbed(.45, 2.2, 0); k = pym(t, -.55, .95, .95, 'Sitting_Idle_Loop', look=(0, -.4)); k.root.location = V3(.0, 1.2, 0); seat(k, .98); k.add_rot('head', x=.12); light(0, (1.6, 3.2, 3.4), (.4, 1.2, 1.5), 130, '#ffc880', .8); light(1, (-3, -3, 7), (0, 2, 1), 130, '#88a8ff', 2); cam_at(cam, V3(lerp(-.6, -1.2, u), lerp(-6.5, -9.5, u), lerp(2.6, 5.2, u)), V3(.35, 2.2, lerp(1.9, 2.3, u)), 29, 0, None, 4)
# ---------------------------------------------------------------- 17..19: the box
def cleaning(lt, D, t):      # dust, a broom, a shaft of light
    backroom(.72); u = lt / D; k = at('ivy', .35, .2, .35, 'Idle_Loop', t, mood='calm', mouth=I_(t), look=(0, -.3)); w = .35 * math.sin(t * 6); p = V3(.35 + .25 * w, -.55, 1.75); broom(p + V3(.10 * w, 0, -.95), (.18, .30 * w, 0), .92); reach(k, 'R', p + V3(0, 0, .35)); reach(k, 'L', p + V3(0, 0, -.15)); dustm((0, 0, 2.5), t, size=.03); light(0, (2.8, -2.5, 7.5), (.2, 0, 1.2), 620, '#ffe2a8', .7); light(1, (-3, -5, 4), (0, 0, 2), 190, '#8ab4ff', 3); cam_at(cam, V3(lerp(-.8, -.2, u), -7.6, 2.5), V3(.1, 0, 2.2), 31, 0, None, 4)
def abox(lt, D, t):          # the lid swings open by itself
    backroom(.72); u = ease(max(0, min(1, (lt - .15) / .8))); case(.0, 2.7, 0, u, mitten=False); k = at('ivy', -1.15, -.9, 2.75, 'Idle_Loop', t, mood='shock', mouth=I_(t, 'small')); dustm((0, 1, 2.5), t, size=.03); light(0, (1.6, -2.8, 7.2), (0, 2.7, 2), 560, '#ffe2a8', .8); light(1, (-3, -4, 4), (0, 1, 2), 170, '#8ab4ff', 3); cam_at(cam, V3(lerp(1.3, .9, lt / D), -6.9, 2.9), V3(-.15, 1.5, 2.2), 30, 0, None, 4.4)
def mysize(lt, D, t):        # exactly her size: she stands next to the hole, arms just like that
    backroom(.85); u = ease(lt / D); case(.55, 2.7, 0, 1., mitten=False); k = at('ivy', lerp(-1.3, -1.05, u), 1.7, .18, 'A_TPose' if 0 else 'Idle_Loop', t, mood='shock', mouth=I_(t, 'small'), look=(.65, 0)); arm(k, 'L', (.30, .05, -1), (.16, .10, -1)); arm(k, 'R', (-.30, .05, -1), (-.16, .10, -1)); k.add_rot('head', y=.38); h = V3(-.3, 2, 2.3); light(0, (1.2, -3.6, 6.4), h, 620, '#ffe6b8', 1.2); light(1, (-3.5, -2, 4), h, 200, '#8ab4ff', 2); cam_at(cam, V3(lerp(-.2, -.1, u), lerp(-6.6, -5.6, u), 2.6), V3(-.12, 2, 2.15), 31, 0, None, 4.4)
# ---------------------------------------------------------------- 20..24: the label
def label(lt, D, t, z=0.):   # Found, one girl
    backroom(.7); u = ease(lt / D); tag('girl', V3(0, 0, 2.9), (-.06 + .04 * math.sin(t * 2), .05 * math.sin(t * 1.7), .03 * math.sin(t * 1.3)), .275); light(0, (-2, -4, 5), (0, 0, 2.9), 210, '#ffe8c0', 1.5); light(1, (3, 2, 4), (0, 0, 3), 200, '#8ab4ff', 2); dustm((0, 1, 3), t, size=.02); cam_at(cam, V3(lerp(.5, .1, u), lerp(-4.9, -4.0, u) + z, 2.95), V3(0, 0, 2.87), 36, 0, None, 3)
def brownhair(lt, D, t):     # one hand in her hair
    backroom(.85); k = at('ivy', 0, 0, .12, 'Idle_Loop', t, mood='shock', mouth=I_(t, 'small'), look=(-.5, .4)); h = H(k); reach(k, 'R', h + V3(-.52, -.10, .12 - .18 * lt / D), (-1, .1, -.4)); k.add_rot('head', z=.10, y=-.06); h = H(k); day(h, 380, 320, 260); cam_at(cam, h + V3(.5, -4.0, -.1), h + V3(-.05, 0, -.08), 37, 0, None, 2.8)
def bites(lt, D, t):         # bites her nails. She is biting her nails
    backroom(.85); q = ease(min(1, lt / .35)); fr = lt > .85; k = at('ivy', 0, 0, .05, 'Idle_Loop', t, mood='shock' if fr else 'sad', mouth='small', look=(0, 0) if fr else (.3, -.4)); h = H(k); nib = .03 * math.sin(t * 24) * (not fr); reach(k, 'R', h + V3(-.10, -.50, -.34 - .5 * (1 - q) + nib), (-.9, .2, -.7)); k.add_rot('head', x=.06); h = H(k); day(h, 380, 320, 260); cam_at(cam, h + V3(lerp(-.3, 0, lt / D), lerp(-3.9, -3.3, ease(lt / D)), -.15), h + V3(0, 0, -.10), 37, 0, None, 2.6)
def laughed(lt, D, t):       # I laughed
    backroom(.9); k = at('ivy', 0, 0, -.10, 'Idle_Loop', t, mood='calm', mouth='laugh', look=(0, .2)); k.add_rot('head', x=-.14 + .05 * math.sin(t * 15), z=.07); k.root.location.z = .03 * abs(math.sin(t * 15)); h = H(k); day(h, 420, 320, 300); cam_at(cam, V3(-.6, -5.3, 2.7), h + V3(0, 0, -.42), 34, 0, None, 3)
def wholoses(lt, D, t):      # who loses a girl? A shrug, and the box behind her
    backroom(.85); case(.9, 3.2, -.1, 1., mitten=False); k = at('ivy', -.35, 0, -.05, 'Idle_Loop', t, mood='calm', mouth=I_(t, 'laugh'), look=(0, 0)); q = back(min(1, lt / .28)); [arm(k, s, (x * .55, .25, -.7), (x * .85, .45, .25 * q)) for s, x in (('L', 1), ('R', -1))]; k.root.location.z = .05 * q; k.add_rot('head', z=.16 * q); h = H(k); day(h, 400, 320, 300); cam_at(cam, V3(.3, -6.6, 2.7), V3(-.05, 0, 2.35), 31, 0, 6.4, 2.8)
# ---------------------------------------------------------------- 25..26: the other mitten
def emptybox(lt, D, t):      # slowly into the dark shape
    backroom(.62); u = ease(lt / D); case(0, 2.7, 0, 1.); dustm((0, 1.5, 2.5), t, size=.025); light(0, (1.2, -3.0, 7.0), (0, 2.7, 2), 480, '#ffe2a8', .8); light(1, (-3.5, -2, 3.5), (0, 2.5, 2), 150, '#8ab4ff', 2); cam_at(cam, V3(lerp(-.5, .1, u), lerp(-4.9, -2.9, u), 2.5), V3(.1, 2.7, lerp(2.15, 1.95, u)), 32, 0, None, 4)
def onemitten(lt, D, t):     # one yellow mitten, where a hand should be
    backroom(.62); u = ease(lt / D); case(0, 2.7, 0, 1.); light(0, (1.6, -1.2, 4.4), (.74, 2.7, 1.3), 120, '#ffe6b0', .6); light(1, (-2, 0, 3), (.7, 2.7, 1.3), 60, '#8ab4ff', 1.5); cam_at(cam, V3(lerp(.35, .6, u), lerp(-.9, -.1, u), 1.75), V3(.74, 2.75, 1.34), 42, 0, None, 2.6)
def looksdown(lt, D, t):     # she looks down
    backroom(.8); u = ease(min(1, lt / .4)); k = at('ivy', 0, 0, .0, 'Idle_Loop', t, mood='shock', mouth='small', look=(.1 * u, -.9 * u)); k.add_rot('head', x=.30 * u); h = H(k); day(h, 340, 300, 240); cam_at(cam, V3(.4, -4.7, 2.5), V3(.05, 0, 2.32), 34, 0, None, 2.8)
def theother(lt, D, t):      # on a string around her neck: the other one
    backroom(.8); u = ease(lt / D); k = at('ivy', 0, 0, .0, 'Idle_Loop', t, mood='shock', mouth='small', look=(0, -.9)); c = V3(.14, -.35, 1.98); light(0, (-1.8, -3.5, 3.6), c, 130, '#ffe6b0', 1); light(1, (2, -1, 3), c, 70, '#8ab4ff', 1.5); cam_at(cam, c + V3(lerp(-.5, -.1, u), lerp(-3.2, -2.2, u), .25), c, 40, 0, None, 2.6)
# ---------------------------------------------------------------- 27..29: six days
def mrpym(lt, D, t):         # Mr Pym? Small, behind him
    office(.95, glass=.97); k = ivy(t, .82, -.5, -.45, mood='sad', look=(-.4, .3)); p = pym(t, -.72, -1.9, .20, look=(0, -.8), mood='calm'); p.add_rot('head', x=.30); h = H(k); light(0, V3(-2.6, -8, 5.6), V3(0, -1.5, 3), 420, '#fff0dc', 3); light(1, V3(3, 3, 6), h, 300, '#a8c8ff', 2); cam_at(cam, V3(.35, -7.6, 3.4), V3(-.02, -1.2, 3.1), 30, 0, 6.6, 3.4)
def howlong(lt, D, t):       # how long have I worked here?
    hall(.95); u = ease(lt / D); k = at('ivy', 0, 0, .10, 'Idle_Loop', t, mood='sad', mouth=I_(t), look=(-.1, .2)); arm(k, 'R', (-.2, .3, -.9), (.55, .45, .25)); arm(k, 'L', (.2, .3, -.9), (-.45, .5, .15)); h = H(k); day(h, 360, 320, 240); cam_at(cam, V3(lerp(.7, .4, u), lerp(-4.9, -4.1, u), 2.75), h + V3(0, 0, -.28), 35, 0, None, 2.8)
def sixdays(lt, D, t):       # he does not look up
    office(.9, glass=0.); u = ease(lt / D); k = pym(t, 0, -1.75, 0, look=(0, -.95)); k.add_rot('head', x=.34); w = .12 * math.sin(t * 13); ledger((.0, -2.75, TOP + .10), (-X90 + .25, 0, 0), .50); reach(k, 'R', V3(-.28 + w * .4, -2.70, TOP + .32)); reach(k, 'L', V3(.55, -2.6, TOP + .2)); h = H(k); light(0, h + V3(-3, -4.5, 1), h, 320, '#dfe8ff', 2); light(1, h + V3(3, 2.5, 2), h, 320, '#a8c8ff', 2); light(2, h + V3(-1.2, -1.3, -1.), h, 5, '#8affc0', .6); cam_at(cam, V3(lerp(.6, .3, u), lerp(-7.6, -7.0, u), 3.5), V3(0, -2, 3.15), 33, 0, None, 3)
# ---------------------------------------------------------------- 30..35: nothing before that
def before(lt, D, t):        # and before that?
    hall(.9); u = ease(lt / D); k = at('ivy', 0, 0, 0, 'Idle_Loop', t, mood='sad', mouth=I_(t, 'small'), look=(.5 * math.sin(t * 2.4), .1)); h = H(k); day(h, 320, 320, 220); cam_at(cam, h + V3(.1, lerp(-4.2, -3.5, u), -.05), h + V3(0, 0, -.10), 37, 0, None, 2.4)
def remember(lt, D, t):      # the shelves race past behind her eyes
    hall(.95); r = REG['hall'][0]; r.location.y = -((lt * 16) % 6) * 1. - 6 * (1 if 0 else 0); k = at('ivy', 0, 0, 0, 'Idle_Loop', t, mood='closed' if lt < .7 else 'shock', mouth=I_(t, 'small')); r2 = k.root; [arm(k, s, (x * .55, .45, .15), (-x * .35, .25, .95)) for s, x in (('L', 1), ('R', -1))]; h = H(k); day(h, 340, 320, 240); cam_at(cam, V3(.0, -5.4, 2.9) + shake(t, .05, 6), h + V3(0, 0, -.15), 28, .10 * math.sin(t * 2), None, 2.8)
def _jars(lt, D, t, i):      # three jars with names on them. All three are empty
    hall(.9); plank(1.0, .3); J = (('st', 'MY STREET'), ('mu', 'MY MUM'), ('na', 'MY NAME')); [ejar(a, b, ((q - 1) * 1.75, .25 * (q != i), 1.0), 1.25, .12 * (1 - q)) for q, (a, b) in enumerate(J)]; x = (i - 1) * 1.75; u = ease(lt / D); light(0, (x - 2, -4, 4.6), (x, 0, 1.8), 240, '#fff0dc', 1.6); light(1, (x + 2.5, 2.5, 4), (x, 0, 1.8), 240, '#8ab4ff', 2); cam_at(cam, V3(x + lerp(.5, .2, u), lerp(-4.9, -4.3, u), 2.5), V3(x, 0, 1.82), 35, 0, None, 2.8)
def street(lt, D, t): _jars(lt, D, t, 0)
def mymum(lt, D, t): _jars(lt, D, t, 1)
def nothing(lt, D, t):       # Nothing.
    _jars(lt, D, t, 2); k = at('ivy', 0, 3.2, 0, 'Idle_Loop', t, mood='sad', mouth='small'); cam_at(cam, V3(0, lerp(-5.0, -8.0, ease(lt / D)), 2.9), V3(0, 1, 2.2), 29, 0, None, 4); light(0, (-3, -4, 5.5), (0, 2, 2.4), 400, '#fff0dc', 2)
def myname(lt, D, t):        # even my name: her badge
    hall(.95); u = ease(lt / D); k = at('ivy', 0, 0, 0, 'Idle_Loop', t, mood='sad', mouth=I_(t, 'small'), look=(-.2, -.9)); k.add_rot('head', x=.22); c = V3(-.22, -.35, 1.98); light(0, (-1.8, -3.5, 4.2), c, 150, '#fff0dc', 1); light(1, (2, -1, 3), c, 90, '#8ab4ff', 1.5); cam_at(cam, c + V3(lerp(.5, .1, u), lerp(-2.9, -2.1, u), .25), c + V3(.06, 0, 0), 40, 0, None, 2.6)
def shelfname(lt, D, t):     # IV . Y: only the number of a shelf
    hall(.95); u = ease(min(1, lt / D)); shelfsign((0, 1.2, 4.35), (.10, 0, 0), 1.); k = at('ivy', 0, .2, PI, 'Idle_Loop', t); k.add_rot('head', x=-.35); light(0, (-2.4, -4, 5.8), (0, 1, 3.9), 330, '#fff0dc', 1.5); light(1, (3, -1, 6), (0, 1, 4), 200, '#8ab4ff', 2); cam_at(cam, V3(lerp(.5, .1, u), lerp(-5.8, -4.3, u), lerp(2.3, 2.9, u)), V3(0, 1, lerp(3.45, 3.9, u)), 31, 0, None, 3.4)
# ---------------------------------------------------------------- 36..40: one of the things
def dontwork(lt, D, t):      # the window from the other side: she is behind the glass
    office(1.05, glass=0., clock=8.6); u = ease(lt / D); k = ivy(t, 0, -2.05, 0, mood='teary', look=(0, 0)); [reach(k, s, V3(x * .62, -2.90, 2.75), (x, -.2, -1)) for s, x in (('L', 1), ('R', -1))]; h = H(k); front(h, 480, 300); cam_at(cam, V3(lerp(1.2, .3, u), lerp(-7.2, -6.4, u), 3.1), V3(0, -2.5, 3.0), 32, 0, None, 3.6)
def onething(lt, D, t):      # a shelf of lost things, and she is standing in it
    hall(1.); u = ease(lt / D); shelfwall('ivy'); k = at('ivy', 0, 1.55, 0, 'Idle_Loop', t, mood='teary', mouth=I_(t, 'small')); tag('girl2', (.56, .9, 1.55), (.0, .06, -.15), .20); h = H(k); light(0, (-2.5, -5, 5.5), (0, 1.5, 2.5), 420, '#fff0dc', 2); light(1, (3, -3, 5), (0, 1.5, 2.5), 200, '#8ab4ff', 2); cam_at(cam, V3(.2, lerp(-4.2, -8.6, u), lerp(3.0, 3.6, u)), V3(0, 1.5, lerp(2.9, 3.4, u)), 29, 0, None, 4)
def nobody(lt, D, t):        # and nobody has asked for you
    office(.85, glass=0.); u = ease(lt / D); k = pym(t, -.55, -1.7, .18, look=(.3, -.4)); k.add_rot('head', x=.12, y=.15); v = at('ivy', 1.05, -1.95, -.45, 'Idle_Loop', t, mood='teary', mouth='small', look=(-.3, .5)); v.add_rot('head', x=-.12); h = H(k); light(0, h + V3(-3, -4.5, 1), h, 330, '#dfe8ff', 2); light(1, h + V3(3, 2.5, 2), h, 320, '#a8c8ff', 2); cam_at(cam, V3(lerp(.6, .3, u), lerp(-9.2, -8.4, u), 3.4), V3(.20, -2, 3.1), 31, 0, None, 3.4)
def setdown(lt, D, t):       # he puts the stamp down next to her, carefully
    office(.85, glass=0.); q = ease(min(1, lt / .7)); stamper((-.2, -2.55, TOP + .9 * (1 - q)), (0, 0, .1), .62); k = pym(t, -.55, -1.5, .0, look=(0, -.9)); reach(k, 'R', V3(-.2, -2.5, TOP + .75 + .9 * (1 - q))); tag('girl2', (.55, -2.5, TOP + .02), (-X90, 0, -.15), .22); c = V3(.1, -2.5, TOP + .4); light(0, (-2, -6, 4.6), c, 210, '#fff0dc', 1.5); light(1, (2.5, .5, 4.5), c, 160, '#8ab4ff', 2); cam_at(cam, V3(.7, -6.2, 3.3), c + V3(.12, 0, .1), 33, 0, None, 3)
def daysix(lt, D, t):        # That was day six
    office(.9, glass=0., clock=lerp(11.2, 11.985, ease(lt / D))); u = ease(lt / D); light(0, (-2.6, -8.5, 9), (0, -3, 7.6), 520, '#fff0dc', 2); light(1, (3, -7, 6), (0, -3, 7), 200, '#8ab4ff', 2); cam_at(cam, V3(lerp(.6, .1, u), lerp(-11.0, -10.2, u), 6.4), V3(0, -3.3, 7.05), 30, 0, None, 4)
def tomorrow(lt, D, t):      # tomorrow is day seven: the lamps go out, one after the other, towards her
    hall(lerp(1., .42, min(1, lt / 2.2)), bulb=5.); n = lt / max(.2, D - .55) * 9; I = [o for o in REG['hall'][0].children if o.instance_collection == MOD['lamp']]; [setattr(o, 'hide_render', i >= 1 and (len(I) - 1 - i) < n + 3) for i, o in enumerate(sorted(I, key=lambda o: o.location.y))]; u = ease(lt / D); k = at('ivy', 0, 1.0, 0, 'Idle_Loop', t, mood='teary', mouth=I_(t, 'small'), look=(0, .1)); h = H(k); light(0, h + V3(-1.6, -3.5, 2.2), h, lerp(330, 170, u), '#ffe0b0', 1.5); light(1, h + V3(3, 3, 2), h, lerp(300, 120, u), '#8ab4ff', 2); cam_at(cam, V3(0, lerp(-4.6, -11.5, u), lerp(2.8, 4.6, u)), V3(0, 1, lerp(2.7, 3.2, u)), 27, 0, None, 4)
def cover_shot():            # the window, the stamp, the label: a girl behind glass
    onething(.1, 2., 2.)
def _mid(i, k=.5): return S_(i) + k * (E_(i) - S_(i))
SH = [(0, hook), (W0(1), handed), (_mid(1, .62), endless), (W0(2), trainin), (_mid(2, .58), trainover), (W0(3), umbr), (W0(4), teeth_), (W0(5), onesock), (W0(6), towindow), (W0(7), sayit), (W0(8), stamp1), (_mid(8, .55), stamp2), (W0(9), knight1), (_mid(9, .45), knight2), (W0(10), king1), (_mid(10, .6), king2), (W0(11), singer1), (_mid(11, .62), singer2), (W0(12), seven), (W0(13), pymface), (_mid(13, .55), forever), (W0(14), pymup), (W0(15), neverlost), (W0(16), nevergone), (W0(17), cleaning), (W0(18), abox), (W0(19), mysize), (W0(20), label), (W0(21), brownhair), (W0(22), bites), (W0(23), laughed), (W0(24), wholoses), (W0(25), emptybox), (W0(26), onemitten), (E_(26) + .06, looksdown), (E_(26) + .66, theother), (W0(27), mrpym), (W0(28), howlong), (W0(29), sixdays), (W0(30), before), (W0(31), remember), (W0(32), street), (W0(33), mymum), (W0(34), nothing), (W0(35), shelfname), (_mid(35, .62), myname), (W0(36), dontwork), (W0(37), onething), (W0(38), nobody), (_mid(38, .7), setdown), (W0(39), daysix), (W0(40), tomorrow)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
