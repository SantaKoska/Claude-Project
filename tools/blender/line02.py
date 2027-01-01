# THE QUEUE, Part 2 ("The middle"): every shot is timed to build/line2/timing.json.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lineworld as lw; from lineworld import *
globals().update({k: v for k, v in vars(lw).items() if not k.startswith('__')}); globals().update(load_story('line', 2))
B_ = lambda t, r='closed': talk(t, 'B', r)
def bo(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('bo', x, y, rz, clip, t, **({'mouth': B_(t), 'mood': 'calm'} | f))
c_ = lambda d: V3(d[0], -d[1], d[2])
# ---------------------------------------------------------------- 0..2: nobody believes me
def circle(lt, D, t):        # the whole ring, and down we go
    ringland(t, 1.08); u = ease(lt / D); cam_at(cam, V3(lerp(0, 3, u), lerp(-18, -70, u), lerp(215, 46, u)), V3(0, lerp(0, -30, u), 0), lerp(34, 26, u), lerp(-.5, 0, u), None, None)
def nofront(lt, D, t):       # he shouts at the whole line. Nobody turns around
    hland(t, 1.05, 180, 4.6); [at(n, x, y, 0, 'Idle_Loop', t + i) for i, (n, x, y) in enumerate((('lady', 0, -.6), ('tdad', .05, 1.2), ('gdad', 0, 2.8)))]; k = bo(t, 1.55, -1.9, -.55, mood='shock', mouth=B_(t, 'small'), look=(-.3, .2), z=.10 * abs(math.sin(t * 8))); [arm(k, s, (x * .9, .3, .5 + .3 * math.sin(t * 13 + x)), (x * .4, .2, .9)) for s, x in (('L', 1), ('R', -1))]; L1((.5, -1, 2), 560, 360); u = ease(lt / D); cam_at(cam, V3(lerp(1.4, .9, u), lerp(-9.0, -8.2, u), 2.7), V3(.45, 0, 2.45), 28, 0, None, None)
def believes(lt, D, t):      # three faces that look straight ahead, and his
    hland(t, 1.05, 180, 3.6); [at(n, x, y, 0, 'Idle_Loop', t + i) for i, (n, x, y) in enumerate((('tdad', -.75, 1.0), ('lady', .85, 1.2)))]; k = bo(t, .05, -.9, 0, mood='sad', mouth=B_(t, 'small'), look=(0, 0) if lt > .5 else (.9, .1)); k.add_rot('head', z=.5 * (1 - ease(min(1, max(0, (lt - .35) / .3))))); h = H(k); L1(h, 380, 300, 2.5); cam_at(cam, h + V3(.1, lerp(-5.3, -4.6, ease(lt / D)), .2), h + V3(0, 0, .12), 34, 0, None, 3)
# ---------------------------------------------------------------- 3..6
def shh(lt, D, t):           # one finger on her lips
    gate(1.0); b = bo(t, .74, 1.3, -.05, mood='sad', mouth='small', look=(-.5, .4)); k = at('lady', -.10, -.1, .05, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'L', 'small'), look=(.3, 0)); h = H(k); p = h + V3(.02, -.64, -.50); reach(k, 'R', p, (-1, .1, -.4)); finger(k, 'R', (0, 0, 1)); L1(h, 400, 300, 2); cam_at(cam, h + V3(.15, lerp(-4.9, -4.4, lt / D), -.02), h + V3(.06, 0, -.12), 34, 0, None, 3)
def loseplace(lt, D, t):     # she doesn't turn around either
    gate(1.0); k = at('lady', -.34, -.5, .12, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'L', 'laugh'), look=(.5, .1)); b = bo(t, .66, .55, -.25, mood='sad', mouth='small', look=(-.6, .5)); h = H(k); L1(h, 430, 300); cam_at(cam, V3(.5, lerp(-6.6, -6.1, lt / D), 2.95), V3(.08, 0, 2.75), 32, 0, None, 4)
def inwhat(lt, D, t):        # My place in what?
    gate(.98); k = bo(t, .05, .5, 0, mood='shock', mouth=B_(t, 'small'), look=(-.2, .5)); k.add_rot('head', y=.14); h = H(k); [arm(k, s, (x * .6, .25, -.55), (x * .8, .45, .25)) for s, x in (('L', 1), ('R', -1))]; L1(h, 340, 300, 2); cam_at(cam, h + V3(.1, lerp(-4.8, -4.3, lt / D), -.1), h + V3(0, 0, -.22), 34, 0, None, 2.8)
def newqueue(lt, D, t):      # she is thrilled
    gate(1.05); b = bo(t, .80, 1.2, -.1, mood='sad', mouth='closed', look=(-.3, 0)); k = at('lady', -.18, -.2, .05, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'L', 'laugh'), z=.10 * abs(math.sin(t * 9))); [arm(k, s, (x * .75, .2, .65), (x * .25, .2, 1)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L1(h, 430, 300); cam_at(cam, h + V3(.25, -5.9, -.2), h + V3(.14, 0, -.05), 31, .03 * math.sin(t * 9), None, 3.4)
# ---------------------------------------------------------------- 7..9: the worst thing you can do
def worst(lt, D, t):         # he looks down at the rope
    hland(t, 1.05, 180, 2.8); k = bo(t, -.35, -1.2, -.35, mood='sad' if lt > 1.2 else 'calm', mouth=B_(t, 'small'), look=(-.6, -.8) if lt > .8 else (0, 0)); k.add_rot('head', x=.18 * ease(min(1, max(0, lt - .7) / .4))); at('gdad', .1, .5, 0, 'Idle_Loop', t); h = H(k); L1(h, 400, 300); u = ease(lt / D); cam_at(cam, V3(lerp(-.1, -.35, u), lerp(-7.9, -6.7, u), lerp(2.9, 2.6, u)), V3(-.45, 0, 2.2), 30, 0, None, 3.6)
def overrope(lt, D, t):      # one shoe, very slowly, over the rope
    q = ease(min(1, max(0, (lt - .15) / (D - .35)))); hland(t * .2, 1.05, 180, 3.0); at('gdad', .55, .9, 0, 'Idle_Loop', 2.); k = at('bo', -.62 - .35 * q, -1.2, -X90, 'Idle_Loop', .6); aim(k, 'thR', c_((0, lerp(.1, .95, math.sin(PI * min(1, q * .75 + .1))), -lerp(1, .45, math.sin(PI * min(1, q * .75 + .1))))), 1.); aim(k, 'shR', c_((0, lerp(0, .35, q), -1)), 1.); L1((-1.2, -1.2, 1), 420, 300); u = ease(lt / D); cam_at(cam, V3(lerp(-1.0, -1.4, u), -5.4, .95), V3(-1.25, -1.0, .95), 31, 0, None, 3.)
def gasp(lt, D, t):          # ten thousand people
    L = hland(t, 1.08, 180, 3.6, hop=.0); q = back(min(1, lt / .16)); P_ = (('gdad', .0, -1.2), ('tdad', -.62, .2), ('twa', .72, -.9), ('twb', -.95, -1.1), ('lady', .62, .5)); [(lambda k: [reach(k, s, hs(k) + V3(x * .34, -.52, -.20 - .5 * (1 - q)), (x, .1, -.5)) for s, x in (('L', 1), ('R', -1))] if n in ('tdad', 'lady') else 0)(at(n, x, y, 0, 'Idle_Loop', t, mood='shock', mouth='wide', look=(-.5, 0), z=.16 * (1 - min(1, lt / .3)) * (lt > 0))) for n, x, y in P_]; L1((0, -1, 2), 560, 380); cam_at(cam, V3(.1, lerp(-7.3, -6.7, q), 2.4), V3(0, 0, 2.55), 29, 0, None, None)
def grass(lt, D, t):         # It was just grass. And a bee
    hland(t, 1.08); k = bo(t, -4.0, -1.6, -.1, mood='calm', mouth=B_(t, 'laugh') if lt > .15 else 'small', look=(.35 * math.sin(t * 2), -.5)); k.add_rot('head', x=.16); a = t * 2.2; h = hs(k); bee(h + V3(.85 * math.cos(a), -.55 + .3 * math.sin(a), -.1 + .2 * math.sin(a * 1.3)), t, 1.3); [arm(k, s, (x * .6, .1, -.7), (x * .7, .3, -.1)) for s, x in (('L', 1), ('R', -1))]; L1((-4, -1.6, 2), 460, 320); u = ease(lt / D); cam_at(cam, V3(-3.7, lerp(-7.4, -8.4, u), 2.4), V3(-3.95, 0, 2.2), 29, 0, None, 4)
# ---------------------------------------------------------------- 10..14: the Warden
def backinline(lt, D, t):    # a whistle, a hat, a chase
    hland(t, 1.08); u = lt / D; x = lerp(-6.6, -3.2, u); k = bo(t, x + 1.9, -2.4, X90 - .35, 'Sprint_Loop', mood='shock', mouth='laugh'); w = at('ward', x - .9, -1.7, X90 - .3, 'Sprint_Loop', t + .2, mood='angry' if 0 else 'determined', mouth=talk(t, 'W', 'wide')); arm(w, 'L', (.3, .9, .5), (.1, .9, .7)); L1((x, -2, 2), 560, 380); cam_at(cam, V3(x + .5, -9.6, 1.7) + shake(t, .04, 12), V3(x + .5, 0, 2.45), 27, .03, None, None)
def chase(lt, D, t):         # right over the camera
    hland(t, 1.08); u = lt / D; y = lerp(3.0, -3.2, u); k = bo(t, -4.9, y - 1.0, .05, 'Sprint_Loop', mood='calm', mouth='laugh'); w = at('ward', -4.0, y + 1.6, -.1, 'Sprint_Loop', t + .2, mood='determined', mouth=talk(t, 'W', 'wide')); [arm(w, s, (x * .5, .8, .3), (x * .1, .9, .5)) for s, x in (('L', 1), ('R', -1))]; L1((-4.5, y, 2), 560, 380); cam_at(cam, V3(-4.3, -8.8, 1.1) + shake(t, .05, 12), V3(-4.5, 0, 2.6), 26, -.03, None, None)
def whotold(lt, D, t):       # he simply stops
    hland(t, 1.05); k = bo(t, -5.0, -1.9, .55, look=(.5, .5)); w = at('ward', -3.5, -1.6, -.45, 'Idle_Loop', t, mood='shock', mouth='small', look=(-.5, -.5)); w.add_rot('head', x=.1); L1((-4.2, -1.8, 2), 520, 340); u = ease(lt / D); cam_at(cam, V3(-4.1, lerp(-8.6, -8.0, u), 2.6), V3(-4.25, 0, 2.55), 29, 0, None, 4)
def thefront(lt, D, t):      # he points along the line
    hland(t, 1.05); w = at('ward', -3.9, -1.6, -.2, 'Idle_Loop', t, mood='determined', mouth=talk(t, 'W', 'small'), look=(0, 0)); arm(w, 'L', (1, .15, .15), (1, .2, .12)); finger(w, 'L', (1, .2, .1)); h = H(w); L1(h, 420, 300); cam_at(cam, h + V3(.5, lerp(-5.9, -5.4, lt / D), -.1), h + V3(.28, 0, -.12), 32, 0, None, 3)
def nofront2(lt, D, t):      # There is no front
    hland(t, 1.0); k = bo(t, -4.2, -1.8, .25, mood='sad', mouth=B_(t, 'closed'), look=(.35, .45)); h = H(k); u = ease(lt / D); L1(h, 340, 300, 2); cam_at(cam, h + V3(.1, lerp(-4.5, -3.9, u), -.1), h + V3(0, 0, -.1), 35, 0, None, 2.8)
def wardface(lt, D, t):      # ... nothing moves except one thought
    hland(t, 1.0); w = at('ward', -3.9, -1.6, -.05, 'Idle_Loop', 2., mood='shock', mouth='small', look=(lerp(0, .7, ease(min(1, lt / .5))), 0), blink=0.); h = H(w); L1(h, 360, 300, 2); cam_at(cam, h + V3(0, lerp(-4.9, -4.5, lt / D), 0), h + V3(0, 0, .12), 35, 0, None, 2.8)
def forty(lt, D, t):         # an old whistle on a red coat
    look('qday', 1.); u = ease(lt / D); g = need('wchest', lambda: (lambda g: (box(g, (6, .5, 6), (0, .55, 0), L_('wch', '#a8242e', .85, 44, .8), .2), [P(cyl('bu', .26, .14, gold2(), 26), g, (x, .24, z), (X90, 0, 0)) for x in (-1.15, 1.15) for z in (-1.4, -.2, 1.0, 2.2)], [P(curve([(s * .9, .1, 3.2), (s * .45, .0, 1.6), (s * .04, -.10, .42)], .045, mat('wh_s', '#ffd23a', .6)), g, (0, 0, 0)) for s in (-1, 1)], g)[3])(grp('wchest'))); whistle((-.15, -.25, .05 + .03 * math.sin(t * 2)), (0, .10 * math.sin(t * 2), .25), 1.15); light(0, (-3, -4, 4), (0, 0, 0), 300, '#fff0dc', 1.5); light(1, (3, -3, 1), (0, 0, 0), 140, '#a8c8ff', 2); cam_at(cam, V3(lerp(.9, .2, u), lerp(-6.0, -4.9, u), lerp(.5, .15, u)), V3(0, 0, .12), 33, .04 * (1 - u), None, 3.2)
def satdown(lt, D, t):       # suddenly small
    hland(t, .98); w2 = W0(16) + 1.45; q = ease(min(1, max(0, (t - w2) / .6))); w = at('ward', -4.0, -1.2, .0, 'Sitting_Idle_Loop', t, mood='sad', mouth='closed', look=(0, -.6)); seat(w, .42); w.add_rot('head', x=.22); w.extra_on('whi', q <= 0); w.extra_on('bcap', False); wcap((-5.45, -1.9, .06), (.0, .10, .5), .82); h = hs(w); p = h + V3(0, -.68, lerp(-.95, -1.35, q)); [reach(w, s, p + V3(x * .14, .1, -.05), (x, .1, -.5)) for s, x in (('L', 1), ('R', -1))]; whistle(p + V3(.02, -.08, .1), (.3, 0, .2), .36) if q > 0 else None; L1((-4, -1.2, 1.5), 420, 300); u = ease(lt / D); cam_at(cam, V3(lerp(-3.2, -3.8, u), lerp(-6.6, -8.6, u), lerp(2.0, 2.7, u)), V3(-4.15, -.6, 1.45), 29, 0, None, 4)
# ---------------------------------------------------------------- 17..19: heads, heads, heads
def looked(lt, D, t):        # from the grass: the line on the hills
    hland(t, 1.05); k = at('bo', -5.4, -1.6, PI + .55, 'Idle_Loop', t); k.add_rot('head', z=-.2); L1((-5, -2, 2), 460, 340); u = ease(lt / D); cam_at(cam, V3(lerp(-7.2, -6.8, u), lerp(-8.6, -7.6, u), 3.1), V3(-1.6, 8, 3.2), 24, 0, None, None)
def heads1(lt, D, t):        # the back of somebody's head
    hland(t, 1.05).set(hpath, 1.15, .6, t, 190, 0, (), PI); p = hpath(.6); u = lt / D; cam_at(cam, V3(lerp(.7, -.5, u), -4.0, 3.15), V3(0, 4, 3.0), 36, 0, None, 2.8)
def heads2(lt, D, t):        # of somebody's head
    hland(t, 1.05).set(hpath, 1.15, .0, t, 190, 0, (), PI); u = lt / D; cam_at(cam, V3(lerp(-2.4, -2.0, u), lerp(8, 12, u), lerp(7.5, 8.2, u)), V3(6, 34, 5.5), 40, 0, None, None)
def heads3(lt, D, t):        # of somebody's head
    hland(t, 1.05).set(hpath, 1.15, .0, t, 190, 0, (), PI); u = lt / D; y = lerp(1, 8, u); p = hpath(y + 3); cam_at(cam, V3(p.x + .4, y - 1.5, p.z + 12), V3(p.x, y + 3, p.z + 1.5), 27, .5, None, None)
def sideways(lt, D, t):      # one child turns her head. Her mother turns it back
    q1, q2 = ease(min(1, max(0, (lt - .15) / .35))), ease(min(1, max(0, (lt - 1.35) / .25))); hland(t, 1.05, 180, 3.2); F = mother(t, q1, q2); need('mhand', lambda: (lambda g: (box(g, (.26, .30, .30), (0, 0, 0), mat('fk_s0', SK[0], .55), .08, seg=4), box(g, (.34, .34, .9), (.34, .34, .05), mat('fk_c5', CC[5], .8), .08, (0, .9, .5), seg=3), g)[2])(grp('mhand'))).location = (lerp(1.6, .50, ease(min(1, max(0, (lt - 1.05) / .28)))), .0, 2.35) if lt > 1.0 else (0, 0, -50); L1((0, -1, 2), 420, 300); cam_at(cam, V3(-.5, lerp(-5.9, -5.4, lt / D), 2.35), V3(.06, 0, 2.25), 31, 0, None, 3.4)
# ---------------------------------------------------------------- 20..21: what is in the middle?
def soidid(lt, D, t):        # he looks sideways: at us
    hland(t, 1.05, 180, 3.0); q = ease(min(1, max(0, lt - .12) / .28)); k = bo(t, -2.6, -1.4, lerp(-X90, 0, q), look=(0, 0)); h = H(k); L1(h, 360, 300, 2); cam_at(cam, h + V3(.1, lerp(-4.7, -4.3, lt / D), -.05), h + V3(0, 0, -.1), 35, 0, None, 2.8)
def inthemiddle(lt, D, t):   # the ring from above, and in the centre one small green dot
    ringland(t, 1.05); need('midtree', _midtree); u = ease(lt / D); cam_at(cam, V3(0, lerp(-3, -8, u), lerp(262, 62, u ** 1.6)), V3(0, 0, 0), 34, lerp(.25, 0, u), None, None)
# ---------------------------------------------------------------- 22..25: all day
def field_(t, k=1.05, w='qday'): ringland(t, k, w, None, False); tall()
def walked(lt, D, t):        # the line behind him gets as thin as a thread
    field_(t); u = lt / D; y = lerp(-31.5, -29.8, u); k = bo(t, 0, y, PI, 'Walk_Loop', z=gz(0, y), look=(0, .1)); k.root.rotation_euler.z = 0; z = gz(0, y); L1((0, y, z + 2), 460, 320); cam_at(cam, V3(.9, y - 7.2, z + 2.9), V3(0, y, z + 2.25), 27, 0, None, None)
def norope(lt, D, t):        # the last post stands alone
    field_(t); z = gz(0, -38); need('lastpost', lambda: (lambda g: (post_(g, 0, 0, 0), P(curve([(0, 0, .86), (-.3, -.05, .5), (-.42, -.1, .10), (-.9, -.15, .05), (-1.5, .1, .05)], .05, rope_()), g, (0, 0, 0)), g)[2])(grp('lastpost'))).location = (.3, -38, z); k = bo(t, -.6, lerp(-34.6, -33.9, lt / D), PI, 'Walk_Loop', z=gz(-.6, -34)); L1((0, -37, 1), 420, 300); cam_at(cam, V3(.1, -43.0, z + 1.15), V3(-.05, -36, z + 1.55), 27, 0, None, 3.4)
def nowhistle(lt, D, t):     # only a bee
    field_(t); z = gz(1, -25); p = V3(.9, -25, z + 1.75); bee(p + V3(-.1 + .3 * math.sin(t * 3), -.3, .42), t, 1.9); L1(p, 260, 180, 2); cam_at(cam, p + V3(0, -4.6, .2), p + V3(-.1, 0, .22), 36, 0, None, 2.4)
def uptohere(lt, D, t):      # Flowers up to here
    field_(t); y = -23.5; z = gz(0, y); k = bo(t, 0, y, 0, mouth=B_(t, 'laugh'), z=z); q = ease(min(1, max(0, (lt - .55) / .3))); arm(k, 'R', (-.75, .25, lerp(-1, -.15, q)), (-.25, .9, .05)); arm(k, 'L', (.75, .25, lerp(-1, -.15, q)), (.25, .9, .05)); h = H(k); L1(h, 420, 300); cam_at(cam, V3(.35, y - 6.4, z + 2.9), V3(0, y, z + 2.25), 30, 0, None, 3.6)
# ---------------------------------------------------------------- 26..31: the tree
def atree(lt, D, t):         # right in the middle
    middle(t, 1.05); u = ease(lt / D); k = at('bo', -.9, lerp(-12.5, -11.3, u), PI, 'Walk_Loop', t, z=gz(-.9, -12)); L1((0, -6, 3), 1500, 900, 6); cam_at(cam, V3(lerp(1.2, .5, u), lerp(-21, -18.8, u), lerp(1.6, 2.6, u)), V3(0, 0, lerp(5.2, 5.6, u)), 22, 0, None, None)
def oldman(lt, D, t, tie=True, **f):      # under the tree
    k = at('oldy', .15, -2.1, .05, 'Sitting_Idle_Loop', t, **({'mood': 'calm', 'mouth': 'closed', 'look': (-.2, -.8)} | f)); seat(k, .62); return k
def undertree(lt, D, t):
    middle(t, 1.05); k = oldman(lt, D, t); k.add_rot('chest', x=.35); k.add_rot('head', x=.2); u = ease(lt / D); [reach(k, s, V3(.0 + x * .14, -3.25, .55), (x, .1, .4)) for s, x in (('L', 1), ('R', -1))]; b = at('bo', -1.55, -5.1, PI - .35, 'Idle_Loop', t); L1((0, -3, 2), 620, 380); cam_at(cam, V3(lerp(1.9, .9, u), lerp(-11.5, -8.6, u), lerp(3.1, 2.7, u)), V3(-.1, -2, lerp(2.3, 1.85, u)), 26, 0, None, 4)
def tying(lt, D, t):         # two thin hands, one knot
    middle(t, 1.05); u = ease(min(1, max(0, (lt - .2) / 1.25))); shoe('old', u, True, (.1, -6, .02), .28, 1.25, t); L1((0, -6, 1), 300, 220, 2); q = ease(lt / D); cam_at(cam, V3(lerp(-.9, -.4, q), lerp(-11.6, -10.9, q), 2.5), V3(.1, -6, 1.15), 34, 0, None, 3.2)
def oh_(lt, D, t):           # he looks up
    middle(t, 1.05); q = ease(min(1, lt / .25)); k = oldman(lt, D, t, mood='shock', mouth=talk(t, 'O', 'small'), look=(-.35, lerp(-.8, .25, q))); k.add_rot('head', x=.35 * (1 - q)); h = H(k); L1(h, 340, 280, 2); cam_at(cam, h + V3(-.25, lerp(-4.7, -4.4, lt / D), .1), h + V3(0, 0, -.02), 33, 0, None, 2.8)
def hello(lt, D, t):         # Hello
    middle(t, 1.05); k = oldman(lt, D, t, mood='calm', mouth=talk(t, 'O', 'laugh'), look=(-.35, .3)); arm(k, 'R', (-.7, .3, .1), (-.25 + .25 * math.sin(t * 11), .2, 1)); b = at('bo', -1.5, -4.6, PI - .5, 'Idle_Loop', t); h = H(k); L1(h, 420, 300); cam_at(cam, V3(1.0, -8.6, 2.9), V3(-.25, -2, 2.2), 29, 0, None, 3.4)
def stillthere(lt, D, t):    # he looks past Bo, to the horizon
    middle(t, 1.0, 'qeve'); u = ease(min(1, lt / (D * .9))); k = at('oldy', .75, -3.6, PI + .15, 'Idle_Loop', t); b = at('bo', -.75, -4.4, PI - .1 + .0, 'Idle_Loop', t); L1((0, -4, 2), 520, 380); cam_at(cam, V3(lerp(.3, 0, u), lerp(2.9, 4.4, u), lerp(2.9, 3.6, u)), V3(0, -20, lerp(2.5, 2.2, u)), 25, 0, None, None); k.root.rotation_euler.z = .15; b.root.rotation_euler.z = -.1
def worried(lt, D, t):       # Are they still there?
    middle(t, 1.0, 'qeve'); k = at('oldy', .1, -3.6, .0, 'Idle_Loop', t, mood='shock', mouth=talk(t, 'O', 'small'), look=(.1, .1)); arm(k, 'R', (-.8, .5, .35), (.85, .35, .75)); h = H(k); u = ease(lt / D); L1(h, 400, 300); cam_at(cam, h + V3(.3, lerp(-5.4, -4.9, u), -.1), h + V3(0, 0, -.1), 33, 0, None, 3)
def cover_shot(): inthemiddle(1.9, 3., 42.)
def _mid(i, k=.5): return S_(i) + k * (E_(i) - S_(i))
SH = [(0, circle), (W0(1), nofront), (W0(2), believes), (W0(3), shh), (W0(4), loseplace), (W0(5), inwhat), (W0(6), newqueue), (W0(7), worst), (W0(8), overrope), (E_(8) + .22, gasp), (W0(9), grass), (W0(10), backinline), (W0(11), chase), (W0(12), whotold), (W0(13), thefront), (W0(14), nofront2), (E_(14) + .02, wardface), (W0(15), forty), (W0(16), satdown), (W0(17), looked), (W0(18), heads1), (_mid(18, .30), heads2), (_mid(18, .66), heads3), (W0(19), sideways), (W0(20), soidid), (W0(21), inthemiddle), (W0(22), walked), (W0(23), norope), (W0(24), nowhistle), (W0(25), uptohere), (W0(26), atree), (W0(27), undertree), (W0(28), tying), (W0(29), oh_), (W0(30), hello), (W0(31), worried), (E_(31) + .12, stillthere)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
