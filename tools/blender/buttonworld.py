# buttonworld: sets and cast of DON'T PRESS IT (Parts 1 to 3): bedroom, kitchen, door frame, garden with the tree, roof at night, workshop, stairs.
from storykit import *
import storykit as kt; globals().update({k: v for k, v in vars(kt).items() if not k.startswith('__')})
TEXD = os.path.join(ROOT, 'build', 'button_tex'); os.makedirs(TEXD, exist_ok=True); nw.TEXD = TEXD
WORLDS['bday'] = (('#ffe9c0', '#9adcf8', '#3a9cf0', '#ffffff', .9), 1.1, (3.4, '#fff0cc', 46, 200, 2)); WORLDS['bnight'] = (('#5a78d8', '#2c48b0', '#101c58', '#6a86d8', .5), .62, (.9, '#a8c4ff', 52, 205, 3)); WORLDS['broof'] = (('#6a84f0', '#2f50c8', '#0e1c68', '#5a74d8', .35), 1.15, (2.0, '#b8d0ff', 34, 165, 3)); WORLDS['bwarm'] = (('#ffd9a0', '#e8a070', '#8a5a78', '#ffe8c8', .5), .55, (1.2, '#ffd8a0', 40, 205, 3)); WORLDS['bdusk'] = (('#ffc070', '#ff8a8a', '#5a5ad0', '#ffe0c0', .8), .95, (2.6, '#ffb870', 20, 215, 2)); WORLDS['bdawn'] = (('#ffdf9a', '#ffb0a0', '#6a9cf0', '#fff0dc', .9), 1.05, (3.2, '#ffd090', 16, 160, 2)); WORLDS['bdust'] = (('#c8ccd0', '#98a4b0', '#6a7a90', '#d8dce0', .4), .55, (1.0, '#fff0d8', 40, 205, 3)); WORLDS['bblack'] = (('#05060c', '#03040a', '#020208', '#05060c', .0), .15, (.0, '#ffffff', 40, 200, 2))
redg = lambda: mat('btn_red', '#c40000', .18, 0., '#ff0600', .25); white = lambda: mat('bw_white', '#fbf6ea', .4); oak = lambda: mat('bw_oak', '#c98a4e', .5); oak2 = lambda: mat('bw_oak2', '#a86c38', .55); dark = lambda: mat('bw_dark', '#3a2a24', .6)
F_ = lambda n, c, r=.85, s=90, k=.4: fabric('bw_' + n, c, r, s, k)
# ---------------------------------------------------------------- the brothers
class Bro(Person):
    def _build(self, r):
        super()._build(r); o = self.o; n = self.name; B = lambda k, w='head': r.bind_world(k, w); mid, neck = B('mid'), B('neck'); cz = (mid.z + neck.z) / 2; hc = r.head_c
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        by = mid.y + .145; ears = [p for p in r.parts if p.name.startswith('ear')]
        if o.get('button'):
            d = .05 if o['jacket'] == 'vest' else .03
            if o['jacket'] != 'vest':    # the old red vest, sewn into the grown-up jacket
                v = F_('oldvest', '#ffc414', .5, 70, .12); [on(rbox('ov', .36, .05, .125, .035, v), 'chest', (0, by + .012, cz + (i - 1) * .118)) for i in range(3)]; [on(rbox('ov', .085, .03, .30, .02, v), 'chest', (s * .115, mid.y - .157, cz + .0)) for s in (-1, 1)]; st = mat('ovst', '#fff3cf', .8); [on(rbox('ost', .03, .008, .008, .002, st), 'chest', (s * .195, by + .034, cz - .16 + j * .04), (0, .6, 0)) for s in (-1, 1) for j in range(9)]
            on(cyl('bt0', .150, .035, white(), 40), 'chest', (0, by + d + .018, cz), (X90, 0, 0)); on(cyl('bt1', .116, .07, redg(), 40, .104), 'chest', (0, by + d + .045, cz), (-X90, 0, 0)); on(torus(.150, .013, steel(), 40, 8), 'chest', (0, by + d + .034, cz), (X90, 0, 0))
        if o.get('robot'):
            for e, q in zip(ears, (-1, 1)): e.data.transform(T(Vector((q * .028, .012, 0))) @ Matrix.Rotation(q * .55, 4, 'Z') @ Matrix.Diagonal((1.15, 1.55, 1.65, 1)))
            self.ear = getattr(self, 'ear', {}); self.ear[r.kind] = ears
            for q, s in zip(('earL', 'earR'), (-1, 1)):    # under the ear: a socket
                on(cyl('so', .036, .02, steel(), 20), 'head', hc + Vector((s * (self.HW / 2 + .004), 0, -.03)), (0, X90, 0)); on(cyl('so2', .022, .026, blackm(), 16), 'head', hc + Vector((s * (self.HW / 2 + .004), 0, -.03)), (0, X90, 0))
            on(cyl('port', .034, .018, steel(), 20), 'chest', (0, by + .004, cz - .02), (X90, 0, 0)); on(cyl('port2', .020, .022, mat('port_l', '#ffb84a', .3, 0., '#ffb02a', .6), 16), 'chest', (0, by + .005, cz - .02), (X90, 0, 0))
            fy = mid.y - .145; z = cz - .005; h = 'hatch'      # the little door in his chest
            on(rbox('ha', .27, .012, .27, .03, steel2()), 'chest', (0, fy - .012, z), key=h); on(rbox('ha', .225, .012, .225, .02, mat('bw_inside', '#1a1626', .6)), 'chest', (0, fy - .016, z), key=h)
            for i, (x, zz, R_) in enumerate(((-.065, .062, .040), (.058, -.070, .046), (-.060, -.066, .030), (.072, .066, .026))):
                gm = (gold(), steel(), gold2(), steel())[i]; on(cyl('gw', R_, .014, gm, 20), 'chest', (x, fy - .028, z + zz), (X90, 0, 0), h); [on(rbox('gt', .012, .014, R_ * 2.35, .002, gm), 'chest', (x, fy - .028, z + zz), (0, a * PI / 5, 0), h) for a in range(5)]; on(cyl('gh', R_ * .3, .020, blackm(), 12), 'chest', (x, fy - .030, z + zz), (X90, 0, 0), h)
            hm = mat('heart_live', '#ffa412', .12, 0., '#ffa000', 1.5); hs = slab(heart_pts(.066), .008, .012, hm); on(hs, 'chest', (0, fy - .048, z), (X90, 0, 0), h)
            dr = rbox('hd', .27, .018, .27, .03, F_('tobyhatch', o['coat'], .8, 150, .4)); on(dr, 'chest', (.27, fy - .10, z), (0, 0, -1.05), h); on(rbox('hd2', .23, .01, .23, .02, steel()), 'chest', (.262, fy - .088, z), (0, 0, -1.05), h)
            [on(curve([(x0, 0, z0), ((x0 + x1) / 2 + .02, -.02, (z0 + z1) / 2), (x1, 0, z1)], .006, mat('wire' + c, c, .4)), 'chest', (0, fy - .034, z), key=h) for c, x0, z0, x1, z1 in (('#e23a2a', -.10, .0, -.03, .01), ('#2f86e0', .10, .01, .03, -.005), ('#f2d23e', .0, .10, .0, .05))]
    hatch = False
    def pose(self, clip, t, *a, **kw):
        r = super().pose(clip, t, *a, **kw)
        if self.o.get('robot'): self.extra_on('hatch', self.hatch)      # the little door stays secret until Part 2, whatever he does
        return r
CAST.update(
    toby=dict(name='toby', scale=1.92, coat='#2d6fe0', trim='#1b3f96', inner='#ffe6ae', pants='#6a4a34', shoes='#f4efe2', hair2=('#24150e', '#7a4a28'), hair_kind='neat', eye='#2f9cf0', brow='#3a2214', skin='#f6caa6', jacket='knit', patch='#ffcf3a', mood='calm', freckles=False, seed=3, per=60, robot=1, weave=70, weave_k=.7),
    max8=dict(name='max8', scale=1.56, coat='#fbeccb', trim='#1f9a94', inner='#fbeccb', pants='#34588e', shoes='#ffcf3a', hair2=('#a83e14', '#ffa44e'), hair_kind='messy', eye='#26a866', brow='#b85a22', skin='#f8c8a2', jacket='vest', vest='#ffc414', mood='calm', gap=True, seed=5, per=56, button=1),
    max19=dict(name='max19', scale=2.36, coat='#33587c', trim='#20364e', inner='#f4ead6', pants='#3a3a46', shoes='#7a3a22', hair2=('#9a3812', '#f79640'), hair_kind='messy', eye='#26a866', brow='#a84e1c', skin='#f4c09a', jacket='rain', mood='calm', seed=7, per=60, button=1),
    grandad=dict(name='grandad', scale=2.1, coat='#9a5a3a', trim='#5a7a4a', inner='#f4ead6', pants='#5a5048', shoes='#3a2a22', hair2=('#c8c0b8', '#ffffff'), beard2=('#c8c0b8', '#ffffff'), hair_kind='old', eye='#5a8aa8', brow='#f0ece6', skin='#e8b08c', jacket='keeper', glasses=1, mood='calm', freckles=False, old=True, seed=4, per=70, hrad=.0016),
    lily=dict(name='lily', scale=2.22, coat='#fff3da', trim='#e88a2a', inner='#fff3da', pants='#2f7a78', shoes='#f4efe2', hair2=('#1a100c', '#5a3422'), hair_kind='bob', eye='#8a4a1c', brow='#24140c', skin='#b87a4e', jacket='dress', vest='#ffb52e', mood='calm', freckles=False, seed=8, per=56))
def who(n): return need('p_' + n, lambda: Bro(CAST[n]))
EARS = []
def toby(x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., hatch=False, ears=(1, 1), **f):
    k = who('toby'); k.hatch = hatch; stand(k, x, y, rz, clip, t, z, **({'blink': 0.} | f))        # he never blinks: nobody notices
    k.hatch = hatch; k.extra_on('hatch', hatch); return k
def ear_off(k, side): e = k.ear[k.cur.kind][side]; e.hide_render = True          # side 1 = his left ear, screen right when he faces us
def maxy(n, x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., **f): k = who(n); k.root.scale = (CAST[n]['scale'],) * 3; stand(k, x, y, rz, clip, t, z, **f); return k
m8 = lambda *a, **k: maxy('max8', *a, **k); m19 = lambda *a, **k: maxy('max19', *a, **k)
def btn(e): redg(); emit('btn_red', e * .55)
def chest(k, c=(0, 0, 0)): bpy.context.view_layer.update(); M = k.cur.arm.matrix_world @ k.cur.bone('chest').matrix; h = M.translation; rz = k.root.rotation_euler.z; return h + rgt(rz) * -c[0] + fwd(rz) * c[1] + UP * c[2]
def _earprop():
    r = grp('earp'); s = mat('toby_skin', CAST['toby']['skin'], .5); box(r, (.10, .24, .30), (0, 0, 0), s, .045, seg=4); box(r, (.05, .13, .17), (-.045, 0, 0), mat('ear_in', '#e0a080', .6), .03); P(cyl('es', .035, .16, steel(), 14), r, (.11, 0, 0), (0, X90, 0)); [P(torus(.036, .008, steel2(), 16, 6), r, (.07 + i * .03, 0, 0), (0, X90, 0)) for i in range(4)]; return r
def earprop(p, rot=(0, 0, 0), s=1.): r = need('earprop', _earprop); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
# ---------------------------------------------------------------- pictures
def _skycard(night):
    S, H_ = 700, 900; im = nw._grad(S, H_, '#14246e' if night else '#3a9cf0', '#4a6ad0' if night else '#d8f2ff'); d = ImageDraw.Draw(im); R = random.Random(4)
    if night: [d.ellipse((x, y, x + q, y + q), fill='#fff6d8') for x, y, q in [(R.uniform(0, S), R.uniform(0, H_ * .7), R.choice((3, 4, 6, 8))) for _ in range(90)]]; d.ellipse((420, 120, 590, 290), fill='#fff3c8'); d.ellipse((470, 100, 620, 250), fill='#1c2f80')
    else: [d.ellipse((x + v * 50, y - abs(v) * -14, x + v * 50 + 110, y + 70), fill='#ffffff') for x, y in ((90, 180), (420, 320), (250, 90)) for v in (0, 1, 2)]; d.ellipse((-140, 620, 420, 1200), fill='#58b84a'); d.ellipse((260, 680, 900, 1300), fill='#48a844')
    return im.filter(ImageFilter.GaussianBlur(1.2))
def _crayon():
    """Toby's drawing: MAX is a robot"""
    S, H_ = 900, 1120; im = Image.new('RGB', (S, H_), '#fff8e4'); d = ImageDraw.Draw(im); R = random.Random(9); F = lambda s: ImageFont.truetype(FONT, s)
    def ln(p, c, w=13):
        for q in range(3): d.line([(x + R.uniform(-4, 4), y + R.uniform(-4, 4)) for x, y in p], fill=c, width=w, joint='curve')
    def bx(a, b, c, e, col, f=None):
        if f: [d.line((a + 6, y, c - 6, y + R.uniform(-9, 9)), fill=f, width=9) for y in range(int(b) + 8, int(e) - 4, 11)]
        ln([(a, b), (c, b), (c, e), (a, e), (a, b)], col)
    bx(300, 210, 600, 450, '#2a2a3a', '#ffc08a'); [ln([(x - 34, 300), (x + 34, 300), (x + 34, 360), (x - 34, 360), (x - 34, 300)], '#2a2a3a', 9) for x in (380, 520)]; ln([(360, 412), (420, 412), (440, 396), (460, 412), (540, 412)], '#2a2a3a', 9); ln([(450, 205), (450, 130)], '#2a2a3a'); d.ellipse((425, 90, 475, 140), fill='#e8262a'); [ln([(330 + i * 40, 205), (322 + i * 42, 165)], '#f08030', 12) for i in range(7)]
    bx(330, 480, 570, 760, '#2a2a3a', '#e8484a'); d.ellipse((405, 560, 495, 650), fill='#ff1f1f', outline='#2a2a3a', width=10); [ln([(330 if s < 0 else 570, 520), (210 if s < 0 else 690, 600), (200 if s < 0 else 700, 700)], '#2a2a3a', 20) for s in (-1, 1)]; [ln([(x, 765), (x, 930), (x + (-50 if x < 450 else 50), 930)], '#2a2a3a', 20) for x in (390, 510)]; [ln([(130, 250 + i * 60), (170, 230 + i * 60), (200, 260 + i * 60)], '#3a9cf0', 9) for i in range(3)]
    d.text((450, 1030), 'MAX = ROBOT', font=F(104), fill='#2d6fe0', anchor='mm'); ln([(720, 380), (640, 380)], '#e8262a', 12); ln([(665, 355), (640, 380), (665, 405)], '#e8262a', 12); return im
try: ImageFont
except NameError: from PIL import ImageFont
def _drawing(): r = grp('drawing'); c = card('dr', imgmat('crayon', _crayon(), .30), 3.0, 3.73); P(c, r, (0, -.03, 0)); box(r, (3.2, .05, 3.95), (0, 0, 0), white(), .02); [P(cyl('pin', .09, .10, mat('pinr', '#e8262a', .3), 16), r, (x, -.08, 1.74), (X90, 0, 0)) for x in (-1.3, 1.3)]; return r
def drawing(p, rot=(0, 0, 0), s=1.): r = need('drawing', _drawing); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
# ---------------------------------------------------------------- set 1: the bedroom
def _toyrobot(r, c, s=1., col='#7ac8d8'):
    j = joint('toyr', r, c); j.scale = (s,) * 3; m = mat('tr' + col, col, .35, .3); box(j, (.42, .34, .46), (0, 0, .46), m, .05); box(j, (.34, .30, .28), (0, 0, .86), steel(), .05); [box(j, (.07, .03, .07), (a * .08, -.16, .88), glow('tr_eye', '#ffd23e', 2.5), .02) for a in (-1, 1)]; [box(j, (.11, .16, .24), (a * .11, 0, .12), steel2(), .03) for a in (-1, 1)]; [box(j, (.09, .12, .34), (a * .27, 0, .46), steel2(), .03) for a in (-1, 1)]; P(cyl('an', .012, .16, steel(), 8), j, (0, 0, 1.06)); P(rbox('an2', .07, .07, .07, .03, redm()), j, (0, 0, 1.15)); return j
def _bed(r, x, col, col2, y=.4, rumple=False, L=5.0, W=3.0):
    w = oak(); box(r, (W + .2, .28, 2.5), (x, y + L / 2, 1.25), w, .10); box(r, (W + .2, .26, 1.5), (x, y - L / 2, .75), w, .10); [box(r, (.18, L, .5), (x + s * W / 2, y, .75), w, .06) for s in (-1, 1)]; box(r, (W - .1, L - .2, .5), (x, y, 1.05), F_('sheet', '#fffaf0', .9, 40, .3), .14); q = F_('bl' + col[1:], col, .9, 34, .7); q2 = F_('bl' + col2[1:], col2, .9, 34, .7)
    if not rumple: box(r, (W + .06, L * .62, .42), (x, y - L * .17, 1.28), q, .14); box(r, (W + .10, .55, .46), (x, y + L * .15, 1.30), q2, .14); box(r, (1.9, .95, .42), (x, y + L * .36, 1.48), white(), .17, (.16, 0, 0), 4)
    return r
def _bedroom():
    r = grp('bedr'); wl = mat('br_low', '#f7e7c6', .8); wu = mat('br_up', '#2f8fbe', .85); sk_ = mat('br_sk', '#fffaf0', .5); Y = 3.4
    fl = [(-8 + i * .9, -2.6, -.1, .86, 12.4, .2, 0, ('#c98a4e', '#b87a42', '#d49a5c')[i % 3]) for i in range(19)]; box_cloud('br_floor', fl, color_attr_mat('br_fl', .42))
    W = 1.75; Z0, Z1 = 3.3, 7.5
    for a in ((-8, -W, 2.3, 11), (W, 8, 2.3, 11), (-W, W, Z1, 11), (-W, W, 2.3, Z0)): nw._wallbox(a[0], a[1], Y, Y + .25, a[2], a[3], wu, .01)
    nw._wallbox(-8, 8, Y - .03, Y + .25, 0, 2.3, wl, .01); [nw._wallbox(-8 + i * .8, -8 + i * .8 + .06, Y - .07, Y, .5, 2.2, sk_, .01) for i in range(21)]; nw._wallbox(-8, 8, Y - .16, Y, 2.2, 2.42, sk_, .03); nw._wallbox(-8, 8, Y - .12, Y, 0, .5, sk_, .03)
    for s in (-1, 1): nw._wallbox(min(s * 8, s * 8.2), max(s * 8, s * 8.2), -3.5, Y, 2.3, 11, wu, .01); nw._wallbox(min(s * 7.97, s * 8.2), max(s * 7.97, s * 8.2), -3.5, Y, 0, 2.3, wl, .01)
    for a in ((-W - .25, -W, Z0 - .25, Z1 + .25), (W, W + .25, Z0 - .25, Z1 + .25), (-W - .25, W + .25, Z1, Z1 + .28), (-W - .45, W + .45, Z0 - .30, Z0)): nw._wallbox(a[0], a[1], Y - .14, Y + .2, a[2], a[3], sk_, .04)
    nw._wallbox(-.06, .06, Y + .02, Y + .14, Z0, Z1, sk_, .01); nw._wallbox(-W, W, Y + .02, Y + .14, 5.35, 5.47, sk_, .01)
    day = card('wday', imgmat('bw_day', _skycard(False), 1.5), 4.4, 5.6); day.location = (0, Y + .6, 5.4); nt = card('wnight', imgmat('bw_night', _skycard(True), 1.1), 4.4, 5.6); nt.location = (0, Y + .6, 5.4)
    cu = F_('curt', '#f4b23a', .9, 30, .7)
    for s in (-1, 1): [setattr(rbox('cur', .30, .16, 5.1, .10, cu, 2), 'location', (s * (W + .12 + i * .24), Y - .26 - .05 * (i % 2), 5.35)) for i in range(4)]
    o = cyl('crod', .05, 5.8, gold(), 12); o.rotation_euler = (0, X90, 0); o.location = (0, Y - .28, 7.98)
    _bed(r, -4.7, '#2d6fe0', '#ffe6ae'); _bed(r, 4.7, '#ea3a34', '#ffd9a0', rumple=True)
    box(r, (1.5, 1.2, 1.7), (-1.9, 2.6, .85), oak2(), .07); box(r, (1.2, .05, .55), (-1.9, 1.98, 1.15), oak(), .03); P(cyl('kn', .06, .08, gold(), 12), r, (-1.9, 1.93, 1.15), (X90, 0, 0)); P(cyl('lb', .26, .10, gold(), 20), r, (-1.9, 2.6, 1.75)); P(cyl('ls', .05, .7, gold(), 10), r, (-1.9, 2.6, 2.1)); P(cyl('lsh', .55, .7, glow('br_lamp', '#ffc86a', 4.), 24, .34), r, (-1.9, 2.6, 2.75))
    stm = glow('br_star', '#ffe89a', 1.2); R = random.Random(12)
    for i in range(34):
        x, z = R.uniform(-7.4, 7.4), R.uniform(3.2, 9.8)
        if abs(x) < 3.1 and z < 8.4: continue
        q = R.uniform(.09, .19); s_ = slab(star_pts(q, q * .45), .01, .02, stm); s_.location = (x, Y - .05, z); s_.rotation_euler = (X90, R.uniform(-.4, .4), 0)
    for (x, z, w) in ((5.0, 6.1, 4.2), (-5.0, 6.1, 4.2)): box(r, (w, .9, .16), (x, Y - .45, z), oak2(), .04); [box(r, (.14, .7, .4), (x + a * w * .38, Y - .36, z - .26), oak2(), .03) for a in (-1, 1)]
    bk = ('#e8484a', '#f2b81e', '#2fa88a', '#3a6ad0', '#e88ab0', '#f4e6c8', '#8a5ad0'); x = -6.9
    for i in range(9): w = R.uniform(.16, .28); h = R.uniform(.75, 1.05); box(r, (w, .6, h), (x + w / 2, Y - .45, 6.18 + h / 2), mat('bk%d' % (i % 7), bk[i % 7], .6), .02); x += w + .02
    _toyrobot(r, (-4.3, Y - .5, 6.18), 1.0); gl = rbox('globe', .8, .8, .8, .38, mat('globem', '#3a9cd8', .3), 6); P(gl, r, (-3.5, Y - .5, 6.85)); P(cyl('gb', .2, .12, gold(), 16), r, (-3.5, Y - .5, 6.25))
    rk = joint('rk', r, (3.7, Y - .5, 6.18)); P(cyl('r1', .22, .9, white(), 20), rk, (0, 0, .72)); P(cyl('r2', .22, .42, redm(), 20, .01), rk, (0, 0, 1.38)); [box(rk, (.06, .30, .42), (math.cos(a) * .24, math.sin(a) * .24, .32), redm(), .02, (0, 0, a + X90)) for a in (0, 2.1, 4.2)]; P(cyl('r3', .09, .04, mat('rkw', '#3a9cf0', .2), 16), rk, (0, -.22, .86), (X90, 0, 0))
    bl = joint('bl', r, (5.1, Y - .5, 6.18)); [box(bl, (.34, .34, .34), ((-.2, .2, 0)[i], 0, (.17, .17, .51)[i]), mat('blk%d' % i, ('#f2b81e', '#2fa88a', '#e8484a')[i], .5), .04) for i in range(3)]; bb = joint('tb', r, (6.3, Y - .5, 6.18)); P(rbox('tbear', .5, .42, .52, .2, F_('tbear', '#b87a42', .95, 50, .8), 5), bb, (0, 0, .28)); P(rbox('tbear', .42, .38, .38, .17, F_('tbear', '#b87a42', .95, 50, .8), 5), bb, (0, 0, .68)); [P(rbox('te', .14, .1, .14, .05, F_('tbear', '#b87a42', .95, 50, .8), 3), bb, (a * .17, 0, .88)) for a in (-1, 1)]; [P(rbox('ty', .05, .03, .05, .02, blackm()), bb, (a * .08, -.19, .72)) for a in (-1, 1)]
    rg = cyl('rug', 2.4, .06, F_('rug', '#ffcf5a', .95, 40, .8), 48); rg.location = (.2, -2.4, .03); rg2 = cyl('rug2', 1.75, .06, F_('rug2', '#ea5a4a', .95, 40, .8), 48); rg2.location = (.2, -2.4, .05); [setattr(rbox('lg', .36, .36, .24, .04, mat('lg%d' % (i % 4), ('#2fa88a', '#3a6ad0', '#f2b81e', '#ea3a34')[i % 4], .35)), 'location', (R.uniform(-2.2, 2.4), R.uniform(-3.6, -1.2), .2)) for i in range(7)]
    fc = ('#ea3a34', '#ffcf3a', '#2fa88a', '#3a8ae0', '#f48ab0')
    for s in (-1, 1):
        pts = [(s * (3.1 + 4.8 * u), Y - .2, 9.4 - .7 * math.sin(PI * u)) for u in np.linspace(0, 1, 13)]; curve(pts, .02, sk_)
        for i in range(1, 12): f = slab([(-.2, 0), (.2, 0), (0, -.46)], .005, .012, mat('fl%d' % (i % 5), fc[i % 5], .8)); f.location = V3(*pts[i]) + V3(0, -.02, 0)
    return dict(r=r, day=day, night=nt)
def _maxblanket():    # Max's rumpled blanket and pillow (only when he is not in it)
    r = grp('mbl'); q = F_('blea3a34', '#ea3a34', .9, 34, .7); box(r, (2.9, 2.4, .5), (4.75, -.7, 1.35), q, .2, (0, .05, .1), 4); box(r, (2.0, .8, .5), (4.9, .6, 1.5), q, .2, (.2, 0, -.2), 4); box(r, (1.9, .95, .42), (4.6, 2.1, 1.5), white(), .17, (.2, 0, .14), 4); return r
def bedroom(k=1., night=False, w=None, empty=True, lamp=None):
    d = need('bedroom', _bedroom); d['day'].hide_render = night; d['night'].hide_render = not night; look(w or ('bnight' if night else 'bday'), k); emit('br_star', 5. if night else .8); emit('br_lamp', (5. if night else 1.) if lamp is None else lamp); empty and need('maxblanket', _maxblanket); return d
# ---------------------------------------------------------------- set 2: the kitchen
def _spag(r, c, s=1., n=26, seed=3):
    R = random.Random(seed); m = mat('spag', '#ffd270', .4); j = joint('spag', r, c)
    for i in range(n): a = R.uniform(0, math.tau); q = R.uniform(.12, .42) * s; h = R.uniform(.02, .30) * s * (1.2 - q / (.5 * s)); ph = R.uniform(0, 6); P(curve([(math.cos(a + u * 4.6) * q * (1 + .2 * math.sin(u * 9 + ph)), math.sin(a + u * 4.6) * q, h + .05 * math.sin(u * 12 + ph) * s) for u in np.linspace(0, 1, 16)], .022 * s, m), j, (0, 0, 0))
    P(rbox('sauce', .36 * s, .34 * s, .14 * s, .06, mat('sauce', '#e03a1e', .25), 3), j, (0, 0, .27 * s)); [P(rbox('mb', .15 * s, .15 * s, .15 * s, .07, mat('mball', '#8a4a26', .5), 4), j, (x * s, y * s, .36 * s)) for x, y in ((-.08, -.05), (.1, .03), (0, .12))]; return j
def _plate(r, c, full=True, s=1., seed=3):
    P(cyl('pl', .62 * s, .05, white(), 32, .74 * s), r, c); P(cyl('pl2', .46 * s, .02, mat('plb', '#2f8fbe', .4), 32), r, (c[0], c[1], c[2] + .025)); full and _spag(r, (c[0], c[1], c[2] + .03), s, seed=seed); return r
def _kitchen():
    r = grp('kit'); Y = 4.; f = rbox('kf', 24, 16, .2, .01, checker('kfl', '#fff4dc', '#e8604a', .62, .25), 1); f.location = (0, -2, -.1); wl = mat('kw', '#ffd268', .8); tl = mat('ktile', '#fffaf0', .25); nw._wallbox(-9, 9, Y, Y + .2, 0, 11, wl, .01); nw._wallbox(-9, 9, Y - .05, Y, 3.0, 5.0, tl, .01); [nw._wallbox(-9 + i * .8, -9 + i * .8 + .04, Y - .07, Y - .04, 3.0, 5.0, mat('kgr', '#d8c8a8', .8), .0) for i in range(23)]; nw._wallbox(-9, 9, Y - .07, Y - .04, 3.98, 4.02, mat('kgr', '#d8c8a8', .8), .0)
    c = mat('kcup', '#1f9a94', .4); c2 = mat('kcup2', '#2fb4ac', .4)
    for i in range(5): x = -7 + i * 3.1; box(r, (3.0, 1.9, 2.8), (x, Y - 1., 1.4), c, .05); [box(r, (1.3, .08, 2.1), (x + s * .74, Y - 1.98, 1.35), c2, .05) for s in (-1, 1)]; [P(rbox('kh', .07, .1, .4, .03, gold()), r, (x + s * .14, Y - 2.06, 1.9)) for s in (-1, 1)]
    box(r, (16, 2.1, .2), (-.6, Y - 1., 2.9), oak(), .05)
    for x in (-6.2, 5.6): box(r, (3.4, 1.2, 2.5), (x, Y - .6, 7.3), c, .05); [box(r, (1.5, .08, 2.1), (x + s * .82, Y - 1.23, 7.3), c2, .05) for s in (-1, 1)]
    for a in ((-2.5, -2.25, 5.0, 9.0), (2.25, 2.5, 5.0, 9.0), (-2.5, 2.5, 8.8, 9.05), (-2.7, 2.7, 4.9, 5.12), (-.06, .06, 5, 9), (-2.4, 2.4, 6.9, 7.0)): nw._wallbox(a[0], a[1], Y - .16, Y, a[2], a[3], white(), .03)
    d = card('kday', imgmat('bw_kday', _skycard(False), 1.6), 4.6, 4.4); d.location = (0, Y - .03, 6.95); cm = F_('kcurt', '#ea5a4a', .9, 30, .6); [setattr(rbox('kc', .42, .16, 1.1, .1, cm, 2), 'location', (-2.4 + i * .44, Y - .28 - .05 * (i % 2), 8.5)) for i in range(12)]
    P(cyl('pot', .48, .55, mat('pot', '#e8484a', .3), 28), r, (-3.4, Y - 1.1, 3.28)); P(cyl('potl', .5, .07, steel(), 28), r, (-3.4, Y - 1.1, 3.6)); [P(rbox('fr', .3, .3, .3, .14, mat('kfr%d' % i, ('#ea3a34', '#ff9a2a', '#8ac83a')[i], .35), 5), r, (3.0 + i * .34, Y - 1.1, 3.2 + .05 * (i % 2))) for i in range(3)]; P(cyl('bowl', .32, .2, white(), 28, .62), r, (3.34, Y - 1.1, 3.08))
    # table with a cloth, two chairs
    t = joint('tbl', r, (0, -.6, 0)); box(t, (6.4, 2.9, .2), (0, 0, 2.05), oak(), .06); [box(t, (.28, .28, 2.0), (a * 2.9, b * 1.15, 1.0), oak2(), .05) for a in (-1, 1) for b in (-1, 1)]; box(t, (3.4, 3.0, .04), (0, 0, 2.17), F_('cloth', '#fff3da', .9, 26, .5), .015); [box(t, (.16, 3.02, .045), (x, 0, 2.172), F_('cloth2', '#3a8ae0', .9, 26, .5), .01) for x in (-1.3, 0, 1.3)]
    for s in (-1, 1): h = joint('kch', r, (s * 1.65, 1.35, 0)); box(h, (1.4, 1.3, .18), (0, 0, 1.15), oak2(), .06); [box(h, (.16, .16, 1.1), (a * .58, b * .5, .55), oak2(), .03) for a in (-1, 1) for b in (-1, 1)]; [box(h, (.16, .16, 2.1), (a * .6, .56, 2.2), oak2(), .04) for a in (-1, 1)]; [box(h, (1.2, .12, .30), (0, .56, z), oak(), .05) for z in (2.3, 2.95)]
    lp = joint('klamp', r, (0, -.6, 8.4)); P(cyl('kl', .9, .7, mat('kl', '#1f9a94', .4), 32, .2), lp, (0, 0, .2)); P(cyl('klb', .3, .3, glow('klb', '#ffe2a0', 5.), 20), lp, (0, 0, -.1)); P(cyl('klr', .03, 3, blackm(), 8), lp, (0, 0, 2.)); return r
def kitchen(k=1.): r = need('kitchen', _kitchen); look('bday', k); return r
TZ = 2.20
def plates(spec):   # [(x, y, full)] on the table; cached by position
    for i, (x, y, f) in enumerate(spec): need('plate_%.1f_%.1f_%d' % (x, y, f), lambda: _plate(grp('pl'), (x, y - .6, TZ), f, 1., 3 + i))
# ---------------------------------------------------------------- set 3: the door frame with the pencil lines
LINE8 = {4: 2.02, 5: 2.28, 6: 2.52, 7: 2.74, 8: 2.95}; LINE19 = {9: 3.15, 10: 3.36, 11: 3.56, 12: 3.78, 13: 4.00, 14: 4.20, 15: 4.36, 16: 4.46, 17: 4.53, 18: 4.60, 19: 4.66}; TLINE = 3.62
def _doorway():
    r = grp('dw'); wl = mat('dw_wall', '#2f8fbe', .85); w = mat('dw_wood', '#fff6e2', .45); f = rbox('dwf', 20, 12, .2, .01, oak(), 1); f.location = (0, -3, -.1)
    nw._wallbox(-9, -3.3, 0, .3, 0, 12, wl, .01); nw._wallbox(3.3, 9, 0, .3, 0, 12, wl, .01); nw._wallbox(-3.3, 3.3, 0, .3, 7.9, 12, wl, .01)
    for s in (-1, 1): box(r, (1.75, .42, 7.9), (s * 2.5, .0, 3.95), w, .05); box(r, (.16, .5, 7.9), (s * 3.36, .0, 3.95), w, .04)
    box(r, (7.4, .5, .7), (0, 0, 8.1), w, .06); box(r, (7.8, .6, .2), (0, 0, 8.5), w, .05); bg = card('dwb', imgmat('dwb', nw._grad(300, 700, '#ffd89a', '#c87a4a'), .6), 3.6, 8); bg.location = (0, 3, 4); fl = rbox('dwf2', 3.4, 4, .1, .01, oak2(), 1); fl.location = (0, 1.8, -.02); return r
def _marks(L, x0, name, col, lab):
    r = grp('mk'); m = mat('pencil' + col, col, .9)
    for a, z in L.items(): box(r, (.40, .02, .034), (x0 - .10, -.222, z), m, .008, (0, R_(a) * .02, 0))
    for a, z in L.items():      # 16, 17 and 18 stand so close together that only their lines fit
        if a in (16, 17, 18): continue
        t = text('%s %s' % (lab, a), .165, m, .004, 'LEFT'); P(t, r, (x0 + .15, -.225, z + .0), (X90, 0, 0))
    return r
R_ = lambda a: math.sin(a * 12.9898) 
def marks8(): need('mk8', lambda: _marks(LINE8, -3.02, 'm8', '#c8402a', 'MAX'))
def marks19(upto=19): L = [need('mk_%d' % a, lambda: _marks({a: LINE19[a]}, -3.02, 'm', '#c8402a', 'MAX')) for a in LINE19 if a <= upto]; return L
def marksT():
    def mk():
        r = grp('mkT'); m = mat('pencil#2a4ab0', '#2a4ab0', .9); [box(r, (.74, .02, .030), (2.05 + .012 * i, -.222, TLINE + .016 * (i - 2)), m, .008, (0, .022 * (i - 2), 0)) for i in range(5)]
        for i in range(5): t = text('TOBY 10', .165, m, .004, 'LEFT'); P(t, r, (2.52, -.225, TLINE + .46 - i * .23), (X90, 0, 0))
        return r
    return need('mkT', mk)
def doorway(k=1.): r = need('doorway', _doorway); look('bday', k); return r
# ---------------------------------------------------------------- set 4: the garden with the big tree
def _blob(r, c, s, m, seed=0):
    R = random.Random(seed); o = rbox('leaf', s, s * .95, s * .86, s * .30, m, 4); P(o, r, c, (R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(0, 1.5))); return o
def _garden():
    r = grp('gard'); R = random.Random(7); g = rbox('gg', 160, 160, .2, .01, floor_grass(), 1); g.location.z = -.1
    bl = []
    for i in range(1500):
        x, y = R.uniform(-13, 13), R.uniform(-9, 8.5)
        if abs(x + 1.2) < 1.5 and R.random() < .8: continue
        h = R.uniform(.12, .34); bl.append((x, y, h / 2, .05, .04, h, R.uniform(0, 3), R.choice(('#5cb83a', '#74cc48', '#48a030', '#8ad85a'))))
    for i in range(130):
        x, y = R.uniform(-13, 13), R.uniform(3, 8.6) if R.random() < .7 else R.uniform(-8, 3)
        if abs(x + 1.2) < 1.7: continue
        c = R.choice(('#ffffff', '#ffd23e', '#ff7ab0', '#ea3a34', '#b07af0')); z = R.uniform(.3, .55); bl += [(x, y, z / 2, .04, .04, z, 0, '#48a030'), (x, y, z, .20, .20, .10, R.uniform(0, 1), c), (x, y, z + .05, .08, .08, .08, 0, '#ffb02a')]
    for i in range(7): bl.append((-1.2 + R.uniform(-.12, .12), -7.4 + i * 2.1, .03, 1.7, 1.25, .1, R.uniform(-.12, .12), ('#d8d0c0', '#c8c0b0', '#e4dccc')[i % 3]))
    for i in range(44):      # picket fence
        x = -17 + i * .8; bl += [(x, 9.2, 1.0, .46, .12, 2.0, 0, '#fffaf0'), (x, 9.2, 2.1, .30, .12, .24, 0, '#fffaf0')]
    for z in (.6, 1.5): bl.append((0, 9.35, z, 35, .12, .22, 0, '#f2eadb'))
    for i, (x, y, s, h) in enumerate(((-20, 40, 34, 9), (16, 46, 40, 13), (44, 38, 26, 8), (-46, 50, 40, 15), (0, 62, 60, 17))): o = rbox('hill', s, s * .7, h * 2, min(s * .33, h * .9), mat('hill%d' % (i % 3), ('#7cc85a', '#5cb460', '#98d870')[i % 3], .95), 6); P(o, r, (x, y, 0))
    for i in range(26): x = R.uniform(-50, 50); y = R.uniform(24, 40); bl += [(x, y, 1.2, .5, .5, 2.4, 0, '#7a4a2c'), (x, y, 3.4, 2.6, 2.6, 3.2, R.uniform(0, 1), R.choice(('#4aa040', '#5cb848', '#3a9048'))), (x, y, 5.0, 1.7, 1.7, 1.4, R.uniform(0, 1), '#6cc458')]
    for i in range(7): x = -34 + i * 11.5 + R.uniform(-2, 2); y = 30 + R.uniform(-3, 3); c = R.choice(('#fff0d4', '#ffd8a8', '#f8b8a0', '#bcdcf0')); bl += [(x, y, 2.2, 5, 4, 4.4, 0, c), (x, y, 4.8, 5.6, 4.6, .8, 0, '#d8503a'), (x, y, 5.5, 3.8, 4.4, .8, 0, '#c8442e'), (x, y, 6.2, 2.0, 4.2, .7, 0, '#b83a28'), (x - 1.2, y - 2.05, 2.6, 1.0, .1, 1.1, 0, '#6ab0d8'), (x + 1.2, y - 2.05, 2.6, 1.0, .1, 1.1, 0, '#6ab0d8'), (x, y - 2.05, 1.0, 1.0, .1, 2.0, 0, '#8a4a2c')]
    box_cloud('garden_bits', bl, color_attr_mat('gardm', .7))
    bk = mat('bark', '#8a5a38', .9); bk2 = mat('bark2', '#744826', .9); tx, ty = 5.2, 4.6; curve([(tx + .2, ty, -.3, 1.5), (tx, ty, 2, 1.15), (tx - .2, ty, 4.6, 1.0), (tx + .1, ty, 7.6, .8), (tx, ty, 10, .5)], 1.0, bk)
    for q in ((tx, ty, 4.4, tx - 4.4, ty - .3, 7.1, .42), (tx, ty, 5.6, tx + 3.4, ty, 8.4, .36), (tx, ty, 7.0, tx - 2.4, ty + .6, 10.2, .32), (tx, ty, 7.0, tx + 1.8, ty - .8, 10.6, .30)): curve([(q[0], q[1], q[2], 1), ((q[0] + q[3]) / 2, (q[1] + q[4]) / 2, (q[2] + q[5]) / 2 - .2, .8), (q[3], q[4], q[5], .5)], q[6], bk2)
    for i in range(5): a = i * 1.26; curve([(tx + math.cos(a) * .7, ty + math.sin(a) * .7, .7, 1), (tx + math.cos(a) * 1.5, ty + math.sin(a) * 1.5, .1, .7), (tx + math.cos(a) * 2.3, ty + math.sin(a) * 2.3, -.15, .3)], .32, bk)
    lv = [mat('leafm%d' % i, c, .8) for i, c in enumerate(('#48b03a', '#62c84a', '#38982e', '#7cd85a'))]
    for i in range(40): a = R.uniform(0, math.tau); q = R.uniform(.5, 4.9); z = 11.2 + R.uniform(-1.9, 2.8) * (1 - q / 9); _blob(r, (tx - .6 + math.cos(a) * q * 1.15, ty + .4 + math.sin(a) * q * .8, z), R.uniform(1.9, 3.1), lv[i % 4], i)
    for x, y, z, s in ((tx - 4.9, ty - .2, 7.9, 1.9), (tx - 4.0, ty + .5, 8.5, 2.1), (tx + 3.9, ty, 9.1, 2.0)): _blob(r, (x, y, z), s, lv[1], int(s * 10)) if x != tx - 4.9 else None
    wl = mat('gh_w', '#fff2d4', .8); box(r, (5, 9, 9.6), (-11.0, 5.0, 4.8), wl, .08); box(r, (.3, 2.0, 4.2), (-8.45, 2.6, 2.1), mat('gh_d', '#ea5a3a', .5), .06); box(r, (.2, 2.5, 4.7), (-8.5, 2.6, 2.3), white(), .05); box(r, (.25, 2.0, 2.0), (-8.5, 6.3, 5.6), white(), .05); box(r, (.27, 1.6, 1.6), (-8.48, 6.3, 5.6), mat('gh_g', '#7ac0e8', .15), .03); box(r, (6.4, 10.4, .6), (-10.8, 5.0, 9.8), mat('gh_r', '#d8503a', .7), .1)
    return r
def floor_grass():
    m = bpy.data.materials.get('grassm')
    if m: return m
    m = bpy.data.materials.new('grassm'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .95; g = nt.nodes.new('ShaderNodeNewGeometry'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .55; n.inputs['Detail'].default_value = 6; nt.links.new(g.outputs['Position'], n.inputs['Vector']); r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .35; e[0].color = (*hexrgb('#4aa236'), 1); e[1].position = .68; e[1].color = (*hexrgb('#86d254'), 1); nt.links.new(n.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); return m
TH = V3(1.9, 4.3, 6.9)     # floor of the treehouse, on the long branch
def _tree_half():          # as far as they got when Max was eight: a few boards and a sign
    r = grp('th0'); R = random.Random(3); [box(r, (.55, 3.2, .14), (TH.x - 1.5 + i * .62, TH.y, TH.z), (oak(), oak2())[i % 2], .02, (0, 0, R.uniform(-.05, .05))) for i in range(6) if i != 4]; [box(r, (.16, .16, 2.4), (TH.x + a * 1.7, TH.y + 1.4, TH.z + 1.2), oak2(), .03, (0, .03 * a, 0)) for a in (-1, 1)]; box(r, (3.4, .1, .5), (TH.x, TH.y + 1.35, TH.z + .9), oak(), .02, (0, .04, 0)); return r
def _tree_full():
    r = grp('th1'); R = random.Random(3); c = (oak(), oak2(), mat('bw_oak3', '#dba060', .5)); [box(r, (.62, 3.6, .14), (TH.x - 1.9 + i * .64, TH.y, TH.z), c[i % 3], .02) for i in range(7)]; W = TH.y - 1.6
    for i in range(7):       # front wall with a door hole that is too small
        x = TH.x - 1.9 + i * .64; lo = 2.0 if i in (2, 3, 4) else 0.; box(r, (.62, .12, 3.0 - lo), (x, W, TH.z + .05 + lo + (3.0 - lo) / 2), c[(i + 1) % 3], .03)
        box(r, (.62, .12, 3.0), (x, TH.y + 1.6, TH.z + 1.55), c[i % 3], .03)
    for s in (-1, 1): [box(r, (.12, .78, 3.0), (TH.x + s * 2.2, W + .4 + j * .8, TH.z + 1.55), c[j % 3], .03) for j in range(4)]; [box(r, (2.7, 4.3, .14), (TH.x + s * 1.18, TH.y, TH.z + 3.65), redm(), .04, (0, s * .48, 0))]
    box(r, (.3, 4.4, .24), (TH.x, TH.y, TH.z + 4.25), oak2(), .05); fl = slab([(0, 0), (1.3, -.35), (0, -.75)], .01, .015, mat('thflag', '#ffcf3a', .7)); P(fl, r, (TH.x, W, TH.z + 5.9), (X90, 0, 0)); P(cyl('thp', .05, 1.8, white(), 8), r, (TH.x, W, TH.z + 5.1)); return r
def _ladder(): r = grp('ladder'); [box(r, (.16, .14, 7.4), (TH.x + s * .55, TH.y - 2.3, 3.5), oak2(), .03, (-.10, 0, 0)) for s in (-1, 1)]; [box(r, (1.1, .13, .13), (TH.x, TH.y - 2.65 + .1 * i * .75, .7 + i * .75), oak(), .03) for i in range(9)]; return r
def _swing():
    r = joint('swing', None, (1.3, 4.3, 6.75)); rp = mat('rope', '#e8d0a0', .9); [P(curve([(x, 0, 0), (x, 0, -5.3)], .05, rp), r, (0, 0, 0)) for x in (-.72, .72)]; box(r, (1.8, .7, .14), (0, 0, -5.3), oak(), .04); return r
def swing(a): r = need('swing', _swing); r.rotation_euler = (a, 0, 0); return r
def garden(k=1., w='bday', tree=0, ladder=None):
    r = need('garden', _garden); look(w, k); (tree if ladder is None else ladder) and need('ladder', _ladder); need('th%d' % tree, (_tree_half, _tree_full)[tree]); return r
def _cone():
    r = grp('icone'); w = mat('waffle', '#e0a04a', .6); P(cyl('cn', .05, .62, w, 24, .20), r, (0, 0, 0)); cr = mat('cream1', '#ff9ac0', .35); cr2 = mat('cream2', '#fff3d8', .35); s1_ = rbox('sc', .46, .46, .40, .19, cr, 6); P(s1_, r, (0, 0, .42)); P(rbox('sc2', .40, .40, .36, .17, cr2, 6), r, (.02, 0, .70)); P(rbox('ch', .14, .14, .14, .07, mat('cherry', '#e0182a', .15), 5), r, (.02, 0, .93)); return r
def icecream(p, rot=(0, 0, 0), s=1.): r = need('icone', _cone); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _splat(): r = grp('splat'); R = random.Random(2); [P(rbox('sp', q, q * .9, .09, .04, mat(('cream1', 'cream2')[i % 2], '#ff9ac0', .35), 3), r, (math.cos(i * 1.1) * (.2 + .5 * R.random()), math.sin(i * 1.1) * (.2 + .5 * R.random()), .07), (0, 0, i)) for i, q in enumerate([R.uniform(.25, .6) for _ in range(9)])]; return r
def _bucket(): r = grp('bucket'); m = mat('bucketm', '#3a8ae0', .35); P(cyl('bu', .42, .85, m, 32, .56), r, (0, 0, .43)); P(cyl('bu2', .50, .04, mat('bwater', '#7ac8ff', .08, 0., '#4aa8f0', .25), 32), r, (0, 0, .80)); P(torus(.56, .04, steel(), 32, 8), r, (0, 0, .86)); return r
def bucket(p, rz=0., s=.85): r = need('bucket', _bucket); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; return r
def drops(c, t, n=16, up=3.2, spread=.9, c_eye=False, key='drops', g=9.):   # fountains of tears from a point (or two)
    L = need(key, lambda: [rbox('dp', .075, .075, .11, .037, mat('tear', '#9ad4ff', .05, 0., '#6ab8ff', .5), 4) for _ in range(40)])
    for i, o in enumerate(L):
        if i >= n: o.hide_render = True; continue
        R = random.Random(i * 7 + 1); life = .62; a = ((t + i * life / n) % life); s = 1 if i % 2 else -1; vx = s * R.uniform(.5, 1.) * spread; o.location = Vector(c) + V3(s * (.27 if c_eye else .19) + vx * a * 1.6, -.15 - R.uniform(.1, .7) * a, up * a * R.uniform(.7, 1.) - g * a * a / 1.5); q = 1.15 - a * .9; o.scale = (q, q, q); o.rotation_euler = (0, vx * 1.2, 0); o.hide_render = False
# ---------------------------------------------------------------- set 5: the roof at night
def _roofset():
    r = grp('roofs'); R = random.Random(5); bx = []
    for s in (-1, 1):
        for j in range(8):
            for i in range(26): x = -10.4 + i * .82 + (.41 if j % 2 else 0); y = s * (.35 + j * .78); z = -.18 - j * .56; bx.append((x, y, z, .78, .98, .13, 0, R.choice(('#d8684a', '#e87a58', '#c85a3c', '#dc7c60'))))
    me = box_cloud('tiles', bx, color_attr_mat('tilem', .55)); me = None
    [P(cyl('ridge', .22, .80, mat('ridgem', '#b84a30', .5), 16), r, (-10.4 + i * .82, 0, .02), (0, X90, 0)) for i in range(26)]
    ch = mat('chim', '#a85a44', .85); box(r, (1.5, 1.3, 3.0), (5.6, .8, .9), ch, .05); box(r, (1.75, 1.55, .3), (5.6, .8, 2.45), mat('chim2', '#e8d8c0', .7), .05); [P(cyl('chp', .24, .6, mat('chim3', '#d8704a', .6), 16, .19), r, (5.6 + a * .38, .8, 2.9)) for a in (-1, 1)]
    st = []
    for i in range(1500):
        a = R.uniform(-1.1, 1.1); b = R.uniform(.06, 1.25); d = 210; q = R.choice((.5, .6, .7, .9, 1.3)) * (1.5 if R.random() < .06 else .8); st.append((math.sin(a) * math.cos(b) * d, math.cos(a) * math.cos(b) * d, math.sin(b) * d, q, q, q, R.uniform(0, 1), '#ffffff'))
    for i in range(240): u = R.uniform(-1, 1); a = u * .9; b = .52 + .42 * u + R.gauss(0, .07); d = 211; q = R.uniform(.3, .6); st.append((math.sin(a) * math.cos(b) * d, math.cos(a) * math.cos(b) * d, math.sin(b) * d, q, q, q, 0, '#ffffff'))
    box_cloud('stars', st, s1.nosamp(glow('b_star', '#fff6dc', 5.))); mo = rbox('moon', 26, 2, 26, .9, s1.nosamp(glow('b_moon', '#fff0c0', 2.1)), 2); bpy.data.objects.remove(mo); mo = cyl('moon', 13, .5, s1.nosamp(glow('b_moon', '#fff0c0', 2.1)), 72); mo.rotation_euler = (X90, 0, 0); mo.location = (-24, 190, 62); [(setattr(o, 'location', (-24 + x, 189.4, 62 + z)), setattr(o, 'rotation_euler', (X90, 0, 0))) for x, z, q in ((-4, 3, 2.6), (3.5, -4, 3.4), (5, 4.5, 1.7), (-5.5, -5, 1.6)) for o in [cyl('crat', q, .3, s1.nosamp(glow('b_moon2', '#f0d898', 1.7)), 32)]]
    hs, wn = [], []
    for i in range(260):
        x, y = R.uniform(-95, 95), R.uniform(20, 130); w = R.uniform(4, 7); h = R.uniform(4, 9); z = -15 + y * .03; c = R.choice(('#5a6cc8', '#6a7cd8', '#7a68c0', '#5a80c8', '#8a78c8')); hs += [(x, y, z + h / 2, w, w, h, 0, c), (x, y, z + h + .5, w * 1.1, w * 1.1, 1.0, 0, '#2a2c6a'), (x, y, z + h + 1.4, w * .7, w * 1.05, .9, 0, '#242660')]
        for q in range(3):
            if R.random() < .62: wn.append((x + R.uniform(-1.6, 1.6), y - w / 2 - .05, z + R.uniform(1.4, h - .8), .8, .1, 1.0, 0, '#ffffff'))
    box_cloud('town', hs, color_attr_mat('townm', .8)); box_cloud('townw', wn, s1.nosamp(glow('townw', '#ffc05a', 4.))); g = rbox('tg', 400, 400, .2, .01, mat('tgm', '#1a2a5a', .95), 1); P(g, r, (0, 150, -16)); return r
def roof(k=1., w='broof'): r = need('roofset', _roofset); look(w, k); [setattr(o, 'hide_render', False) for o in REG['roofset'][0].children_recursive if o.name.split('.')[0] in ('stars', 'moon', 'crat', 'townw')]; return r    # Part 3's dawn shot hides the night sky: always bring it back
SEAT = .24      # top of the ridge: the boys sit on a little brick box, their feet on the ridge
def sitback(k, side, z, t, lean=-.30, turn=.34, gap=.0, clip='Sitting_Idle_Loop'):
    """sitting upright with the back at x = 0: side -1 = on the left, facing left"""
    rz = side * (X90 - turn); k.place(0, 0, z, rz); k.pose(clip, t); k.add_rot('spine', x=lean); bpy.context.view_layer.update(); p = chest(k); k.root.location += V3(side * (.145 * k.root.scale.x + gap) - p.x, -p.y, 0); return k
def backtoback(t, a='toby', b='max8', glow_=0., gap=0., la=(0, 0), lb=(0, 0), fa={}, fb={}, scale=None, clip='Sitting_Idle_Loop', near=.42):
    """the two brothers on the ridge, back to back: Toby on the left. glow_ = how warm the contact is, gap = not touching yet"""
    need('brickbox', _brickbox); ka = who(a); kb = who(b); kb.root.scale = (scale or CAST[b]['scale'],) * 3; sitback(ka, -1, SEAT, t, gap=gap, clip=clip); sitback(kb, 1, SEAT - (.17 if b == 'max19' else -.15), t + 1.3, gap=gap + .05, clip=clip)
    ka.face(**({'blink': 0, 'mood': 'calm', 'mouth': 'closed', 'look': (0, -.5)} | fa)); kb.face(**({'blink': blink(t, 3), 'mood': 'calm', 'mouth': 'closed', 'look': (0, -.5)} | fb)); ka.extra_on('hatch', False)
    for k, q in ((ka, la), (kb, lb)): k.add_rot('head', x=-.22 + q[0], y=q[1])
    if b == 'max19': ka.root.location.y -= near; bpy.context.view_layer.update(); arm(kb, 'R', (-.15, .60, -.75), (.05, .95, .05)); arm(ka, 'L', (.15, .60, -.75), (-.05, .95, .0))      # the small one sits a little nearer, so the big one's hair does not hide his face
    btn(.5 + 5 * glow_); return ka, kb
def _brickbox():
    r = grp('bbox'); R = random.Random(1); m = mat('chim', '#a85a44', .85); m2 = mat('chimb', '#b8664c', .85); [box(r, (.56, .34, .20), (-.56 + i * .58 + (.14 if j % 2 else 0), y, .28 + j * .215), (m, m2)[(i + j) % 2], .03) for j in range(3) for i in range(3) for y in (-.45, 0, .45)]; box(r, (2.1, 1.5, .12), (0, 0, .93), oak2(), .04); return r
# ---------------------------------------------------------------- set 6: Grandad's workshop
def heart(r, c, s=1., lit=False, rot=(0, 0, 0), key=None):
    m = mat('heart_lit', '#ffb04a', .12, 0., '#ffa010', 5.) if lit else mat('heart_dark', '#4a5a74', .10, .2, '#20304a', .2); j = joint('heart', r, c); j.rotation_euler = rot; j.scale = (s,) * 3; P(slab(heart_pts(.5), .06, .10, m), j, (0, 0, 0), (X90, 0, 0)); P(cyl('hc', .07, .16, steel(), 16), j, (0, 0, .36)); P(cyl('hc2', .045, .12, gold(), 12), j, (0, 0, .48)); return j
def _jar(r, c, lit=False, s=1.):
    j = joint('jar', r, c); j.scale = (s,) * 3; P(cyl('jg', .40, .95, nw.glassy('jarg', .10, .14), 28), j, (0, 0, .48)); P(cyl('jl', .36, .14, gold2(), 24), j, (0, 0, 1.01)); heart(j, (0, 0, .46), .50, lit); return j
def _workshop():
    r = grp('ws'); R = random.Random(6); Y = 3.6; wl = mat('ws_w', '#b8845a', .8); wd = [mat('ws_b%d' % i, c, .75) for i, c in enumerate(('#a8744a', '#b8845a', '#9a6a42'))]; box_cloud('ws_floor', [(-8 + i * .95, -2, -.1, .92, 13, .2, 0, ('#8a5c3a', '#7c5030', '#966642')[i % 3]) for i in range(18)], color_attr_mat('ws_fl', .5))
    [box(r, (.98, .2, 11), (-8 + i, Y + .1, 5.5), wd[i % 3], .02) for i in range(17)]; [box(r, (.2, 9, 11), (s * 8.2, -1, 5.5), wd[1], .02) for s in (-1, 1)]
    box(r, (9.4, 2.6, .30), (-1.6, Y - 1.5, 2.55), oak(), .06); [box(r, (.4, .4, 2.5), (-1.6 + a * 4.3, Y - 1.5 + b * 1.0, 1.2), oak2(), .05) for a in (-1, 1) for b in (-1, 1)]; box(r, (8.6, .1, .8), (-1.6, Y - 2.65, 2.0), oak2(), .03); [P(cyl('wkn', .08, .1, gold(), 12), r, (-4.6 + i * 2, Y - 2.74, 2.0), (X90, 0, 0)) for i in range(4)]
    box(r, (6.4, .14, 3.0), (-3.0, Y - .1, 5.0), mat('ws_peg', '#e0b070', .8), .04)      # tools on the board
    for i, (x, kind) in enumerate(((-5.7, 'w'), (-5.0, 'h'), (-4.2, 's'), (-3.6, 's'), (-3.0, 'w'), (-2.3, 'h'))):
        z = 5.3
        if kind == 'w': box(r, (.16, .08, 1.3), (x, Y - .24, z), steel(), .03); P(torus(.17, .07, steel(), 20, 8), r, (x, Y - .24, z + .75), (X90, 0, 0))
        if kind == 'h': box(r, (.14, .12, 1.4), (x, Y - .24, z), oak2(), .03); box(r, (.62, .18, .26), (x, Y - .26, z + .7), steel2(), .04)
        if kind == 's': P(cyl('sd', .09, .55, mat('sdr%d' % i, ('#ea3a34', '#2f86e0')[i % 2], .35), 12), r, (x, Y - .24, z + .35)); P(cyl('sd2', .03, .7, steel(), 8), r, (x, Y - .24, z - .25))
    sk_ = mat('toby_skin', CAST['toby']['skin'], .5)      # a row of spare ears: nobody asks why
    [box(r, (.20, .10, .30), (-1.5 + i * .42, Y - .24, 5.9), sk_, .045) for i in range(4)]; box(r, (1.9, .1, .1), (-.85, Y - .2, 6.14), oak2(), .02)
    for z in (4.6, 6.1, 7.6): box(r, (6.0, 1.0, .16), (4.6, Y - .5, z), oak2(), .04)
    for i in range(15): x = 2.1 + (i % 5) * 1.22; z = (4.68, 6.18, 7.68)[i // 5]; _jar(r, (x, Y - .5, z), False, .95) if i != 4 else None
    box(r, (.62, .55, .62), (6.95, Y - .5, 5.0), mat('boxb', '#c89a5a', .9), .03)
    lp = joint('wl', r, (-5.3, Y - 1.2, 2.7)); P(cyl('w1', .34, .1, mat('wlm', '#2fa88a', .35), 24), lp, (0, 0, .05)); P(curve([(0, 0, .1), (.1, 0, 1.3), (.9, -.2, 2.0)], .05, mat('wlm', '#2fa88a', .35)), lp, (0, 0, 0)); P(cyl('w2', .46, .5, mat('wlm', '#2fa88a', .35), 24, .14), lp, (1.1, -.25, 1.95), (0, .5, 0)); P(rbox('w3', .30, .30, .30, .14, glow('ws_bulb', '#ffd890', 9.), 5), lp, (1.02, -.25, 1.75))
    for a in ((-7.6, -7.35, 4.0, 7.6), (-6.95, -6.8, 4.0, 7.6)): pass
    bk = ('#e8484a', '#f2b81e', '#2fa88a', '#3a6ad0'); [box(r, (.5, .9, .12), (1.6, Y - 1.4, 2.78 + i * .13), mat('wb%d' % i, bk[i], .6), .02, (0, 0, R.uniform(-.3, .3))) for i in range(4)]; return r
def _armchair():
    r = joint('armch', None, (0, 0, 0)); m = F_('arm', '#3a8a5a', .9, 40, .7); m2 = F_('arm2', '#e8b04a', .9, 40, .7); box(r, (2.5, 2.2, .9), (0, 0, .8), m, .2, (0, 0, 0), 4); box(r, (1.7, 1.9, .42), (0, -.2, 1.42), m2, .18, (0, 0, 0), 4); box(r, (2.5, .7, 3.0), (0, .95, 2.2), m, .28, (.10, 0, 0), 4); [box(r, (.62, 2.1, 1.0), (s * 1.18, -.1, 1.55), m, .26, (0, 0, 0), 4) for s in (-1, 1)]; [P(cyl('al', .12, .36, oak2(), 12), r, (a * 1.0, b * .85, .18)) for a in (-1, 1) for b in (-1, 1)]; box(r, (1.5, .16, .8), (0, .60, 3.2), m2, .1, (.1, 0, 0), 3); return r
def armchair(p, rz=0.): r = need('armchair', _armchair); r.location = p; r.rotation_euler = (0, 0, rz); return r
def _screwdriver(): r = grp('scr'); P(cyl('s1', .075, .42, mat('scr_h', '#ffb02a', .3), 14), r, (0, 0, .0)); P(cyl('s2', .05, .12, mat('scr_h', '#ffb02a', .3), 14, .03), r, (0, 0, .27)); P(cyl('s3', .024, .55, steel(), 10), r, (0, 0, .55)); box(r, (.07, .02, .1), (0, 0, .85), steel(), .006); return r
def screwdriver(p, rot=(0, 0, 0), s=1.): r = need('screwdr', _screwdriver); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def workshop(k=1., w='bwarm', lamp=9.): r = need('workshop', _workshop); look(w, k); emit('ws_bulb', lamp); return r
def soft_pts(pts, n=120, w=5):     # the same outline with its sharp tip rounded, so that the bevel stays clean
    p = np.array(list(pts) + [pts[0]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; u = np.linspace(0, d[-1], n, endpoint=False); q = np.stack([np.interp(u, d, p[:, 0]), np.interp(u, d, p[:, 1])], 1); k = np.exp(-np.linspace(-2, 2, 2 * w + 1) ** 2); k /= k.sum(); return [tuple(sum(k[j + w] * q[(i + j) % n] for j in range(-w, w + 1))) for i in range(n)]
def _bheart(lit): j = joint('heart', None, (0, 0, 0)); m = mat('heart_lit', '#ffb04a', .12, 0., '#ffa010', 5.) if lit else mat('heart_dark', '#4a5a74', .10, .2, '#20304a', .2); P(slab(soft_pts(heart_pts(.5, 200)), .05, .12, m), j, (0, 0, 0), (X90, 0, 0)); P(cyl('hc', .07, .16, steel(), 16), j, (0, 0, .36)); P(cyl('hc2', .045, .12, gold(), 12), j, (0, 0, .48)); return j
def bigheart(p, s=1., lit=False, rot=(0, 0, 0)): r = need('bheart%d' % lit, lambda: _bheart(lit)); r.location = p; r.scale = (s,) * 3; r.rotation_euler = rot; return r
# ---------------------------------------------------------------- small things
def _magn(): r = grp('magn'); P(torus(.52, .065, gold(), 48, 12), r, (0, 0, 0), (X90, 0, 0)); P(cyl('mg', .09, .95, oak2(), 16), r, (0, 0, -1.05)); P(cyl('mg2', .07, .16, gold(), 16), r, (0, 0, -.58)); P(cyl('mgl', .50, .02, nw.glassy('magg', .04, .10), 48), r, (0, 0, 0), (X90, 0, 0)); return r
def magnifier(p, rot=(0, 0, 0), s=1.): r = need('magn', _magn); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _fork(): r = grp('fork'); box(r, (.06, .03, 1.0), (0, 0, 0), steel(), .01); box(r, (.20, .03, .10), (0, 0, .52), steel(), .01); [box(r, (.03, .025, .24), (x, 0, .68), steel(), .008) for x in (-.085, -.028, .028, .085)]; return r
def clear():
    clear9(); btn(.5)
    for n in ('p_toby', 'p_max8', 'p_max19', 'p_grandad', 'p_lily'):
        if n in REG: k = REG[n][0]; k.root.rotation_euler = (0, 0, 0); k.hatch = False
# ================================================================ Parts 2 and 3: eleven years later
def tint(name, c): m = bpy.data.materials.get(name); m and setattr(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', (*hexrgb(c), 1))
WORLDS['bold'] = (('#ffe0b0', '#c8ccd8', '#8aa0c0', '#fff0dc', .5), .72, (2.2, '#ffe2b0', 32, 205, 3))
def _blueprint(k):
    """Max's drawings of his brother: page after page"""
    S, H_ = 700, 900; im = Image.new('RGB', (S, H_), ('#2a58b8', '#24489a', '#3464c8')[k % 3]); d = ImageDraw.Draw(im); R = random.Random(k); w = '#e8f2ff'; F = lambda s: ImageFont.truetype(FONT, s)
    [d.line((x, 0, x, H_), fill='#3c6ccc', width=2) for x in range(0, S, 50)]; [d.line((0, y, S, y), fill='#3c6ccc', width=2) for y in range(0, H_, 50)]
    if k % 3 == 0:
        d.rounded_rectangle((230, 110, 470, 320), 26, outline=w, width=8); [d.rounded_rectangle((x - 30, 190, x + 30, 250), 10, outline=w, width=6) for x in (295, 405)]; d.rounded_rectangle((245, 345, 455, 610), 20, outline=w, width=8); [d.line([(230 if s < 0 else 470, 370), (150 if s < 0 else 550, 560)], fill=w, width=8) for s in (-1, 1)]; [d.line([(x, 612), (x, 800)], fill=w, width=8) for x in (300, 400)]; d.ellipse((310, 420, 390, 500), outline='#ffb04a', width=9); d.line((392, 440, 600, 330), fill='#ffb04a', width=5); d.text((560, 290), 'HEART?', font=F(40), fill='#ffb04a', anchor='mm')
    elif k % 3 == 1:
        p = [(350 + x * 480, 430 - z * 480) for x, z in heart_pts(.42, 60)]; d.line(p + p[:1], fill=w, width=10); [d.line((350, 430, 350 + 300 * math.cos(a), 430 + 300 * math.sin(a)), fill='#9ac0ff', width=3) for a in np.linspace(0, 6.28, 9)]; d.text((350, 800), 'No. %d' % (1000 + 731 * k), font=F(70), fill=w, anchor='mm'); d.line((180, 700, 520, 160), fill='#ff5a4a', width=16); d.line((520, 700, 180, 160), fill='#ff5a4a', width=16)
    else:
        for i in range(4): x, y, q = 200 + 280 * (i % 2), 250 + 320 * (i // 2), 70 + 20 * (i % 3); d.ellipse((x - q, y - q, x + q, y + q), outline=w, width=8); [d.line((x + q * math.cos(a), y + q * math.sin(a), x + (q + 24) * math.cos(a), y + (q + 24) * math.sin(a)), fill=w, width=12) for a in np.linspace(0, 6.28, 11)[:-1]]
        d.text((350, 820), 'TOBY', font=F(90), fill='#ffb04a', anchor='mm')
    return im
def _web(r, c, s, rot=(0, 0, 0)):
    j = joint('web', r, c); j.rotation_euler = rot; m = mat('webm', '#eef2f8', .9); A = np.linspace(0, X90, 5); [P(curve([(0, 0, 0), (math.cos(a) * s, 0, -math.sin(a) * s)], .010, m), j, (0, 0, 0)) for a in A]; [P(curve([(math.cos(a) * s * q * (1 - .10 * (i % 2)), 0, -math.sin(a) * s * q * (1 - .10 * (i % 2))) for i, a in enumerate(np.linspace(0, X90, 9))], .008, m), j, (0, 0, 0)) for q in (.3, .5, .7, .9)]; return j
def _older():     # what eleven years did to the bedroom: drawings, jars with dark hearts, cobwebs
    r = grp('older'); Y = 3.4; k = 0
    for x, z, rz in ((-2.75, 3.6, .05), (2.75, 3.55, -.04), (-6.9, 4.1, .03), (-5.6, 4.35, -.05), (-4.2, 4.2, .04), (4.2, 4.3, -.03), (5.6, 4.15, .05), (6.9, 4.35, -.04), (-3.4, 8.7, -.05), (3.5, 8.9, .05), (-5.2, 8.9, .03), (5.2, 8.7, -.03)):
        c = card('bp%d' % k, imgmat('bprint%d' % k, _blueprint(k), .12), 1.15, 1.5); P(c, r, (x, Y - .10, z), (0, rz, 0)); P(cyl('bpin', .05, .06, redm(), 10), r, (x, Y - .14, z + .66), (X90, 0, 0)); k += 1
    _web(r, (-7.9, Y - .2, 10.8), 2.4); _web(r, (7.9, Y - .2, 10.8), 2.2, (0, 0, PI)); R = random.Random(8)
    for i in range(16): _jar(r, (-2.9 + (i % 8) * .85, 2.95 - .0 * i, 0.0 if i < 8 else 0.0) if i < 8 else (R.choice((-3.0, 3.0)) + R.uniform(-.2, .2), 2.2 - (i - 8) * .55, 0), False, .72)
    return r
def oldroom(k=1., w='bold', lamp=.6, night=False, empty=True): bedroom(k, night, w, empty, lamp); tint('br_up', '#4f8298'); tint('br_low', '#e4dcc8'); need('older', _older)
def newroom(): tint('br_up', '#2f8fbe'); tint('br_low', '#f7e7c6')
def dustair(c=(0, .3, .5), s=(3.4, 1.3, 5.5), t=0., size=.026): motes('dust', 'amber').set(c, s, t, size, .03)
def _dustcap(k): return None
def dusty(k, t=0., a=1.):      # dust on Toby's head and shoulders, a cobweb from his finger
    h = H(k); z = k.root.rotation_euler.z; r = need('dustc', lambda: _dustset()); r.location = h; r.rotation_euler = (0, 0, z); r.scale = (k.root.scale.x / 1.92,) * 3; return r
def _dustset():
    r = grp('dustc'); m = [mat('dustm%d' % i, c, 1.) for i, c in enumerate(('#cfcabf', '#b8b2a6', '#e4e0d6'))]; R = random.Random(4); [P(rbox('du', (q := R.uniform(.05, .13)), q * R.uniform(.7, 1.3), .035, .014, m[i % 3], 2), r, (R.uniform(-.42, .42), R.uniform(-.38, .36), .425 + R.uniform(-.014, .014)), (R.uniform(-.1, .1), 0, R.uniform(0, 3))) for i in range(44)]
    w = _web(r, (.50, -.30, .42), .42, (0, .1, .2)); return r
def _slipper(): r = grp('slip'); m = F_('slipm', '#e8604a', .95, 40, .8); m2 = F_('slipm2', '#fff3d8', .95, 40, .8); box(r, (.34, .80, .10), (0, 0, 0), m2, .045); box(r, (.38, .44, .26), (0, -.19, .11), m, .10, seg=4); box(r, (.30, .10, .14), (0, .08, .17), m2, .05); [P(rbox('ey', .06, .05, .08, .028, blackm()), r, (s * .09, -.42, .17)) for s in (-1, 1)]; P(rbox('no', .07, .05, .05, .022, mat('slipn', '#ffb0c0', .6)), r, (0, -.43, .09)); [(box(r, (.11, .06, .36), (s * .10, -.22, .40), m, .03, (-.15, s * .16, 0)), box(r, (.05, .02, .24), (s * .105, -.258, .40), m2, .01, (-.15, s * .16, 0))) for s in (-1, 1)]; return r   # a rabbit slipper
def slipper(p, rot=(0, 0, 0), s=1.1): r = need('slipper', _slipper); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _bike():
    r = grp('bike'); m = mat('bikem', '#e8262a', .22, .2); R_ = .62; w = []
    for y in (-1.0, 1.0): j = joint('whl', r, (0, y, R_)); w.append(j); P(torus(R_ - .07, .075, blackm(), 40, 10), j, (0, 0, 0), (0, X90, 0)); P(torus(R_ - .15, .022, steel(), 40, 6), j, (0, 0, 0), (0, X90, 0)); [P(cyl('sp', .010, 2 * (R_ - .15), steel(), 6), j, (0, 0, 0), (a, 0, 0)) for a in np.linspace(0, PI, 7)[:-1]]; P(cyl('hb', .06, .16, steel(), 12), j, (0, 0, 0), (0, X90, 0))
    T_ = lambda a, b, q=.05: P(curve([a, b], q, m), r, (0, 0, 0)); T_((0, 1.0, R_), (0, .25, .55)); T_((0, .25, .55), (0, .45, 1.35)); T_((0, .25, .55), (0, -.72, 1.25)); T_((0, .42, 1.2), (0, -.72, 1.32)); T_((0, 1.0, R_), (0, .42, 1.2)); T_((0, -.72, 1.45), (0, -1.0, R_)); P(curve([(0, -.72, 1.4), (0, -.66, 1.72)], .04, steel()), r, (0, 0, 0)); P(curve([(-.42, -.50, 1.78), (-.2, -.66, 1.74), (.2, -.66, 1.74), (.42, -.50, 1.78)], .04, steel()), r, (0, 0, 0)); [P(cyl('gr', .055, .2, blackm(), 10), r, (s * .42, -.46, 1.79), (X90, 0, s * .4)) for s in (-1, 1)]; box(r, (.28, .52, .12), (0, .50, 1.45), blackm(), .05); P(cyl('pd', .16, .05, steel(), 16), r, (0, .25, .55), (0, X90, 0)); [box(r, (.14, .22, .05), (s * .14, .25 + s * .16, .55 - s * .0), blackm(), .02) for s in (-1, 1)]; box(r, (.5, .40, .34), (0, -1.0, 1.55), mat('bask', '#d8a050', .8), .05); P(cyl('lmp', .09, .1, glow('bkl', '#ffe8a0', 3.), 14), r, (0, -1.24, 1.5), (X90, 0, 0)); r['w'] = 1; BIKE[:] = w; return r
BIKE = []
def bike(p, rz=0., t=0., v=0., lean=0., s=1.): r = need('bike', _bike); r.location = p; r.rotation_euler = (0, lean, rz); r.scale = (s,) * 3; [setattr(j, 'rotation_euler', (-v * t / (.62 * s), 0, 0)) for j in BIKE]; return r
def _hourheart():     # the glass heart seen close: the light inside goes down like sand
    r = grp('hh'); g = mat('hh_glass', '#8fb0d8', .05, .1); m = bpy.data.materials.new('hh_light'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .08; tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sx.inputs[0]); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 9.; nt.links.new(tc.outputs['Object'], no.inputs['Vector']); ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .05; nt.links.new(no.outputs['Fac'], ad.inputs[0]); nt.links.new(sx.outputs['Y'], ad.inputs[2]); gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'LESS_THAN'; gt.name = 'level'; gt.inputs[1].default_value = .2; nt.links.new(ad.outputs[0], gt.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*hexrgb('#3a4c70'), 1); mx.inputs[7].default_value = (*hexrgb('#ffa010'), 1); nt.links.new(gt.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], b.inputs['Base Color']); ml = nt.nodes.new('ShaderNodeMath'); ml.operation = 'MULTIPLY'; ml.inputs[1].default_value = 1.6; ml.name = 'em'; nt.links.new(gt.outputs[0], ml.inputs[0]); b.inputs['Emission Color'].default_value = (*hexrgb('#ff9a00'), 1); nt.links.new(ml.outputs[0], b.inputs['Emission Strength'])
    o = slab(soft_pts(heart_pts(.5, 200)), .06, .14, m); P(o, r, (0, 0, 0), (X90, 0, 0)); P(cyl('hc', .07, .16, steel(), 20), r, (0, 0, .36)); P(cyl('hc2', .05, .14, gold(), 14), r, (0, 0, .49)); return r
def hourheart(p, lv, s=1., rot=(0, 0, 0), e=.75): r = need('hourh', _hourheart); nt = bpy.data.materials['hh_light'].node_tree; nt.nodes['level'].inputs[1].default_value = lerp(-.62, .48, lv); nt.nodes['em'].inputs[1].default_value = e; r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _sand(): return [rbox('snd', .028, .028, .028, .012, glow('sandm', '#ffb040', 6.), 2) for _ in range(26)]
def sand(c, t, h=.5, w=.03): [(setattr(o, 'location', Vector(c) + V3(math.sin(i * 2.4) * w, -.02, -h * ((t * 1.1 + i / 26) % 1) ** 1.6)), setattr(o, 'hide_render', False)) for i, o in enumerate(need('sand', _sand))]
def box_stool(x, y, z): r = need('stool', lambda: box(grp('stool'), (1.1, 1.0, 1.), (0, 0, .5), redm(), .04).parent); r.location = (x, y, 0); r.scale = (1, 1, z); return r
def scaled(k, s): k.root.scale = (s,) * 3; return k
def _spark(): return None
# ---------------------------------------------------------------- set 7: the stairs (side view), set 8: side by side on the roof, Grandad's secret shelf
def _stairs():
    r = grp('stairs'); w = mat('st_w', '#e8a04a', .85); w2 = mat('st_w2', '#fff3da', .6); st = oak(); st2 = oak2(); nw._wallbox(-16, 16, 1.6, 1.8, -12, 16, w, .01)
    for i in range(-14, 15): x, z = i * .62, i * .42; box(r, (.66, 2.4, .12), (x, .3, z), st, .03); box(r, (.10, 2.3, .42), (x + .30, .3, z + .20), w2, .02); i % 2 == 0 and P(cyl('bal', .05, 1.7, white(), 10), r, (x, -.85, z + .85)); box(r, (.62, .10, 8), (x, 1.56, z - 4.0), w2, .0)
    a = math.atan2(.42, .62); box(r, (21, .18, .16), (0, -.85, 1.75), st2, .06, (0, -a, 0)); R = random.Random(2)
    for i, x in enumerate((-4.4, -2.3, -.2, 1.9, 4.0)):
        z = x / .62 * .42 + 4.3; box(r, (1.25, .10, 1.5), (x, 1.5, z), gold(), .05); c = card('fam', imgmat('fam%d' % i, _family(i), .25), 1.02, 1.26); P(c, r, (x, 1.43, z))
    return r
def _family(i):
    S, H_ = 410, 506; im = nw._grad(S, H_, '#9ad8f4', '#e8f4d8'); d = ImageDraw.Draw(im); d.ellipse((-60, 380, 470, 700), fill='#6cc454')
    def kid(x, h, hair, coat, w): y = 440 - h; d.rounded_rectangle((x - w * .5, y + w * 1.02, x + w * .5, 440), 10, fill=coat); d.rounded_rectangle((x - w * .58, y, x + w * .58, y + w * 1.05), 14, fill='#f6caa6'); d.rounded_rectangle((x - w * .64, y - w * .16, x + w * .64, y + w * .30), 12, fill=hair); [d.ellipse((x + s * w * .24 - 6, y + w * .46, x + s * w * .24 + 6, y + w * .46 + 14), fill='#2a2030') for s in (-1, 1)]; d.arc((x - 16, y + w * .62, x + 16, y + w * .86), 10, 170, fill='#a03a3a', width=5)
    ms = (110, 140, 175, 205, 235)[i]; kid(140, 205, '#4a2c1a', '#2d6fe0', 92); kid(285, ms, '#e0702a', '#ffc414', 62 + 7 * i); return im
def stairs(k=1., w='bwarm'): r = need('stairset', _stairs); look(w, k); return r
def piggy(a, b, p, rz, t, clip='Walk_Loop', hz=1.95, d=.62, sp=1., **fb):
    """a carries b on the back"""
    a.place(*p, rz); a.pose(clip, t * sp); a.add_rot('chest', x=.16); b.place(0, 0, 0, rz); b.pose('Sitting_Idle_Loop', t); b.face(**({'blink': blink(t, 7), 'mood': 'calm', 'mouth': 'grin', 'look': (0, 0)} | fb)); b.add_rot('head', y=-.75); bpy.context.view_layer.update(); c = V3(*p) - fwd(rz) * d + V3(0, -.42, .10) + UP * (hz + .04 * math.sin(t * sp * 12)); hp = b.cur.arm.matrix_world @ b.cur.bone('hips').head; b.root.location += c - hp; h = H(a)
    for s, x in (('R', 1), ('L', -1)): reach(b, s, h + rgt(rz) * (x * .30) + fwd(rz) * .48 - UP * .78, (-x * .8, 0, -.5)); reach(a, s, c + rgt(rz) * (x * .50) + fwd(rz) * .35 - UP * .30, (-x * .9, -.3, -.3))
    return a, b
def sideby(t, a='toby', b='max19', xa=-.62, xb=.62, fa={}, fb={}, la=(0, 0, 0), lb=(0, 0, 0)):
    """side by side on the brick box, facing us (Toby on the left)"""
    need('brickbox', _brickbox); K = []
    for k, x, f, q, rz in ((who(a), xa, fa, la, .16), (who(b), xb, fb, lb, -.16)):
        scaled(k, CAST[k.name]['scale']); k.place(x, 0, 0, rz); k.pose('Sitting_Idle_Loop', t + x); k.add_rot('spine', x=-.10); bpy.context.view_layer.update(); hp = k.cur.arm.matrix_world @ k.cur.bone('hips').head; k.root.location += V3(x, .12, .99 + .15 * k.root.scale.x) - hp; k.face(**({'blink': 0 if k.name == 'toby' else blink(t, 3), 'mood': 'calm', 'mouth': 'closed', 'look': (0, -.5)} | f)); k.add_rot('head', x=-.10 + q[0], y=q[1], z=q[2]); K.append(k)
    return K
def _secret():     # behind the jars: a smaller one, with a label
    r = grp('secret'); j = joint('mini', r, (0, 0, 0)); sk_ = mat('toby_skin', CAST['toby']['skin'], .5); m = F_('minic', '#ff7ab0', .85, 90, .4); box(j, (.50, .46, .44), (0, 0, 1.02), sk_, .07, seg=4); box(j, (.46, .34, .46), (0, 0, .56), m, .05); [box(j, (.14, .18, .28), (s * .12, 0, .18), mat('minip', '#6a4a8a', .6), .03) for s in (-1, 1)]; [box(j, (.12, .16, .40), (s * .30, 0, .56), m, .03) for s in (-1, 1)]; [box(j, (.05, .12, .15), (s * .27, 0, 1.02), sk_, .03) for s in (-1, 1)]; hr = mat('minih', '#5a2e18', .6); box(j, (.56, .50, .16), (0, .02, 1.26), hr, .06); [box(j, (.16, .30, .16), (s * .36, .04, 1.16), hr, .06) for s in (-1, 1)]; [box(j, (.11, .02, .12), (s * .12, -.235, 1.03), mat('minie', '#1a2038', .1), .03) for s in (-1, 1)]; [box(j, (.07, .01, .012), (s * .12, -.248, 1.03), glow('minieg', '#5a7aa8', .6), .002) for s in (-1, 1)]
    P(cyl('sck', .06, .05, steel(), 12), j, (0, -.18, .60), (X90, 0, 0)); tg = joint('tag', r, (.02, -.30, .42)); tg.rotation_euler = (0, .10, 0); box(tg, (.86, .03, .28), (0, 0, 0), mat('tagm', '#fff3d0', .7), .015); t = text('FOR TOBY', .145, mat('tagt', '#c8302a', .6), .004); P(t, tg, (0, -.022, 0), (X90, 0, 0)); P(curve([(-.35, 0, .12), (-.15, .05, .36), (0, .1, .42)], .010, mat('string', '#c8a060', .9)), tg, (0, 0, 0)); return r
def secret(p): r = need('secret', _secret); r.location = p; return r
