# IF I'M LATE, I'M THE PIZZA, Part 3 ("Send it back"): every shot is timed to build/pizza3/timing.json.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pizzaworld as pw; from pizzaworld import *
globals().update({k: v for k, v in vars(pw).items() if not k.startswith('__')}); globals().update(load_story('pizza', 3))
N_ = lambda t, r='closed': talk(t, 'N', r)
D_ = lambda t, r='closed': talk(t, 'D', r)
P_ = lambda t, r='closed': talk(t, 'P', r)
G_ = lambda t, r='closed': talk(t, 'G', r)
def bv(t, k=1.): return min(1., venv(t) * 4.5) * k if any(l['who'] == 'B' and l['s'] - .03 <= t <= l['e'] + .05 for l in LN) else 0.
def nia(t, x=0., y=0., rz=0., clip='Idle_Loop', n='nia', **f): return at(n, x, y, rz, clip, t, **({'mouth': N_(t), 'mood': 'calm'} | f))
def dad(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('pdad', x, y, rz, clip, t, **({'mouth': D_(t), 'mood': 'calm'} | f))
def post(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('post', x, y, rz, clip, t, **({'mouth': P_(t), 'mood': 'shock'} | f))
def grub(t, x=0., y=0., rz=0., clip='Idle_Loop', **f): return at('grub', x, y, rz, clip, t, **({'mouth': G_(t), 'mood': 'determined'} | f))
def sh(h, a=400, b=280, c=220): day(h, a, b, c)
def square(k=1., t=0., lid=.12, look_=(0, -.7), mouth=0., talk_=0., brow=-.3, cars=True):      # the town in the morning, he looks over the roofs
    need('townp', _townp); look('pdawn', k); light(2, V3(-22, 2, 46), V3(0, 46, 15), 42000, '#ffe0c0', 14); bigone(t, c=(0, 52, -6), s=1.55, lid=lid, look_=look_, mouth=mouth, talk_=talk_, brow=brow)
W14 = ((1, -2.5, .6), (2, 2.4, .8), (4, -1.5, 1.7), (6, 1.5, 1.9), (7, -2.9, 2.8), (8, 2.9, 2.9), (11, .0, 2.6), (13, -1.1, 3.8), (14, 1.2, 3.9), (16, -2.3, 4.7), (18, 2.4, 4.9), (20, .1, 5.0))
def crowd(t, act='cheer', dy=0., rz=0., L=W14, **k): return [folk(i, x, y + dy, rz - .06 * x, t, act, kind='del', **k) for i, x, y in L]
# ---------------------------------------------------------------- 0..2: the wave
def hook(lt, D, t):          # a street inside a monster, and a wave of cheese as high as the houses
    stomach(1.08); u = lt / D; cheese(t, lerp(15, 9.0, u), lerp(8.6, 9.4, u), 7.4); k = nia(t, -.3, lerp(.2, -3.0, u), .0, 'Sprint_Loop', mood='shock', mouth=N_(t, 'wide')); d = dad(t + .3, 1.0, lerp(.9, -1.6, u), .05, 'Sprint_Loop', mood='shock', mouth='open'); [folk(i, x * .95, y + lerp(1.2, -1.4, u), .03 * i % .2, t, 'dash', kind='del', mood='sad', mouth='small') for i, x, y in W14[:7]]; L2((0, 0, 2.5), 640, 420, 4); cam_at(cam, V3(lerp(1.6, .4, u), -11.2, lerp(3.6, 1.7, u)) + shake(t, .05, 11), V3(0, 5, 3.9), 20, lerp(-.05, .03, u), None, None)
def swallowed(lt, D, t):     # four hundred pizzas come down the throat
    u = lt / D; gullet(t, -7., 1.25); boxrain(t, lt + .6, (0, 0, 2), 5.0, 13., lane=(.5, .3, 1.75)); light(0, (0, -1, 11), (0, 0, 0), 1500, '#ffd8c0', 3); light(1, (0, 0, -3), (0, 0, 4), 500, '#ffb02a', 2); cam_at(cam, V3(.5, .3, -2.4), V3(0, 0, 8), 15, t * .35, None, None)
def hits(lt, D, t):          # and the wave hits the street
    stomach(1.05); u = lt / D; cheese(t, lerp(9.5, -1.0, u * u), 8.4, 7.4); splash((0, lerp(7, -4, u * u), 1.5), lt - .1, 'ch', '#ffb80a', 1.5); L2((0, 2, 3), 640, 420, 4); cam_at(cam, V3(.3, -9.8, 1.2) + shake(t, .05 + .22 * u, 13), V3(0, 4, 3.8), 20, .05 * math.sin(t * 6), None, None)
def onthebus(lt, D, t):      # Everybody on the bus!
    stomach(1.); bus((0, 2.2, 0), (0, 0, 0)); d = dad(t, 0, -.5, 0, mood='determined', mouth=D_(t, 'wide')); d.root.location.z = 3.45; arm(d, 'R', (-.75, .2, .75), (-.35, .1, .9)); arm(d, 'L', (.6, .25, .1), (-.1, .5, .85)); onbus(t, (0, 2.9, 0), (0, 0, 0), 6, 'wave', first=2); h = H(d); sh(h, 420, 300, 260); cam_at(cam, h + V3(.5, lerp(-6.4, -5.6, lt / D), -1.0), h + V3(0, 0, -.35), 29, .03, None, 4)
def floats(lt, D, t):        # forty people on one roof, and the bus floats
    stomach(1.05); u = lt / D; z = flood(1.7, t, 3.5); b = V3(.1 * math.sin(t), 2.0, z - .75); r = (.05 * math.sin(t * 2.4), .05 * math.sin(t * 1.9), .10 * math.sin(t * .8)); bus(b, r, t, 0); onbus(t, b, r, 8, 'cheer'); L2((0, 1, 4), 680, 460, 4); cam_at(cam, V3(lerp(-3.0, -1.2, u), -11.0, 6.2), V3(0, 3, 4.3), 21, .02 * math.sin(t * 2), None, None)
# ---------------------------------------------------------------- 3..6: two ways out
TW = ((1, -2.3, -4.2), (2, 2.3, -4.4), (4, -1.15, -5.3), (6, 1.2, -5.2), (7, 0., -4.0))
def twoways(lt, D, t):       # a dark tunnel, and an arrow pointing down
    exitway(1.); u = ease(lt / D); [folk(i, x, y, PI + .08 * x, t, 'still', kind='del') for i, x, y in TW]; k = nia(t, .1, -6.6, PI, mood='calm'); L2((0, -2, 3.5), 760, 520, 5); cam_at(cam, V3(lerp(1.6, .5, u), lerp(-16.5, -14.5, u), 4.6), V3(0, 0, lerp(5.6, 4.9, u)), 24, 0, None, None)
def nobody(lt, D, t):        # they all turn round, one after another
    exitway(1.); q = [ease(max(0, min(1, (lt - .35 - .14 * j) / .35))) for j in range(6)]; [folk(i, x, y, lerp(PI, .04 * x, q[j]), t, 'still' if q[j] < .9 else 'beg', kind='del', mood='sad', mouth='small') for j, (i, x, y) in enumerate(TW)]; k = nia(t, .1, -6.6, lerp(PI, 0, q[5]), mood='shock', mouth=N_(t, 'small'), look=(0, 0)); L2((0, -5, 3), 800, 520, 5); cam_at(cam, V3(lerp(-.6, -.2, lt / D), -13.6, 3.3), V3(0, -3, 3.3), 26, 0, None, 5)
def remembered(lt, D, t):    # page two. Her eyes light up
    stomach(.95); u = ease(lt / D); q = ease(max(0, min(1, (lt - .5) / .25))); k = nia(t, 0, 0, 0, mood='calm' if q < .5 else 'shock', mouth=N_(t, 'small' if q < .5 else 'laugh'), look=(lerp(.5, 0, q), lerp(.5, .05, q))); k.add_rot('head', z=.10 * (1 - q)); h = H(k); sh(h, 420, 300, 260); cam_at(cam, h + V3(.25, lerp(-4.9, -3.7, u), -.05), h + V3(0, 0, -.12), 36, 0, None, 2.8)
def pagetwo(lt, D, t):       # the corner Mr Grub always hid
    look('pstom', .9); u = ease(lt / D); contract((0, 0, 3.0), (0, .02 * math.sin(t * 4), 0), 1., 1); light(0, (-3, -5, 6), (0, 0, 3), 300, '#fff4e4', 2); light(1, (3, -3, 4), (0, 0, 3), 150, '#ffc0d0', 2); cam_at(cam, V3(lerp(.5, 0, u), lerp(-6.7, -5.5, u), 3.0), V3(.0, 0, 2.85), 34, lerp(.04, 0, u), None, None)
def worstfood(lt, D, t):     # forty people roll up their sleeves
    stomach(1.05); bus((0, 7.5, 0), (0, 0, 0)); crowd(t, 'cheer' if lt > D * .6 else 'still', .9); k = nia(t, 0, -1.0, 0, mood='determined', mouth=N_(t, 'laugh'), look=(0, .05)); q = .5 - .5 * math.cos(min(1, lt / 1.1) * 4 * PI); [reach(k, 'L', hs(k) + V3(lerp(-.15, .42, q), -.72, lerp(-.95, -.75, q)), (1, 0, -.6)), arm(k, 'R', (-.25, .65, -.45), (.45, .7, .35))] if lt < 1.15 else [arm(k, s, (x * .75, .2, -.35), (-x * .35, .25, -.75)) for s, x in (('L', 1), ('R', -1))]; h = H(k); L2((0, 0, 3), 620, 420, 4); u = ease(lt / D); cam_at(cam, V3(lerp(.9, .2, u), lerp(-7.0, -9.4, u), lerp(2.9, 3.3, u)), V3(0, 1, lerp(3.0, 2.95, u)), 26, 0, None, 5)
# ---------------------------------------------------------------- 8..15: the worst food in the world
def _sockp():
    r = grp('sockpile'); R = random.Random(4); [_sock(r, (R.uniform(-1.9, 1.9) * (1 - q * .22), .4 + R.uniform(-.7, .9) * (1 - q * .2), .18 + q * .36 + R.uniform(0, .1)), PAL[(i * 4) % 9], PAL[(i * 4 + 5) % 9], R.uniform(.9, 1.2), R.uniform(-1.4, 1.4)) for q in range(4) for i in range(q * 11, q * 11 + 11 - q * 2)]; return r
def socks_(lt, D, t):        # a mountain of socks, and she is standing in it
    stomach(1.); need('sockpile', _sockp); k = nia(t, 0, 1.2, 0, mood='calm', mouth=N_(t, 'laugh')); k.root.location.z = .55; q = back(min(1, lt / .2)); [arm(k, s, (x * .6, .25, lerp(-.2, .65, q)), (x * .15, .15, .95)) for s, x in (('L', 1), ('R', -1))]; bpy.context.view_layer.update(); [(lambda g, p: (setattr(g, 'location', p), setattr(g, 'rotation_euler', (0, .15 * math.sin(t * 9 + i), 0))))(need('hsock%d' % i, lambda i=i: (lambda g: (_sock(g, (0, 0, -.45), PAL[i * 3 + 1], PAL[i * 3 + 4], 1.25, 0), g)[1])(grp('hsock%d' % i))), hand(k, s) + V3(0, -.12, .30)) for i, s in enumerate('LR')]; L2((0, 1, 2.8), 560, 380, 3); cam_at(cam, V3(.4, -6.4, 2.5) + shake(t, .05 * math.exp(-lt * 6), 12), V3(0, 1, 2.75), 29, .03, None, 4)
def threeyears(lt, D, t):    # three years old: a green cloud
    stomach(.95); q = V3(0, -.3, 2.30); g = need('bsock', lambda: (lambda g: (_sock(g, (0, 0, -.1), PAL[4], PAL[7], 1.7, 0), g)[1])(grp('bsock'))); g.location = q; g.rotation_euler = (0, .10 * math.sin(t * 6), .1); [puffg(t, q + V3(x, .2, .9), i) for i, x in enumerate((-.35, .35))]; k = nia(t, .0, 2.0, 0, mood='shock', mouth=N_(t, 'small'), look=(0, -.2)); L2((0, .5, 2.8), 480, 360, 3); cam_at(cam, V3(lerp(-.5, -.2, lt / D), -5.6, 3.1), V3(0, 1, 2.95), 31, 0, 5.2, 4)
def puffg(t, c, n): need('stink%d' % n, lambda: Motes(glow('stinkm', '#8ae05a', 1.1), 30, n)).set(c, (.35, .2, 1.3), t, .055, .6)
def soap(lt, D, t):          # Soap!
    stomach(1.); k = post(t, 0, .4, 0, mood='calm', mouth=P_(t, 'laugh')); q = back(min(1, lt / .2)); p = hs(k) + V3(0, lerp(-1.05, -.55, max(0, min(1, q * 1.6 - .6))), lerp(-1.4, .95, q)); g = need('bigsoap', lambda: (lambda g: (box(g, (1.5, .7, .8), (0, 0, 0), mat('soap1', '#ffb0d0', .12), .26, seg=6), P(text('SOAP', .34, mat('so_t', '#b8145a', .4), .02), g, (0, -.36, 0), (X90, 0, 0)), g)[2])(grp('bigsoap'))); g.location = p; g.rotation_euler = (.1, .08 * math.sin(t * 10), 0); [reach(k, s, p + V3(x * .68, .0, -.25), (x, .1, -.4)) for s, x in (('L', 1), ('R', -1))]; gl = nw.glassy('se_b', .03, .25); [setattr(need('bub%d' % i, lambda i=i: ball(grp('bub%d_' % i), (0, 0, 0), .07 + .025 * (i % 4), gl)), 'location', p + V3((-1, 1)[i % 2] * (.86 + .30 * (i // 2 % 4) + .03 * math.sin(t * 3 + i)), -.25, (t * .9 + i // 8 * 1.1 + (i // 2 % 4) * .47 + i % 2 * .3) % 2.2 - 1.0)) for i in range(16)]; h = H(k); sh(h, 420, 300, 260); cam_at(cam, h + V3(.3, -6.0, -.1), h + V3(0, 0, .0), 31, 0, None, 3.5)
def andonions(lt, D, t):     # And onions.
    stomach(1.); onions((0, .2, 0), 1.0); k = nia(t, -1.25, 1.9, .2, mood='calm', mouth=N_(t, 'laugh'), look=(.4, -.3)); arm(k, 'L', (.55, .55, -.35), (.5, .6, .2)); L2((0, .5, 2), 560, 380, 3); u = ease(lt / D); cam_at(cam, V3(lerp(1.2, .7, u), lerp(-6.6, -5.8, u), 2.7), V3(-.15, 1, 2.1), 28, 0, None, 4)
def notonions(lt, D, t):     # Not onions.
    stomach(.95); k = dad(t, 0, 0, 0, mood='shock', mouth=D_(t, 'small'), look=(-.3, -.4)); k.add_rot('head', y=.20 * math.sin(t * 9)); h = H(k); sh(h, 420, 300, 260); cam_at(cam, h + V3(.1, lerp(-4.9, -4.3, lt / D), -.05), h + V3(0, 0, -.14), 35, 0, None, 2.8)
def dadlook(lt, D, t):       # Dad.
    stomach(.95); k = nia(t, 0, 0, 0, mood='determined', mouth=N_(t), look=(0, 0)); [arm(k, s, (x * .35, .45, -.65), (-x * .85, .35, .15)) for s, x in (('L', 1), ('R', -1))]; h = H(k); sh(h, 420, 300, 260); cam_at(cam, h + V3(-.1, -4.0, -.05), h + V3(0, 0, -.12), 37, 0, None, 2.6)
def fine(lt, D, t):          # Fine.
    stomach(.95); k = dad(t, 0, 0, 0, mood='sad', mouth=D_(t), look=(0, -.5)); k.add_rot('head', x=.14); h = H(k); sh(h, 420, 300, 260); cam_at(cam, h + V3(.1, -4.2, -.05), h + V3(0, 0, -.10), 36, 0, None, 2.8)
def lies(lt, D, t):          # he closes his eyes and lies down in them
    stomach(1.); onions((0, 0, 0), 1.15); q = ease(min(1, lt / .28)); k = dad(t, .0, .9, 0, mood='closed', mouth=D_(t)); k.root.rotation_euler = Euler((-1.38 * q, 0, 0)); k.root.location = V3(0, lerp(1.3, -1.2, q), lerp(.5, 1.25, q)); [arm(k, s, (x * .9, .1, .1), (x * .9, .2, .1)) for s, x in (('L', 1), ('R', -1))]; L2((0, 0, 2), 520, 360, 3); cam_at(cam, V3(lerp(.5, .2, lt / max(D, .1)), -3.4, 7.0), V3(0, .5, 1.1), 26, 0, None, None)
# ---------------------------------------------------------------- 16..20: jump
def _jz(t):
    j = WD(16, 3); q = (t - j) / .62
    if t < j: a = (t - S_(16)) / max(.05, j - S_(16)) * 3; return -.14 * abs(math.sin(a * PI)), 0
    return (3.0 * 4 * q * (1 - q), q) if q < 1 else (0., q)
def jump(lt, D, t):          # forty people, all at the same time
    stomach(1.05); z, q = _jz(t); F = crowd(t, 'cheer' if q > 0 else 'still', .3)
    for f in F: f.root.location.z = max(0, z); f.root.scale = (f.h, f.h, f.h * (1 + min(0, z) * .9 + .10 * (0 < q < .5)))
    k = nia(t, -.85, -.9, .0, 'Jump_Loop' if q > 0 else 'Idle_Loop', mood='determined', mouth=N_(t, 'laugh'), look=(0, .1)); d = dad(t, .85, -.8, -.0, 'Jump_Loop' if q > 0 else 'Idle_Loop', mood='closed', mouth='laugh')
    for o in (k, d): o.root.location.z += max(0, z); (q > 0) and [arm(o, s, (x * .6, .15, .6), (x * .15, .1, .95)) for s, x in (('L', 1), ('R', -1))]
    L2((0, 1, 3 + z * .6), 640, 440, 4); u = ease(lt / D); cam_at(cam, V3(lerp(-.8, .2, u), -10.6, 2.2), V3(0, 1, 3.1 + max(0, z) * .55), 22, 0, None, None)
def land(lt, D, t):          # BOOM
    stomach(1.05); q = min(1, lt / .10); s_ = math.exp(-max(0, lt - .10) * 7); F = crowd(t, 'cheer', .3)
    for f in F: f.root.location.z = 1.2 * (1 - q); f.root.scale = (f.h * (1 + .16 * s_ * q), f.h, f.h * (1 - .26 * s_ * q))
    k = nia(t, -.85, -.9, 0, mood='determined', mouth='laugh'); d = dad(t, .85, -.8, 0, mood='closed', mouth='laugh'); [setattr(o.root.location, 'z', 1.2 * (1 - q)) for o in (k, d)]; [o.add_rot('head', x=.3 * s_) for o in (k, d)]; dust(t, -.5, lt - .10, 2.4); splash((0, 1, .3), lt - .10, 'ch', '#ffb80a', 1.0); L2((0, 1, 2.6), 680, 440, 4); cam_at(cam, V3(.2, -9.6, 1.5) + shake(t, .34 * s_ * (lt > .08), 15), V3(0, 1, 2.9 - .25 * s_), 22, .03 * s_, None, None)
def ugh(lt, D, t):           # outside: he turns green
    v = bv(t); q = ease(min(1, lt / max(.4, D))); bigset(1.1, t, mouth=.10 + .35 * v, lid=.42, look_=(0, -.2), brow=-1., sick=.75 * q); bigL(); cam_at(cam, V3(1.2, lerp(-22, -20.5, lt / D), 7.5) + shake(t, .05, 7), V3(0, 1, 13.4), 21, .02, None, None)
def whatdid(lt, D, t):
    v = bv(t); bigset(1.1, t, mouth=.15 + .45 * v, lid=.30, look_=(.4 * math.sin(t * 2.4), -.8), brow=-1., sick=.85); bigL(); cam_at(cam, V3(lerp(-2.2, -1.2, lt / D), -19, 8.8), V3(0, 1, 13.2), 21, -.02, None, None)
def us(lt, D, t):            # US! very small, from inside
    bigset(1.1, t, mouth=1., lid=.1, look_=(0, -1.), brow=-.8, sick=.85); k = nia(t, 0, 1.9, 0, mood='determined', mouth=N_(t, 'wide')); k.root.location.z = 4.80; [arm(k, s, (x * .55, .15, .65), (x * .25, .1, .95)) for s, x in (('L', 1), ('R', -1))]
    for i, x, y in ((1, -1.7, 2.8), (2, 1.6, 2.7), (4, -2.9, 3.5), (6, 2.8, 3.4), (7, .1, 4.0)): folk(i, x, y, 0, t, 'cheer', kind='del').root.location.z += 4.75
    light(0, (-6, -14, 14), (0, 2, 6), 4200, '#fff0dc', 6); light(1, (4, -5, 9), (0, 2, 6.5), 900, '#ffd8c8', 3); cam_at(cam, V3(.6, lerp(-13.5, -12.2, lt / D), 7.8), V3(0, 1, 7.9), 20, 0, None, None)
def money(lt, D, t):         # I want my money back!
    v = bv(t); u = lt / D; bigset(1.1, t, mouth=.15 + .55 * v, lid=.22, look_=(.2, -.9), brow=-.9, sick=1.); bigL(); cam_at(cam, V3(lerp(1.6, .6, u), lerp(-20, -18, u), 8.6) + shake(t, .05 + .08 * u, 9), V3(0, 1, 12.9), 21, .02 * math.sin(t * 3), None, None)
def holds(lt, D, t):         # his cheeks fill. His eye goes wide
    u = min(1, lt / D); g = bigset(1.1, t, mouth=0., lid=0., look_=(0, 0), brow=-1., sick=1.); g.scale = (1.0 + .07 * u, 1.0, 1.0 - .04 * u); bigL(); cam_at(cam, V3(0, lerp(-20, -17, u), 9.5) + shake(t, .05 + .2 * u, 15), V3(0, 1, 12.6), 21, 0, None, None)
def burp(lt, D, t):          # BUUURP
    bigset(1.15, t, mouth=ease(min(1, lt / .12)), lid=.6, look_=(0, .5), brow=-.5, sick=1. - .5 * min(1, lt / max(D, .1)), tongue=.10 + .05 * math.sin(t * 30)); u = lt
    for i, (x, zv, v, a) in enumerate(((-.5, 5.0, 21, 1), (.9, 7.5, 16, 2), (-2.2, 6.2, 18, 4), (2.6, 4.2, 20, 6), (-3.2, 8.5, 14, 7), (1.6, 9.6, 13, 8), (-.9, 10, 12, 11), (3.4, 7.6, 15, 13))): f = folk(a, x * (.6 + 1.1 * u), 3 - v * u, .3 * x + t * 2, t, 'cheer', kind='del'); f.root.location.z = 6.2 + zv * u - 4.5 * u * u; f.root.rotation_euler = Euler((t * 2.2 * (-1) ** i + i, .6 * math.sin(t * 3 + i), t * 1.5 + i))
    bus((lerp(0, 1.2, u), 4 - 11 * u, 6.0 + 7.5 * u - 2.5 * u * u), (-.5 + .5 * u, .25 * u, .4 * u), t, 8); stuff(t, lt, (0, -2 - 9 * u, 6.5), 7.0, 6., 1.5, .9); splash((0, -1, 7), lt, 'ch', '#ffb80a', 1.5); bigL(); cam_at(cam, V3(1.0, -25, 5.2) + shake(t, .35 * math.exp(-lt * 1.5), 14), V3(0, 0, 10.2), 20, .05 * math.sin(t * 12) * math.exp(-lt * 2), None, None)
# ---------------------------------------------------------------- 21..22: flying home
FL_ = ((1, -2.3, 2.0, 2.4), (2, 2.3, 1.4, 1.6), (4, -2.5, .5, -1.5), (6, 2.2, 2.2, -2.0), (7, -1.4, 4.0, 4.0), (8, 1.5, 4.4, 4.4), (11, .3, 3.5, -3.6))
def flew(lt, D, t):          # a bus against the sunrise, people, boxes, socks
    skyhome(t, 1.1, 7.); light(0, (-8, -10, 8), (0, 1, 1), 2000, '#ffe4b8', 6); light(1, (9, 4, 2), (0, 1, 1), 1200, '#ffb0c0', 5); b = V3(0, 3.2 + .0, .2 + .3 * math.sin(t * 2)); r = (.10 * math.sin(t * 1.7), .12 * math.sin(t * 1.3), .55 + .2 * math.sin(t * .9)); bus(b, r, t, 4); onbus(t, b, r, 6, 'cheer', first=4)
    for i, x, y, z in FL_: f = folk(i, x, y, .3 * math.sin(t + i), t, 'cheer', kind='del'); f.root.location.z = z + .3 * math.sin(t * 2.3 + i) - 1; f.root.rotation_euler = Euler((.5 * math.sin(t * 1.9 + i * 2), .5 * math.sin(t * 1.5 + i), .4 * math.sin(t + i)))
    R = random.Random(1); need('stuff', _stuff); [(setattr(j, 'location', (p.x * 1.1, 1 + p.y, -6 + ((a * 3 + t * (1. + v)) % 13))), setattr(j, 'rotation_euler', (t * 2 * v + a, t + a, a)), setattr(j, 'scale', (.8,) * 3)) for j, p, a, v in SX]; u = lt / D; cam_at(cam, V3(lerp(-1.5, .9, u), -12.5, -.6), V3(0, 2, lerp(.9, 1.3, u)), 21, lerp(-.10, .06, u), None, None)
def handinhand(lt, D, t):    # the two of them, holding hands in the air
    skyhome(t, 1.1, 7.); k = nia(t, -.95, 0, .35, 'Jump_Loop', mood='closed' if lt % 1.4 < .5 else 'calm', mouth=N_(t, 'laugh'), look=(.5, 0), z=.0); d = dad(t, .95, .1, -.35, 'Jump_Loop', mood='calm', mouth='laugh', look=(-.5, -.3), z=.1 * math.sin(t * 2)); p = V3(0, -.35, 1.95 + .1 * math.sin(t * 3)); reach(k, 'L', p + V3(-.08, 0, 0)); reach(d, 'R', p + V3(.08, 0, 0)); arm(k, 'R', (-.9, .1, .35), (-.7, .1, .7)); arm(d, 'L', (.9, .1, .35), (.7, .1, .7)); light(0, (-4, -6, 5), (0, 0, 2.6), 520, '#ffe4b8', 3); light(1, (4, 4, 4), (0, 0, 2.6), 420, '#ffb0c0', 3); cam_at(cam, V3(lerp(-.6, .4, lt / D), -7.2, 2.3), V3(0, 0, 2.65), 28, .06 * math.sin(t * 1.5), None, 5)
def postman(lt, D, t):       # the postman lands on a doorstep, and finally delivers his letter
    doorstep(1.1); q = min(1, lt / .45); g = math.exp(-max(0, lt - .45) * 6) * (q >= 1); z = 6.5 * (1 - q * q); k = post(t, .1, .3, 0 if lt < 1.3 else 0, 'Jump_Loop' if q < 1 else 'Idle_Loop', mood='shock' if lt < .9 else 'calm', mouth='open' if lt < .9 else 'laugh', look=(0, 0)); k.root.location.z = .40 + z - .22 * g; w = ease(max(0, min(1, (lt - .95) / .3))); p = hs(k) + V3(-.30, -.62, lerp(-1.5, -.98, w)); letter(p + V3(0, -.10, .12), (0, .05 * math.sin(t * 9), .08), .80); reach(k, 'R', p + V3(-.18, .08, -.12)); q >= 1 and dust(t, .3, lt - .45, 1.0); light(0, (-3.5, -6, 6), (0, .5, 2.6), 620, '#ffe8c8', 3); light(1, (4, -2, 5), (0, .5, 2.6), 320, '#ffb0c0', 3); cam_at(cam, V3(lerp(1.0, .4, lt / D), -7.6, 2.6) + shake(t, .14 * g, 13), V3(0, 1, 2.95), 27, 0, None, 5)
# ---------------------------------------------------------------- 23..30: whose rule?
def late(lt, D, t):          # You're late!
    square(1.1, t, lid=.9); q = back(min(1, lt / .22)); k = grub(t, .35, .2, -.05, mouth=G_(t, 'wide'), look=(0, .05)); h = H(k); p = h + V3(-.80, -.75, lerp(-1.6, .35, q)); contract(p, (0, .06 * math.sin(t * 13), .1), .42, 0); reach(k, 'R', p + V3(.25, .12, -.45)); arm(k, 'L', (.55, .45, .0), (.05, .6, .7)); k.root.location.z += .05 * abs(math.sin(t * 9)); sh(h, 440, 300, 260); cam_at(cam, h + V3(.2, -5.6, -.1), h + V3(-.18, 0, -.22), 32, .03, None, 3.4)
def threelate(lt, D, t):     # Three years late! (to the two of them, still smoking)
    square(1.1, t, lid=.9); k = nia(t, -.85, .6, .25, mood='calm', mouth='small', look=(.3, 0)); d = dad(t, .80, .9, -.1, mood='calm', mouth='small', look=(-.2, -.3)); g = at('grub', .55, -3.2, PI - .15, 'Idle_Loop', t, mood='determined', mouth='wide'); arm(g, 'R', (-.55, .5, .25), (-.2, .5, .85 + .1 * math.sin(t * 20))); [puffy3(t, hs(o) + V3(0, 0, .5), i) for i, o in enumerate((k, d))]; L2((0, 0, 2.6), 620, 420, 4, '#ffe8c8', '#ffb0c0'); cam_at(cam, V3(-.8, -8.6, 3.2), V3(-.05, 0, 2.8), 27, 0, None, 5)
def puffy3(t, c, n): need('smk%d' % n, lambda: Motes(mat('smkm', '#c8b8c0', .9), 18, n)).set(c, (.3, .2, .9), t, .07, .5)
def knowrule(lt, D, t):      # You know the rule!
    square(1.05, t, lid=.9); u = ease(lt / D); contract((-.0, -.2, 3.0), (0, .03 * math.sin(t * 14), .02), .86, 0); k = grub(t, .0, 1.3, 0, z=1.1, mouth=G_(t, 'wide')) if 0 else None; L2((0, 0, 3), 520, 300, 3, '#ffe8c8', '#ffb0c0'); cam_at(cam, V3(lerp(.5, .1, u), lerp(-5.6, -4.9, u), 3.0), V3(0, 0, 2.95), 32, 0, None, None)
def monsters(t, w=0., rise=1., oy=0.):      # they stand behind her: the volcano, the octopus, the giant's slipper. And all of them shake their heads
    lavam(t, (-2.95, 4.7 + oy, lerp(-5, 0, rise)), .14 + .22 * w * math.sin(t * 9), .88, 0, (.2, .2), (.2, -.5)); octo(t, (2.95, 4.9 + oy, lerp(-6, .1, rise)), -.14 + .2 * w * math.sin(t * 9 + 1), .84, (-.2, -.5), 0., .15)
def whose(lt, D, t):         # Whose rule?
    square(1.1, t, lid=.15, look_=(0, -.9)); q = ease(min(1, max(0, lt - .25) / .5)); u = ease(lt / D); k = nia(t, 0, -1.2, 0, mood='determined' if lt > .5 else 'calm', mouth=N_(t), look=(0, 0)); monsters(t, 0, q); L2((0, 0, 3), 700, 480, 4, '#ffe8c8', '#ffb0c0'); cam_at(cam, V3(lerp(.3, .1, u), lerp(-6.2, -13.0, u), lerp(3.2, 3.0, u)), V3(0, 2, lerp(3.0, 5.0, u)), lerp(30, 21, u), 0, None, None)
def neverliked(lt, D, t):    # a very small voice for a mountain
    v = bv(t); u = lt / D; square(1.1, t, lid=.28, look_=(.3 * math.sin(t * 2), -.8), talk_=.10 + .25 * v, brow=-1.); monsters(t, 1.); L2((0, 4, 4), 1200, 700, 6, '#ffe8c8', '#ffb0c0'); cam_at(cam, V3(lerp(-1.0, -.4, u), -8.5, 2.4), V3(0, 16, 10.5), 18, 0, None, None)
def inthecontract(lt, D, t): # It was in the contract.
    v = bv(t); u = ease(lt / D); square(1.1, t, lid=.35, look_=(0, -1.), talk_=.08 + .25 * v, brow=-1.); g = at('grub', 0, -.6, PI, 'Idle_Loop', t, mood='shock', mouth='small'); g.add_rot('head', x=-.25); L2((0, 0, 3), 700, 480, 4, '#ffe8c8', '#ffb0c0'); cam_at(cam, V3(lerp(.9, .3, u), -8.0, 1.5), V3(0, 12, 9.3), 20, 0, None, None)
def neverrule(lt, D, t):     # she takes the paper out of his hand and turns it over
    square(1.1, t, lid=.3); u = ease(lt / D); k = nia(t, 0, 0, 0, mood='determined', mouth=N_(t), look=(0, -.15 if lt < D * .5 else 0)); h = H(k); p = h + V3(0, -.85, -1.12); contract(p, (-.25, 0, PI if lt > .0 else 0), .46, 0); [reach(k, s, p + V3(x * .46, .05, .05)) for s, x in (('L', 1), ('R', -1))]; sh(h, 440, 300, 260); cam_at(cam, h + V3(lerp(.5, .1, u), lerp(-5.4, -4.6, u), -.05), h + V3(0, 0, -.36), 33, 0, None, 3)
def hisname(lt, D, t):       # It was his.
    look('pdawn', 1.05); u = ease(lt / D); signature((0, 0, 3.0), (0, .015 * math.sin(t * 3), .03), .62); light(0, (-3, -5, 6), (0, 0, 3), 280, '#fff4e4', 2); light(1, (3, -3, 4), (0, 0, 3), 130, '#ffc0d0', 2); cam_at(cam, V3(lerp(.6, .1, u), lerp(-5.9, -4.9, u), 3.0), V3(0, 0, 2.95), 31, lerp(-.06, 0, u), None, None)
def gulpg(lt, D, t):         # everybody looks at Mr Grub
    square(1.1, t, lid=.3); k = grub(t, 0, 0, 0, mood='shock', mouth='small', look=(.8 * math.sin(t * 7), .1)); h = H(k); q = ease(min(1, lt / .4)); k.root.location.z -= .25 * q; [reach(k, s, hs(k) + V3(x * .25, -.62, -.95)) for s, x in (('L', 1), ('R', -1))]; h = H(k); [folk(i, x, 1.8, .0 if 0 else -.35 * x, t, 'still', kind='del', mood='sad', mouth='small') for i, x in ((2, -1.5), (6, 1.5))]; sh(h, 440, 300, 260); cam_at(cam, h + V3(.1, lerp(-5.0, -4.3, lt / D), .25), h + V3(0, 0, -.16), 35, 0, None, 3)
# ---------------------------------------------------------------- 31..34: and now
def deliveries(lt, D, t):    # now he does the deliveries
    volcano(1.1); u = lt / D; lavam(t, (2.0, 8.5, 0), -.25, 1.25, .5, (2.6 + .2 * math.sin(t * 12), 2.6), (-.3, -.3)); k = ride(t, lerp(.9, -.5, u), lerp(8.0, -2.6, u), .06, 22, .45 * abs(math.sin(t * 7)), .05 * math.sin(t * 9), .06 * math.sin(t * 11), n='grub', mood='shock', mouth='wide'); L2((0, 2, 2), 900, 560, 4, '#ffd8a8', '#ff9aa8'); cam_at(cam, V3(-1.0, -8.0, 1.3) + shake(t, .06, 11), V3(0, 5, 3.6), 22, -.04, None, None)
def wemake(lt, D, t):        # and my dad and I make the pizza
    shop(1.1); twocaps(); q = (t * 1.25) % 1; k = nia(t, -.95, 1.55, .15, n='niah', mood='calm', mouth=N_(t, 'laugh'), look=(.3, .6), z=.75); d = dad(t, 1.0, 1.55, -.15, mood='calm', mouth='laugh', look=(-.4, .2), z=.75); pz = hs(k) + V3(.35, -.35, .55 + 1.6 * 4 * q * (1 - q)); pizza(pz, (.25 * math.sin(t * 5), .2, t * 7), .55); [arm(k, s, (x * .45, .35, .45 + .2 * (q < .2)), (x * .1, .25, .95)) for s, x in (('L', 1), ('R', -1))]; r = V3(1.0, .30, 1.62); pbox(r + V3(-.1, .1, -.12), (0, 0, 0), 1., .72); [reach(d, s, r + V3(x * .25, .25, .35 + .12 * math.sin(t * 9 + x))) for s, x in (('L', 1), ('R', -1))]; sh(V3(0, 1, 3.2), 460, 300, 260); u = ease(lt / D); cam_at(cam, V3(lerp(-.6, .2, u), lerp(-7.6, -6.8, u), 3.6), V3(.02, 1, 3.15), 26, 0, None, 5)
def iflate(lt, D, t):        # and if it's late? two caps on the hook
    shop(1.05); twocaps(); k = nia(t, -.72, 1.2, .1, n='niah', mood='calm', mouth=N_(t, 'laugh'), look=(0, 0), z=-.25); h = H(k); u = ease(lt / D); [arm(k, s, (x * .4, .3, -.75), (x * .5, .5, .8)) for s, x in (('L', 1), ('R', -1))]; sh(h, 430, 300, 260); cam_at(cam, h + V3(.75, lerp(-5.8, -5.2, u), .35), h + V3(.52, 0, .12), 31, 0, None, 4)
def canwait(lt, D, t):       # I can wait.
    v = bv(t); u = lt / D; bigset(1.1, t, w='pbig', mouth=.12 + .35 * v, lid=.30, look_=(0, -1.), brow=-.4); bigL(); cam_at(cam, V3(lerp(-1.4, -.6, u), lerp(-19.5, -18.0, u), 9.2), V3(0, 1, 13.0), 21, 0, None, None)
def theend(lt, D, t):        # Mr Grub, one small pizza, and a clock that is nearly done
    q = ease(max(0, min(1, (lt - .9) / 1.3))); bigset(1.1, t, mouth=.55 * q, lid=.22 - .1 * q, look_=(0, -1.), brow=-.3 + .6 * q); scooter(1.8, -9.8, .9, t, 0); k = grub(t, -.1, -9.6, PI if 0 else 0, mood='shock', mouth='small', look=(.6 * math.sin(t * 5), .3)); p = hs(k) + V3(0, -.72, -1.05); pbox(p, (.1, 0, 0), 0, .60); [reach(k, s, p + V3(x * .42, .05, -.02)) for s, x in (('L', 1), ('R', -1))]; bigL(); light(2, V3(-3.5, -16, 5), V3(0, -9.6, 1.5), 900, '#ffe2b8', 3); u = ease(min(1, lt / D)); cam_at(cam, V3(lerp(-1.0, -.3, u), lerp(-16.8, -24.5, u), lerp(2.0, 2.8, u)), V3(0, lerp(-7, 0, u), lerp(2.9, 9.4, u)), lerp(25, 20, u), 0, None, None)
def cover_shot(): flew(1., 2., 35.2)
def _mid(i, k=.5): return S_(i) + k * (E_(i) - S_(i))
SH = [(0, hook), (W0(1), swallowed), (_mid(1, .62), hits), (W0(2), onthebus), (E_(2) + .05, floats), (W0(3), twoways), (W0(4), nobody), (W0(5), remembered), (W0(6), pagetwo), (W0(7), worstfood), (W0(8), socks_), (W0(9), threeyears), (W0(10), soap), (W0(11), andonions), (W0(12), notonions), (W0(13), dadlook), (W0(14), fine), (W0(15), lies), (W0(16), jump), (max(E_(16) + .12, WD(16, 3) + .54), land), (W0(17), ugh), (W0(18), whatdid), (W0(19), us), (W0(20), money), (E_(20) + .05, holds), (E_(20) + .48, burp), (W0(21), flew), (_mid(21, .72), handinhand), (W0(22), postman), (W0(23), late), (W0(24), threelate), (W0(25), knowrule), (W0(26), whose), (W0(27), neverliked), (W0(28), inthecontract), (W0(29), neverrule), (W0(30), hisname), (E_(30) + .04, gulpg), (W0(31), deliveries), (W0(32), wemake), (W0(33), iflate), (W0(34), canwait), (E_(34) + .15, theend)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
