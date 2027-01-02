# IF I'M LATE, I'M THE PIZZA, Part 2 ("Please eat me"): every shot is timed to build/pizza2/timing.json.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pizzaworld as pw; from pizzaworld import *
globals().update({k: v for k, v in vars(pw).items() if not k.startswith('__')}); globals().update(load_story('pizza', 2))
N_ = lambda t, r='closed': talk(t, 'N', r)
D_ = lambda t, r='closed': talk(t, 'D', r)
P_ = lambda t, r='closed': talk(t, 'P', r)
def bv(t, k=1.): return min(1., venv(t) * 4.5) * k if any(l['who'] == 'B' and l['s'] - .03 <= t <= l['e'] + .05 for l in LN) else 0.
def nia(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('nia', x, y, rz, clip, t, **({'mouth': N_(t), 'mood': 'calm'} | f))
def dad(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('pdad', x, y, rz, clip, t, **({'mouth': D_(t), 'mood': 'calm'} | f))
def post(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('post', x, y, rz, clip, t, **({'mouth': P_(t), 'mood': 'shock'} | f))
def sh(h, a=400, b=280, c=220): day(h, a, b, c)
def ontooth(t, m=.75, i=3, **f):      # Nia sits on a tooth as big as a door, legs swinging
    k = nia(t, 0, 0, 0, 'Sitting_Idle_Loop', **f); sitooth(k, m, i, t=t); w = .32 * math.sin(t * 4.5); [aim(k, 'ca' + s, (0, .35 * (q * w), -1)) if 0 else None for s, q in (('L', 1), ('R', -1))]; return k
def tower(t, i=1, m=.75, n=10): p = toothtop(m, i); return stack(n, (p.x, p.y + .1, p.z + .05), t, .05, .92)
# ---------------------------------------------------------------- 0..5
def hook(lt, D, t):          # a tiny girl on a tooth, and an eye as big as a house right above her
    u = ease(lt / D); bigset(1.15, t, mouth=.72, lid=.10, look_=(lerp(-.3, .12, u), -1.), brow=.2, tongue=0.); k = ontooth(t, .72, 3, mouth=N_(t, 'laugh')); tower(t, 1, .72, 7); bigL(); h = H(k); light(2, h + V3(-4, -7, 3), h, 700, '#ffe8cc', 3); cam_at(cam, V3(lerp(-2.8, -1.0, u), lerp(-13.0, -20.5, u), lerp(7.2, 8.2, u)), V3(lerp(.9, .1, u), 0, lerp(9.0, 13.2, u)), lerp(24, 22, u), 0, None, None)
def theplan(lt, D, t):       # that's the plan
    bigset(1.05, t, mouth=.72, lid=.15, look_=(.1, -1.)); k = ontooth(t, .72, 3, look=(0, 0)); h = H(k); p = h + V3(-.52, -.62, -.62); reach(k, 'R', p); icecream(p + V3(.0, -.02, .28), .95, (.1, -.1, 0)); light(0, h + V3(-3, -5, 2), h, 420, '#fff0dc', 2.5); light(1, h + V3(3.5, 1.5, 3), h, 340, '#a8c0ff', 2); cam_at(cam, h + V3(lerp(.5, .2, lt / D), -5.2, -.15), h + V3(-.05, 0, -.30), 33, 0, None, 3)
def thebigone(lt, D, t):     # The Big One: from the ground, up and up
    u = ease(lt / D); bigset(1.1, t, mouth=.10, lid=.2, look_=(0, -.3), brow=.35); bigL(); cam_at(cam, V3(lerp(4, 2.4, u), -27, .2), V3(0, 2, lerp(6, 17.5, u)), 19, .03, None, None)
def mountain(lt, D, t):      # a mountain with a mouth: it opens, and a tongue rolls by
    q = ease(min(1, lt / .9)); bigset(1.1, t, mouth=q, lid=.12, look_=(.2, -.5), brow=-.2); bigL(a=9500); u = lt / D; cam_at(cam, V3(lerp(-3, -1.5, u), lerp(-19, -14, ease(u)), lerp(8, 8.2, u)), V3(0, 3, lerp(11.5, 9.2, u)), 21, -.02, None, None)
def fourhundred(lt, D, t):   # four hundred pizzas a night: they rain in
    bigset(1.1, t, mouth=1., lid=.35, look_=(0, .7), brow=-.3); boxrain(t, lt + .8, (0, 1.5, 11), 8., 16.); bigL(); cam_at(cam, V3(lerp(2.5, 1.2, lt / D), -24, 5.5), V3(0, 1, 12.6), 22, 0, None, None)
def extracheese(lt, D, t):   # extra cheese: he licks his lips
    bigset(1.1, t, mouth=.35 + .2 * math.sin(t * 9), lid=.55, look_=(0, .3), brow=-.5, tongue=.14 + .05 * math.sin(t * 9)); bigL(); cam_at(cam, V3(lerp(-1, -.4, lt / D), -17.5, 9.4), V3(0, 1, 12.4), 21, 0, None, None)
# ---------------------------------------------------------------- 6..9
def early(lt, D, t):         # You're early.
    v = bv(t); bigset(1.1, t, mouth=.45 + .4 * v, lid=.05, look_=(.12, -1.), brow=-.35); ontooth(t, .45 + .4 * v, 3, mouth='closed', look=(0, .6)); bigL(); cam_at(cam, V3(1.8, lerp(-18.5, -17.0, lt / D), 9.5), V3(.1, 1, 13.6), 21, 0, None, None)
def iknow(lt, D, t):         # I know.
    bigset(1.05, t, mouth=.72, lid=.1, look_=(.1, -1.)); k = ontooth(t, .72, 3, look=(.2, .3)); h = H(k); light(0, h + V3(-3, -5, 2), h, 420, '#fff0dc', 2.5); light(1, h + V3(3.5, 1.5, 3), h, 340, '#a8c0ff', 2); cam_at(cam, h + V3(-.5, -4.6, .2), h + V3(0, 0, -.18), 35, 0, None, 2.8)
def illwait(lt, D, t):       # she licks an ice cream
    bigset(1.05, t, mouth=.72, lid=.1, look_=(.1, -1.)); k = ontooth(t, .72, 3, mood='closed' if lt > .55 else 'calm', mouth='laugh' if lt > .5 else N_(t), look=(-.2, -.3)); k.add_rot('head', x=.06 * math.sin(t * 9)); h = H(k); p = h + V3(-.24, -.66, -.62); reach(k, 'R', p); icecream(p + V3(0, .02, .26), .95, (-.15, .1, 0)); h = H(k); light(0, h + V3(-3, -5, 2), h, 420, '#fff0dc', 2.5); light(1, h + V3(3.5, 1.5, 3), h, 340, '#a8c0ff', 2); cam_at(cam, h + V3(.5, -4.7, .0), h + V3(-.05, 0, -.22), 35, 0, None, 2.8)
def couldjust(lt, D, t):     # he is a little embarrassed: the eye looks away and back
    v = bv(t); u = lt / D; bigset(1.1, t, mouth=.35 + .42 * v, lid=.30, look_=(.9 * math.cos(u * 4.2), -.45), brow=-1.); ontooth(t, .35 + .42 * v, 3, mouth='closed', look=(0, .7)); bigL(); cam_at(cam, V3(-1.6, lerp(-19.5, -17.5, u), 9.8), V3(0, 1, 14.0), 21, 0, None, None)
# ---------------------------------------------------------------- 10..15: Oh no. I'm late.
def _count(lt, D, t, n):     # fingers: three, two, one
    bigset(1.05, t, mouth=.72, lid=.1, look_=(.1, -1.)); k = ontooth(t, .72, 3, look=(0, 0)); arm(k, 'R', (-.55, .45, -.35), (-.15, .45, .9)); h = H(k); p = hand(k, 'R'); [(lambda o: (setattr(o, 'location', p + V3((i - 1) * .125, -.02, .22)), setattr(o, 'rotation_euler', (0, (i - 1) * .16, 0))))(need('fing%d' % i, lambda: box(grp('fing%d_' % i), (.10, .11, .34), (0, 0, 0), mat('nia_fin', '#b9784c', .5), .045, seg=4))) for i in range(n)]; light(0, h + V3(-3, -5, 2), h, 440, '#fff0dc', 2.5); light(1, h + V3(3.5, 1.5, 3), h, 340, '#a8c0ff', 2); cam_at(cam, h + V3((-.3, .1, .4)[3 - n], -4.9 + .35 * (3 - n), -.1), h + V3(-.18, 0, -.20), 35, 0, None, 3)
def three(lt, D, t): _count(lt, D, t, 3)
def two(lt, D, t):
    look('pnight', 1.); watch((0, 0, 3), .9 - .8 * lt / D, (0, 0, .1), 1.); light(0, (-3, -4, 6), (0, 0, 3), 240, '#fff0dc', 2); light(1, (3, -2, 4), (0, 0, 3), 160, '#a8c8ff', 2); cam_at(cam, V3(.5, -3.9, 3.15), V3(0, 0, 3.08), 36, .05, None, None)
def one(lt, D, t):           # both look at each other
    bigset(1.1, t, mouth=.6, lid=.0, look_=(.05, -1.), brow=-.6, pupil=1.); ontooth(t, .6, 3, mouth=N_(t), look=(0, .8)); bigL(); cam_at(cam, V3(.6, -15.0, 9.6), V3(.15, 1, 12.9), 21, 0, None, None)
def ohno(lt, D, t):          # the flattest voice in the world
    bigset(1.05, t, mouth=.72, lid=.1, look_=(.1, -1.)); k = ontooth(t, .72, 3, look=(0, 0)); [arm(k, s, (x * .5, .3, -.75), (x * .55, .45, .85)) for s, x in (('L', 1), ('R', -1))]; h = H(k); light(0, h + V3(-3, -5, 2), h, 440, '#fff0dc', 2.5); light(1, h + V3(3.5, 1.5, 3), h, 340, '#a8c0ff', 2); cam_at(cam, h + V3(0, -5.3, -.1), h + V3(0, 0, -.28), 34, 0, None, 3)
def imlate(lt, D, t):
    bigset(1.05, t, mouth=.72, lid=.1, look_=(.1, -1.)); k = ontooth(t, .72, 3, look=(.0, 0)); h = H(k); u = ease(lt / D); light(0, h + V3(-3, -5, 2), h, 440, '#fff0dc', 2.5); light(1, h + V3(3.5, 1.5, 3), h, 340, '#a8c0ff', 2); cam_at(cam, h + V3(.1, lerp(-4.3, -3.4, u), 0), h + V3(0, 0, -.08), 37, 0, None, 2.6)
def rules(lt, D, t):         # a tongue like a red carpet
    v = bv(t); q = ease(min(1, lt / .8)); bigset(1.1, t, mouth=max(.55 + .35 * q, .55 + .4 * v), lid=.35, look_=(0, -.8), brow=-.7, tongue=q); ontooth(t, .55 + .35 * q, 4, mouth='small', look=(-.3, .2)); bigL(a=10000); cam_at(cam, V3(lerp(-3.2, -1.4, lt / D), -22, 4.0), V3(0, 0, 9.8), 20, .02, None, None)
def gulp(lt, D, t):          # from inside: the teeth close, she waves
    q = ease(max(0, min(1, (lt - .12) / .45))); look('pbig', .9); need('bigset', _bigset); bigone(t, mouth=1 - q, lid=.5, tongue=0.); u = lt / D; k = nia(t, lerp(.6, .1, u), lerp(1.6, 4.6, u * u), 0 + PI * 0, 'Idle_Loop', mouth='laugh', z=lerp(4.9, 4.5, u)) if 0 else None; n = nia(t, .3, lerp(2.0, 3.8, u), PI + .0, mood='calm', mouth='laugh'); n.root.location.z = 4.75; arm(n, 'L', (.6, .2, .6), (.1 + .4 * math.sin(t * 14), .1, 1)); light(0, (0, 6, 11.5), (0, 2, 7), 500, '#ff9a9a', 2); light(1, (-3, -9, 12), (0, 2, 7), 2600, '#ffd8b0', 5); cam_at(cam, V3(.2, 10.2, 7.9), V3(.1, 0, 7.3), 19, .03 * math.sin(t * 9), None, None)
# ---------------------------------------------------------------- 16..22: it was dark
def _fall(lt, D, t, k_=1.):
    gullet(t, 11., k_); z = 2.0 + .35 * math.sin(t * 3); k = nia(t, .25 * math.sin(t * 2.2), 0, .25 * math.sin(t * 1.5), 'Jump_Loop', mood='shock', mouth=N_(t, 'small'), look=(0, .3), z=z); [arm(k, s, (x * .9, .15, .35 + .2 * math.sin(t * 9 + x)), (x * .55, .1, .8)) for s, x in (('L', 1), ('R', -1))]; k.root.rotation_euler.x = -.35; return k
def dark(lt, D, t):          # feet first, past pink rings
    k = _fall(lt, D, t, 1.2); k.root.rotation_euler.x = -1.05; h = H(k); light(0, h + V3(-1, -1, 4.5), h, 300, '#ffd0c0', 1.5); light(1, h + V3(1.4, 1, -3), h, 160, '#8ab0ff', 1.5); cam_at(cam, V3(.5, -1.2, 8.3), V3(0, .1, 2.4), 16, t * .5, None, None)
def smelled(lt, D, t):       # a pizza falls next to her; she takes a bite
    k = _fall(lt, D, t, 1.2); k.root.rotation_euler.x = -.1; h = H(k); pizza(h + V3(-.80, -.35, .0 + .1 * math.sin(t * 5)), (1.1, .2, t * 1.5), .62); light(0, h + V3(-.75, -1.55, -.45), h + V3(0, 0, -.05), 46, '#ffe0c8', .5); light(1, h + V3(1.8, 1, 1), h, 130, '#8ab0ff', 1.5); cam_at(cam, h + V3(.1, -1.95, -.42), h + V3(-.26, 0, -.10), 15, .08 * math.sin(t * 2), None, None)
def switched(lt, D, t):      # one lamp. Two. Six
    n = int(max(0, lt - .35) / max(.05, (D - .5) / 6) + (lt > .35)); stomach(lerp(.10, 1., min(1, n / 6)), on=n); k = nia(t, 0, -3.0, PI, mood='calm'); light(0, (-3, -8, 6), (0, -2, 2), 40 + 60 * n, '#ffe0d0', 3); light(1, (4, 0, 6), (0, -2, 2), 20 + 30 * n, '#a8c0ff', 3); n < 6 and [setattr(o, 'hide_render', True) for o in REG['stom'][0].children if o.type == 'LIGHT' and o.data.energy > 300]; u = ease(lt / D); cam_at(cam, V3(lerp(.8, .3, u), lerp(-9.6, -10.8, u), 2.3), V3(0, 6, 4.3), 20, 0, None, None)
CROWD = ((1, -2.0, 4.0, .5), (2, 2.2, 5.0, -.5), (4, -1.2, 7.2, .2), (6, 1.0, 9.0, -.1), (7, -2.6, 10.5, .4), (8, 2.8, 8.0, -.6), (11, .2, 12.0, 0), (13, -3.2, 7.4, .8))
def street(lt, D, t):        # the camera rises: a whole neighbourhood in pink walls
    stomach(1.); bus((1.0, 17, 0), (0, 0, -.08)); people(t, CROWD, 'wave'); k = nia(t, 0, -3.0, PI, mood='calm'); u = ease(lt / D); L2((0, 2, 2), 420, 260, 4); cam_at(cam, V3(lerp(.4, -1.8, u), lerp(-8.6, -9.6, u), lerp(2.0, 8.0, u)), V3(lerp(0, .5, u), 9, lerp(4.2, 2.6, u)), 19, 0, None, None)
def lamps(lt, D, t):         # Lamps.
    stomach(1.); light(0, (-5.5, -3, 6), (-3.3, 3.4, 4), 130, '#ffe8d8', 2); u = lt / D; cam_at(cam, V3(lerp(-1.6, -1.2, u), -1.2, 2.6), V3(-2.2, 6, 4.5), 23, .05, None, None)
def shops(lt, D, t):         # Shops.
    stomach(1.); people(t, ((2, 1.7, 2.6, 1.9), (8, 2.9, 5.2, 1.2)), 'look'); u = lt / D; light(0, (0, -3, 6), (5, 3, 2.5), 420, '#fff0e0', 3); cam_at(cam, V3(lerp(-2.6, -2.2, u), lerp(-2.6, -1.2, u), 2.9), V3(4.4, 3.4, 3.1), 20, 0, None, None)
def abus(lt, D, t):          # A bus. Ding ding
    stomach(1.); u = lt / D; bus((.4, lerp(7.5, 3.2, u), .03 * abs(math.sin(t * 9))), (0, 0, 0), t, 9); people(t, ((1, -2.6, 2.5, 1.0), (7, 3.0, 2.0, -1.0)), 'wave'); L2((0, 1, 2.5), 520, 320, 4); cam_at(cam, V3(-1.5, -8.2, 1.9), V3(.2, 4, 3.0), 23, 0, None, None)
# ---------------------------------------------------------------- 23..27: everybody who was ever late
def everybody(lt, D, t):     # everybody looks up
    stomach(1.); q = min(1, lt / .5); L = [(i, x * .8, 1.0 + (j // 3) * 1.9, -x * .08) for j, (i, x) in enumerate(((1, -2.4), (2, 0.), (4, 2.4), (6, -2.9), (7, -.9), (8, 1.2), (11, 3.0), (13, -2.), (14, .2), (16, 2.2)))]; people(t, L, 'look' if lt > .4 else 'still'); L2((0, 1, 2.5), 560, 320, 4); u = ease(lt / D); cam_at(cam, V3(lerp(-1.6, .2, u), lerp(-7.4, -8.4, u), lerp(2.8, 3.8, u)), V3(0, 3, 2.9), 23, 0, None, None)
def pizzapeople(lt, D, t):   # two with towers of boxes
    stomach(1.); people(t, ((2, -1.05, 1.2, .2), (8, 1.1, 1.4, -.2)), 'light'); stack(6, (-1.05, .35, 1.9), t, .05, .55, 1); stack(5, (1.1, .5, 1.9), t, .05, .55, 2); L2((0, 1, 2.5), 480, 300, 3); cam_at(cam, V3(lerp(.6, .2, lt / D), -6.4, 2.7), V3(0, 1, 2.75), 30, 0, None, 4)
def noodlepeople(lt, D, t):  # two with steaming noodle bowls
    stomach(1.); people(t, ((4, -1.0, 1.2, .25), (13, 1.05, 1.2, -.25)), 'look'); need('bowls', _bowls).location = (0, 0, 0); [puffy(t, V3(x, .2, 2.5), i) for i, x in enumerate((-1.0, 1.05))]; L2((0, 1, 2.5), 480, 300, 3); cam_at(cam, V3(lerp(-.6, -.2, lt / D), -6.4, 2.7), V3(0, 1, 2.65), 30, 0, None, 4)
def _bowls():
    r = grp('bowls')
    for x in (-1.0, 1.05): cone(r, (x, .25, 1.92), .22, .46, .42, mat('nb_w', '#fff4e4', .3), 30); P(torus(.455, .03, red_(), 34, 8), r, (x, .25, 2.13)); ball(r, (x, .25, 2.10), (.42, .42, .10), mat('nb_n', '#ffe08a', .5)); [P(torus(.12 + .05 * (i % 3), .022, mat('nb_n2', '#f8cc5a', .5), 20, 6), r, (x - .12 + .12 * (i % 3), .18 + .06 * i, 2.18), (.3, .2 * i, 0)) for i in range(4)]; [P(cyl('cs', .018, .9, mat('nb_s', '#a84a2a', .5), 6), r, (x + .22 + .06 * i, .22, 2.5), (.15, .35, 0)) for i in range(2)]
    return r
def puffy(t, c, n): need('steam%d' % n, lambda: Motes(glow('steamm', '#fff4f0', .7), 12, n)).set(c + V3(0, .42, .1), (.3, .1, .9), t, .035, .5)
def confused(lt, D, t):      # one very confused postman
    stomach(1.); k = post(t, 0, .6, 0, look=(.7 * math.sin(t * 3.2), .2), mouth='small'); k.add_rot('head', z=.16 * math.sin(t * 2.2), y=.3 * math.sin(t * 3.2)); [people(t, ((2, -2.3, 3.2, -.6), (8, 2.3, 3.4, .6)), 'still')]; L2((0, .6, 2.5), 480, 300, 3); h = H(k); cam_at(cam, V3(lerp(.7, .3, lt / D), -6.0, 2.9), h + V3(0, 0, -.45), 31, 0, None, 3.4)
def aletter(lt, D, t):       # I only had a letter!
    stomach(1.); k = post(t, 0, .6, 0, mouth=P_(t, 'open'), look=(0, 0)); q = back(min(1, lt / .22)); p = V3(-.30, -.40, lerp(1.6, 2.28, q)); letter(p + V3(0, -.12, .22), (0, .08 * math.sin(t * 15), .1), .82); reach(k, 'R', p + V3(-.2, .08, -.1)); arm(k, 'L', (.7, .2, -.5), (.6, .3, .7)); h = H(k); sh(h, 430, 300, 240); cam_at(cam, h + V3(.25, -4.8, -.15), h + V3(-.05, 0, -.32), 34, 0, None, 3)
# ---------------------------------------------------------------- 28..32: the door
def secondfl(lt, D, t):      # Second floor.
    flat(1., 0.); k = nia(t, lerp(-2.6, -.5, ease(min(1, lt / D))), .2, 2.4, 'Walk_Loop'); light(0, (-3, -6, 6), (0, 1.5, 2.6), 520, '#fff0dc', 3); light(1, (4, -3, 5), (0, 1.5, 2.6), 260, '#a8c0ff', 2); cam_at(cam, V3(lerp(.6, .1, lt / D), -8.4, 3.2), V3(-.15, 2, 2.9), 27, 0, None, 5)
def rang(lt, D, t):          # one finger, and the bell
    flat(1., 0.); q = ease(min(1, lt / .4)); p = V3(1.95, 2.15 - .25 * (1 - q), 2.34); k = nia(t, .62, .9, 2.2, mood='shock'); reach(k, 'L', p + V3(-.05, -.35, .0)); need('belf', lambda: box(grp('belf_'), (.12, .40, .12), (0, 0, 0), mat('nia_fin', '#b9784c', .5), .05, seg=4)).location = p + V3(0, -.10, 0); q >= 1 and spark(t, p, t - lt + .42, 'bell2'); light(0, (0, -3, 4.5), p, 200, '#fff0dc', 1.5); light(1, (4, 0, 4), p, 90, '#a8c0ff', 1.5); cam_at(cam, p + V3(.55, -3.1, .35), p + V3(-.16, 0, .02), 34, 0, None, 3)
def practising(lt, D, t):    # her hand fixes her hair; her lips move without a sound
    flat(.95, 0.); u = ease(lt / D); k = nia(t, .1, -.1, .05, mood='sad', mouth=N_(t, 'small'), look=(.3 * math.sin(t * 2.5), -.1)); q = .5 + .5 * math.sin(t * 3.2); h = H(k); reach(k, 'R', h + V3(-.52, -.18, lerp(-.15, .25, q)), (-1, .1, -.5)); h = H(k); sh(h, 380, 300, 240); cam_at(cam, h + V3(lerp(.5, .15, u), lerp(-5.0, -4.1, u), -.1), h + V3(0, 0, -.18), 35, 0, None, 3)
def onesmall(lt, D, t):      # the door opens: light on her face
    q = ease(min(1, max(0, lt - .1) / .6)); flat(.9, q); k = nia(t, -.50, .5, PI - .1, mood='sad'); d = dad(t, .50, 4.1, -.05, mood='calm', mouth='closed', look=(0, -.5)); light(0, (0, 6.5, 5), (0, 1, 2.3), 420 * q, '#ffd8a0', 2); light(1, (-3, -5, 5), (0, .5, 2.4), 300, '#ffd8d8', 3); cam_at(cam, V3(lerp(.2, -.1, lt / D), -6.2, 3.1), V3(.05, 3, 2.85), 29, 0, None, 4)
def noonions(lt, D, t):      # it is all she can get out
    flat(.9, 1.); k = nia(t, 0, 0, 0, mood='teary', mouth=N_(t, 'small'), look=(0, .45)); k.add_rot('head', x=-.10); h = H(k); light(0, h + V3(-2, -4, 2), h, 300, '#ffd8a0', 2); light(1, h + V3(3, 2, 2), h, 260, '#ffb0c0', 2); cam_at(cam, h + V3(.15, lerp(-4.3, -3.5, ease(lt / D)), .15), h + V3(0, 0, -.12), 37, 0, None, 2.6)
# ---------------------------------------------------------------- 33..36
def tall(lt, D, t):          # You got tall.
    flat(1., 1.); u = ease(lt / D); k = dad(t, 0, 4.2, 0, mood='teary', mouth=D_(t, 'small'), look=(0, -.3)); h = H(k); light(0, h + V3(-2.4, -4, 1.4), h, 330, '#ffe0b8', 2); light(1, h + V3(3, 1, 2), h, 280, '#ffb0c0', 2); cam_at(cam, h + V3(lerp(-.3, 0, u), lerp(-4.9, -4.0, u), -.1), h + V3(0, 0, -.16), 35, 0, None, 2.8)
def hugd(lt, D, t):          # and then nobody says anything
    flat(1., 1.); d = dad(t, .34, 1.1, -.55, mood='closed', mouth='laugh'); k = nia(t, -.62, .72, 1.75, mood='closed', mouth='laugh'); [reach(k, s, hs(d) + V3(x * .3 - .1, -.3, -1.1), (x, 0, -.5)) for s, x in (('L', 1), ('R', -1))]; reach(d, 'R', hs(k) + V3(-.25, .25, -.95), (-1, 0, -.5)); reach(d, 'L', hs(k) + V3(.45, .05, -.6), (1, 0, -.5)); light(0, (-3, -4.5, 5), (0, 1, 2.6), 400, '#ffe0b8', 2.5); light(1, (3, 4.5, 4.5), (0, 1, 2.6), 360, '#ffcf90', 2); cam_at(cam, V3(lerp(.7, 1.1, lt / D), -5.4, 3.0), V3(-.05, 1, 2.72), 30, 0, None, 3)
def shouldnt(lt, D, t):      # Nia, you shouldn't have come.
    flat(1., 1.); d = dad(t, .62, 1.0, -.45, mood='sad', look=(-.3, -.4)); k = nia(t, -.95, .3, 2.1, mood='calm', look=(.2, .5)); reach(d, 'R', hs(k) + V3(.25, .1, -.72)); light(0, (-3, -4.5, 5), (0, .6, 2.6), 420, '#ffe0b8', 2.5); light(1, (3, 3.5, 4.5), (0, 1, 2.6), 320, '#ffcf90', 2); cam_at(cam, V3(lerp(-.2, .1, lt / D), -6.4, 3.1), V3(.0, .6, 2.8), 30, 0, None, 3.4)
def noway(lt, D, t):         # the wall of crossed-out plans
    flat(1., 1.); u = lt / D; light(0, (-3, 1.5, 6), (0, 7.4, 4), 360, '#fff0dc', 2); cam_at(cam, V3(lerp(-.6, .5, u), 1.9, 4.0), V3(lerp(-.5, .4, u), 7.4, lerp(4.6, 4.3, u)), 25, .03, None, None)
def triedall(lt, D, t):      # everything
    flat(1., 1.); d = dad(t, 0, 4.6, .1, mood='sad', look=(0, -.1)); [arm(d, s, (x * .5, .3, -.7), (x * .85, .45, .15)) for s, x in (('L', 1), ('R', -1))]; h = H(d); sh(h, 360, 260, 220); cam_at(cam, V3(lerp(.5, .2, lt / D), -1.6, 3.5), V3(0, 5, 3.45), 29, 0, None, 4)
# ---------------------------------------------------------------- 37..43: what's that noise?
def _shk(t, a=1.): return V3(0, 0, 0) + shake(t, .05 * a, 13)
def dadq(lt, D, t):
    flat(.95, 1.); k = nia(t, 0, 0, .1, mood='shock', mouth=N_(t, 'small'), look=(.6, .2)); h = H(k); sh(h, 380, 300, 240); cam_at(cam, h + V3(-.2, -4.3, -.05) + _shk(t, .4), h + V3(0, 0, -.14), 36, 0, None, 2.8)
def noise_(lt, D, t):        # the lamps shake
    stomach(lerp(1., .8, abs(math.sin(t * 23)))); a = .05 * math.sin(t * 31); [(setattr(g, 'location', g.location), None) for g, q, l in LM]; people(t, ((1, -2.0, 3.0, 2.6), (2, 1.6, 4.0, -2.6), (4, 0, 6, 3.0)), 'still'); L2((0, 1, 2.5), 420, 300, 4); cam_at(cam, V3(.4, -7.6, 2.0) + shake(t, .16, 14), V3(0, 6, 4.0), 21, .04 * math.sin(t * 11), None, None)
def ordert(lt, D, t):        # What did he order tonight?
    flat(.9, 1.); u = ease(lt / D); k = dad(t, 0, 1.2, 0, mood='shock', look=(0, -.35)); h = H(k); light(0, h + V3(-2.4, -4, 1.4), h, 330, '#ffe0b8', 2); light(1, h + V3(3, 1, 2), h, 280, '#ffb0c0', 2); cam_at(cam, h + V3(.2, lerp(-4.9, -4.1, u), -.05) + _shk(t, .5), h + V3(0, 0, -.14), 35, 0, None, 2.8)
def four00(lt, D, t):        # Four hundred pizzas.
    flat(.9, 1.); k = nia(t, 0, 0, 0, mood='shock', mouth=N_(t, 'small'), look=(0, .4)); h = H(k); sh(h, 360, 300, 240); cam_at(cam, h + V3(-.3, -4.6, .1) + _shk(t, .7), h + V3(0, 0, -.16), 36, .02, None, 2.8)
def xcheese(lt, D, t):       # a yellow drop falls between them
    flat(.9, 1.); q = min(1, lt / .45); c = V3(0, -.4, lerp(6.4, .2, q * q)); need('bigdrop', lambda: ball(grp('bdr'), (0, 0, 0), 1., chm())).location = c; o = REG['bigdrop'][0]; o.scale = (.24, .24, .42) if q < 1 else (.9, .7, .07); splash((0, -.4, .2), lt - .45, 'ch2', '#ffb80a', .5); k = nia(t, -1.15, .6, .5, mood='shock', mouth=N_(t, 'small'), look=(.5, -.5)); d = dad(t, 1.1, .9, -.5, mood='shock', mouth='small', look=(-.5, -.6)); light(0, (-3, -5, 5), (0, .5, 2), 420, '#ffe8c8', 3); light(1, (3, -1, 5), (0, .5, 2), 300, '#ffb0c0', 2); cam_at(cam, V3(0, -7.4, 3.0) + _shk(t, .8), V3(0, .5, 2.5), 29, 0, None, None)
def whodel(lt, D, t):        # And who delivered them?
    flat(.9, 1.); u = ease(lt / D); k = dad(t, 0, 1.2, .05, mood='shock', look=(0, -.35)); h = H(k); light(0, h + V3(-2.4, -4, 1.4), h, 330, '#ffe0b8', 2); light(1, h + V3(3, 1, 2), h, 280, '#ffb0c0', 2); cam_at(cam, h + V3(-.15, lerp(-4.4, -3.5, u), -.05) + _shk(t, 1.), h + V3(0, 0, -.14), 36, 0, None, 2.8)
def me(lt, D, t):            # Me.
    flat(.9, 1.); k = nia(t, 0, 0, 0, mood='shock', mouth=N_(t, 'small'), look=(0, .3)); arm(k, 'R', (-.5, .35, -.7), (.25, .45, .85)); h = H(k); sh(h, 360, 300, 240); cam_at(cam, h + V3(0, -4.2, 0) + _shk(t, 1.), h + V3(0, 0, -.18), 36, 0, None, 2.8)
def wave(lt, D, t):          # higher than the street lamps: it comes around the corner
    stomach(1.05); u = lt / D; cheese(t, lerp(22, 7.5, u ** .8), lerp(8.0, 9.2, u), 7.4); k = nia(t, -.75, lerp(.5, -2.6, u), -.1, 'Sprint_Loop', mood='shock', mouth='wide'); d = dad(t + .3, .85, lerp(.8, -2.2, u), .1, 'Sprint_Loop', mood='shock', mouth='open'); people(t, ((1, -2.5, lerp(3, -1, u), .1), (8, 2.6, lerp(3.4, -.6, u), -.1), (6, .2, lerp(4.6, .8, u), 0)), 'dash'); L2((0, 0, 2.5), 620, 400, 4); cam_at(cam, V3(.4, -9.8, 1.4) + shake(t, .05 + .15 * u, 13), V3(0, 5, 4.0), 20, .04, None, None)
def cover_shot(): hook(2.2, 3., 2.2)
def _mid(i, k=.5): return S_(i) + k * (E_(i) - S_(i))
SH = [(0, hook), (W0(1), theplan), (W0(2), thebigone), (W0(3), mountain), (W0(4), fourhundred), (W0(5), extracheese), (W0(6), early), (W0(7), iknow), (W0(8), illwait), (W0(9), couldjust), (W0(10), three), (W0(11), two), (W0(12), one), (W0(13), ohno), (W0(14), imlate), (W0(15), rules), (E_(15) + .05, gulp), (W0(16), dark), (W0(17), smelled), (W0(18), switched), (W0(19), street), (W0(20), lamps), (W0(21), shops), (W0(22), abus), (W0(23), everybody), (W0(24), pizzapeople), (W0(25), noodlepeople), (W0(26), confused), (W0(27), aletter), (W0(28), secondfl), (W0(29), rang), (W0(30), practising), (W0(31), onesmall), (W0(32), noonions), (W0(33), tall), (E_(33) + .05, hugd), (W0(34), shouldnt), (W0(35), noway), (W0(36), triedall), (W0(37), dadq), (W0(38), noise_), (W0(39), ordert), (W0(40), four00), (W0(41), xcheese), (W0(42), whodel), (W0(43), me), (E_(43) + .15, wave)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
