# NINE PEOPLE, Part 1 ("I Lost One"): every shot is timed to build/nine1/timing.json.
#   python3 tools/blender/nine01.py shots | still <t> <out> | sheet <shots> <dir> <u,u> | render <shots> | cover <out>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nineworld as nw; from nineworld import *
globals().update({k: v for k, v in vars(nw).items() if not k.startswith('__')}); globals().update(nw.load_part(1)); PI = math.pi
sam = lambda: who('sam')
def seats(): return [V3(x, y, fz(y) + 3.05) for x, y in SEAT] + [V3(NINE[0], NINE[1], fz(NINE[1]) + 3.6)]
def ghost(x=0., t=0., still=True, rz=0., **f):   # his reflection, standing exactly where the ninth chair is
    g = who('ghost'); g.place(x, NINE[1] - .3, fz(NINE[1]) - .55, rz); g.pose('Idle_Loop', 0 if still else t); g.face(**({'blink': 0., 'look': (0, 0), 'mouth': 'closed', 'mood': 'calm'} | f)); return g
def painting(t=0., glass=True, g=True, turn=0., k=1., refl=.10, door=False, chair_out=0., **f):
    hall(k, door=door); glasspane(glass, refl); c = inroom(); c.location.y = NINE[1] + 1.05 * chair_out; c.location.z = fz(c.location.y); c.rotation_euler = (0, 0, .42 * chair_out); L = table_guards(t, turn=turn, still=True, **f); return L, (ghost() if g else None)

def cold_face(lt, D, t):     # his frightened face in torchlight, eight people and one empty chair behind him
    painting(glass=False, g=False); shards(9.); k = stand(sam(), -.30, -10.4, .06, t=t, mood='terror', mouth=talk(t, 'S', 'small'), look=(.1, 0)); arm(k, 'R', (-.25, .35, -.9), (.45, .85, .25)); p = hand(k); torch(p + V3(0, -.1, .05), (.12, .5, .86), 9, False); h = H(k); light(0, h + V3(.6, -3.0, -1.3), h, 105, '#ffe2a0', 1.4); light(1, h + V3(3, 2.4, 2), h, 300, '#7a9cff', 2); light(2, h + V3(-3, 2.6, 1.5), h, 260, '#ffb050', 1.6); cam_at(cam, (.62 - .1 * lt, -17.4 + .5 * lt, 3.0), (.12, -6, 4.15), 27, .02, focus=6.8, fstop=5)
def cold_count(lt, D, t):    # his torch runs along the table: people in a painting
    painting(glass=False, g=False); u = ease(lt / D); x = lerp(-3.2, 3.0, u); torch((-.6, -12, 3.0), V3(x + .6, 15.5, 2.2), 500, False, .16); k = stand(sam(), -1.9, -8.6, PI - .1, t=t); arm(k, 'R', (.2, .8, -.35), (.2, 1, .1)); cam_at(cam, (lerp(-.5, .9, u), -10.6 + .5 * u, 4.9), (lerp(-1.2, 1.2, u), 3, 5.4), 27)
def cold_empty(lt, D, t):    # tonight I lost one: the empty chair
    painting(glass=False, g=False); u = ease(lt / D); light(3, (0, 6.5, 9.2), (0, 11, 6), 260 * ease(lt / .5), '#fff0c0', 1.2); cam_at(cam, (0, lerp(-6.5, -.2, u), 6.4), (0, 10.9, lerp(6.1, 6.5, u)), 40)
def _rface(t, on, mood, mouth, sh=0., d=0., look_=(0, -.2), side=.0):   # the radio in his hand, big, his face behind it
    hall(.8); k = stand(sam(), 0, -13, 0, t=t, mood=mood, mouth=mouth, look=look_); k.extra_on('radio', False); arm(k, 'R', (-.15, .55, -.8), (.55, .75, .55)); h = H(k); q = h + V3(-.36 + side, -1.75, -.62) + shake(t, sh, 26); radio(q, (0, .10, .22), on, .50); light(0, h + V3(2.4, -4, 2), h, 150, '#c8d8ff', 2.5); light(1, h + V3(-3, 2.6, 2), h, 340, '#5a8cff', 1.8); light(2, h + V3(-1.6, -2.6, -.9), h, 34 * on, '#ff3a28', .6); light(3, q + V3(-1.0, -2.0, 1.2), q, 60, '#fff0dc', 1.); cam_at(cam, h + V3(.02, -5.3 + d, -.22) + shake(t, sh * .6, 20), h + V3(-.03, 0, -.34), 40, 0, focus=3.9 - d, fstop=3.2); return k, h, q
def radio_scream(lt, D, t):  # LOCK THE DOORS!
    _rface(t, .15 if (lt % .36) > .24 else 1., 'terror', 'o', .05 + .10 * venv(t) * 3, .5 * ease(lt / D))
def midnight(lt, D, t):      # THREE HOURS EARLIER: the museum under the moon
    outside(); u = ease(lt / D); cam_at(cam, (-2 + 1.0 * u, -47 + 3 * u, lerp(3, 5, u)), (0, 0, 12.6), 27)
def cap_on(lt, D, t):        # the cap falls on his head: far too big
    hall(1.05); a = .34; k = stand(sam(), 0, -12, .06, t=t, mood='shock' if lt < a + .16 else 'cocky', mouth='o' if lt < a + .16 else 'grin', look=(0, .6) if lt < a else (0, 0)); k.extra_on('hat', lt >= a); k.extra_on('badge', False); k.add_rot('head', x=.22 * math.exp(-max(0, lt - a) * 7) * (lt >= a)); bpy.context.view_layer.update(); h = H(k)
    if lt < a: c = need('lcap', _loosecap); c.location = h + V3(0, 0, .42 + 14 * (a - lt) ** 2 + 1.1 * (a - lt)); c.rotation_euler = (.5 * (a - lt), .8 * (a - lt), 0)
    keyrim(k, 230, 460); light(2, h + V3(-3, 2.5, 1.5), h, 320, '#7a9cff', 2); cu(k, 5.4 - .3 * lt, .1, .1, 36, .15, 3.)
def badge_on(lt, D, t):      # he pins his badge on, the wrong way round
    hall(1.05); k = stand(sam(), 0, -12, -.12, t=t, mood='cocky', mouth='grin', look=(-.3, -.7)); a = ease(lt / .16) * (1 - ease((lt - .30) / .16)); k.add_rot('head', x=.22, y=-.10); arm(k, 'R', (.05, .75, -.65), (.92, .25, .28), a); h = H(k); keyrim(k, 230, 430); cam_at(cam, h + V3(.55, -4.3 + .3 * lt, -.45), h + V3(.08, 0, -.62), 44, 0, focus=4.0, fstop=3.)
def one_rule(lt, D, t):      # the Boss, for the first time: a dry voice from a radio
    _rface(t, .35 + .65 * min(1, venv(t) * 7), 'calm', 'closed', 0, .2 * lt, (-.3, -.6))
def every_hour(lt, D, t):    # the great hall from high up, one small guard walking to the star
    painting(k=1.05); shp = ease(lt / D); y = -14.5 + 3.1 * lt; k = stand(sam(), 0, y, PI, 'Walk_Loop', t * 1.15); light(0, V3(-3, y - 4, 6), (0, y, 2), 420, '#ffe6b8', 3); cam_at(cam, (lerp(3.4, 2.2, shp), lerp(-27, -24.8, shp), lerp(9.5, 7.2, shp)), (0, -3.5, 5.2), 23)
def star_boots(lt, D, t):    # his boots land on the brass star
    hall(1.05); a = .30; u = min(1, lt / a); y = lerp(-10.7, -9.0, u); k = stand(sam(), 0, y, PI, 'Jog_Fwd_Loop' if lt < a else 'Idle_Loop', .35 + lt); k.root.location.z = 1.0 * 4 * u * (1 - u); light(0, (2.5, -13, 4.5), (0, -9, .6), 700, '#ffe0a0', 2.5); light(1, (-3, -5.5, 3), (0, -9, .4), 520, '#7a9cff', 2); cam_at(cam, V3(1.5, -13.6, 1.9) + hit(t, t - lt + a, .16), (0, -8.9, .75), 26, 0, focus=4.8, fstop=4.)
def ots(lt, D, t):           # over his shoulder: the painting fills the screen behind clean, shiny glass
    painting(refl=.13); k = stand(sam(), -.95, -9.6, PI - .08, t=t); k.add_rot('head', x=-.10); h = H(k); light(0, h + V3(-2, -3, 2.5), h, 260, '#ffe6b8', 2); cam_at(cam, (.55, -16.6 + .55 * lt, 4.0), (.15, 0, 5.6), 21.5)
def must_be_nine(lt, D, t):  # seen from inside the picture: he counts with one finger behind the glass
    hall(1.25, door=True); glasspane(True, .035); k = stand(sam(), 0, -5.2, 0 + PI, t=t); k.root.rotation_euler.z = PI; b = int(lt / .19); k.face(mood='calm', mouth='small' if b % 2 else 'closed', look=(round(-.8 + (b % 9) * .2, 1), 0), blink=0); k.add_rot('head', y=.30 - .066 * (b % 9)); arm(k, 'R', (-.1, .85, -.25), (.35 - .09 * (b % 9), 1, .35 + .12 * (b % 2))); h = H(k); light(0, h + V3(-2.4, 4.4, 1.8), h, 420, '#ffdca0', 3); light(1, h + V3(3, -3, 2), h, 520, '#7a9cff', 2); light(2, (0, -19, 9), (0, -28, 6), 1500, '#ffd8a0', 4); cam_at(cam, h + V3(.7, 6.6 - .35 * lt, .05), h + V3(.1, 0, -.55), 38)
def _count(lt, D, t, t0, dt, n=9, u0=0., g=True, glass=True, ss=1.):
    painting(glass=glass, g=g); u = ease(lt / D); cam_at(cam, (lerp(-1.3, 1.3, u) * ss, -12.4, 6.4), (lerp(-.2, .2, u) * ss, 2.5, 5.75), 22.5); S = seats(); O = [0, 1, 2, 3, 8, 7, 6, 5, 4]
    if n == 8: O = [0, 1, 2, 3, 7, 6, 5, 4]
    for j, i in enumerate(O): numpop(j + 1, S[i], (lt - t0 - j * dt) / .16)
def count12(lt, D, t): _count(lt, D, t, .30, .135)      # Midnight. Nine people. Nine chairs
def easy(lt, D, t):          # Easy.
    hall(1.05, door=True); k = stand(sam(), 0, -8.8, PI, t=t, mood='cocky', mouth=talk(t, 'S', 'grin'), look=(0, 0)); k.add_rot('head', z=.10, x=-.05); arm(k, 'R', (-.75, .15, -.62), (.85, .25, -.35)); arm(k, 'L', (.75, .15, -.62), (-.85, .25, -.35)); keyrim(k, 240, 430); cu(k, 4.9 - .35 * lt, .15, -.05, 40, .32, 2.4)
def count1(lt, D, t): _count(lt, D, t, .06, .075, ss=-1.)
def munch(lt, D, t):         # he eats; the ninth one is chewing too
    painting(refl=.10, g=False); ch = 'wide' if (t * 4.4) % 1 < .5 else 'small'; g = ghost(0, t, False, .0, mouth=ch); arm(g, 'R', (-.1, .7, -.6), (.55, .55, .75)); sandwich(H(g) + V3(-.08, -.62, -.42), .95, (.3, 0, .3), 1); k = stand(sam(), -.86, -8.9, PI - 1.9, t=t, mood='calm', mouth=ch, look=(.4, .1)); arm(k, 'R', (-.1, .75, -.45), (.45, .55, .9)); h = H(k); f = fwd(PI - 1.9); sandwich(h + f * (.66 - .06 * (ch == 'wide')) - UP * .32, 1., (.25, 0, PI - 1.9)); light(0, h + V3(2.5, -4, 1.5), h, 300, '#ffe6b8', 2); cam_at(cam, (.45 - .2 * lt, -14.9, 4.7), (.05, 0, 5.6), 24)
def count2(lt, D, t): _count(lt, D, t, .04, .05)
def yawn(lt, D, t):          # so bored
    hall(1.05, door=True); k = stand(sam(), 0, -8.8, PI, t=t, mood='closed', mouth='scream' if lt < .62 else 'small', look=(0, 0)); k.add_rot('head', x=-.24 * ease(lt / .2), z=.14); arm(k, 'R', (-.55, .5, .45), (.45, .15, .85)); keyrim(k, 230, 430); cu(k, 5.1, -.2, .0, 38, .3, 2.6)
def dribble(lt, D, t):       # football with a knight's helmet down the hall of armour
    armour(); y = 14 - 5.4 * lt; k = stand(sam(), -.1, y, 0, 'Jog_Fwd_Loop', t * 1.25, mood='cocky', mouth='laugh', look=(0, -.4)); b = (t * 2.5) % 1; helm((.35 + .25 * math.sin(t * 7), y - 1.5 - 1.5 * math.sin(math.pi * b), .42 + .5 * abs(math.sin(math.pi * b))), (-(t * 9), 0, .3)); h = H(k); light(0, h + V3(2, -5, 2.5), h, 420, '#fff0dc', 3); light(1, h + V3(-3, 3, 2), h, 420, '#7a9cff', 2); cam_at(cam, V3(.7, y - 7.2, 1.25) + shake(t, .05, 3), (.0, y, 1.9), 27)
def shoot_(lt, D, t):        # and he shoots
    armour(); a = .42; q = ease(lt / a); k = stand(sam(), -.35, 6.0, 0, 'Jog_Fwd_Loop' if lt < .2 else 'Idle_Loop', .1 + lt, mood='determined', mouth='scream' if lt > a - .1 else 'grin', look=(0, -.3)); w = math.sin(PI * min(1, max(0, (lt - a + .30) / .42))); aim(k, 'thR', V3(.05, .9 - 2.0 * (lt > a - .10), -.5 + .15 * (lt > a - .1)), .95 * w); aim(k, 'shR', V3(0, .9 - 1.8 * (lt > a - .10), -.35), .9 * w); arm(k, 'L', (.8, .3, -.1), (.7, .5, .3), w); k.add_rot('chest', x=-.18 * w); z = max(0, lt - a); helm((-.2 + 2.0 * z, 5.0 - 10.5 * z, .42 + 5.2 * z - 1.0 * z * z), (-22 * z, 3 * z, 0)); h = H(k); light(0, h + V3(2, -5, 2.5), h, 420, '#fff0dc', 3); light(1, h + V3(-3, 3, 2), h, 460, '#7a9cff', 2); cam_at(cam, V3(1.1, -1.2, 1.0) + hit(t, t - lt + a, .22), (-.1, 6, 2.2), 25)
def fly(lt, D, t):           # slow motion: the helmet sails toward the painting
    painting(); u = lt / D; p = V3(lerp(-1.8, .5, u), lerp(-9.5, -1.5, u), 5.2 + 1.7 * math.sin(math.pi * (.25 + .55 * u))); helm(p, (-2.2 * lt - .4, .5 * lt, .3), 1.25); light(0, p + V3(-3, -4, 3), p, 620, '#fff0dc', 2.5); light(1, p + V3(3, 2, 2), p, 420, '#7a9cff', 2); cam_at(cam, p + V3(.9, -5.0, -.5), p + V3(.25, 5, -.2), 27, .06)
def crash(lt, D, t):         # it goes through the glass
    a = .10; painting(glass=lt < a, g=lt < a); s = max(0, lt - a); p = V3(.6, -1.2 - 1.6 * s, 6.4 - 1.5 * s * s); helm(p if lt >= a else V3(.6, -1.2 - 5 * (a - lt), 6.4), (-3 * lt, 1.4 * s, 0), 1.2); shards(s * .55 if lt >= a else -1); light(0, (2, -9, 9), (.5, 0, 6), 1300, '#e8f4ff', 3); light(1, (-5, -5, 3), (0, 0, 6), 500, '#7ad0ff', 2); cam_at(cam, V3(-.5, -11.8 - .5 * lt, 4.2) + hit(t, t - lt + a, .55, 5), (.1, 0, 6.3), 25)
def oops(lt, D, t):          # silence. His face
    hall(1.05, door=True); k = stand(sam(), 0, -8.8, PI, t=t, mood='terror', mouth='o', look=(0, .1)); arm(k, 'R', (-.85, .25, .30), (.62, .1, .75)); arm(k, 'L', (.85, .25, .30), (-.62, .1, .75)); keyrim(k, 240, 420, '#e8f4ff'); need('bs_g', lambda: Burst(mat('shard2', '#cfeaff', .05), 26, 5, (.05, .14))).set(H(k) + V3(0, 1.3, 1.6), .15 + lt * .5, 1.6, 5.); cu(k, 5.0 - .25 * lt, .1, -.05, 38, .3, 2.6)
def sweep(lt, D, t):         # he sweeps the pieces under a rug and whistles
    painting(glass=False, g=False); r = need('rug', _rug); r.location = (.9, -8.2, 0); shards(9.); q = math.sin(lt * 9); k = stand(sam(), -1.5, -8.9, 1.05, t=t, mood='calm', mouth='o', look=(round(.8 * math.sin(lt * 4), 1), .5)); arm(k, 'R', (-.05, .62, -.75), (.5, .75, .2)); arm(k, 'L', (.05, .6, -.75), (-.35, .9, -.2)); k.add_rot('chest', x=.12); b = need('broom', _broom); b.location = V3(-.15 + .32 * q, -8.7, .02); b.rotation_euler = (0, -.34 - .05 * q, .25); h = H(k); light(0, h + V3(2.5, -4.5, 2), h, 420, '#fff0dc', 3); light(1, h + V3(-3, 3, 2), h, 380, '#7a9cff', 2); cam_at(cam, (.35 - .2 * lt, -16.2 + .3 * lt, 2.8), (-.55, -7, 3.0), 25)
def count3(lt, D, t):        # Three o'clock. Eight. The number nine never comes
    _count(lt, D * 1.25, t, .10, .085, 8, g=False, glass=False)
def whisper(lt, D, t):       # Boss? There were nine people in this painting
    painting(glass=False, g=False); k = stand(sam(), .95, -11.2, -.15, t=t, mood='shock', mouth=talk(t, 'S', 'small'), look=(-.7 if lt < 1.0 else 0, 0)); k.extra_on('radio', False); arm(k, 'R', (-.2, .5, -.85), (.42, .55, .80)); h = H(k); radio(h + V3(-.42, -.72, -.36), (.1, .12, .3), .15, .34); light(0, h + V3(-2.2, -4, 1.6), h, 230, '#ffe6c0', 2.5); light(1, h + V3(3, 2.6, 2), h, 430, '#7a9cff', 2); cam_at(cam, h + V3(-.95, -5.5 + .25 * lt, -.05), h + V3(-.55, 0, .02), 34, 0, focus=5.0, fstop=4.)
def now_eight(lt, D, t):     # eight, and the empty chair
    painting(glass=False, g=False); u = ease(lt / D); k = stand(sam(), 1.75, -9.2, PI + .1, t=t); cam_at(cam, (-.7, -14.6 + 1.6 * u, 4.6), (0, 2, 5.9), 29)
def radio_calm(lt, D, t):    # Then one of them got out
    _rface(t, .3 + .7 * min(1, venv(t) * 7), 'shock', 'small', 0, .3 * lt, (-.2, -.5))
GP = ((0, -12.6, 4.4), (1.8, -11.6, 2.2), (-2.0, -12.2, 6.4), (0, -10.4, 3.4))
def _door(i, lt, D, t, slow=False):
    look('mus', 1.1); a = .20 if not slow else .24; gate(i, 1 - min(1, lt / a) ** 2, 0 if lt < a + .04 else ease((lt - a - .04) / (.16 if not slow else .55))); h = V3(0, 0, 4.6); light(0, h + V3(-3, -9, 5), h, 1300, '#ffe6c0', 3); light(1, h + V3(5, -6, 1), h, 700, '#7a9cff', 2); c = GP[i]; cam_at(cam, V3(*c) + hit(t, t - lt + a, .35, 9), (0, 0, c[2] * .35 + 3.2), 24, (.05, -.05, .04, 0)[i])
def door1(lt, D, t): _door(0, lt, D, t)
def door2(lt, D, t): _door(1, lt, D, t)
def door3(lt, D, t): _door(2, lt, D, t)
def door4(lt, D, t): _door(3, lt, D, t, True)
def with_him(lt, D, t):      # he understands what he has done
    look('mus', 1.05); gate(3, 0, 1); k = stand(sam(), 0, -4.2, 0, t=t, mood='shock' if lt < .3 else 'terror', mouth='small', look=(round(.9 * min(1, lt / .3), 1), 0)); k.add_rot('head', y=.25 * ease(lt / .4)); keyrim(k, 230, 420); cu(k, 4.9 - .5 * lt, .0, -.1, 40, .3, 2.4)
def radio_close(lt, D, t):   # What did he look like?
    _rface(t, .3 + .7 * min(1, venv(t) * 7), 'shock', 'closed', 0, 1.15 + .25 * lt, (0, -.5), .10)
def _look_like(lt, t, d, tight):
    look('mus', 1.05); gate(3, 0, 1); k = stand(sam(), 0, -4.2, 0, t=t, mood='shock' if t < S_(24) else 'terror', mouth=talk(t, 'S', 'small'), look=(round(.5 * math.sin(t * 2.6), 1), .1)); k.extra_on('radio', False); arm(k, 'R', (-.2, .5, -.85), (.35, .55, .75)); h = H(k); radio(h + V3(-.52, -.75, -.72), (.1, .12, .3), .2, .34); keyrim(k, 250, 440); light(2, h + V3(-3, 2.4, 1.6), h, 300, '#7a9cff', 2); cu(k, d, .05, .06, tight, .02, 3.)
def looks1(lt, D, t): _look_like(lt, t, 5.1 - .22 * lt, 40)   # Yellow cap. Round glasses.
def looks2(lt, D, t): _look_like(lt, t, 4.2 - .18 * lt, 46)   # He looked scared.
def under_whale(lt, D, t):   # I checked under the whale
    whale(1.1); x = -10.6 + 1.5 * lt; k = stand(sam(), x, -1.6, PI / 2, 'Crouch_Fwd_Loop', t, mood='shock', mouth='o', look=(0, .3)); arm(k, 'R', (0, .8, -.4), (.1, 1, .1)); hold_torch(k, (1, -.15, .22), e=700); h = H(k); light(0, h + V3(2, -5, 2), h, 420, '#ffe6c0', 2.5); light(1, (-14, -9, 9), (-10, 0, 5), 620, '#b8d8ff', 3); cam_at(cam, (-13.6 + .6 * lt, -11.2, 1.5), (-10.3 + .6 * lt, 0, 3.55), 20)
def visors(lt, D, t):        # visors snap open as we rush past
    L = armour(1.05); u = lt / D; y = lerp(-2.6, 15.8, u); R_ = [1, 3, 5, 7, 9]
    for j, i in enumerate(R_): L[i][2].rotation_euler = (-1.25 * back(max(0, min(1, (y + 3.0 - (-1 + j * 4.6)) / 1.7)), 2.2), 0, 0)
    light(0, (1.5, y - 1.0, 6.5), (-3.6, y + 3.0, 3.2), 620, '#fff0dc', 2.5); cam_at(cam, (-.55, y - .4, 3.45), (-3.66, y + 2.5, 3.45), 19, -.03)
def mouse(lt, D, t):         # in the last one sits a mouse
    L = armour(1.05); r, h, v = L[0]; v.rotation_euler = (-1.25 * back(min(1, lt / .10), 2.2), 0, 0); m = need('mouse', _mouse); bpy.context.view_layer.update(); w = h.matrix_world @ V3(0, -.34 + .30 * max(0, 1 - lt / .05), .30); m.location = w + V3(0, 0, .02 * math.sin(lt * 40)); m.rotation_euler = (0, 0, r.rotation_euler.z); d = fwd(r.rotation_euler.z); light(0, w + d * 3 + V3(0, -2, 1.5), w, 260, '#fff0dc', 1.5); cam_at(cam, w + d * 2.9 + V3(0, -.7, .15), w + V3(0, 0, .12), 40, .04)
def _corr(t, up, y=-13., d=0.):
    corridor(1.25); k = stand(sam(), 0, y, PI, t=t, mood='terror', mouth='small'); arm(k, 'R', V3(-.12, .30, -.95).lerp(V3(-.82, .30, .02), up), V3(-.05, .6, -.8).lerp(V3(-.10, .35, .92), up)); return k
def saw_him(lt, D, t):       # the end of a dark corridor: a small figure looking straight at him
    k = _corr(t, 0, -9.5); light(0, (-1.5, -17, 5), (0, -9.5, 3), 260, '#7a9cff', 2.5); light(1, (.8, -3.0, 7.0), (0, -9.5, 2.6), 560, '#ffd9a0', 1.4); cam_at(cam, (1.55 - .1 * lt, -15.4 + .4 * lt, 4.2), (-.20, 0, 3.7), 29)
def saw_close(lt, D, t):     # Yellow cap. Round glasses.
    k = _corr(t, 0, -7.0); camhide(k); light(1, (0, -1.0, 8.6), (0, -7, 2.8), 520, '#ffd9a0', 1.5); light(0, (2.5, -2.5, 3.5), (0, -7, 3), 240, '#7a9cff', 2); cam_at(cam, (.35, -9.4 + .5 * lt, 3.7), (0, 7.0, 3.35), 36)
def lift1(lt, D, t):         # I lifted my torch. He lifted his
    u = ease((lt - .35) / .5); k = _corr(t, u, -8.4); p = hand(k); d = V3(0, 1, -.62 + .70 * u); torch(p + d.normalized() * .1 + V3(.05, 0, .1), d, 260, False, .30); light(1, (0, -1.0, 8.6), (0, -7, 2.8), 260, '#ffd9a0', 1.5); light(0, (-2.5, -13, 5), (0, -8, 3), 200, '#7a9cff', 2); cam_at(cam, (2.0, -14.8 + .3 * lt, 4.3), (.05, 0, 3.9), 26)
def lift2(lt, D, t):         # his face, the light climbing
    corridor(1.2); u = ease((lt - .05) / .4); k = stand(sam(), 0, -8.4, PI, t=t, mood='terror' if lt < .9 else 'shock', mouth='o', look=(0, 0)); arm(k, 'R', (-.15, .85, -.3), (.05, 1, .10)); h = H(k); p = hand(k); torch(p + V3(0, .1, 0), (0, 1, .1), 0, False); light(0, h + V3(-.6, 4.5, .3), h, 190 * u + 50, '#ffe6a8', 1.6); light(1, h + V3(-3, -3, 2), h, 340, '#7a9cff', 2); cu(k, 5.2 - .3 * lt, .2, -.1, 38, .35, 2.6)
def mirror(lt, D, t):        # It was a mirror
    k = _corr(t, 1., -8.4 + .0 * lt); u = ease(lt / .6); p = hand(k); torch(p + V3(.05, .1, .1), (0, 1, .02), 200, False, .5); light(1, (0, -6, 9.5), (0, 0, 4), 1300 * u, '#ffe2b0', 2.5); light(0, (-2.6, -14, 5), (0, -8, 3), 260, '#fff0dc', 2); light(2, (2.2, -1.6, 3.5), (0, -8, 3), 300, '#ffd9a0', 2); cam_at(cam, (1.9, -15.2 - .9 * u, 4.9), (-.1, 0, 4.2), 27)
def nobody_out(lt, D, t):    # relief
    corridor(1.35); k = stand(sam(), 0, -8.4, PI, t=t, mood='calm', mouth=talk(t, 'S', 'grin'), look=(0, 0)); k.add_rot('head', x=-.06, z=.08); h = H(k); light(0, h + V3(-1.6, 4.5, 1.2), h, 330, '#ffe6b8', 2.4); light(1, h + V3(3, -3, 2), h, 360, '#7a9cff', 2); cu(k, 4.9, .1, -.05, 38, .32, 2.6)
def reflection(lt, D, t):    # the flashback: his reflection lands exactly on the ninth chair
    L, _ = painting(g=False, refl=.05); u = ease(lt / (D * .72)); g = ghost(lerp(3.3, 0, u), t, False, 0); g.root.location.z += .25 * (1 - u); k = stand(sam(), lerp(-1.5, -.95, u), -8.8, PI - .05, t=t); light(3, (0, 7.5, 10.5), (0, 11, 6), 200 * ease((lt - D * .6) / .3), '#fff0c0', 1.2); light(0, H(k) + V3(-2, -3, 2.5), H(k), 280, '#ffe6b8', 2); cam_at(cam, (lerp(-.5, .5, u), -16.4, 4.0), (lerp(-.15, .15, u), 0, 5.65), lerp(21.5, 23.5, u))
def skip_(lt, D, t):         # I laughed all the way back
    armour(1.1); y = 15 - 4.2 * lt; h1 = abs(math.sin(t * 7.5)); k = stand(sam(), .25 * math.sin(t * 3.7), y, .12 * math.sin(t * 3.7), 'Jog_Fwd_Loop', t * 1.1, mood='closed', mouth='laugh', look=(0, 0)); k.root.location.z = .42 * h1; k.add_rot('head', z=.16 * math.sin(t * 7.5), x=-.12); arm(k, 'R', (-.8, .1, .25), (-.35, .1, .9)); arm(k, 'L', (.8, .1, .25), (.35, .1, .9)); h = H(k); light(0, h + V3(2, -5, 2.5), h, 460, '#fff0dc', 3); light(1, h + V3(-3, 3, 2), h, 420, '#ffb060', 2); cam_at(cam, (.6, y - 7.0, 2.2), (0, y, 2.5), 27)
def stopped(lt, D, t):       # Then I stopped
    armour(.95); k = stand(sam(), 0, 6, 0, t=t, mood='calm' if lt < .22 else 'shock', mouth='laugh' if lt < .12 else 'small', look=(0, 0)); a = ease(lt / .25); arm(k, 'R', (-.8, .1, .25), (-.35, .1, .9), 1 - a); arm(k, 'L', (.8, .1, .25), (.35, .1, .9), 1 - a); keyrim(k, 240, 420, '#e8f0ff', '#7a9cff'); cu(k, 5.3 - .8 * ease(lt / D), .0, -.05, 40, .3, 2.4)
def eight_people(lt, D, t):  # the painting without its glass
    painting(glass=False, g=False); cam_at(cam, (0, -14.6 + 1.2 * lt, 5.3), (0, 2, 5.9), 28)
def ninth_chair(lt, D, t):   # so who was the ninth chair for? Real, painted, empty
    painting(glass=False, g=False); u = ease(lt / D); light(3, (0, 6.5, 9.2), (0, 11, 6), 240, '#fff0c0', 1.2); cam_at(cam, (0, lerp(-3.5, 3.6, u), lerp(6.7, 7.1, u)), (0, 10.9, 6.35), 38)
def lean_in(lt, D, t):       # he leans in with his torch to read their badges
    painting(glass=False, g=False); k = stand(sam(), 1.55, -3.3, PI + .5, t=t, mood='shock', mouth=talk(t, 'S', 'small'), look=(.5, .1)); k.add_rot('chest', x=.12); arm(k, 'R', (-.2, .8, -.35), (.1, 1, .15)); h = H(k); torch(hand(k) + V3(0, .2, 0), (-.55, 1, .10), 260, False, .3); light(0, h + V3(3, -2.2, 1.5), h, 260, '#7a9cff', 2); light(1, h + V3(-3.5, 1.5, .8), h, 260, '#ffc470', 2); cam_at(cam, h + V3(3.3, -6.4 + .3 * lt, .9), h + V3(-1.7, 3, .6), 30)
def _badge(n, lt, D, t, d=3.15, mood='terror', push=.25):
    painting(glass=False, g=False); k = who(n); i = NAMES.index(n); k.face(mood=mood, mouth='small', look=(0, 0), blink=0); s = 1 if i < 4 else -1; bpy.context.view_layer.update(); b = k.extra['badge'][0].matrix_world.translation.copy(); h = H(k); c = V3(b.x * .55 + h.x * .45, b.y * .55 + h.y * .45, b.z * .60 + h.z * .40); f = fwd(k.root.rotation_euler.z); v = (f * .8 + V3(0, -.75, .06)).normalized(); light(0, c + v * 2.4 + V3(s * .8, 0, 1.2), c, 95, '#fff4dc', 1.2); cam_at(cam, c + v * (d - push * lt / max(.1, D)), c, 34, 0); return k
def b1(lt, D, t): _badge('one', lt, D, t)
def b2(lt, D, t): _badge('two', lt, D, t)
def b3(lt, D, t): _badge('three', lt, D, t)
def b4(lt, D, t): _badge('four', lt, D, t)
def b5(lt, D, t): _badge('five', lt, D, t)
def b6(lt, D, t): _badge('six', lt, D, t)
def b7(lt, D, t): _badge('seven', lt, D, t)
def b8(lt, D, t): _badge('eight', lt, D, t, 3.3, 'terror', .3)
def all_guards(lt, D, t):    # They were all guards: past four frightened faces, then the other four
    painting(glass=False, g=False, mood='terror', mouth='small'); q = lt < D * .5; u = (lt / (D * .5)) % 1 if lt < D else 1; sx = -1 if q else 1; y = lerp(1.0, 5.9, u) if q else lerp(1.6, 6.2, u); c = V3(-sx * .85, y - 1.1, fz(y) + 3.35); light(0, (c.x - sx * .4, y - 2.0, c.z + 1.6), (sx * 2.9, y + 1.2, fz(y) + 3), 170, '#fff4dc', 2); cam_at(cam, c, (sx * 2.75, y + 1.5, fz(y) + 2.95), 20, .03 * sx)
def read_mine(lt, D, t):     # Then I read mine: 9
    hall(1.05); k = stand(sam(), 0, -9, .0, t=t, mood='shock' if lt < 1.0 else 'terror', mouth='small', look=(-.2, -.8) if lt < 1.25 else (0, 0)); k.add_rot('head', x=.24 * (1 - .7 * ease((lt - 1.2) / .2)), y=-.10); a = ease((lt - .34) / .30); w = 1 - ease((lt - .62) / .24); arm(k, 'R', (.05, .72, -.68), (.90, .30, .20 + .1 * math.sin(PI * a)), w); badge2(k, a); bpy.context.view_layer.update(); h = H(k); b = REG['b2'][0].matrix_world.translation.copy(); light(0, b + V3(-1.4, -4.0, 1.8), b, 330, '#fff0dc', 2.4); light(1, h + V3(3, 2.6, 2), h, 380, '#7a9cff', 2); u = ease(lt / D); cam_at(cam, V3(.16, -9 - lerp(5.0, 3.5, u), h.z - .30), V3(lerp(.08, .16, u), -9, lerp(h.z - .42, b.z + .26, u)), 38, 0, focus=lerp(4.6, 3.1, u), fstop=4.)
def sit_down(lt, D, t):      # Sit down, number nine: the ninth chair slides out by itself
    painting(glass=False, g=False, chair_out=ease((lt - .15) / .7)); light(3, (1.5, 6.5, 10.6), (0, 11.2, 6), 170, '#fff0c0', 1.2); u = ease(lt / D); cam_at(cam, (lerp(2.5, 2.0, u), lerp(4.2, 5.4, u), 9.7), (.0, 11.3, 5.75), 24)
def heads_turn(lt, D, t):    # eight painted heads turn to him
    u = ease(lt / D); a = ease((lt - .10) / .45); painting(glass=False, g=False, chair_out=1., turn=a, mood='shock', look=(0, 0)); light(0, (0, -4.5, 7.5), (0, 5, 5), 500, '#fff4dc', 4); cam_at(cam, (0, lerp(-13.4, -10.9, u), 6.2), (0, 2.5, 5.75), 22.5)
def cover_shot(lt=0, D=1, t=1.):   # Sam's face, the painting behind him, one empty chair
    painting(glass=False, g=False); k = stand(sam(), -.52, -10.2, .10, t=.4, mood='terror', mouth='o', look=(0, 0)); arm(k, 'R', (-.75, .35, -.1), (.55, .35, .8)); arm(k, 'L', (.75, .35, -.1), (-.55, .35, .8)); h = H(k); light(0, h + V3(-1.8, -4, 1.6), h, 420, '#fff0dc', 2.5); light(1, h + V3(3, 2.6, 2), h, 560, '#7a9cff', 2); light(2, h + V3(-3, 2.6, 1.6), h, 460, '#ffb050', 1.8); light(3, (1.5, 6.5, 10.6), (0, 11.2, 6), 260, '#fff0c0', 1.2); cam_at(cam, (1.15, -17.0, 3.1), (-.05, -4, 4.55), 25)

SH = [(0, cold_face), (1.50, cold_count), (S_(1) - .04, cold_empty), (W0(2), radio_scream), (E_(2) + .12, midnight), (W0(3), cap_on), (S_(3) + .92, badge_on), (W0(4), one_rule), (W0(5), every_hour), (S_(5) + 1.24, star_boots), (S_(5) + 2.18, ots), (W0(6), must_be_nine), (E_(6) + .28, count12), (W0(8) - .02, easy), (W0(9), count1), (S_(9) + .80, munch), (W0(10), count2), (S_(10) + .78, yawn), (W0(11), dribble), (S_(11) + 1.40, shoot_),
      (W0(12), fly), (S_(12) + .72, crash), (S_(12) + 1.62, oops), (W0(13), sweep), (W0(14), count3), (W0(16), whisper), (W0(17), now_eight), (W0(18), radio_calm), (W0(19), radio_scream), (W0(20), door1), (S_(20) + .40, door2), (S_(20) + .84, door3), (S_(20) + 1.28, door4), (S_(21) + .42, with_him), (W0(22), radio_close), (W0(23), looks1), (W0(24), looks2), (W0(25), under_whale), (W0(26) + .12, visors), (S_(26) + 1.28, mouse),
      (W0(27), saw_him), (W0(28), saw_close), (W0(29), lift1), (W0(30), lift2), (W0(31), mirror), (W0(32), nobody_out), (W0(33), reflection), (W0(34), skip_), (W0(35), stopped), (W0(36), eight_people), (W0(37), ninth_chair), (W0(38), lean_in), (S_(39) + .10, b1), (S_(39) + .43, b2), (S_(39) + .88, b3), (S_(39) + 1.36, b4), (S_(39) + 1.55, b5), (S_(39) + 1.73, b6), (S_(39) + 1.90, b7), (S_(39) + 2.07, b8), (W0(40), all_guards), (W0(41), read_mine), (W0(42) - .02, sit_down), (S_(42) + 1.15, heads_turn)]
SH = [(round(s * FPS) / FPS, f) for s, f in SH]
clear = nw.clear9
def shot_at(t):
    k = max(i for i in range(len(SH)) if SH[i][0] <= t + 1e-6); return k, SH[k][0], SH[k + 1][0] if k + 1 < len(SH) else DUR
def frame(f):
    t = f / FPS; k, t0, t1 = shot_at(t); clear(); SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k
def parse(a):
    L = []
    for p in a.split(','): x = p.split('-'); L += range(int(x[0]), int(x[-1]) + 1)
    return L
if __name__ == '__main__':
    import shrun; shrun.run(globals())
