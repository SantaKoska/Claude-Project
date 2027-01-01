# Split EP32 (a 349 rupee recharge, 13 times a year): path-traced Cycles film. 1 unit = about 2 cm at the desk.
# python3 tools/blender/recharge32.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
# Sets stand far apart on the x axis: RING (month blocks round the phone), CAL (31 day tiles), YEAR (left-over days of 12 months), SPLIT (the phone in cost slices), TOWER, RACK, CARD, SCALE, DAYS
import os, sys
__file__ = os.path.abspath(__file__)
_a4 = open(os.path.join(os.path.dirname(__file__), 'aravana04.py')).read()
exec(open(os.path.join(os.path.dirname(__file__), 'auto31.py')).read().split("# ---------------------------------------------------------------- the auto\n")[0])
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B4 = os.path.join(ROOT, 'build', 'split32'); EV = json.load(open(os.path.join(B4, 'ev.json'))); T = EV['t']; END = EV['end']
c.transparent_max_bounces = 24; V3 = Vector; TAU = 2 * math.pi; rnd = random.Random(8)
def part(a, b): i = _a4.index(a); return _a4[i:_a4.index(b, i)]
exec(part('def empty(', 'SETS = {')); exec(part('def inst(', '# ----')); exec(part('def turned(', 'def tin_mesh')); SETS = {k: empty(k, (i * 500., 0, 0)) for i, k in enumerate(('RING', 'CAL', 'YEAR', 'SPLIT', 'TOWER', 'RACK', 'CARD', 'SCALE', 'DAYS'))}
RG, CL, YR, SP_, TW, RK, CD, SC, DY = (SETS[k] for k in SETS)
# ---------------------------------------------------------------- materials and pictures
M.update(inox=mat('inox', (.62, .63, .65), 1, .26, 0, .04, 30), inox2=mat('inox2', (.40, .41, .43), 1, .38, 0, .05, 22), walnut=mat('walnut', (.20, .088, .036), 0, .38, .3, .2, .5, (.12, .05, .02)), plaster=mat('plaster', (.60, .60, .58), 0, .9, 0, .15, 2), strip=mat('strip', (1, .97, .9), 0, .4, emit=5),
         body=mat('body', (.05, .055, .07), 1, .30, .3, .03, 60), paper=mat('paper', (.86, .85, .82), 0, .6, .1, .05, 40), redp=mat('redp2', (.72, .03, .025), 0, .38, .4), limep=mat('limep', (.40, .86, .03), 0, .4, .3, emit=.25), sticky=mat('sticky', (1, .72, .07), 0, .75, 0, .1, 20), teal=mat('teal', (.03, .20, .24), 0, .7, 0, .1, 1.5, (.045, .27, .31)),
         c0=mat('c0', (1, .30, .03), 0, .35, .4, emit=.35), c1=mat('c1', (.95, .68, .04), 0, .35, .4, emit=.3), c2=mat('c2', (.04, .36, .95), 0, .35, .4, emit=.4), c3=mat('c3', (.50, .10, .75), 0, .35, .4, emit=.4), c4=mat('c4', (.30, .85, .03), 0, .35, .4, emit=.35),
         hill=mat('hill', (.035, .085, .02), 0, .95, 0, 1., .25, (.075, .14, .03)), galv=mat('galv', (.55, .57, .60), .9, .42, 0, .08, 12), towr=mat('towr', (.70, .05, .03), 0, .5, .2), ant=mat('ant', (.82, .83, .84), 0, .45, .2), beac=mat('beac', (1, .04, .02), 0, .3, emit=14), sig=mat('sig', (.25, .75, 1), 0, .4, emit=3.5), ledg=mat('ledg', (.1, 1, .25), 0, .4, emit=7), leda=mat('leda', (1, .5, .04), 0, .4, emit=7),
         dust=mat('dust', (.28, .22, .15), .3, .85, 0, .6, 6, (.13, .10, .075)), dark=mat('dark', (.02, .024, .03), .6, .42, 0, .05, 30), cab=mat('cab', (.10, .12, .15), .8, .40, 0, .05, 25), bulb=mat('bulb', (1, .75, .38), 0, .4, emit=5))
FB = os.path.join(ROOT, 'assets', 'fonts_ttf', 'baloo-chettan-2-800-full.ttf'); FI = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; RQ = ImageFont.Layout.RAQM
def im_(w, h, bg): im = Image.new('RGB', (w, h), bg); return im, ImageDraw.Draw(im)
def tx(d, xy, s, z, col, f=FI, a='mm'): d.text(xy, s, font=ImageFont.truetype(f, z, layout_engine=RQ), fill=col, anchor=a)
def pic(name, im, rough=.35, coat=.3, emit=0.):
    p = os.path.join(B4, 'tex_%s.png' % name); q = p + '.%d.png' % os.getpid(); im.save(q); os.replace(q, p); m = mat(name, (1, 1, 1), 0, rough, coat); nt = m.node_tree; x = nt.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(p); I = nt.nodes['Principled BSDF'].inputs; nt.links.new(x.outputs[0], I['Base Color'])
    if emit: nt.links.new(x.outputs[0], I['Emission Color']); I['Emission Strength'].default_value = emit
    M[name] = m; return name
def prism(pts, d, front, side='body', back='body', cut=None, box_=None, w=.03, par=None):
    """outline [(x, z)] in the front plane, pushed back by d; the front face carries a picture stretched over box_ = (x0, z0, x1, z1); level edges use the cut material"""
    me = bpy.data.meshes.new('prism'); bm = bmesh.new(); uv = bm.loops.layers.uv.new(); x0, z0, x1, z1 = box_ or (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
    un = list(dict.fromkeys([front, side, back] + ([cut] if cut else []))); A_, B_ = [bm.verts.new((x, -d / 2, z)) for x, z in pts], [bm.verts.new((x, d / 2, z)) for x, z in pts]; fs = [(bm.faces.new(A_), front), (bm.faces.new(B_[::-1]), back)]
    for i in range(len(pts)): j = (i + 1) % len(pts); lv = cut and abs(pts[i][1] - pts[j][1]) < 1e-6 and abs(pts[i][0] - pts[j][0]) > 2.; fs.append((bm.faces.new((A_[j], A_[i], B_[i], B_[j])), cut if lv else side))
    for f, m in fs:
        f.material_index = un.index(m)
        for l_ in f.loops: l_[uv].uv = ((l_.vert.co.x - x0) / (x1 - x0), (l_.vert.co.z - z0) / (z1 - z0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); [me.materials.append(M[m]) for m in un]; o = bpy.data.objects.new('prism', me); sc.collection.objects.link(o); o.parent = par; return bev(o, w) if w else o
def rrect(w, h, r, a=0., b=1., n=10):   # rounded rectangle standing on z = 0, only the part between the heights a and b
    q = [(s * (w / 2 - r) + r * math.cos(t_), zc + r * math.sin(t_)) for s, zc, t0 in ((1, h - r, 0), (-1, h - r, P2), (-1, r, 2 * P2), (1, r, 3 * P2)) for t_ in [t0 + P2 * i / n for i in range(n + 1)]]; lo, hi = a * h, b * h; out = []
    for i in range(len(q)):
        p, s = q[i], q[(i + 1) % len(q)]
        if lo - 1e-9 <= p[1] <= hi + 1e-9: out.append(p)
        for c_ in sorted((lo, hi), key=lambda v: abs(v - p[1])):
            if (p[1] - c_) * (s[1] - c_) < -1e-12: u = (c_ - p[1]) / (s[1] - p[1]); out.append((p[0] + u * (s[0] - p[0]), c_))
    return out
# the phone: 3.7 wide, 7.8 high
PW, PH, PD = 3.7, 7.8, .42
def screen(name, a, b, c_=None, za=330, bg=((18, 60, 54), (8, 20, 34)), emit=.9):
    w, h = 740, 1560; im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h): d.line([0, y, w, y], fill=tuple(int(lerp(p, q, y / h)) for p, q in zip(*bg)))
    k = Image.new('L', (w, h), 0); ImageDraw.Draw(k).rounded_rectangle([22, 22, w - 22, h - 22], 70, fill=255); o = Image.new('RGB', (w, h), (2, 2, 3)); o.paste(im, (0, 0), k); d = ImageDraw.Draw(o); d.ellipse([w / 2 - 16, 50, w / 2 + 16, 82], fill=(0, 0, 0)); tx(d, (70, 68), '9:41', 34, (255, 255, 255), a='lm')
    for i in range(4): d.rounded_rectangle([w - 190 + i * 18, 80 - 8 * (i + 1), w - 178 + i * 18, 82], 3, fill=(255, 255, 255))
    d.rounded_rectangle([w - 104, 54, w - 56, 80], 7, outline=(255, 255, 255), width=3); d.rectangle([w - 99, 59, w - 72, 75], fill=(190, 255, 60)); tx(d, (w / 2, 560), a, 78, (190, 255, 60), FB); tx(d, (w / 2, 790), b, za, (255, 255, 255))
    if c_: d.rounded_rectangle([110, 1010, w - 110, 1130], 60, fill=(190, 255, 60)); tx(d, (w / 2, 1066), c_, 62, (10, 20, 16), FB)
    return pic(name, o, .12, 1., emit)
screen('scr349', 'റീചാർജ്', '₹349', '28 ദിവസം', 250); screen('scrq', 'ഒരു ദിവസം', '₹?', None, 360)
def phone(par, scr, a=0., b=1., cut=None, w=.05): return prism(rrect(PW, PH, .52, a, b), PD, scr, 'body', 'body', cut, (-PW / 2, 0, PW / 2, PH), w, par)
def room(par, col='teal', wood='walnut', back=26., h=40.):    # a desk in front of a softly lit wall
    box((90, 60, 1), (0, 6, -.5), wood, .1, par); box((140, .5, h + 20), (0, back, h / 2 - 8), col, 0, par); M.setdefault('win', mat('win', (.95, .93, .82), 0, .5, emit=1.5)); M.setdefault('wfr', mat('wfr', (.55, .36, .20), 0, .6))
    for x in (-16, 16): box((11, .2, 15), (x, back - .4, 17), 'win', 0, par); [box((.5, .3, 15.6), (x + k * 5.5, back - .6, 17), 'wfr', .05, par) for k in (-1, 0, 1)]; [box((11.5, .3, .5), (x, back - .6, 17 + k * 7.5), 'wfr', .05, par) for k in (-1, 0, 1)]
    for i, h_ in enumerate((3.2, 2.5, 3.6, 2.8, 3.1)): box((.75, 2.4, h_), (-11.5 + i * .82, 17, h_ / 2), ('redp', 'limep', 'c2', 'paper', 'c0')[i], .05, par)
    cyl(1.5, 2.6, (10.5, 17, 1.3), 'paper', par=par, r2=1.9, w=.08); [loft([(0, .05, -.02, .02), (1.6, .42, -.03, .03), (3.4, .36, -.03, .03), (4.8, .03, -.02, .02)], 'leaf', par, p=1, n=12) for _ in range(9)]
    for i, o in enumerate([q for q in par.children if q.name.startswith('loft')][-9:]): a = i * 2.4; o.location = (10.5, 17, 2.4); o.rotation_euler = (0, -1.25 + .09 * (i % 5), a)
def bokeh(par, pts): [ball(p, (.5,) * 3, 'bulb', par, 12) for p in pts]
# coins: Rs 10, gold ring and silver middle
COIN = turned([(0, 0), (.62, 0), (.64, .02), (.64, .11), (.62, .13), (.57, .13), (.56, .115), (.40, .115), (.39, .105), (0, .105)], ['gold'] * 7 + ['silver'] * 2, seg=40, name='coin')
def stack(par, x, y, n): return [inst(COIN, (x + rnd.uniform(-.03, .03), y + rnd.uniform(-.03, .03), i * .133), par, (0, 0, rnd.random() * TAU)) for i in range(n)]
# ---------------------------------------------------------------- RING: twelve month blocks round the phone, and a thirteenth
MON = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(); DM = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31); room(RG); BLK = []
def block(par, top, mid, name, red=False, s=1.95):
    im, d = im_(420, 420, (214, 24, 22) if red else (246, 244, 238)); d.rectangle([0, 0, 420, 118], fill=(120, 6, 10) if red else (222, 34, 30)); tx(d, (210, 60), top, 84, (255, 255, 255)); tx(d, (210, 268), mid, 210, (255, 255, 255) if red else (26, 28, 34)); pic(name, im, .4, .3, .25 if red else .0)
    return prism([(-s / 2, 0), (s / 2, 0), (s / 2, s), (-s / 2, s)], .7 * s / 1.7, name, 'redp' if red else 'paper', 'paper', None, None, .05, par)
RR = 5.7
for i in range(12): a = math.radians(-148 + i * 296 / 11); b = block(RG, MON[i], str(i + 1), 'm%d' % i); b.location = (RR * math.sin(a), -RR * .80 * math.cos(a) + 1.2, 0); b['a'] = a; BLK.append(b)
B13 = block(RG, 'EXTRA', '13', 'm13', True, 3.0); PH0 = phone(RG, 'scr349'); PHQ = phone(RG, 'scrq'); [setattr(o.rotation_euler, 'x', -.10) for o in (PH0, PHQ)]; [setattr(o, 'location', (0, 1.6, .02)) for o in (PH0, PHQ)]
# ---------------------------------------------------------------- CAL: the 31 days of a month; the plan covers 28
room(CL); TS = 1.34
def tile(par, s, name, bg, fg, size=1.2, emit=0., z=150, sub=None):
    if name not in M:
        im, d = im_(256, 256, bg); tx(d, (128, 132 if not sub else 104), s, z, fg)
        if sub: tx(d, (128, 204), sub, 44, fg, FB)
        pic(name, im, .4, .3, emit)
    h = size / 2; return prism([(-h, -h), (h, -h), (h, h), (-h, h)], .22, name, {(246, 244, 238): 'paper'}.get(bg, 'redp' if bg[0] > 150 and bg[1] < 90 else 'limep'), 'paper', None, None, .04, par)
WHT, INKc, LIMc, REDc = (246, 244, 238), (26, 28, 34), (176, 246, 40), (222, 34, 30); BRD = empty('brd', (0, 2, .55), CL); BRD.rotation_euler = (-.16, 0, 0); box((7 * TS + .7, .3, 5 * TS + .7), (0, .30, 2.5 * TS), 'body', .12, BRD); DW, DL = [], []
for i in range(31):
    p = ((i % 7 - 3) * TS, 0, (4.5 - i // 7) * TS); o = tile(BRD, str(i + 1), 'd%d' % i, WHT, INKc); o.location = p; DW.append(o)
    q = tile(BRD, str(i + 1), ('l%d' if i < 28 else 'r%d') % i, LIMc if i < 28 else REDc, INKc if i < 28 else (255, 255, 255), 1.24, .35); q.location = p; q['p'] = p; DL.append(q)
# ---------------------------------------------------------------- YEAR: 12 small months, the days the plan does not cover, and the block they make
room(YR, 'teal', 'walnut', 30); BW = empty('bw', (0, 6, .4), YR); BW.rotation_euler = (-.14, 0, 0); MB, LD = [], []
for k in range(12):
    cx, cz = (k % 4 - 1.5) * 4.0, (2 - k // 4) * 4.1 + .3; im, d = im_(512, 512, WHT); d.rectangle([0, 0, 512, 104], fill=(40, 46, 58)); tx(d, (256, 54), MON[k], 76, (255, 255, 255))
    for i in range(DM[k]): x, y = 20 + (i % 7) * 68, 116 + (i // 7) * 78; d.rounded_rectangle([x, y, x + 60, y + 68], 9, fill=(176, 232, 90) if i < 28 else (236, 214, 208))
    pic('yr%d' % k, im, .5, .2); o = prism([(-1.8, 0), (1.8, 0), (1.8, 3.6), (-1.8, 3.6)], .3, 'yr%d' % k, 'paper', 'paper', None, None, .05, BW); o.location = (cx, 0, cz); MB.append(o)
    for i in range(28, DM[k]): u = 3.6 / 512; x, y = 20 + (i % 7) * 68 + 30, 116 + (i // 7) * 78 + 34; q = tile(BW, str(i + 1), 'r%d' % i, REDc, (255, 255, 255), .62, .35); q['p'] = (cx - 1.8 + x * u, -.24, cz + 3.6 - y * u); LD.append(q)
assert len(LD) == 29      # 365 - 12 x 28
# ---------------------------------------------------------------- SPLIT: the phone cut into the five parts of the price, and a pile of coins
room(SP_); PART = [('gst', 53), ('lic', 24), ('run', 112), ('mach', 99), ('keep', 61)]; assert sum(p for _, p in PART) == 349; SL = []; z = 349.
CC = ((255, 112, 30), (250, 200, 40), (40, 120, 255), (160, 60, 220), (130, 225, 40)); im, d = im_(740, 1560, (0, 0, 0)); zz = 0
for (k, v), c__ in zip(PART, CC): h = v / 349 * 1560; d.rectangle([0, zz, 740, zz + h], fill=tuple(int(q * .30) for q in c__)); d.rounded_rectangle([26, zz + 14, 714, zz + h - 14], 34, fill=c__); tx(d, (370, zz + h / 2), '₹%d' % v, int(min(190, h * .78)), (255, 255, 255) if k in ('run', 'mach') else (16, 20, 24)); zz += h
pic('slices', im, .15, 1., .55)
for i, (k, v) in enumerate(PART): b = z / 349; z -= v; o = phone(SP_, 'slices', z / 349, b, 'c%d' % i, .035); o['zc'] = (z + v / 2) / 349 * PH; SL.append(o)
PHF = phone(SP_, 'scr349'); CS = stack(SP_, 3.6, -1.6, 35)
# ---------------------------------------------------------------- TOWER: a lattice mast on a hill
def hills(par):
    me = bpy.data.meshes.new('h'); n = 90; sx, sy = 260, 190; V, F = [], []; r_ = random.Random(3); W_ = [(r_.uniform(.02, .09), r_.uniform(.02, .09), r_.random() * 6, r_.uniform(.5, 1.)) for _ in range(9)]
    for j in range(n):
        for i in range(n):
            x, y = (i / (n - 1) - .5) * sx, j / (n - 1) * sy - 45; h = sum(a * math.sin(x * fx + y * fy + p) for fx, fy, p, a in W_) * (1.2 + max(0, y) * .055); d2 = math.hypot(x, y); h = h * sm((d2 - 9) / 26) + 1.0 * max(0, y - 45) * .22 - max(0, d2 - 9) * .05 * (y < 45); V.append((x, y, h))
    for j in range(n - 1):
        for i in range(n - 1): a = j * n + i; F.append((a, a + 1, a + n + 1, a + n))
    me.from_pydata(V, [], F); return add(me, 'hill', 'hills', par), V
HL, HV = hills(TW); NB_, TH = 12, 44.
hw = lambda z: lerp(3.4, .75, (z / TH) ** .8)
for s, q in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    for k in range(NB_): z0, z1 = TH * k / NB_, TH * (k + 1) / NB_; tube([(s * hw(z0), q * hw(z0), z0), (s * hw(z1), q * hw(z1), z1)], .17, 'towr' if k % 2 else 'ant', TW)
for k in range(NB_):
    z0, z1 = TH * k / NB_, TH * (k + 1) / NB_; a, b = hw(z0), hw(z1); m = 'towr' if k % 2 else 'ant'
    for s in (1, -1): [tube(p, .085, m, TW) for p in ([(-a, s * a, z0), (b, s * b, z1)], [(a, s * a, z0), (-b, s * b, z1)], [(s * a, -a, z0), (s * b, b, z1)], [(s * a, a, z0), (s * b, -b, z1)], [(-b, s * b, z1), (b, s * b, z1)], [(s * b, -b, z1), (s * b, b, z1)])]
for zz in (36.5, 42.5):
    cyl(2.5, .16, (0, 0, zz - 1.9), 'galv', par=TW)
    for i in range(6): a = TAU * i / 6 + .3; box((.75, .36, 3.6), (2.55 * math.cos(a), 2.55 * math.sin(a), zz), 'ant', .1, TW, (0, 0, a + P2)); tube([(.6 * math.cos(a), .6 * math.sin(a), zz), (2.4 * math.cos(a), 2.4 * math.sin(a), zz)], .07, 'galv', TW)
for a, zz in ((-1.2, 31), (-2.2, 28)): q = empty('q', (1.7 * math.cos(a), 1.7 * math.sin(a), zz), TW); q.rotation_euler = (0, P2, a); cyl(1.15, .8, (0, 0, .5), 'ant', par=q, w=.1)
tube([(0, 0, TH), (0, 0, TH + 5)], .08, 'galv', TW); BCN = [ball((0, 0, TH + 5.1), (.32,) * 3, 'beac', TW)] + [ball((s * hw(22), -hw(22), 22), (.26,) * 3, 'beac', TW) for s in (1, -1)]; SIGR = []
for i in range(4): bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.02, major_segments=96, minor_segments=8); o = bpy.context.object; o.data.materials.append(M['sig']); o.parent = TW; SIGR.append(o)
for i in range(3): box((1.5, 1.3, 3.2), (-6.2 + i * 1.8, -4.4, 1.5), 'ant', .08, TW); box((1.1, .05, .8), (-6.2 + i * 1.8, -5.07, 2.2), 'inox2', .02, TW); LEDB = [ball((-6.2 + i * 1.8, -5.1, 1.3), (.07,) * 3, 'ledg', TW, 10) for i in range(3)]
for x in range(-9, 10): box((.12, .12, 2.6), (x, -7.5, 1.0), 'galv', 0, TW)
for zz in (.7, 1.5, 2.2): box((18, .05, .05), (0, -7.5, zz), 'galv', 0, TW)
r_ = random.Random(11); far = [v for v in HV if v[1] > 40 and v[2] > -3]
for v in r_.sample(far, 130): s_ = r_.uniform(.14, .30); ball((v[0] + r_.uniform(-1, 1), v[1], v[2] + .7), (s_,) * 3, 'bulb', TW, 8)
im = Image.new('RGB', (1024, 1024)); px = im.load(); r_ = random.Random(5)
for y in range(1024):
    u_ = y / 1023; k_ = ((20, 34, 92), (70, 74, 140), (236, 128, 92), (255, 196, 120)); q_ = min(2.999, u_ * 3); i_ = int(q_); cc = tuple(int(lerp(a, b, sm(q_ - i_))) for a, b in zip(k_[i_], k_[i_ + 1]))
    for x in range(1024): px[x, y] = cc
d = ImageDraw.Draw(im); [d.ellipse([x, y, x + 1.5, y + 1.5], fill=(235, 238, 255)) for x, y in [(r_.random() * 1024, r_.random() ** 1.6 * 560) for _ in range(170)]]; cl = Image.new('L', (1024, 1024), 0); d = ImageDraw.Draw(cl)
for _ in range(46): x, y, w_ = r_.random() * 1100 - 60, r_.uniform(470, 860), r_.uniform(60, 230); d.ellipse([x, y, x + w_, y + w_ * .10], fill=r_.randint(70, 170))
im.paste(Image.new('RGB', (1024, 1024), (255, 170, 130)), (0, 0), cl.filter(ImageFilter.GaussianBlur(9))); pic('sky', im, 1, 0, 1.); bsdf('sky')['Base Color'].default_value = (0, 0, 0, 1); [M['sky'].node_tree.links.remove(l_) for l_ in list(M['sky'].node_tree.links) if l_.to_socket.name == 'Base Color']
SKY = prism([(-260, -45), (260, -45), (260, 460), (-260, 460)], .5, 'sky', 'dark', 'dark', None, None, 0, TW); SKY.location = (0, 150, 0)
# ---------------------------------------------------------------- RACK: the machines at the foot of the mast
box((60, 60, 1), (0, 10, -.5), 'dark', .05, RK); box((60, .5, 40), (0, 13, 18), 'teal', 0, RK); UN = []; RLED = []
for cx in (-8.3, 0, 8.3):
    for s in (1, -1): box((.35, 6, 17), (cx + s * 3.7, 3, 8.5), 'cab', .06, RK)
    box((7.7, 6, .4), (cx, 3, 17.1), 'cab', .06, RK); box((7.4, .3, 17), (cx, 6, 8.5), 'dark', 0, RK)
    for i in range(11):
        old = cx == 0 and i in (3, 5, 7); e = empty('un', (cx, 0, .8 + i * 1.47), RK); e['old'] = -1 if not old else (7, 5, 3).index(i); box((6.9, 5.2, 1.28), (0, 2.7, .66), 'dust' if old and i == 7 else 'dark', .05, e); box((7.0, .14, 1.30), (0, .05, .66), 'dust' if old and i == 7 else 'cab', .04, e); [box((.13, .22, .9), (s * 3.15, -.08, .66), 'inox', .03, e) for s in (1, -1)]
        for k in range(14 if i % 3 else 7): box((.16, .05, .62), (-2.5 + k * .27, -.03, .66), 'black', 0, e)
        for k in range(3 + i % 3): q = ball((1.75 + k * .36, -.05, .9 if k % 2 else .5), (.075,) * 3, 'leda' if old else 'ledg' if (i + k) % 4 else 'sig', e, 10); q['h'] = rnd.random(); RLED.append(q)
        if old: UN.append(e)
        elif i % 3 == 0: [tube([(-2.2 + k * .55, -.05, .5), (-2.3 + k * .62, -.55, .1), (-2.9 + k * .3, -.7, -.7)], .055, ('c0', 'c2', 'c1')[k % 3], e) for k in range(5)]
# ---------------------------------------------------------------- CARD: the plan, and the word we stick on it
room(CD); cw, ch = 9.0, 5.7; im, d = im_(1800, 1140, (16, 62, 58))
for y in range(1140): d.line([0, y, 1800, y], fill=(int(lerp(14, 6, y / 1140)), int(lerp(92, 34, y / 1140)), int(lerp(84, 52, y / 1140))))
d.ellipse([1240, -320, 2100, 540], fill=(24, 116, 100)); tx(d, (110, 130), 'PREPAID PACK', 84, (190, 255, 60), a='lm'); tx(d, (110, 420), '₹349', 300, (255, 255, 255), a='lm'); tx(d, (1690, 130), 'EXAMPLE', 50, (160, 220, 205), a='rm'); d.rounded_rectangle([90, 660, 1710, 960], 50, fill=(190, 255, 60)); tx(d, (900, 812), 'VALIDITY: 28 DAYS', 160, (8, 24, 22)); tx(d, (110, 1050), '2 GB / DAY   ·   UNLIMITED CALLS', 62, (200, 235, 225), a='lm'); pic('card', im, .28, .8, .12)
CRD = empty('crd', (0, 2, .1), CD); CRD.rotation_euler = (-.22, 0, 0); k_ = prism(rrect(cw, ch, .35), .14, 'card', 'paper', 'paper', None, (-cw / 2, 0, cw / 2, ch), .03, CRD)
im, d = im_(900, 420, (255, 206, 50)); tx(d, (450, 205), '1 മാസം?', 210, (150, 20, 16), FB); pic('stk', im, .7, 0, .1); me = bpy.data.meshes.new('stk'); NS = 16; me.from_pydata([(x, 0, -i * 2.2 / NS) for i in range(NS + 1) for x in (-2.35, 2.35)], [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(NS)]); uv = me.uv_layers.new()
for l_ in me.loops: v = me.vertices[l_.vertex_index].co; uv.data[l_.index].uv = ((v.x + 2.35) / 4.7, 1 + v.z / 2.2)
STK = add(me, 'stk', 'stk', CRD)
def curl(k, lift=0.):    # k: 0 flat on the card, 1 rolled up and gone
    a = 0.; y = -.10 - lift; z = 2.45 + lift * .5
    for i in range(NS + 1):
        for j in (0, 1): STK.data.vertices[2 * i + j].co = ((-2.35, 2.35)[j], y, z)
        a = (k * 3.3) * (i / NS) ** .7; z -= 2.2 / NS * math.cos(a); y -= 2.2 / NS * math.sin(a)
    STK.data.update()
# ---------------------------------------------------------------- SCALE: two plans weighed by price
room(SC); cyl(2.3, .5, (0, 3, .25), 'gold', par=SC, w=.1); cyl(.28, 9.6, (0, 3, 5), 'gold', par=SC, w=.03); ball((0, 3, 10.1), (.5,) * 3, 'gold', SC); BEAM = empty('beam', (0, 3, 9.5), SC); tube([(-4, 0, 0), (-2, 0, .28), (0, 0, .3), (2, 0, .28), (4, 0, 0)], .17, 'gold', BEAM); PAN = []
for s in (-1, 1):
    e = empty('pan', (0, 0, 0), SC); inst(turned([(0, -.55), (1.2, -.45), (2.2, -.1), (2.45, .1), (2.38, .12), (2.1, -.02), (1.15, -.35), (0, -.45)], 'gold', seg=56), (0, 0, 0), e); [tube([(2.4 * math.cos(a), 2.4 * math.sin(a), .08), (0, 0, 5.0)], .03, 'inox', e) for a in (P2, P2 + TAU / 3, P2 + 2 * TAU / 3)]; PAN.append(e)
def pack(par, a, b, bg, fg, name): im, d = im_(600, 760, bg); tx(d, (300, 190), a, 250, fg); tx(d, (300, 395), b, 118, fg, FB); pic(name, im, .35, .5, .15); o = prism(rrect(2.5, 3.1, .22), .32, name, 'paper', 'paper', None, None, .04, par); o.location = (0, -.3, -.42); return o
pack(PAN[0], '28', 'ദിവസം', (176, 246, 40), INKc, 'pk28'); pack(PAN[1], '1', 'മാസം', (40, 150, 255), (255, 255, 255), 'pk1'); XC = [inst(COIN, (0, 0, 0), PAN[1], (0, 0, rnd.random() * TAU), 1.25) for _ in range(6)]
# ---------------------------------------------------------------- DAYS: the plan as 28 single days
room(DY); DB = empty('db', (0, 2, .5), DY); DB.rotation_euler = (-.16, 0, 0); D28 = []
for i in range(28): hit = i == 10; o = tile(DB, '₹12.46' if hit else str(i + 1), 'hit' if hit else ('e%d' % i), LIMc if hit else WHT, INKc, 1.24, .45 if hit else 0., 66 if hit else 150, '1 ദിവസം' if hit else None); o['p'] = ((i % 7 - 3) * TS, 0, (3.5 - i // 7) * TS); D28.append(o)
# ---------------------------------------------------------------- lights and camera (shared with the aravana film)
exec(part('def area(name', 'ANC = {}')); ANC = {}; KID = {k: kids(e) for k, e in SETS.items()}
exec(open(os.path.join(os.path.dirname(__file__), 'recharge32_shots.py')).read())
exec(_a4[_a4.index('def anchors('):])
