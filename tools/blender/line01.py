# THE QUEUE, Part 1 ("Next"): every shot is timed to build/line1/timing.json.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lineworld as lw; from lineworld import *
globals().update({k: v for k, v in vars(lw).items() if not k.startswith('__')}); globals().update(load_story('line', 1))
B_ = lambda t, r='closed': talk(t, 'B', r)
def bo(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('bo', x, y, rz, clip, t, **({'mouth': B_(t), 'mood': 'calm'} | f))
def front(t, k=1.05, n=180, gd=True, hop=0., w='qday', s0=2.6):      # Bo's place, seen from the door: Grandad behind him, then everybody
    hland(t, k, n, s0, w, hop)
    if gd: g = at('gdad', .10, .55, .04, 'Idle_Loop', t + 2); return g
def back_(t, k=1.05, open_=0., n=26, s0=2.3, lady=False, gd=True, hop=0.):      # and seen from behind: backs, and the green door
    gate(k, open_); line('b', 26, 5).set(backs, 1.15, s0, t, n, hop)
    if gd: at('gdad', .08, -1.35, PI - .03, 'Idle_Loop', t + 2)
    if lady: return at('lady', 0, 1.35, PI, 'Idle_Loop', t + 1)
# ---------------------------------------------------------------- 0..2
def hook(lt, D, t):          # a boy, and behind him a line that goes up into the mountains
    front(t); k = bo(t, -.12, -1.3, .05, look=(0, .1)); h = H(k); u = ease(lt / D); L1(h, 420, 260); cam_at(cam, V3(lerp(.5, 1.9, u), lerp(-5.4, -8.6, u), lerp(2.5, 4.4, u)), V3(lerp(-.05, .5, u), lerp(0, 9, u), lerp(2.7, 3.9, u)), lerp(28, 23, u), 0, None, None)
def nobody(lt, D, t):        # backs, hats, and one small green door
    back_(t, lady=True); bo(t, 0, 0, PI); u = ease(lt / D); L1((0, 0, 2), 700, 420); cam_at(cam, V3(lerp(-2.6, -1.9, u), lerp(-9.5, -7.6, u), lerp(4.6, 4.1, u)), V3(.15, 2, 2.1), 26, 0, None, None)
def imnext(lt, D, t):        # Today, I'm next
    front(t); k = bo(t, 0, -1.2, 0, mouth=B_(t, 'grin')); h = H(k); L1(h, 330, 280, 2); cam_at(cam, h + V3(.12, lerp(-4.6, -3.7, ease(lt / D)), .05), h + V3(0, 0, -.10), 36, 0, None, 2.6)
# ---------------------------------------------------------------- 3: along it. And along it. And along it
def hills(lt, D, t):
    hland(t, 1.05); u = lt / D; s = lerp(6, 34, u); p, q = hpath(s), hpath(s + 15); cam_at(cam, V3(p.x - 3.4, p.y - 4, p.z + lerp(3.6, 6.4, u)), V3(q.x, q.y, q.z + 1.4), 21, .06 * math.sin(u * 3), None, None); light(0, p + V3(-6, -6, 9), p, 900, '#fff0dc', 6)
def river(lt, D, t): riverset(t, 1.05); u = lt / D; cam_at(cam, V3(lerp(-1.6, 1.4, u), -18.6, lerp(-1.6, -3.6, u)), V3(lerp(-1.0, .8, u), 0, lerp(-2.2, -4.0, u)), 22, 0, None, None)
def school(lt, D, t): schoolset(t, 1.05); u = ease(lt / D); a = lerp(-.25, .30, u); cam_at(cam, V3(27 * math.sin(a), -27 * math.cos(a), lerp(13.5, 18, u)), V3(0, 0, 2.6), 24, 0, None, None); light(0, (-9, -18, 14), (0, 0, 2), 3000, '#fff0dc', 8)
# ---------------------------------------------------------------- 4..7: one rule
def tenk(lt, D, t): hland(t, 1.05); u = ease(lt / D); cam_at(cam, V3(lerp(-9, -12, u), lerp(1, -3, u), lerp(9, 15, u)), V3(5, 34, 5), 22, 0, None, None)
def onerule(lt, D, t):       # a knee-high rope, a row of shoes, and two boots walking past
    gate(1.05); line('b', 26, 5).set(lambda s: V3(.2 + .0, 6.5 - s, 0), 1.15, 0, t); rope('a', [(-1.15, 3.0), (-1.15, .2), (-1.15, -2.6), (-1.15, -5.4), (-1.15, -8.2)]); u = lt / D; k = at('ward', -2.0, lerp(-2.6, 1.0, u), PI, 'Walk_Formal_Loop', t); L1((-1, -1, 1), 520, 300); cam_at(cam, V3(-2.35, -7.9, .75), V3(-.8, 1.2, .62), 25, 0, None, 4)
def stepout(lt, D, t):       # the Warden and his list
    front(t); k = bo(t, .62, -.9, 0); w = at('ward', -.72, -1.7, .25, 'Idle_FoldArms_Loop', t, mood='determined', look=(.5, -.3)); h = H(w); L1(h + V3(.5, 0, -.4), 430, 280); cam_at(cam, V3(lerp(.5, .2, lt / D), -8.4, 2.9), V3(-.05, 0, 2.75), 29, 0, None, 4)
def nopushing(lt, D, t):     # right next to our ear
    front(t); k = bo(t, .48, -1.0, .1, mood='shock', mouth='small', look=(-.9, .3)); w = at('ward', -.85, -1.0, .85, 'Idle_Loop', t, mood='angry' if 0 else 'determined', mouth=talk(t, 'W', 'wide'), look=(.5, -.2)); w.add_rot('head', x=.16); h = H(k); L1(h, 420, 300); cam_at(cam, V3(-.05, lerp(-6.3, -5.7, lt / D), 2.95) + shake(t, .05 * venv(t) * 3, 13), V3(-.18, 0, 3.0), 33, .03, None, 3.6)
# ---------------------------------------------------------------- 8..11: a whole life
def married(lt, D, t):       # both look straight ahead. Of course
    hland(t, 1.05, 180, 3.6); folk(1, -.05, 0, 0, t, 'still', kind='groom', mood='calm'); folk(5, .10, 1.35, 0, t, 'still', kind='bride', mood='calm'); arch(0, .5); petals((0, -.1, .2), t); u = ease(lt / D); L1((0, 0, 2), 520, 320); cam_at(cam, V3(lerp(4.6, 3.0, u), lerp(-5.6, -6.8, u), 2.5), V3(.1, 1.0, 2.25), 26, 0, None, None)
def born(lt, D, t):          # a suitcase is a good cradle
    front(t, gd=False, s0=2.9); g = at('gdad', .35, .1, -.1, 'Idle_Loop', t, mood='calm', mouth='laugh', look=(-.1, -.8)); g.add_rot('head', x=.30); suitcase((-.15, -1.5, .0), .12, 1., 1.25); k = at('babybo', -.15, -1.45, .05, 'Sitting_Idle_Loop', t, mood='calm', mouth='grin', look=(0, .6)); seat(k, .34); L1((0, -1, 1.5), 420, 280); u = ease(lt / D); cam_at(cam, V3(lerp(-.9, -.4, u), lerp(-7.6, -6.6, u), 2.5), V3(0, 0, 1.95), 30, 0, None, 4)
def towalk(lt, D, t):        # one step. Then everybody: one step
    q = ease(min(1, max(0, (lt - .35) / .5))); hland(t, 1.05, 180, lerp(3.4, 2.9, ease(min(1, max(0, (lt - .9) / .4))))); g = at('gdad', .1, lerp(.9, .45, ease(min(1, max(0, (lt - .8) / .4)))), 0, 'Idle_Loop', t, mood='calm', mouth='laugh', look=(0, -.9)); g.add_rot('head', x=.25); k = at('babybo', -.02, lerp(-1.0, -1.45, q), .05 * math.sin(t * 9), 'Walk_Loop' if 0 < q < 1 else 'Idle_Loop', t * .8, mood='calm', mouth='laugh', look=(0, .2)); [arm(k, s, (x * .9, .1, .25), (x * .8, .2, .5)) for s, x in (('L', 1), ('R', -1))]; k.add_rot('head', z=.16 * math.sin(t * 6)); L1((0, -1, 1), 420, 280); cam_at(cam, V3(.7, -6.6, 1.15), V3(.02, -.4, 1.55), 30, 0, None, 4)
def slowly(lt, D, t):        # eleven years later: one step
    q = ease(min(1, max(0, (lt - .25) / .4))); hland(t, 1.05, 180, lerp(2.9, 2.4, q)); g = at('gdad', .1, lerp(.85, .45, q), 0, 'Idle_Loop', t); k = bo(t, 0, lerp(-.9, -1.25, q), 0, 'Walk_Loop' if 0 < q < 1 else 'Idle_Loop'); L1((0, -1, 1.5), 420, 280); cam_at(cam, V3(.7, -7.6, 2.0), V3(.02, -.2, 2.2), 29, 0, None, 4)
# ---------------------------------------------------------------- 12..16: what is it for?
def ideas(lt, D, t):         # the first five, one behind the other, each with the same thinking face
    hland(t, 1.05, 180, 6.2); P_ = (('lady', -.0, -2.4), ('bo', .10, -1.2), ('tdad', -.1, 2.9), ('twb', .5, 1.9), ('twa', -.55, 1.7), ('gdad', .1, .2)); u = ease(lt / D)
    for i, (n, x, y) in enumerate(P_): k = at(n, x, y, 0, 'Idle_Loop', t + i, mouth=B_(t) if n == 'bo' else 'closed', look=(.5 * math.sin(t * 2 + i), .7)); k.add_rot('head', y=.10 * math.sin(t * 2 + i * 2), x=-.08)
    L1((0, -1, 2), 620, 380); cam_at(cam, V3(lerp(-3.9, -2.9, u), lerp(-8.6, -9.6, u), 3.6), V3(.1, .2, 2.45), 27, 0, None, None)
def soup(lt, D, t):          # a word, a spoon
    front(t, gd=False, s0=4.); bo(t, .62, .9, 0, mouth='closed'); k = at('lady', -.08, -1.2, .04, 'Idle_Loop', t, mouth=talk(t, 'L', 'laugh'), mood='calm', look=(0, .2), blink=1. if .95 < lt < 2.2 else 0.); h = H(k); p = h + V3(-.60, -.62, -.42); reach(k, 'R', p + V3(0, .05, -.30)); spoon(p + V3(0, 0, .22), (.0, .10 * math.sin(t * 3), 0), .95); L1(h, 400, 280); cam_at(cam, h + V3(.2, lerp(-5.6, -4.8, ease(lt / D)), -.05), h + V3(-.10, 0, -.16), 34, 0, None, 3)
def dragon(lt, D, t):        # the twins
    front(t, gd=False, s0=3.); q = abs(math.sin(t * 8)); L = [at(n, x, -1.2, rz, 'Idle_Loop', t, mood='shock', mouth=talk(t, 'T', 'laugh'), look=(0, .2), z=.12 * q) for n, x, rz in (('twa', -.52, .08), ('twb', .52, -.08))]; [arm(k, s, (x * .6, .15, .85), (x * .15, .2, 1)) for k in L for s, x in (('L', 1), ('R', -1))]; h = H(L[0]); L1((0, -1, 2), 420, 280); cam_at(cam, V3(.1, lerp(-6.4, -5.9, lt / D), 1.7), V3(0, 0, 2.25), 32, .03 * math.sin(t * 9), None, 3.4)
def toilet(lt, D, t):        # he has crossed his legs
    front(t, gd=False, s0=3.); k = at('tdad', .0, -1.0, .05, 'Idle_Loop', t, mood='shock', mouth=talk(t, 'D', 'small'), look=(.4 * math.sin(t * 7), 0), z=.05 * abs(math.sin(t * 9))); c = lambda d: V3(d[0], -d[1], d[2]); [(aim(k, 'th' + s, c((-x * .42, .10, -1)), 1.), aim(k, 'sh' + s, c((-x * .12, -.12 * x, -1)), 1.)) for s, x in (('L', 1), ('R', -1))]; [arm(k, s, (x * .42, .25, -.9), (-x * .35, .55, -.55)) for s, x in (('L', 1), ('R', -1))]; k.add_rot('head', y=.06 * math.sin(t * 9)); h = H(k); L1((0, -1, 2), 440, 280); cam_at(cam, V3(.6, -8.1, 2.3), V3(0, -.4, 2.25), 28, .02 * math.sin(t * 9), None, 4)
# ---------------------------------------------------------------- 17..19: Grandad
def sixty(lt, D, t):         # a folding chair, a small suitcase
    hland(t, 1.0, 180, 3.0); fchair((.25, -.55, 0), 0, 1.12); k = at('gdad', .25, -.75, 0, 'Sitting_Idle_Loop', t, mood='calm', look=(0, .1)); seat(k, 1.25); suitcase((-1.15, -1.0, 0), .2, 0., .95); u = ease(lt / D); L1((0, -1, 2), 440, 280); cam_at(cam, V3(lerp(-1.6, -.9, u), lerp(-8.4, -7.2, u), 2.3), V3(-.05, -.4, 1.95), 29, 0, None, 4)
def gphoto(lt, D, t):        # and a photo
    hland(t, 1.0, 180, 3.0); u = ease(lt / D); p = V3(0, -1.3, 2.6); photo(p, (-.10, .03 * math.sin(t * 2), .06), 1.1); sk = mat('sh_skold', '#f0b890', .5); need('phh', lambda: (lambda g: ([box(g, (.34, .30, .42), (s * .60, -.06, -.50), sk, .12, (0, 0, -s * .2), seg=4) for s in (-1, 1)], [box(g, (.15, .14, .34), (s * .50, -.16, -.34), sk, .06, (0, s * .25, 0), seg=4) for s in (-1, 1)], [box(g, (.50, .5, .7), (s * .76, .0, -1.0), L_('gsl', '#6a7a3e', .9, 50, .5), .12, (0, -s * .4, 0), seg=3) for s in (-1, 1)], g)[3])(grp('phh'))).location = p; L1(p, 200, 130, 2); cam_at(cam, p + V3(lerp(.25, .05, u), lerp(-4.4, -3.7, u), .05), p + V3(0, 0, -.12), 36, 0, None, 3)
def worthit(lt, D, t):       # Whatever it is, Bo, it will be worth it
    hland(t, 1.0, 180, 3.0); k = at('gdad', 0, -.6, .08, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'G', 'laugh'), look=(.15, -.25)); h = H(k); u = ease(lt / D); L1(h, 340, 300, 2); cam_at(cam, h + V3(lerp(.5, .25, u), lerp(-4.9, -4.1, u), -.25), h + V3(0, 0, -.10), 35, 0, None, 2.8)
# ---------------------------------------------------------------- 20..22: nobody in front
def wentin(lt, D, t):        # a door, a light, and she is gone
    q = ease(min(1, lt / .4)) * (1 - ease(max(0, min(1, (lt - D + .32) / .28)))); u = lt / D; back_(t, 1.05, q); bo(t, 0, -.1, PI); k = at('lady', 0, lerp(1.5, 4.6, min(1, u * 1.25)), PI, 'Walk_Loop', t); k.root.location.z = -60 if u > .80 else 0; L1((0, 0, 2), 700, 420); light(2, (0, 3.2, 2.2), (0, 0, 1.4), 260 * q + 1, '#fff0c8', 2); cam_at(cam, V3(lerp(-1.5, -1.1, u), lerp(-7.6, -6.8, u), 3.7), V3(.1, 2, 2.1), 28, 0, None, None)
def nobodyfront(lt, D, t):   # for the first time he sees no back
    front(t, hop=0); u = ease(lt / D); k = bo(t, 0, -1.2, 0, mood='shock', mouth=B_(t, 'small'), look=(0, .2)); h = H(k); L1(h, 330, 280, 2); cam_at(cam, h + V3(lerp(-.3, 0, u), lerp(-3.5, -5.6, u), lerp(0, .25, u)), h + V3(0, 0, -.14), 34, 0, None, 3)
def onlydoor(lt, D, t):      # only a door
    gate(1.05); u = ease(lt / D); L1((0, 1, 2), 600, 380); cam_at(cam, V3(0, lerp(-6.2, -3.9, u), 2.6), V3(.05, 3, lerp(2.4, 2.2, u)), 27, 0, None, None)
def next_(lt, D, t):         # Next!
    gate(1.05); L1((0, 1, 2), 600, 380); cam_at(cam, V3(.35, lerp(-.9, -1.3, lt / D), 2.2) + shake(t, .02 * venv(t) * 3, 11), V3(.15, 3, 2.1), 27, .02, None, None)
# ---------------------------------------------------------------- 23..27: everybody holds their breath
def shoutit(lt, D, t):       # Grandad jumps off his chair
    hland(t, 1.05, 180, 3.); fchair((1.0, .5, 0), .4, 1.1); k = at('gdad', -.05, -.7, .05, 'Idle_Loop', t, mood='shock', mouth=talk(t, 'G', 'laugh'), look=(.1, -.1), z=.12 * abs(math.sin(t * 7))); [reach(k, s, hs(k) + V3(x * .36, -.60, -.16), (x, .1, -.4)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L1(h, 420, 280); cam_at(cam, h + V3(.3, -5.8, -.3), h + V3(.05, 0, -.32), 32, 0, None, 3)
def tellus(lt, D, t):        # ten thousand people lean forward
    L = hland(t, 1.05, 180, 1.6); [setattr(o.rotation_euler, 'x', .13 * ease(min(1, lt / .35))) for o in L.o[:60]]; u = lt / D; cam_at(cam, V3(lerp(-3.4, -2.6, u), lerp(-4.6, -5.4, u), 3.9), V3(.8, 10, 3.2), 24, 0, None, None); L1((0, 2, 2), 900, 500, 4)
def shoes(lt, D, t):         # I wiped my shoes
    back_(t, 1.05, 0, gd=False, s0=5.); w = math.sin(t * 11); k = bo(t, 0, 1.75, PI + .05 * w, 'Idle_Loop'); c = lambda d: V3(d[0], -d[1], d[2]); aim(k, 'thR', c((-.10, .16 + .22 * w, -1)), 1.); aim(k, 'shR', c((-.02, -.18 + .20 * w, -1)), 1.); L1((0, 1.5, 1), 420, 260); cam_at(cam, V3(-1.5, -2.6, 1.15), V3(-.02, 2.1, .95), 29, 0, None, 3.4)
def hair(lt, D, t):          # I combed my hair
    front(t); q = (lt * 1.5) % 1; k = bo(t, 0, -1.2, 0, mouth=B_(t), look=(.0, .7)); h = hs(k); p = h + V3(lerp(-.34, .22, q), -.34, .44 + .05 * math.sin(PI * q)); reach(k, 'R', p + V3(-.16, .04, -.04), (-1, .1, .2)); comb(p, (.2, .15, 0), .62); L1(h, 330, 280, 2); cam_at(cam, h + V3(.1, -4.6, .15), h + V3(0, 0, -.02), 35, 0, None, 3)
def opened(lt, D, t):        # his hand on the handle, slow
    w2 = W0(27) + .55; q = ease(min(1, max(0, (t - w2) / 1.25))); gate(1.0, .55 * q); hp = V3(-1.14, 3.20, 0); a = 1.9 * .55 * q; kn = hp + V3(1.98 * math.cos(a) + .30 * math.sin(a), 1.98 * math.sin(a) - .30 * math.cos(a), 1.85); k = bo(t, lerp(.30, .15, q), 1.55, PI - .1, look=(0, 0)); reach(k, 'R', kn + V3(0, -.10, 0), (.6, -.2, -.5)); light(0, (-3, -3, 5), (.4, 3, 2), 420, '#fff0dc', 3); light(1, (.5, 3.5, 2.2), (.4, 1, 1.6), 20 + 420 * q, '#fff0c0', 1.5); u = ease(lt / D); cam_at(cam, V3(lerp(3.0, 2.6, u), lerp(-3.4, -2.9, u), 3.0), V3(.05, 2.5, 2.15), 29, 0, None, 3)
# ---------------------------------------------------------------- 28..32: the same lady
def ladysback(lt, D, t):     # a coat
    gate(1.0); u = ease(lt / D); k = at('lady', 0, 0, PI, 'Idle_Loop', t); p = V3(0, 0, 2.3); L1((0, -2, 2), 420, 260, 2); line('b', 26, 5).set(lambda s: V3(.0, 1.4 + s, 0), 1.1, 0, t, 0); hills_ = 0; cam_at(cam, V3(lerp(-.1, .1, u), lerp(-3.3, -3.8, u), lerp(1.9, 2.5, u)), V3(0, 0, lerp(1.9, 2.5, u)), 33, 0, None, 3)
def samelady(lt, D, t):      # the hat with the flower. The spoon
    hland(t, 1.05, 180, 1.3).set(hpath, 1.15, 1.3, t, 180, 0, (), PI); k = at('lady', .05, -.2, PI - .05, 'Idle_Loop', t); h = H(k); p = h + V3(.74, .30, -.55); reach(k, 'R', p + V3(0, 0, -.25)); spoon(p + V3(0, 0, .22), (0, .06, 0), .95); L1(h, 420, 280); cam_at(cam, h + V3(lerp(-.5, -.2, lt / D), -4.9, .35), h + V3(.18, 0, -.12), 33, 0, None, 3)
def helloagain(lt, D, t):    # she is delighted. Behind them: a green door
    gate(1.05); b = bo(t, .62, 1.25, -.05, mood='shock', mouth='small', look=(-.4, .5)); k = at('lady', -.28, -.1, .12, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'L', 'laugh'), look=(.25, .1)); h = H(k); L1(h, 430, 300); cam_at(cam, V3(.35, lerp(-6.4, -5.9, lt / D), 3.05), V3(.02, 0, 2.95), 32, 0, None, 4)
def reallygood(lt, D, t):    # It must be really good!
    gate(1.05); bo(t, .74, 1.5, -.05, mood='shock', mouth='small', look=(-.4, .3)); k = at('lady', -.05, -.1, .05, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'L', 'laugh'), look=(0, .2), blink=1. if lt > .9 and lt < 1.6 else 0.); h = H(k); q = abs(math.sin(t * 8)); p = h + V3(-.62, -.62, -.10 + .10 * q); reach(k, 'R', p + V3(0, .05, -.30)); spoon(p + V3(0, 0, .20), (0, .2 * math.sin(t * 8), 0), .95); L1(h, 400, 300, 2); cam_at(cam, h + V3(.15, lerp(-5.0, -4.3, ease(lt / D)), -.02), h + V3(-.06, 0, -.14), 34, 0, None, 3)
# ---------------------------------------------------------------- 33..37: he knows every hat
def shoulder(lt, D, t):      # on tiptoe, over her shoulder
    gate(1.0); q = ease(min(1, max(0, lt - .2) / .5)); k = bo(t, .62, .55, .0, mood='shock' if lt > .9 else 'calm', mouth=B_(t, 'small'), look=(0, .1), z=.20 * q + .50); l = at('lady', -.42, -.35, 0, 'Idle_Loop', t, mouth='grin', look=(0, 0)); h = H(k); L1(h, 420, 300); u = ease(lt / D); cam_at(cam, h + V3(lerp(-.1, -.1, u), lerp(-5.4, -4.5, u), .12), h + V3(-.28, 0, -.16), 33, 0, None, 3)
def hills2(lt, D, t): hland(t, 1.05).set(hpath, 1.15, 1.0, t, 190, 0, (), PI); u = lt / D; cam_at(cam, V3(-1.4, lerp(-3.6, -2.6, u), lerp(4.0, 4.6, u)), V3(2.2, 16, 4.6), 22, 0, None, None)
def river2(lt, D, t): riverset(t, 1.05, turn=PI); u = lt / D; cam_at(cam, V3(lerp(.6, .2, u), lerp(-16.5, -15, u), -3.2), V3(0, 0, -3.6), 22, 0, None, None)
def school2(lt, D, t): schoolset(t, 1.05, turn=PI); u = lt / D; cam_at(cam, V3(3, lerp(-24, -21, u), 11), V3(0, 0, 2.8), 24, 0, None, None); light(0, (-9, -18, 14), (0, 0, 2), 3000, '#fff0dc', 8)
def twice(lt, D, t): schoolset(t, 1.05, turn=PI); cam_at(cam, V3(0, -6, lerp(34, 30, lt / D)), V3(0, -.5, 0), 23, .1, None, None); light(0, (-9, -18, 24), (0, 0, 2), 4000, '#fff0dc', 8)
# ---------------------------------------------------------------- 38..42: there is no front
def another(lt, D, t):       # It wasn't another queue
    gate(.95); k = bo(t, 0, .6, 0, mood='shock', mouth=B_(t, 'small'), look=(0, .1)); h = H(k); u = ease(lt / D); L1(h, 340, 300, 2); cam_at(cam, h + V3(.1, lerp(-4.6, -3.3, u), 0), h + V3(0, 0, -.08), 36, 0, None, 2.6)
def ours(lt, D, t):          # straight up: one giant ring, closed by one green door
    ringland(t, 1.05); D_ = D; u = ease(lt / D_); k = bo(t, -1.5, -RR, -X90); z = lerp(9, 250, u ** 1.9); cam_at(cam, V3(0, lerp(-RR - 9, -2, u), z), V3(0, lerp(-RR, 0, u ** .8), 0), lerp(24, 33, u), 0, None, None)
def iwasnext(lt, D, t):      # the door from the side: Grandad is next. And Bo ...
    ringland(t, 1.05).set(ringp, math.tau * RR / RN, 3.4, t, RN - 5); k = bo(t, -1.55, -RR, -X90 + .55, mouth=B_(t)); g = at('gdad', 1.45, -RR, -X90 + .45, 'Idle_Loop', t, mood='calm', mouth='laugh'); l = at('lady', -3.0, -RR, -X90 + .2, 'Idle_Loop', t); L1((0, -RR, 2), 700, 420, 4); u = ease(lt / D); cam_at(cam, V3(lerp(4.0, 3.4, u), -RR - lerp(8.6, 9.6, u), 4.6), V3(-.25, -RR, 2.0), 25, 0, None, None)
def nowlast(lt, D, t):       # Now I'm last. Nobody behind him, only a door
    gate(.95); k = bo(t, 0, .5, 0, mood='calm', mouth=B_(t), look=(0, 0) if lt < 1.5 else (0, -.1)); h = H(k); u = ease(min(1, lt / 2.6)); L1(h, 340, 300, 3); cam_at(cam, V3(0, lerp(-3.6, -7.4, u), lerp(2.5, 2.9, u)), V3(0, .5, lerp(2.5, 2.45, u)), 30, 0, None, 4)
def cover_shot(): hook(.9, 2.5, .9)
def _mid(i, k=.5): return S_(i) + k * (E_(i) - S_(i))
SH = [(0, hook), (W0(1), nobody), (W0(2), imnext), (W0(3), hills), (_mid(3, .34), river), (_mid(3, .62), school), (W0(4), tenk), (W0(5), onerule), (W0(6), stepout), (W0(7), nopushing), (W0(8), married), (W0(9), born), (W0(10), towalk), (W0(11), slowly), (W0(12), ideas), (W0(13), soup), (W0(15), dragon), (W0(16), toilet), (W0(17), sixty), (W0(18), gphoto), (W0(19), worthit), (W0(20), wentin), (W0(21), nobodyfront), (_mid(21, .72), onlydoor), (W0(22), next_), (W0(23), shoutit), (W0(24), tellus), (W0(25), shoes), (W0(26), hair), (W0(27), opened), (W0(28), ladysback), (W0(29), samelady), (W0(30), helloagain), (W0(32), reallygood), (W0(33), shoulder), (W0(34), hills2), (W0(35), river2), (W0(36), school2), (W0(37), twice), (W0(38), another), (W0(39), ours), (W0(41), iwasnext), (W0(42), nowlast)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
