# THE HUNDRED-YEAR RACE, Part 3 ("Look back"): every shot is timed to build/race3/timing.json.
#   python3 tools/blender/race03.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> | cover <out>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import raceworld as rw; from raceworld import *
globals().update({k: v for k, v in vars(rw).items() if not k.startswith('__')}); globals().update(load_story('race', 3))
K_ = lambda t, r='closed': talk(t, 'K', r)
J_ = lambda t, r='open': talk(t, 'J', r)
O_ = lambda t, r='laugh': talk(t, 'O', r)
def sun3(k, a=320, b=300, c=260): day(H(k), a, b, c)
def jun(t, x=0., y=0., rz=0., **f): return kit(t, x, y, rz, n='jun', **({'mood': 'shock', 'mouth': 'open'} | f))
def edge(back=9, front=60, ink=14., a=.9, **k): zone(front=front, back=back, **k); ez(ink1=ink); skyfade(0, a)
# ---------------------------------------------------------------- 0..6: one road, two torches
def _duel(t, g, **c): a = kit(t, 0, g, 0, mood='determined', mouth='open'); b = jun(t + .2, 0, -g, PI); light(0, (9, -5, 7), (0, 4, 3), 760, '#fff0dc', 4); light(1, (9, 5, 7), (0, -4, 3), 760, '#fff0dc', 4); light(2, (-8, 0, 7), (0, 0, 3), 500, '#b8ccf0', 3); return a, b
def hook(lt, D, t):          # over his shoulder: she comes straight at him, and there is no room
    place('town', t, 1.1); u = lt / D; g = lerp(8.2, 3.6, ease(u)); zone(c=(0, g), front=5.5, back=15, amp=3.); ez(ink1=10.); skyfade(.3, .25); a = kit(t, .35, g, 0, mood='shock' if u < .5 else 'terror', mouth=K_(t, 'small')); b = jun(t + .2, -1.25, -1.5, PI); dust(t, y=g + .5); h = H(a); day(h, 460, 330, 300); light(3, (2.5, -6, 5), (-1.2, -1.5, 3), 240, '#dfe8ff', 2); rcam(t, (lerp(.3, .1, u), lerp(-8.4, -7.2, u), 3.1), (.1, 4, 2.9), 27, .09, 5)
def straight(lt, D, t): place('void', t, 1.); u = ease(lt / D); j = jun(t, y=lerp(5, -.4, u), mood='terror' if u > .5 else 'shock'); dust(t, y=.5, col='#c8d0e0'); sun3(j, 300, 260, 220); rcam(t, (.8, -6.4, 1.5), (0, 0, 2.85), 29, .10, 2.8)
def _shout(t, n, side, mo, d=4.0, tw=0., up=0., lens=36):
    place('void', t, 1.); k = kit(t, n=n, mood=mo, mouth=K_(t, 'small') if n == 'kit' else J_(t, 'small'), look=(side * -.15, 0)); h = hs(k); sun3(k, 300, 260, 220); dust(t, y=.6, col='#c8d0e0'); rcam(t, h + V3(side, -d, up), h + V3(0, 0, -.28), lens, .08, 2.4, tw)
def move_(lt, D, t): _shout(t, 'jun', -.9, 'angry', lerp(4.4, 3.7, back(lt / .25)), -.10)
def youmove(lt, D, t): _shout(t, 'kit', .9, 'angry', lerp(4.4, 3.7, back(lt / .25)), .10)
def icant(lt, D, t): _shout(t, 'jun', -1.3, 'terror', lerp(4.6, 3.8, ease(lt / D)), -.05, -.3)
def myfamily(lt, D, t):      # over her shoulder: he is ten steps away
    place('void', t, 1.); u = ease(lt / D); k = kit(t, 0, 0, 0); j = jun(t + .2, -.15, lerp(-11, -8, u), PI, mood='angry', mouth=J_(t)); h = hs(k); light(0, (-5, 3, 8), (0, -8, 3), 900, '#fff0dc', 4); light(1, h + V3(3, 4, 2), h, 300, '#b8ccf0', 2); rcam(t, h + V3(-1.9, lerp(5.4, 4.8, u), .55), (.1, -9, 2.9), 33, .07, 5)
def myfamily2(lt, D, t): _shout(t, 'kit', 1.2, 'angry', lerp(4.7, 3.5, ease(lt / D)), .06, -.15, 35)
# ---------------------------------------------------------------- 7..10: the same words, twice
def _hand(t, old, kid, pl, sky, col):
    """side by side at full speed: the torch goes from one to the other"""
    place(pl, t, 1.05, sky=sky); a = run(kid, t, 1.05, 0, 0, mood='shock', mouth='open', look=(.5, .1)); b = run(old, t + .17, -1.05, .1, 0, mood='determined', mouth='open', look=(-.3, 0)); tails(a, t); tails(b, t + .4); arm(b, 'L', (.75, .55, -.1), (.7, .5, .45)); p = hand(b, 'L'); torch('kit', p + UP * .05, (.15, .1, 0), t); reach(a, 'R', p + V3(.10, 0, .32), (-.2, -.3, -1)); dust(t, .6, 0); return a, b
def two1(lt, D, t): a, b = _hand(t, 'finn', 'kit', 'meadow', None, 0); sun3(a, 420, 320, 300); rcam(t, (-.2, lerp(-8.4, -8.0, lt / D), 2.1), (0, 0, 2.9), 32, .06)
def two2(lt, D, t): a, b = _hand(t, 'junp', 'jun', 'sea', 'rsea', 0); sun3(a, 420, 320, 300); rcam(t, (-.2, lerp(-8.4, -8.0, lt / D), 2.1), (0, 0, 2.9), 32, .06)
def _never(lt, D, t, old, kid, pl, sky): a, b = _hand(t, old, kid, pl, sky, 0); b.face(mood='sad', mouth='wide' if venv(t) > .08 else 'open', look=(-.4, 0), blink=0); b.add_rot('head', y=.25, x=-.06); h = hs(b); day(h, 420, 320, 300); rcam(t, h + V3(.9, lerp(-3.9, -3.5, lt / D), -.1), h + V3(.1, 0, -.22), 38, .06)
def same1(lt, D, t): _never(lt, D, t, 'finn', 'kit', 'meadow', None)
def same2(lt, D, t): _never(lt, D, t, 'junp', 'jun', 'sea', 'rsea')
# ---------------------------------------------------------------- 11..15: past each other
def finger_(lt, D, t):       # by a finger, in slow motion
    q = t * .35; place('void', q, 1.); g = lerp(2.9, -1.2, (lt / D) ** .9); a = kit(q * 1., .62, g, 0, mood='terror', mouth='open', look=(.6, 0)); b = jun(q + .2, -.62, -g, PI, look=(.6, 0), mood='terror'); light(0, (9, -5, 7), (0, 1, 3), 640, '#fff0dc', 4); light(1, (8, 6, 7), (0, 0, 3), 560, '#fff0dc', 4); light(2, (-8, 0, 7), (0, 0, 3), 460, '#b8ccf0', 3); cam_at(cam, V3(lerp(10.5, 8.5, ease(lt / D)), -3.2, 2.2), V3(0, 0, 3.0), 27, 0, None, 5)
def scarves(lt, D, t):       # red and blue touch
    q = t * .4; place('void', q, 1.); g = lerp(-1.6, -3.0, ease(lt / D)); a = kit(q, .62, g, 0, mood='shock', mouth='open', look=(-.9, 0)); b = jun(q + .2, -.62, -g, PI, mood='shock', look=(-.9, 0)); tails(a, q * 1.4, 1., (-.38, 1, .18)); tails(b, q * 1.4, 1., (.38, -1, .18)); light(0, (4, -3, 7), (0, 0, 2.9), 420, '#fff0dc', 3); light(1, (-5, 4, 7), (0, 0, 2.9), 360, '#b8ccf0', 3); spark(t, V3(0, 0, 3.0), t - lt + .1, 'c', 4, 1.2); cam_at(cam, V3(4.6, -4.2, 4.6), V3(0, 0, 2.75), 30, 0, None, 3)
def hisnothing(lt, D, t): place('void', t, 1.); k = kit(t); h = hs(k); u = ease(lt / D); light(0, h + V3(-3, 5, 2.5), h, 260, '#fff0dc', 3); light(1, h + V3(3, -4, 2), h, 240, '#b8ccf0', 2); rcam(t, h + V3(lerp(.8, .2, u), lerp(5.0, 10.5, u), lerp(.4, 2.2, u)), h + V3(0, -6, -.6), 28, .07, None)
def notnothing(lt, D, t):    # a road draws itself under her feet, then houses, a harbour
    place('sea', t, 1.); u = ease(lt / (D * .9)); zone(front=lerp(.5, 40, u ** 1.6), back=lerp(1, 30, u), amp=4.); ez(ink1=22.); skyfade(1 - u, 1 - u); k = kit(t, mood='shock', mouth='laugh' if u > .4 else 'open', look=(-.5, .2)); k.add_rot('head', x=-.10); sun3(k, 440, 330, 300); rcam(t, (1.3, lerp(-6.4, -8.8, u), lerp(1.6, 3.2, u)), (-.5, .5, 3.0), 27, .06, 5)
def tworibbons(lt, D, t):    # from above: two ribbons of world out of one point
    place('meadow', .9, 1.05, sky='rday'); u = ease(lt / D); f = lerp(7, 38, u); zone(front=f, back=0, side=12, amp=4.5); zone2(front=f, back=0, side=12); ez(ink1=8.); skyfade(1, 1); a = kit(t, .5, -f + 3, 0); b = jun(t, -.5, f - 3, PI); light(0, (-9, -9, 30), (0, 0, 0), 5200, '#fff0dc', 8); [sparkl(i, (0, q * (f - 3), 6.4), lerp(1.4, 4.4, u), t) for i, q in enumerate((-1, 1))]; cam_at(cam, V3(lerp(6, 3, u), lerp(-9, -5, u), lerp(38, 98, u)), V3(0, 0, 0), 30, lerp(.0, .22, u), None, None)
def sparkl(i, p, s, t): o = need('spl%d' % i, lambda: rbox('farl', 1, 1, 1, .45, glow('farm2', '#ffae00', 2.2), 4)); o.location = p; o.scale = (s * .5 * (1 + .2 * math.sin(t * 21 + i)),) * 3; return o
def helost(lt, D, t):        # he draws her town back
    place('town', t, 1.05); u = ease(lt / D); zone(front=lerp(3, 40, u), back=lerp(3, 40, u), amp=4.); ez(ink1=20.); skyfade(1 - u, 1 - u); k = jun(t, mood='shock', mouth='laugh', look=(.4, .2)); k.add_rot('head', x=-.12); crowd(t, 16, 'cheer', 4.0, mouth='laugh', a=lambda i, y: max(.02, min(1, u * 2.2 - abs(y) / 12))); sun3(k, 440, 330, 300); rcam(t, (-1.2, lerp(-7.0, -8.6, u), lerp(2.0, 3.4, u)), (0, .5, 3.1), 28, .06, 4)
# ---------------------------------------------------------------- 16..19
def _joli(t, x=-1.45, **f): o = run('oli', t + .2, x, -.3, -.3, 1.25, 'Jog_Fwd_Loop', **({'mood': 'cocky', 'mouth': 'laugh', 'look': (.6, .2)} | f)); o.add_rot('head', y=.30, x=-.1); return o
def hey(lt, D, t): place('town', t, 1.05); edge(14, a=.5); k = jun(t, mood='shock', mouth=J_(t, 'open'), look=(0, .3)); k.add_rot('head', x=-.25); crowd(t, 14, 'cheer', 4.0, mouth='laugh'); arm(k, 'R', (-.45, .35, .1), (.30, .35, .55)); h = hs(k); day(h, 420, 330, 300); rcam(t, h + V3(-.7, lerp(-4.6, -4.0, back(lt / .25)), -.3), h + V3(0, 0, -.25), 34, .07)
def aboy(lt, D, t): place('town', t, 1.05); edge(14, a=.5); k = jun(t, .8, mood='calm', mouth=J_(t, 'laugh'), look=(-.5, 0)); k.add_rot('head', y=-.25, x=-.1); o = _joli(t); arm(o, 'L', (.55, .35, .1), (.45, .5, .55)); crowd(t, 16, 'cheer', 4.0, mouth='laugh'); confetti(t); day(V3(-.3, 0, 3), 440, 330, 300); u = lt / D; rcam(t, (lerp(-.9, -.5, u), lerp(-8.4, -7.8, u), 2.5), (-.25, .2, 2.7), 31, .05)
def saysslow(lt, D, t):      # very far away she hears it
    place('sea', t, 1.05); k = kit(t, mood='shock' if lt < .6 else 'calm', mouth='small' if lt < .6 else 'laugh', look=(.5, .2)); k.add_rot('head', x=-.06, y=.12); h = hs(k); day(h, 420, 330, 300); u = ease(lt / D); rcam(t, h + V3(1.3, lerp(-5.2, -4.5, u), .0), h + V3(-.2, 0, -.4), 33, .05)
def finn_(lt, D, t): place('sea', t, 1.05); k = kit(t, mood='teary', mouth='small', look=(0, .1)); h = hs(k); day(h, 400, 330, 300); rcam(t, h + V3(.5, lerp(-3.7, -3.1, ease(lt / D)), .0), h + V3(0, 0, -.18), 38, .03)
# ---------------------------------------------------------------- 20..25
def cantcarry(lt, D, t):     # bigger and bigger white around one tired girl
    u = ease(lt / D); place('storm', t * .6, 1.1); zone(front=lerp(14, 7, u), back=lerp(14, 6, u), side=12, amp=4.); ez(ink1=8.); skyfade(.6 + .4 * u, .6 + .4 * u); k = kit(t * .8, mood='sad', flame=lerp(.7, .4, u), clip='Jog_Fwd_Loop', wind=.6); k.add_rot('head', x=.15); warmface(k, 40); light(0, (-6, -8, 14), (0, 0, 2), 1300, '#dce4ff', 5); cam_at(cam, V3(lerp(5, 7, u), lerp(-12, -17, u), lerp(8, 15, u)), V3(0, 0, 1.6), 29, .03 * math.sin(t * 2), None, None)
def legs(lt, D, t):          # my legs were finished
    u = lt / D; place('town', t * .22, 1.05); zone(front=7, back=5, amp=3.); ez(ink1=9.); skyfade(.9, 1); k = kit(t * .55, mood='sad', clip='Walk_Loop', flame=.35, wind=.25, up=.3, mouth='open', look=(0, -.5)); k.add_rot('head', x=.28, z=.12 * math.sin(t * 5)); k.root.rotation_euler = Euler((.10, .09 * math.sin(t * 5), 0)); day(V3(0, 0, 2.5), 400, 320, 300); cam_at(cam, V3(lerp(-1.6, -.9, u), lerp(-6.8, -6.0, u), lerp(.9, 1.5, u)) + shake(t, .03, 3), V3(.1, 0, lerp(1.7, 2.5, u)), 30, .05 * math.sin(t * 3), None, 3)
CS = .74      # the cake is a little smaller than in Part 1, so that Oli can look over it
def _candles(t, lit=0., z=1): place('town', 4, 1.05); zone(c=(0, 0), R=11, front=-500, amp=4.); ez(ink1=9.); skyfade(.8, .9); cake(0, 0, t, lit, CS)
def cz(x, y, z): return V3(x, y, z) * CS
def mybday(lt, D, t): _candles(t); o = at('oli', -1.75, -1.0, .18, 'Idle_Loop', t, mood='calm', mouth=O_(t), look=(.2, .1)); [arm(o, s, (x * .5, .2, lerp(-.3, .7, back(lt / .3))), (x * .3, .2, .9)) for s, x in (('L', 1), ('R', -1))]; light(0, (-4, -6, 6), (-1, -1, 2.6), 460, '#fff0dc', 3); light(1, (3, 3, 6), (-1, 0, 3.), 380, '#b8ccff', 2); u = ease(lt / D); cam_at(cam, V3(lerp(-.2, -.6, u), lerp(-8.6, -7.8, u), 3.1), V3(-.75, 0, 2.5), 31, 0, None, 3.4)
def lightmy(lt, D, t): _candles(t); u = ease(lt / D); o = at('oli', -.25, 2.05, .0, 'Idle_Loop', t, mood='sad', mouth=O_(t, 'small'), look=(.1, .2)); o.root.location.z += .32; o.add_rot('head', x=.06); light(0, (-3, -5, 5.5), (0, 0, 3.), 420, '#fff0dc', 3); light(1, (3, 4, 6), (0, 1, 3.), 380, '#b8ccff', 2); light(2, (-3.5, -2, 4.5), (-.2, 2, 3), 220, '#fff0dc', 2); cam_at(cam, V3(lerp(.9, .3, u), lerp(-5.0, -4.3, u), 3.9), V3(-.1, .8, 3.0), 31, 0, None, 3.6)
def onlymine(lt, D, t):      # she looks at the flame
    place('town', 4, 1.05); zone(c=(0, 0), R=11, front=-500, amp=4.); ez(ink1=9.); skyfade(.8, .9); k = at('kit', 0, 0, .1, 'Idle_Loop', t, mood='sad', mouth='small', look=(.6, .2)); arm(k, 'L', (.35, .62, -.35), (-.05, .62, .65)); p = hand(k, 'L'); torch('kit', p + UP * -.15, (.05, .05, 0), t, .55, .9); tails(k, t, .15); k.add_rot('head', y=.22); h = hs(k); day(h, 320, 320, 260); warmface(k, 50, (1., -1.6, .2)); u = ease(lt / D); cam_at(cam, h + V3(lerp(-.6, -.2, u), lerp(-5.2, -4.5, u), .15), h + V3(.35, 0, -.18), 35, 0, None, 2.6)
def thatsrule(lt, D, t): onlymine(lt + 1.45, D + 1.45, t); k = who('kit'); u = ease(max(0, min(1, (lt - .35) / .35))); k.face(mood='sad' if u < .6 else 'determined', mouth='small', look=(lerp(.6, -.6, u), 0), blink=0); k.add_rot('head', y=lerp(.1, -.35, u))
# ---------------------------------------------------------------- 26..29: one flame, a whole town
CD0 = V3(.78 * math.cos(.1 - 2 * .6283), .78 * math.sin(.1 - 2 * .6283), 4.64)
def tilt(lt, D, t):          # the torch bends down to the cake
    u = ease(lt / D); _candles(t, 0); k = at('kit', 1.95, .75, -.75, 'Idle_Loop', t, mood='calm', mouth='small', look=(.5, -.2)); o = at('oli', -1.75, 1.0, .5, 'Idle_Loop', t, mood='shock', mouth='small', look=(.5, .2)); p = V3(lerp(1.55, 1.30, u), -.35, lerp(3.2, 3.35, u)); torch('kit', p, (0, lerp(-.15, -.95, u), 0), t, .6, .8); reach(k, 'R', p, (-.5, -.2, -1)); k.add_rot('head', x=.08); tails(k, t, .15); light(0, (-3, -6, 6.), (0, 0, 3.), 480, '#fff0dc', 3); light(1, (3, 4, 6), (0, 0, 3.), 380, '#b8ccff', 2); cam_at(cam, V3(lerp(-.4, 0, u), lerp(-8.0, -7.2, u), 3.9), V3(.15, 0, 2.85), 29, 0, None, 3.4)
def touch(lt, D, t):         # the same flame, and now there are two
    u = lt / D; _candles(t, 0); f = CK['f'][9]; w = ease(max(0, min(1, (lt - .45) / .25))); f.scale = (max(.001, w),) * 3; lick(f, t, .8); bpy.context.view_layer.update(); c = f.matrix_world.translation.copy(); q = lerp(.55, .0, ease(min(1, lt / .45))) + .45 * ease(max(0, min(1, (lt - .8) / .6))); d = V3(.9, 0, .42); tr_ = torch('kit', V3(0, 0, 0), (0, -1.32, 0), t, .6, .72); tr_.location = c - flamepos('kit') + V3(.13, -.02, .06) + d * q; light(0, c + V3(-2, -4, 2), c, 200, '#fff0dc', 2); light(1, c + V3(2, 3, 2), c, 240, '#b8ccff', 1.5); light(3, c + V3(0, -.8, .5), c, 10 + 10 * w, '#ffb040', .3); cam_at(cam, c + V3(lerp(-.2, .1, u), lerp(-3.3, -2.9, u), .40), c + V3(.16, 0, -.02), 38, 0, None, 3.4)
def notsmaller(lt, D, t):    # her face, warm from two sides
    u = ease(lt / D); place('town', 4, 1.05); zone(c=(0, 0), R=lerp(10, 15, u), front=-500, amp=4.); ez(ink1=9.); skyfade(.7, .8); k = at('kit', 0, 0, .0, 'Idle_Loop', t, mood='shock' if u < .4 else 'calm', mouth='small' if u < .4 else 'laugh', look=(0, -.2)); carry(k, t, 'L', lerp(.6, 1., u), .45); tails(k, t, .15); h = hs(k); day(h, 320, 320, 260); light(3, h + V3(-.4, -1.9, -.3), h, lerp(20, 60, u), '#ffb56a', .6); cam_at(cam, h + V3(.3, lerp(-4.3, -3.7, u), .05), h + V3(.12, 0, -.22), 36, 0, None, 2.4)
def _row(t, lit, R_, fade_=.55): _candles(t, lit); zone(c=(0, 0), R=R_, front=-500, amp=4.); skyfade(fade_, fade_); light(0, (-3, -5, 5.5), (0, 0, 3), 400, '#fff0dc', 3); light(1, (3, 3, 5.5), (0, 0, 2.7), 340, '#b8ccff', 2); light(2, (0, -1.2, 4.3), (0, 0, 2.8), 2 * lit + 2, '#ffb040', .8)
def one_(lt, D, t): u = ease(lt / D); _row(t, 1, 12, .7); cam_at(cam, cz(lerp(1.3, 1.0, u), lerp(-4.4, -3.4, u), 4.95), cz(.50, 0, 4.25), 34, 0, None, 3)
def ten_(lt, D, t): u = lt / D; _row(t, lerp(1, 10.5, min(1, u * 1.35)), 14, .6); cam_at(cam, cz(lerp(.6, -.4, u), lerp(-5.4, -6.6, u), 5.1), cz(0, 0, 3.9), 32, 0, None, 3.4)
def wholetown(lt, D, t):     # from hand to hand
    u = ease(lt / D); _row(t, 10, lerp(13, 30, u), lerp(.6, .1, u)); n = 11
    for i in range(n): q = back(max(0, min(1, (lt - .08 * i) / .22))); folk(i, (i % 6 - 2.5) * 1.5 + .7 * (i // 6), 2.6 + 1.8 * (i // 6), 0, t, 'light', mouth='laugh', kind='cand')
    o = at('oli', -1.9, -.3, .2, 'Idle_Loop', t, mood='calm', mouth='laugh'); [arm(o, s, (x * .5, .2, .7), (x * .3, .2, .9)) for s, x in (('L', 1), ('R', -1))]; cam_at(cam, V3(0, lerp(-7.8, -10.0, u), lerp(4.2, 5.0, u)), V3(0, 2, 3.2), 27, 0, None, 4)
# ---------------------------------------------------------------- 30..33
def theyran(lt, D, t):       # straight past the camera on both sides
    place('town', 4, 1.05); zone(c=(0, 0), R=30, front=-500, amp=4.); ez(ink1=9.); skyfade(.1, .2); [folk(i, (i % 4 - 1.5) * 1.75 * (1 + .12 * lt * 3), 5 + 1.9 * (i // 4) - 8.5 * lt - .7 * (i % 2), 0, t, 'dash', mouth='laugh', kind='cand') for i in range(11)]; day(V3(0, 0, 3), 480, 330, 320); confetti(t); cam_at(cam, V3(0, -6.5, 1.5) + shake(t, .09, 6), V3(0, 2, 2.9), 25, 0, None, 4)
def _lights(t, r, n=46, seed=3):   # many little lights running away from the middle
    R_ = random.Random(seed); need('lts', lambda: _mk_lts(n)); [(setattr(o, 'location', (math.cos(a) * r * k, math.sin(a) * r * k, 1.6 + .5 * abs(math.sin(t * 11 + i)))), setattr(o, 'scale', (.5 + .012 * r,) * 3)) for i, (o, a, k) in enumerate(((o, i * 2.39996 + R_.uniform(-.2, .2), R_.uniform(.35, 1.)) for i, o in enumerate(LTS)))]
LTS = []
def _mk_lts(n): r = grp('lts'); LTS[:] = [P(rbox('lt', 1, 1, 1.4, .4, glow('ltm', '#ffae00', 1.9), 3), r, (0, 0, 0)) for _ in range(n)]; return r
def notroad(lt, D, t):       # from above: out of the street in every direction
    u = lt / D; place('meadow', 2, 1.05, sky='rday'); r = lerp(5, 34, u ** 1.1); zone(c=(0, 0), R=r + 3, front=-500, amp=7.); ez(ink1=12.); skyfade(1, 1); _lights(t, r); light(0, (-12, -12, 30), (0, 0, 0), 5200, '#fff0dc', 8); cam_at(cam, V3(lerp(3, 8, u), lerp(-16, -24, u), lerp(36, 62, u)), V3(0, 0, 0), 29, lerp(0, .12, u), None, None)
def everywhere(lt, D, t):    # the white breaks into colour, up to the hills
    u = ease(lt / D); place('meadow', 2.4, 1.05, sky='rday'); r = lerp(16, 150, u ** 1.5); zone(c=(0, 10), R=r, front=-500, amp=9.); ez(ink1=30.); skyfade(1 - u, 1 - u); _lights(t, lerp(12, 60, u)); light(0, (-9, -14, 20), (0, 10, 0), 4200, '#fff0dc', 8); cam_at(cam, V3(0, lerp(-24, -28, u), lerp(13, 11, u)), V3(0, 20, 5), 27, 0, None, None)
def isthatsea(lt, D, t):     # he stands still for the first time in a hundred years
    place('sea', 2.1, 1.1); u = ease(lt / D); o = at('oli', -5.6, 0, -X90 + .55, 'Idle_Loop', t, mood='shock', mouth=O_(t, 'open'), look=(.1, .2)); h = hs(o); light(0, h + V3(-4, -3.5, 2), h, 420, '#fff0dc', 3); light(1, h + V3(3, 3, 2), h, 340, '#b8ccf0', 2); cam_at(cam, h + V3(lerp(-3.2, -3.6, u), lerp(-3.0, -2.6, u), .0), h + V3(0, 0, -.2), 34, 0, None, 2.6)
def thesea(lt, D, t):        # the sea
    place('sea', 2.1, 1.1); u = ease(lt / D); o = at('oli', -7.0, .0, -X90, 'Idle_Loop', t); [_sail(i, -30 - 16 * i, -9 + 12 * i + lt * 1.2, 1.3 + .5 * i) for i in range(3)]; light(0, (0, -6, 7), (-6, 0, 2.4), 420, '#fff0dc', 3); cam_at(cam, V3(lerp(-2.0, -1.2, u), .5, lerp(3.0, 3.5, u)), V3(-20, -.4, lerp(3.2, 3.6, u)), 26, 0, None, 5.6)
def _sail(i, x, y, s): b = need('sl%d' % i, lambda: drawn(_boat(grp('sl'), 0, 0, 1., ('#e8483a', '#2f7ad0', '#ffc23a')[i], .5))); b.location = (x, y, -.2); b.scale = (s,) * 3
# ---------------------------------------------------------------- 34..38
def _sit(t, **f): k = at('kit', 0, 0, 0, 'Sitting_Idle_Loop', t, **f); seat(k, 1.86); k.root.location.y += .25; return k
def chair_(lt, D, t):        # somebody puts a chair behind her
    place('sea', 2.6, 1.05); u = ease(min(1, lt / .8)); k = at('kit', 0, -.5, 0, 'Idle_Loop', t, mood='sad', mouth='open', look=(0, -.4)); k.add_rot('head', x=.18, z=.08 * math.sin(t * 3)); torch('kit', V3(1.15, -1.0, .25), (0, 0, 0), t, .8, .95); reach(k, 'L', V3(1.10, -.95, 1.15), (.5, -.3, -.8)); tails(k, t, .1); y = lerp(4.5, 1.1, u); chair(.0, y); w = at('oldw', .1, y + 1.75, 0, 'Walk_Loop' if u < 1 else 'Idle_Loop', t, mood='calm', mouth='laugh', look=(0, .1)); [reach(w, s, V3(.1 + x * .55, y + .68, 2.75), (x * .5, -.3, -.8)) for s, x in (('L', 1), ('R', -1))]; day(V3(0, 0, 3), 460, 330, 320); cam_at(cam, V3(lerp(-5.2, -4.7, lt / D), -6.8, 3.3), V3(.0, .7, 2.5), 31, 0, None, 3.8)
LAST = ('FIRST', 'PRIZE:', 'A REST')
def _last():                 # the last line of the torch in three short rows, so that every letter faces us
    r = grp('scr3'); m = mat('scrm3', '#3a1c06', .6, 0., '#ffe9a8', .01)
    for b, L_ in enumerate(rw.BANDS[:2]):
        for j, w in enumerate(L_):
            z = .57 - .30 * b + .078 - .078 * j; R_ = .085 + .025 * (z + .225) / 1.05 + .001; d = mat('scrm', '#2c1608', .9)
            for i, ch in enumerate(w):
                if ch != ' ': a = (i - (len(w) - 1) / 2) * .235 - X90; P(text(ch, .066, d, .003), r, (R_ * math.cos(a), R_ * math.sin(a), z), (X90, 0, a + X90))
    for j, w in enumerate(LAST):
        z = -.03 + .080 - .080 * j; R_ = .085 + .025 * (z + .225) / 1.05 + .0015
        os_ = [None if ch == ' ' else text(ch, .074, m, .0015) for ch in w]; bpy.context.view_layer.update(); W = [.011 if o is None else o.dimensions.x for o in os_]; x = -(sum(W) + .0075 * (len(W) - 1)) / 2      # spaced by their real widths
        for o, wd in zip(os_, W):
            if o: a = (x + wd / 2) / R_ - X90; P(o, r, (R_ * math.cos(a), R_ * math.sin(a), z), (X90, 0, a + X90))
            x += wd + .0075
    return r
def firstprize(lt, D, t):    # the last line on the torch: it turns in, stops, and lights up
    place('sea', 2.6, 1.05); u = ease(lt / D); v = ease(min(1, lt / (D * .34))); turn = lerp(1.15, .05, v) - .10 * (lt / D); torch('big', V3(0, 0, 3), (0, .02, 0), t, .9, 1.25); q = need('scr3', _last); q.location = V3(0, 0, 3); q.scale = (1.25,) * 3; q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = Euler((0, .02, 0)).to_quaternion() @ Quaternion((0, 0, 1), turn)
    g = ease(min(1, max(0, lt / D - .22) / .26)); bpy.data.materials['scrm3'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .01 + 2.2 * g
    light(0, (-2.2, -4, 5), (0, 0, 3.), 90, '#fff0dc', 2); light(1, (3, 2, 4), (0, 0, 3.), 200, '#a8c8ff', 1.5); zc = 3 + 1.25 * (-.03); cam_at(cam, V3(lerp(.10, .0, u), lerp(-1.55, -1.06, u), zc + .03), V3(0, 0, zc + lerp(-.02, -.055, u)), 40, 0, None, 3.4)
def satdown(lt, D, t):       # I sat down
    place('sea', 2.6, 1.05); u = ease(min(1, lt / .30)); chair(0, .15); k = _sit(t, mood='closed', mouth='open' if lt < .6 else 'laugh'); k.root.location.z += lerp(1.0, 0, u) - .05 * math.sin(PI * min(1, max(0, lt - .3) / .25)); k.add_rot('head', x=-.14); torch('kit', V3(1.35, -.3, .25), (0, 0, 0), t, .8, .95); tails(k, t, .1); need('puff', lambda: Burst(mat('pfm', '#f0e4c8', .9), 30, 5, (.06, .16))).set(V3(0, .2, .2), max(0, lt - .28), 4, 3, 0) if lt > .28 else None; day(V3(0, 0, 3), 460, 330, 320); cam_at(cam, V3(.8, lerp(-7.2, -6.5, ease(lt / D)), 2.5) + hit(t, t - lt + .3, .12), V3(.15, 0, 2.4), 32, 0, None, 3)
def lastrule(lt, D, t):      # the road behind her, still far too bright
    place('sea', 2.6, 1.15, sky='rhaze'); skyfade(0, .9); zone(back=9); ez(ink=0.); u = ease(lt / D); chair(0, .15); k = _sit(t, mood='calm' if lt < .9 else 'shock', mouth='small', look=(0 if lt < .9 else -.9, 0), blink=0); tails(k, t, .1); h = hs(k); h.z = H(k).z; day(h, 400, 400, 320); cam_at(cam, h + V3(lerp(1.0, .5, u), lerp(-5.2, -3.7, u), .05), h + V3(-.1, 0, -.22), 36, 0, None, 2.2)
def lookback(lt, D, t):      # the same slow turn, as in Part 1
    u = ease(min(1, lt / (D * .8))); place('sea', 2.6, 1.15, sky='rhaze'); skyfade(0, .9 * (1 - u)); zone(back=lerp(9, 60, u)); ez(ink=0.); q = t * .5; k = at('kit', 0, 0, -1.9 * u, 'Idle_Loop', q, mood='shock' if u < .8 else 'teary', mouth='small' if u < .6 else 'open', look=(lerp(-.8, -.1, u), .1)); k.add_rot('head', y=-.55 * math.sin(PI * min(1, u * 1.1)) - .25 * u); tails(k, t, .8, (math.sin(u * 2.4) * 1.3, 1.2 - 1.5 * u, .35 + .2 * math.sin(u * 3))); h = hs(k); light(0, h + V3(-1, lerp(-5, 5, u), 2), h, lerp(300, 620, u), '#fff0dc', 3); light(1, h + V3(3.2, -2, 2), h, 380, '#b8ccf0', 2); rcam(t, h + V3(lerp(-3.3, -4.0, u), lerp(-2.4, 1.1, u), .1), h + V3(0, 0, -.25), 38, .01, 2.2, 0, 0)
def _family(t, wave=1):
    f = at('finn', -.1, 0, .03, 'Idle_Loop', t, mood='calm', mouth=talk(t, 'F', 'laugh')); [arm(f, s, (x * .8, .3, .25 + .1 * math.sin(t * 7)), (x * .5, .3, .75)) for s, x in (('L', 1), ('R', -1))]
    for n, x, y in (('mum', 2.0, 3.4), ('grandpa', -2.7, 6.5), ('ggma', .75, 10.2)): k = at(n, x, y, -.06 * x, 'Idle_Loop', t + y, mood='calm', mouth='laugh'); tails(k, t, .35); arm(k, 'L' if x > 0 else 'R', ((1 if x > 0 else -1) * .45, .1, .8), ((1 if x > 0 else -1) * (.2 + .3 * math.sin(t * 8 + y)), .1, .95))
    tails(f, t, .35)
def youlooked(lt, D, t): place('meadow', 2, 1.1, sky='rday'); u = ease(lt / D); _family(t); light(0, (-4, -6, 7), (0, 1, 3), 560, '#fff0dc', 3); light(1, (5, 5, 8), (0, 5, 3), 700, '#fff0dc', 4); light(2, (-5, 6, 8), (0, 8, 3), 800, '#fff0dc', 4); v = ease(max(0, min(1, (lt - .25) / (D * .75)))); cam_at(cam, V3(lerp(-.2, .1, v), lerp(-5.6, -7.6, v), lerp(2.8, 6.2, v)), V3(.05, 3, lerp(2.9, 2.5, v)), lerp(29, 25, v), 0, None, 5)
def theend(lt, D, t):        # the whole world is drawn. One white spot is left, and a small light moves in it
    look('rnight', .9); need('planet', _planet); u = ease(lt / D); zone(c=(0, 0), R=500, front=-500, amp=1.6); hole(5.2, 4.2, 4.3); ez(ink1=4.); r = REG['planet'][0]; r.rotation_euler = (0, 0, .15 * u); light(0, (-22, -26, 42), (0, 0, 10), 26000, '#fff0dc', 12); light(1, (26, 20, 30), (0, 0, 10), 9000, '#8ab0ff', 10); a = t * 1.1; x, y = 5.2 + 1.5 * math.cos(a), 4.2 + 1.3 * math.sin(a * 1.3); p = V3(x, y, math.sqrt(max(1, 400 - x * x - y * y)) + .5); sparkl(7, p, 1.7, t); [setattr(o, 'hide_render', True) for j in CLD for o in j.children if (j.location.xy - Vector((5.2, 4.2))).length < 7.5]; cam_at(cam, V3(lerp(-3, 1.2, u), lerp(-10, -4, u), lerp(84, 66, u)), V3(lerp(0, 2., u), lerp(-2, .5, u), 10), 34, lerp(-.1, .05, u), None, None)
def cover_shot(): lastrule(1.6, 2.4, 52.4)
SH = [(0, hook), (W0(1), straight), (W0(2), move_), (W0(3), youmove), (W0(4), icant), (W0(5), myfamily), (W0(6), myfamily2), (W0(7), two1), (W0(8), two2), (W0(9), same1), (W0(10), same2), (W0(11), finger_), (WD(11, 4) + .05, scarves), (W0(12), hisnothing), (W0(13), notnothing), (W0(14), tworibbons), (W0(15), helost), (W0(16), hey), (W0(17), aboy), (W0(18), saysslow), (W0(19), finn_), (W0(20), cantcarry), (W0(21), legs), (W0(22), mybday), (W0(23), lightmy), (W0(24), onlymine), (W0(25), thatsrule), (W0(26), tilt), (S_(26) + 1.05, touch), (S_(26) + 2.45, notsmaller), (W0(27), one_), (W0(28), ten_), (W0(29), wholetown), (W0(30), theyran), (W0(31), notroad), (W0(32), everywhere), (W0(33), isthatsea), (WD(33, 3) + .10, thesea), (W0(34), chair_), (S_(34) + 1.45, firstprize), (W0(35), satdown), (W0(36), lastrule), (W0(37), lookback), (W0(38), youlooked), (E_(38) + .75, theend)]
SH, shot_at, frame = timeline(SH, DUR, clear)
if __name__ == '__main__': import shrun; shrun.run(globals())
