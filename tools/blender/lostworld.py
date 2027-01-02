# lostworld: everything LOST AND FOUND needs: an archive without an end, the window, the night train, a station in the snow, and the people and things that got lost.
# The public side of the window is y < -3, Ivy's side is y > -3. The long aisle runs away along +y.
import raceworld as rw; from raceworld import *
globals().update({k: v for k, v in vars(rw).items() if not k.startswith('__')})
L_ = lambda n, c, r=.85, s=90, k=.4: fabric('lw_' + n, c, r, s, k)
WORLDS.update(
    lhall=(('#4a90ac', '#2c6488', '#17385e', '#4a90ac', .0), 1.25, (.9, '#ffdca8', 66, 200, 9)),
    lwin=(('#5a8aaa', '#3a688e', '#22426a', '#5a8aaa', .0), 1.25, (.0, '#ffdca8', 50, 200, 9)),
    lback=(('#3a6a80', '#264c68', '#162c48', '#3a6a80', .0), 1.1, (.0, '#ffdca8', 50, 200, 9)),
    lsnow=(('#7a8ae0', '#3a50b0', '#141f5c', '#8a9ae8', .5), 1.05, (1.1, '#b8c8ff', 40, 205, 5)),
    lwarm=(('#ffe2b0', '#e8a860', '#8a5a50', '#ffe2b0', .2), 1.05, (1.6, '#ffe0b0', 40, 205, 6)),
    ldawn=(('#ffd8b0', '#ffb8b0', '#7a9ae8', '#fff0dc', .7), 1.05, (2.6, '#ffdcb0', 22, 205, 3)))
walnut = lambda: mat('lw_wal', '#8a4f2a', .42); walnut2 = lambda: mat('lw_wal2', '#5f331c', .5); brass = lambda: mat('lw_brass', '#e2b052', .24, 1.); teal = lambda: mat('lw_teal', '#1d6a72', .55); teal2 = lambda: mat('lw_teal2', '#134a54', .6); paperm_ = lambda: mat('lw_paper', '#f4e6c4', .85)
def parcel(name, lines, w=5.2, h=3.0, col='#f2dfb4', ink=(44, 30, 26), sizes=None, hole=True, stamp=None):
    """a parcel tag as a picture: typed lines on old paper"""
    def mk():
        from PIL import Image, ImageDraw, ImageFont; k = 200; W_, H_ = int(w * k), int(h * k); c = tuple(int(255 * v ** (1 / 2.2)) for v in hexrgb(col)); im = Image.new('RGB', (W_, H_), c); d = ImageDraw.Draw(im); R = random.Random(len(name)); [d.point((R.randrange(W_), R.randrange(H_)), fill=tuple(max(0, q - R.randrange(8, 26)) for q in c)) for _ in range(W_ * H_ // 60)]
        d.rectangle((26, 26, W_ - 26, H_ - 26), outline=(168, 60, 44), width=8); y0 = H_ * (.31 if stamp else .5) - sum((sizes or [90] * len(lines))) * .62
        for i, l in enumerate(lines): s = (sizes or [90] * len(lines))[i]; f = ImageFont.truetype(FONT_T, s); wd = d.textlength(l, font=f); f = f if wd <= W_ - 150 else ImageFont.truetype(FONT_T, int(s * (W_ - 150) / wd)); d.text((W_ / 2, y0 + s * .62), l, font=f, fill=ink, anchor='mm'); y0 += s * 1.24
        if stamp and stamp[0]: q = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); e = ImageDraw.Draw(q); f = ImageFont.truetype(FONT_T, 210); b = e.textbbox((W_ / 2, H_ * .69), stamp[0], font=f, anchor='mm'); e.text((W_ / 2, H_ * .69), stamp[0], font=f, fill=stamp[1] + (235,), anchor='mm'); e.rounded_rectangle((b[0] - 34, b[1] - 30, b[2] + 34, b[3] + 30), 26, outline=stamp[1] + (235,), width=16); q = q.rotate(6, resample=3, center=(W_ / 2, H_ * .69)); im.paste(q, (0, 0), q)
        return imgmat('lw_' + name, im, .22)
    m = bpy.data.materials.get('lw_' + name) or mk(); return m
import glob
FONT_T = next((f for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(f)), FONT)
# ================================================================ lost things
PAL = ('#e8453c', '#f59a2c', '#ffd23e', '#3fae6a', '#2f8fe0', '#8a5ad8', '#f06aa0', '#28b8b0', '#f4ecd8', '#3c4a78')
def _c(R, r=.55, metal=0.): c = R.choice(PAL); return mat('li_%s_%d%d' % (c[1:], r * 100, metal * 10), c, r, metal)
def cone(r, c, r1, r2, h, m, v=20, rot=(0, 0, 0)): return P(cyl('co', r1, h, m, v, r2), r, c, rot)
def i_umb(r, c, R): m = _c(R); j = joint('um', r, c); j.rotation_euler = (R.uniform(-.1, .1), R.uniform(-.22, .22), R.uniform(0, 6)); cone(j, (0, 0, .62), .03, .16, 1.0, m, 10); cone(j, (0, 0, 1.18), .16, .05, .14, m, 10); cone(j, (0, 0, 1.38), .025, .025, .35, walnut2(), 8); P(torus(.09, .025, walnut2(), 14, 6), j, (.09, 0, 1.55), (X90, 0, 0))
def i_case(r, c, R): m = _c(R, .5); w, h = R.uniform(.9, 1.25), R.uniform(.62, .85); box(r, (w, .42, h), V3(*c) + UP * h / 2, m, .09, seg=3); [box(r, (.10, .45, h * 1.02), V3(*c) + V3(s * w * .28, 0, h / 2), walnut2(), .02) for s in (-1, 1)]; P(torus(.13, .03, walnut2(), 16, 6), r, V3(*c) + UP * (h + .03), (X90, 0, 0)); [box(r, (.14, .05, .10), V3(*c) + V3(s * w * .28, -.22, h * .62), brass(), .02) for s in (-1, 1)]
def i_hat(r, c, R): m = _c(R, .8); cone(r, V3(*c) + UP * .04, .46, .46, .06, m, 28); cone(r, V3(*c) + UP * .34, .28, .32, .56, m, 28); cone(r, V3(*c) + UP * .14, .295, .30, .12, _c(R, .8), 28)
def i_ball(r, c, R): s = R.uniform(.24, .44); ball(r, V3(*c) + UP * s, s, _c(R, .35)); P(torus(s * .99, s * .09, mat('li_f4ecd8_55', '#f4ecd8', .55), 30, 8), r, V3(*c) + UP * s, (R.uniform(0, 3), R.uniform(0, 3), 0))
def i_books(r, c, R):
    z = 0
    for i in range(R.randint(3, 5)): h = R.uniform(.11, .18); a = R.uniform(-.25, .25); box(r, (.82, .58, h), V3(*c) + UP * (z + h / 2), _c(R, .6), .025, (0, 0, a)); box(r, (.80, .53, h * .72), V3(*c) + V3(.02, -.035, z + h / 2), paperm_(), .01, (0, 0, a)); z += h
def i_bookrow(r, c, R): [box(r, (.13, .58, R.uniform(.72, 1.05)), V3(*c) + V3(-.42 + i * .155, 0, .46), _c(R, .6), .03, (0, R.uniform(-.05, .05), 0)) for i in range(6)]
def i_clock(r, c, R): m = _c(R, .35); P(cyl('ck', .34, .20, m, 30), r, V3(*c) + UP * .44, (X90, 0, 0)); P(cyl('cf', .28, .02, mat('li_face', '#fffaf0', .4), 30), r, V3(*c) + V3(0, -.105, .44), (X90, 0, 0)); box(r, (.03, .02, .20), V3(*c) + V3(0, -.125, .52), blackm(), .005); box(r, (.15, .02, .03), V3(*c) + V3(.07, -.125, .44), blackm(), .005); [ball(r, V3(*c) + V3(s * .20, 0, .80), (.13, .11, .09), brass()) for s in (-1, 1)]; [cone(r, V3(*c) + V3(s * .20, 0, .07), .02, .035, .16, brass(), 8) for s in (-1, 1)]
def i_boot(r, c, R):
    m = _c(R, .25)
    for s in ((-1, 1) if R.random() < .25 else (0,)): box(r, (.27, .58, .22), V3(*c) + V3(s * .20, -.08, .12), m, .09, seg=3); cone(r, V3(*c) + V3(s * .20, .08, .45), .135, .15, .62, m, 18); P(torus(.15, .03, mat('li_f4ecd8_55', '#f4ecd8', .55), 18, 6), r, V3(*c) + V3(s * .20, .08, .76))
def i_box(r, c, R): w, h = R.uniform(.8, 1.2), R.uniform(.5, .95); m = mat('li_card%d' % R.randrange(3), ('#c89058', '#b87c48', '#d8a468')[R.randrange(3)], .9); box(r, (w, .8, h), V3(*c) + UP * h / 2, m, .03); box(r, (w * 1.01, .14, h * 1.01), V3(*c) + UP * h / 2, mat('li_tape', '#e8d4a0', .5), .01); box(r, (.36, .02, .22), V3(*c) + V3(w * .18, -.41, h * .55), paperm_(), .01)
def i_globe(r, c, R): cone(r, V3(*c) + UP * .05, .22, .18, .10, walnut2(), 20); cone(r, V3(*c) + UP * .18, .03, .03, .2, brass(), 8); ball(r, V3(*c) + UP * .62, .36, mat('li_sea', '#2f86d8', .35)); [ball(r, V3(*c) + V3(.36 * math.cos(a) * .62, .36 * math.sin(a) * .62, .62 + .22 * math.sin(a * 3)), (.17, .17, .13), mat('li_land', '#4fb85a', .5)) for a in (1., 2.4, 4.0, 5.2)]; P(torus(.42, .022, brass(), 30, 6), r, V3(*c) + UP * .62, (X90, .4, 0))
def i_lampj(r, c, R): col = R.choice(('#ffb040', '#ff7ab0', '#6ad8ff', '#a8ff7a')); ball(r, V3(*c) + UP * .34, .15, glow('lj_' + col[1:], col, 3.)); cone(r, V3(*c) + UP * .36, .27, .27, .66, nw.glassy('lw_glass', .04, .14), 24); cone(r, V3(*c) + UP * .76, .20, .23, .16, mat('li_cork', '#b8864e', .9), 18)
def i_snow(r, c, R): cone(r, V3(*c) + UP * .09, .34, .29, .18, _c(R, .4), 26); ball(r, V3(*c) + UP * .42, .33, nw.glassy('lw_glass', .04, .14)); cone(r, V3(*c) + UP * .40, .13, .0, .34, mat('li_tree', '#2f9a5a', .7), 10); cone(r, V3(*c) + UP * .20, .24, .22, .05, mat('li_snow', '#ffffff', .8), 20)
def i_car(r, c, R): m = _c(R, .2); box(r, (.95, .44, .24), V3(*c) + UP * .24, m, .09, seg=3); box(r, (.48, .38, .24), V3(*c) + V3(-.04, 0, .44), m, .09, seg=3); box(r, (.40, .40, .13), V3(*c) + V3(-.04, 0, .45), mat('li_win', '#20304a', .1), .03); [P(cyl('wh', .13, .08, blackm(), 18), r, V3(*c) + V3(a * .28, b * .21, .13), (X90, 0, 0)) for a in (-1, 1) for b in (-1, 1)]
def i_teapot(r, c, R): m = _c(R, .18); ball(r, V3(*c) + UP * .32, (.34, .34, .30), m); ball(r, V3(*c) + UP * .64, .06, m); cone(r, V3(*c) + V3(.38, 0, .42), .07, .04, .32, m, 12, (0, .8, 0)); P(torus(.17, .04, m, 20, 8), r, V3(*c) + V3(-.40, 0, .36), (X90, 0, 0))
def i_teddy(r, c, R): m = L_('ted%d' % R.randrange(3), ('#c88a4e', '#e8c088', '#a8663a')[R.randrange(3)], .95, 30, .9); ball(r, V3(*c) + UP * .28, (.27, .24, .29), m); ball(r, V3(*c) + UP * .70, .24, m); [ball(r, V3(*c) + V3(s * .18, 0, .90), .09, m) for s in (-1, 1)]; [ball(r, V3(*c) + V3(s * .24, -.10, .36), (.09, .09, .17), m) for s in (-1, 1)]; [ball(r, V3(*c) + V3(s * .17, -.26, .09), (.11, .17, .10), m) for s in (-1, 1)]; ball(r, V3(*c) + V3(0, -.21, .65), (.10, .07, .08), mat('li_muz', '#f4e0c0', .8)); [ball(r, V3(*c) + V3(s * .09, -.215, .76), .028, blackm()) for s in (-1, 1)]
def i_cam(r, c, R): box(r, (.72, .34, .48), V3(*c) + UP * .24, _c(R, .4), .06, seg=3); P(cyl('ln', .18, .24, blackm(), 24), r, V3(*c) + V3(.06, -.24, .25), (X90, 0, 0)); P(cyl('ln2', .13, .03, mat('li_lens', '#2a4a8a', .05), 24), r, V3(*c) + V3(.06, -.37, .25), (X90, 0, 0)); box(r, (.16, .12, .09), V3(*c) + V3(-.2, 0, .52), brass(), .02)
def i_trump(r, c, R): m = brass(); P(cyl('tr', .035, .95, m, 10), r, V3(*c) + V3(-.1, 0, .32), (0, X90, 0)); P(cyl('tr2', .05, .38, m, 24, .26), r, V3(*c) + V3(.52, 0, .32), (0, X90, 0)); P(torus(.15, .03, m, 22, 8), r, V3(*c) + V3(-.12, 0, .22), (X90, 0, 0)); [cone(r, V3(*c) + V3(-.22 + i * .1, 0, .42), .03, .03, .20, m, 8) for i in range(3)]
def i_gift(r, c, R): w = R.uniform(.5, .8); m, m2 = _c(R, .4), _c(R, .35); box(r, (w, w, w * .8), V3(*c) + UP * w * .4, m, .04); box(r, (w * 1.03, w * .2, w * .82), V3(*c) + UP * w * .4, m2, .01); box(r, (w * .2, w * 1.03, w * .82), V3(*c) + UP * w * .4, m2, .01); [P(torus(w * .15, w * .05, m2, 16, 6), r, V3(*c) + V3(s * w * .14, 0, w * .92), (X90, s * .5, 0)) for s in (-1, 1)]
def i_vase(r, c, R): m = _c(R, .15); cone(r, V3(*c) + UP * .22, .14, .28, .44, m, 24); cone(r, V3(*c) + UP * .60, .28, .11, .32, m, 24); cone(r, V3(*c) + UP * .82, .11, .17, .12, m, 24)
def i_robot(r, c, R): m = _c(R, .3, 1.); box(r, (.44, .34, .44), V3(*c) + UP * .44, m, .05); box(r, (.36, .30, .30), V3(*c) + UP * .84, steel(), .05); [ball(r, V3(*c) + V3(s * .09, -.16, .86), .045, glow('li_eye', '#ffe060', 2.5)) for s in (-1, 1)]; [box(r, (.14, .18, .24), V3(*c) + V3(s * .12, 0, .12), steel2(), .03) for s in (-1, 1)]; [box(r, (.10, .14, .36), V3(*c) + V3(s * .29, 0, .46), steel2(), .03) for s in (-1, 1)]; cone(r, V3(*c) + UP * 1.08, .015, .015, .2, steel(), 6); ball(r, V3(*c) + UP * 1.2, .05, redm())
ITEMS = (i_umb, i_case, i_hat, i_ball, i_books, i_bookrow, i_clock, i_boot, i_box, i_globe, i_lampj, i_snow, i_car, i_teapot, i_teddy, i_cam, i_trump, i_gift, i_vase, i_robot, i_box, i_case, i_lampj)
def _fogm(a, col):
    n = 'lw_fog%d' % round(a * 1000); m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); t = nt.nodes.new('ShaderNodeBsdfTransparent'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*hexrgb(col), 1); x = nt.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = a; nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(e.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; return m
# ================================================================ the archive: modules of six metres, used again and again
LV = 2.05; LVN = 7; AX = 3.1; MOD = {}      # shelf height, how many, where the shelves begin
def _module(seed):
    r = grp('mod%d' % seed); R = random.Random(seed * 13 + 5); k = 0
    for s in (-1, 1):
        x = s * (AX + .75)
        for y in (-3.0, ): box(r, (1.5, .22, LV * LVN), (x, y, LV * LVN / 2), walnut2(), .05); box(r, (.16, .36, LV * LVN), (s * AX, y, LV * LVN / 2), walnut(), .05)
        box(r, (.12, 6, LV * LVN), (s * (AX + 1.5), 0, LV * LVN / 2), teal2(), .01)
        for l in range(LVN):
            z = l * LV + .16; box(r, (1.55, 5.9, .13), (x, 0, z), walnut(), .03); box(r, (.10, 5.9, .24), (s * (AX - .0), 0, z), walnut2(), .03)
            if l % 2 == seed % 2: box(r, (.05, .72, .26), (s * (AX - .07), R.uniform(-1.6, 1.6), z), brass(), .03)
            y = -2.45
            while y < 2.5:
                f = ITEMS[R.randrange(len(ITEMS))] if l < 6 else i_box; w = R.uniform(.92, 1.25); j = joint('it', r, (x - s * R.uniform(.05, .22), y + w / 2, z + .065)); j.rotation_euler = (0, 0, -s * X90 + R.uniform(-.25, .25)); j.scale = (R.uniform(.95, 1.25),) * 3; f(j, (0, 0, 0), R); y += w; k += 1
    return r
def _hanglamp():
    r = grp('hl'); cone(r, (0, 0, 12.), .018, .018, 9., blackm(), 6); cone(r, (0, 0, 7.45), .62, .16, .42, brass(), 30); cone(r, (0, 0, 7.72), .16, .06, .16, brass(), 20); ball(r, (0, 0, 7.28), .24, glow('lw_bulb', '#ffd890', 7.)).visible_shadow = False
    l = bpy.data.lights.new('lampl', 'POINT'); l.energy = 340; l.color = hexrgb('#ffc880'); l.shadow_soft_size = .5; o = bpy.data.objects.new('lampl', l); sc.collection.objects.link(o); o.parent = r; o.location = (0, 0, 6.7); o.visible_glossy = False; return r
def _asmod(name, fn):
    if name in MOD: return MOD[name]
    b = set(bpy.data.objects); fn(); c = bpy.data.collections.new('MOD_' + name); move_to([o for o in bpy.data.objects if o not in b], c); MOD[name] = c; return c
def inst(c, r, p, rz=0., s=1.): e = bpy.data.objects.new('in', None); e.instance_type = 'COLLECTION'; e.instance_collection = c; sc.collection.objects.link(e); e.parent = r; e.location = p; e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; return e
NM = 5
def _hall(n=13):
    r = grp('hall'); [inst(MOD['m%d' % (i * 2 % NM)], r, (0, 3 + i * 6, 0)) for i in range(n)]; [inst(MOD['lamp'], r, (0, 1.5 + i * 6, 0)) for i in range(n)]
    f = _plane(checker('lw_floor', '#e8d8b4', '#a85a3a', .62, .14), 60); P(f, r, (0, 0, 0)); box(r, (2.3, 90, .03), (0, 44, .015), L_('run', '#1f6a74', .95, 40, .7), .01); [box(r, (.16, 90, .035), (s * 1.02, 44, .016), L_('run2', '#f2b84a', .95, 40, .7), .01) for s in (-1, 1)]
    for i in range(1, 6): c = card('fog', _fogm(.20, '#3a86a8'), 9, 15); P(c, r, (0, 12 + i * 10, 7.5)); c.visible_shadow = False; c.visible_diffuse = False; c.visible_glossy = False
    return r
def hall(k=1., w='lhall', bulb=7.):
    [_asmod('m%d' % i, lambda: _module(i)) for i in range(NM)]; _asmod('lamp', _hanglamp); r = need('hall', _hall); look(w, k); [setattr(o, 'hide_render', False) for o in REG['hall'][0].children if o.instance_collection == MOD['lamp']]; gm = bpy.data.materials.get('lw_bulb'); gm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = bulb; return r
# ================================================================ the window
WY = -3.; CZ = 1.62; WW = 2.05; WH = 5.35       # wall, counter top, half width and top of the opening
def _letters(r, s, c, size, m, gap=.02): t = text(s, size, m, .05); P(t, r, c, (X90, 0, 0)); return t
def _window():
    r = grp('window'); W2 = 9.
    for s in (-1, 1): box(r, (W2 - WW, .5, 14), (s * (WW + (W2 - WW) / 2), WY, 7), teal(), .04); [box(r, (1.25, .10, 1.2), (s * (WW + .95 + i * 1.5), WY - .27, 1.0), teal2(), .06) for i in range(4)]; box(r, (W2 - WW, .16, .22), (s * (WW + (W2 - WW) / 2), WY - .28, 1.95), brass(), .05); box(r, (.24, .74, WH - CZ + .3), (s * (WW + .05), WY, (WH + CZ) / 2), walnut(), .07); box(r, (.10, .80, WH - CZ), (s * (WW - .09), WY, (WH + CZ) / 2), brass(), .03)
    box(r, (2 * WW, .5, CZ - .1), (0, WY, (CZ - .1) / 2), teal(), .03); [box(r, (1.15, .10, .95), (x, WY - .27, .78), teal2(), .06) for x in (-1.3, 0, 1.3)]; box(r, (2 * WW, .5, 14 - WH), (0, WY, WH + (14 - WH) / 2), teal(), .03)
    box(r, (2 * WW + .7, .85, .28), (0, WY, WH + .05), walnut(), .08, seg=3); box(r, (2 * WW + 1.1, 1.9, .20), (0, WY, CZ - .02), walnut(), .07, seg=3); box(r, (2 * WW + .95, 1.75, .05), (0, WY, CZ + .09), mat('lw_green', '#1d5a44', .55), .02)
    box(r, (4.9, .22, 1.28), (0, WY - .40, 6.35), walnut2(), .10, seg=3); box(r, (4.6, .16, 1.02), (0, WY - .46, 6.35), mat('lw_sign', '#12303e', .5), .06); m = glow('lw_sign_l', '#ffd070', 2.6); _letters(r, 'LOST & FOUND', (0, WY - .56, 6.35), .58, m)
    for s in (-1, 1):      # wall lamps
        cone(r, (s * 2.95, WY - .36, 4.5), .05, .05, .3, brass(), 10, (X90, 0, 0)); ball(r, (s * 2.95, WY - .62, 4.72), .27, glow('lw_wl', '#ffe0a0', 3.2)); cone(r, (s * 2.95, WY - .62, 4.44), .12, .20, .14, brass(), 20)
    return r
def _pane():
    r = grp('pane'); g = card('gl', nw.glassy('lw_clear', .035, .0), 2 * WW - .2, WH - CZ - .15); P(g, r, (0, 0, (WH - CZ) / 2)); g.visible_shadow = False
    for x, w, a in ((-.95, .34, .085), (-.50, .11, .065), (1.15, .20, .05)):      # the glass is drawn by its streaks of light, so that no studio lamp shows up in it
        me = bpy.data.meshes.new('str'); h = WH - CZ - .2; q = h * .38; me.from_pydata([(x - w - q / 2, 0, .08), (x + w - q / 2, 0, .08), (x + w + q / 2, 0, h), (x - w + q / 2, 0, h)], [], [(0, 1, 2, 3)]); me.materials.append(_fogm(a, '#e8f4ff')); o = bpy.data.objects.new('str', me); sc.collection.objects.link(o); P(o, r, (0, -.01, 0)); o.visible_shadow = False; o.visible_diffuse = False
    box(r, (2 * WW - .2, .07, .10), (0, 0, .06), brass(), .02); [box(r, (.05, .05, WH - CZ), (s * (WW - .14), 0, (WH - CZ) / 2), brass(), .01) for s in (-1, 1)]; return r
def pane(up=0.): r = need('pane', _pane); r.location = (0, WY, CZ + .12 + up * 3.4); return r
def _bell(): r = grp('bell'); cone(r, (0, 0, .04), .22, .20, .08, walnut2(), 24); ball(r, (0, 0, .10), (.19, .19, .15), brass()); cone(r, (0, 0, .28), .025, .035, .06, brass(), 10); return r
def bell(x=1.3, y=-3.75): r = need('bell_', _bell); r.location = (x, y, CZ + .11); return r
def _wclock(): r = grp('wclock'); P(cyl('w1', .78, .18, walnut2(), 44), r, (0, 0, 0), (X90, 0, 0)); P(torus(.76, .07, brass(), 50, 10), r, (0, -.09, 0), (X90, 0, 0)); P(cyl('w2', .70, .02, mat('li_face', '#fffaf0', .4), 44), r, (0, -.10, 0), (X90, 0, 0)); [box(r, (.05, .02, .14 if i % 3 == 0 else .08), (.58 * math.sin(i * PI / 6), -.115, .58 * math.cos(i * PI / 6)), blackm(), .005, (0, i * PI / 6, 0)) for i in range(12)]; h = joint('hh', r, (0, -.13, 0)); box(h, (.075, .02, .40), (0, 0, .17), blackm(), .02); m = joint('hm', r, (0, -.15, 0)); box(m, (.05, .02, .58), (0, 0, .25), mat('lw_red', '#c8282c', .4), .015); P(cyl('hc', .06, .06, brass(), 16), r, (0, -.15, 0), (X90, 0, 0)); WC[:] = [h, m]; return r
WC = []
def wclock(hm, p=(0, WY - .42, 8.0), rz=0., s=1.): r = need('wclock', _wclock); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; WC[0].rotation_euler = (0, hm / 12 * math.tau, 0); WC[1].rotation_euler = (0, (hm % 1) * math.tau, 0); return r
def _desk():      # Ivy's side of the counter: a green lamp, a stack of papers, a rack of stamps
    r = grp('desk'); z = CZ + .11; cone(r, (-1.45, WY + .55, z + .03), .20, .18, .06, brass(), 24); cone(r, (-1.45, WY + .55, z + .35), .025, .025, .6, brass(), 8); P(cyl('gl', .17, .62, mat('lw_shade', '#1f9a5a', .15, 0., '#2fe08a', .35), 24, .17), r, (-1.45, WY + .50, z + .68), (0, X90, 0)); P(cyl('glb', .07, .45, glow('lw_gbulb', '#fff0b0', 5.), 12), r, (-1.45, WY + .50, z + .60), (0, X90, 0))
    for i in range(5): box(r, (.62, .44, .03), (1.45, WY + .55, z + .02 + i * .032), paperm_(), .005, (0, 0, .1 * math.sin(i * 2.1)))
    return r
def _lobby():      # what you see when you look out of the window
    r = grp('lobby'); y = -14.; m = mat('lw_lob', '#f0d4a0', .8); [box(r, (6, .4, 13), (s * 5.0, y, 6.5), m, .03) for s in (-1, 1)]; box(r, (4.2, .4, 7), (0, y, 9.4), m, .03); [box(r, (6, .2, 2.4), (s * 5., y + .2, 1.2), teal(), .04) for s in (-1, 1)]; [box(r, (6, .28, .16), (s * 5., y + .2, 2.45), brass(), .04) for s in (-1, 1)]; [box(r, (.34, .6, 6.1), (s * 2.1, y, 3.05), walnut(), .06) for s in (-1, 1)]; box(r, (4.5, .6, .34), (0, y, 6.05), walnut(), .06)
    c = card('night', imgmat('lw_night', _nightpic(), .8), 4.2, 6.2); P(c, r, (0, y - .5, 3.1), (0, 0, PI)); [box(r, (.16, .24, 5.8), (x, y, 2.95), walnut2(), .03) for x in (-1.9, -.09, .09, 1.9)]; [box(r, (1.9, .24, .2), (s * 1., y, z), walnut2(), .03) for s in (-1, 1) for z in (.2, 1.9, 5.75)]; [ball(r, (s * .24, y + .25, 2.7), .10, brass()) for s in (-1, 1)]
    for x in (-5.0, 5.0): box(r, (3.0, .9, .16), (x, y + 1.3, 1.05), walnut(), .05); box(r, (3.0, .14, 1.0), (x, y + .85, 1.8), walnut(), .05); [box(r, (.16, .8, 1.), (x + s * 1.3, y + 1.3, .5), walnut2(), .04) for s in (-1, 1)]; ball(r, (x, y + .5, 6.3), .45, glow('lw_wl', '#ffe0a0', 3.2))
    for x in (-5.0, 5.0, 0.): l = bpy.data.lights.new('lobl', 'POINT'); l.energy = 520 if x else 300; l.color = hexrgb('#ffd498'); l.shadow_soft_size = .6; o = bpy.data.objects.new('lobl', l); sc.collection.objects.link(o); P(o, r, (x, y + (2.4 if x else 3.5), 5.6 if x else 8.5)); o.visible_glossy = False
    [box(r, (1.5, .06, 1.9), (x, y + .26, 4.3), mat('lw_po%d' % i, c, .7), .02) for i, (x, c) in enumerate(((-4.1, '#e8684a'), (-5.9, '#3a8ac0'), (4.1, '#f2b83a'), (5.9, '#3aa878')))]; return r
def _nightpic():
    from PIL import Image, ImageDraw; im = Image.new('RGB', (420, 620)); d = ImageDraw.Draw(im); R = random.Random(4)
    for y in range(620): u = y / 620; d.line((0, y, 420, y), fill=tuple(int(a + (b - a) * u) for a, b in zip((18, 30, 84), (92, 120, 200))))
    d.ellipse((-90, 480, 300, 760), fill=(214, 226, 250)); d.ellipse((180, 510, 560, 780), fill=(232, 240, 255)); [d.ellipse((x, y, x + s, y + s), fill=(255, 255, 255)) for x, y, s in ((R.randrange(420), R.randrange(620), R.choice((3, 4, 6, 8))) for _ in range(150))]; return im
def office(k=1., w='lwin', clock=None, glass=0., lobby=False, sh=True):
    """the whole front room; clock = time in hours, glass = how far the pane is up (None: no pane)"""
    if sh: hall(k, w)
    else: look(w, k); need('ofloor', lambda: P(_plane(checker('lw_floor', '#e8d8b4', '#a85a3a', .62, .14), 60), grp('of'), (0, 0, 0)).parent)
    need('window', _window); need('desk', _desk); bell()
    if glass is not None: pane(glass)
    if clock is not None: wclock(clock)
    if lobby: need('lobby', _lobby)
def clear():
    rw.clear(); noglint(True)
    if 'hall' in REG:      # the long hall slides in one shot and loses its lamps in another
        r = REG['hall'][0]; r.location.y = 0; [setattr(o, 'hide_render', False) for o in r.children if o.instance_collection == MOD['lamp']]
def noglint(v=False): [setattr(o, 'visible_glossy', v) for o in s1_AR]      # no square lamps mirrored in glass
import shadow01 as _s1; s1_AR = _s1.AR
# ================================================================ the people
yel = lambda: L_('mit', '#ffc81e', .95, 34, .9)
def _mitten(parent=None, c=(0, 0, 0), s=1., rot=(0, 0, 0)):      # cuff up, fingers down
    j = joint('mitt', parent, c); j.rotation_euler = rot; j.scale = (s,) * 3; box(j, (.24, .15, .28), (0, 0, -.20), yel(), .07, seg=4); box(j, (.10, .12, .17), (.15, -.01, -.15), yel(), .05, (0, -.45, 0), seg=4); box(j, (.23, .17, .11), (0, 0, .0), L_('mit2', '#ffe9a8', .95, 34, .9), .04, seg=3); return j
class Soul(rw.Runner):
    """a person of the office: o['name_badge'] text, o['mitt'] the mitten on a string, o['clerk'] buttons, high collar and keys, o['bandage'], o['snowy']"""
    def _build(self, r):
        super()._build(r); o = self.o; n = self.name; B = lambda k, w='head': r.bind_world(k, w); hc = r.head_c; hw, hh = self.HW, self.HH; mid, neck, hips = B('mid'), B('neck'), B('hips'); fy = mid.y - .145; cz = (mid.z + neck.z) / 2; self.extra = getattr(self, 'extra', {})
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        if o.get('name_badge'): on(rbox('nb', .17, .02, .085, .012, brass()), 'chest', (-.115, fy - .034, cz + .035)); on(text(o['name_badge'], .062, mat('lw_bt', '#2a1810', .6), .004), 'chest', (-.115, fy - .047, cz + .035), (X90, 0, 0))
        if o.get('mitt'):      # one yellow mitten, always there, never explained
            st = mat('lw_string', '#fff0c8', .8); pts = [(-.10, .0, .10), (-.085, -.155, .02), (-.02, -.18, -.09), (.06, -.185, -.155)]; pts2 = [(.10, .0, .10), (.105, -.155, .02), (.085, -.18, -.08), (.065, -.185, -.155)]
            for q in (pts, pts2): on(curve([(x, y, z) for x, y, z in q], .0065, st), 'chest', (0, mid.y, neck.z - .03))
            for w, d, c, a in (((.115, .07, .135), .032, (.066, -.19, -.265), 0), ((.05, .06, .085), .024, (.137, -.19, -.235), -.45)): on(rbox('mi', *w, d, yel(), 4), 'chest', (c[0], mid.y + c[1], neck.z - .03 + c[2]), (0, a, 0))
            on(rbox('mi2', .112, .08, .055, .02, L_('mit2', '#ffe9a8', .95, 34, .9), 3), 'chest', (.066, mid.y - .19, neck.z - .03 - .178))
        if o.get('clerk'):
            cm = fabric(n + '_col', o['coat'], .7, 120, .3); on(rbox('hcl', .33, .30, .13, .04, cm, 4), 'neck', (0, neck.y + .005, neck.z + .055)); [on(cyl('bu', .023, .02, brass(), 14), 'chest', (0, fy - .03, neck.z - .035 - i * .078), (X90, 0, 0)) for i in range(5)]; on(cyl('bu', .021, .02, brass(), 14), 'neck', (0, neck.y - .15, neck.z + .055), (X90, 0, 0), 'topb')
            on(torus(.085, .010, steel(), 22, 8), 'hips', (-.17, fy - .05, mid.z - .10), (X90, 0, 0), 'keys'); R = random.Random(3)
            for i in range(16): a = -2.9 + i * .165; L = R.uniform(.10, .15); m = (brass(), steel(), gold2())[i % 3]; x, z = -.17 + .085 * math.cos(a), mid.z - .10 + .085 * math.sin(a); on(rbox('ky', .016, .012, L, .004, m), 'hips', (x + .5 * L * math.cos(a) * .5, fy - .055 - .012 * (i % 3), z - L * .5), (0, -math.cos(a) * .5, 0), 'keys'); on(torus(.019, .006, m, 10, 6), 'hips', (x, fy - .055 - .012 * (i % 3), z), (X90, 0, 0), 'keys')
        if o.get('bandage'): bm = L_('band', '#fff8ec', .95, 30, .6); on(rbox('bd', hw + .035, hw * .95 + .03, .085, .022, bm, 3), 'head', hc + Vector((0, .0, hh / 2 - .085)), (.0, .05, 0), 'band'); on(rbox('bd2', .09, .012, .03, .004, mat('lw_plas', '#f0c8a8', .8)), 'head', hc + Vector((.10, -hw * .475 - .028, hh / 2 - .075)), (0, .9, 0), 'band')
        if o.get('snowy'):
            R = random.Random(9); m = mat('li_snow', '#ffffff', .8)
            for s in (-1, 1): [on(rbox('sn', R.uniform(.06, .12), R.uniform(.08, .16), .04, .018, m, 3), 'chest', (s * R.uniform(.10, .24), mid.y + R.uniform(-.06, .08), neck.z + .012), (0, 0, R.uniform(-.5, .5)), 'snow') for _ in range(5)]
            [on(rbox('sn', R.uniform(.05, .11), R.uniform(.05, .11), .035, .015, m, 3), 'head', hc + Vector((R.uniform(-.17, .17), R.uniform(-.16, .14), hh / 2 + o.get('snow_z', .03))), (0, 0, R.uniform(0, 3)), 'snow') for _ in range(7)]
        if o.get('kcrown'):    # a real crown, too big
            g = gold(); z = hc.z + hh / 2; on(cyl('kc', .255, .10, g, 30, .265), 'head', (0, hc.y, z + .02)); [on(cyl('kp', .045, .17, g, 8, .004), 'head', (.262 * math.cos(a), hc.y + .262 * math.sin(a), z + .14), (0, 0, a)) for a in np.linspace(0, math.tau, 8, endpoint=False)]; [on(rbox('kj', .045, .03, .045, .014, mat('kj%d' % (i % 3), ('#e0243a', '#2a7af0', '#2fbf6a')[i % 3], .1)), 'head', (.263 * math.cos(a), hc.y + .263 * math.sin(a), z + .025), (0, 0, a + X90)) for i, a in enumerate(np.linspace(-X90, -X90 + math.tau, 9, endpoint=False))]
            er = L_('erm', '#fffaf0', .95, 24, 1.); on(rbox('er', .60, .44, .15, .07, er, 4), 'chest', (0, mid.y, neck.z - .03)); [on(rbox('es', .025, .012, .05, .005, blackm()), 'chest', (-.22 + i * .088, mid.y - .222, neck.z - .03 + (.025 if i % 2 else -.025))) for i in range(6)]
CAST.update(
    ivy=dict(name='ivy', scale=1.84, coat='#2f7fd8', trim='#ffd060', inner='#fff2d8', pants='#3a3a6a', shoes='#c8452e', hair2=('#3a1c0e', '#a8642e'), hair_kind='bob', eye='#3f9a5a', brow='#4a2614', skin='#f4c6a2', jacket='knit', name_badge='IVY', mitt=1, mood='calm', freckles=True, seed=6, per=60, weave=70, weave_k=.5),
    ivyb=dict(name='ivyb', scale=1.84, coat='#2f7fd8', trim='#ffd060', inner='#fff2d8', pants='#3a3a6a', shoes='#c8452e', hair2=('#3a1c0e', '#a8642e'), hair_kind='bob', eye='#3f9a5a', brow='#4a2614', skin='#f4c6a2', jacket='knit', mood='calm', freckles=True, seed=6, per=60, weave=70, weave_k=.5),
    pym=dict(name='pym', scale=2.34, coat='#77849a', trim='#56627a', inner='#e8e4da', pants='#4a5468', shoes='#2c2a32', hair2=('#8a8f9a', '#dfe4ec'), hair_kind='neat', eye='#6a8aa8', brow='#a8aeb8', skin='#e6c8b0', jacket='coat', clerk=1, mood='calm', freckles=False, old=True, glasses=1, seed=4, per=56, hrad=.0016),
    pymo=dict(name='pymo', scale=2.34, coat='#77849a', trim='#56627a', inner='#e8e4da', pants='#4a5468', shoes='#2c2a32', hair2=('#8a8f9a', '#dfe4ec'), hair_kind='neat', eye='#6a8aa8', brow='#a8aeb8', skin='#e6c8b0', jacket='keeper', nostrap=1, mood='teary', freckles=False, old=True, glasses=1, seed=4, per=56, hrad=.0016),
    dad=dict(name='dad', scale=2.3, coat='#c8632e', trim='#7a3418', inner='#ffe8c4', pants='#4a5a78', shoes='#4a2e20', hair2=('#3a1c0e', '#a8642e'), hair_kind='messy', eye='#3f9a5a', brow='#4a2614', skin='#eeb890', jacket='rain', scarf='#2f7f74', bandage=1, snowy=1, mood='calm', freckles=False, seed=9, per=56),
    dadm=dict(name='dadm', scale=2.3, coat='#c8632e', trim='#7a3418', inner='#ffe8c4', pants='#4a5a78', shoes='#4a2e20', hair2=('#3a1c0e', '#a8642e'), hair_kind='messy', eye='#3f9a5a', brow='#4a2614', skin='#eeb890', jacket='rain', scarf='#2f7f74', hat='beret', hat_c='#7a3418', hat_c2='#5a2410', snowy=1, snow_z=.10, mood='calm', freckles=False, seed=9, per=56),
    king=dict(name='king', scale=2.2, coat='#c81e3a', trim='#e0a63c', inner='#fff2d8', pants='#5a2a6a', shoes='#5a2a18', hair2=('#b0a8a0', '#ffffff'), beard2=('#c0b8b0', '#ffffff'), hair_kind='old', eye='#4a7ac0', brow='#efe8dc', skin='#f0b890', jacket='keeper', kcrown=1, mood='calm', freckles=False, old=True, seed=4, per=64, hrad=.0016),
    singer=dict(name='singer', scale=2.16, coat='#e83a8a', trim='#ffd060', inner='#ffe8f2', pants='#e83a8a', shoes='#ffd060', hair2=('#16100e', '#4a2c28'), hair_kind='bob', eye='#7a4ad0', brow='#1c1210', skin='#a8683f', jacket='dress', vest='#ff6ab0', mood='calm', freckles=False, seed=9, per=56))
def who(n): return need('p_' + n, lambda: Soul(CAST[n]))
def at(n, x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., **f):
    k = who(n); s = CAST[n]['scale']; k.root.scale = (s * .92, s * .92, s * 1.05) if n in ('pym', 'pymo') else (s,) * 3; stand(k, x, y, rz, clip, t, z, **f); return k
# ---------------------------------------------------------------- the Bear
BR = {}
def _bear():
    r = grp('bear'); m = L_('bearf', '#b87a42', .98, 26, 1.); m2 = L_('bearb', '#e0b47c', .98, 26, 1.); st = mat('lw_thread', '#4a2a18', .8); box(r, (.62, .46, .70), (0, 0, .42), m, .19, seg=6); box(r, (.44, .10, .46), (0, -.205, .41), m2, .05, seg=4); [box(r, (.02, .02, .07), (0, -.262, .28 + i * .09), st, .004, (0, .8, 0)) for i in range(4)]
    h = joint('bh', r, (0, 0, .78)); box(h, (.74, .58, .60), (0, 0, .28), m, .18, seg=6); box(h, (.34, .16, .24), (0, -.30, .17), m2, .07, seg=4); box(h, (.13, .07, .09), (0, -.385, .245), mat('lw_nose', '#2a1812', .3), .03, seg=3)
    e = joint('be', h, (.25, .02, .58)); box(e, (.24, .13, .24), (0, 0, .04), m, .06, seg=4); box(e, (.13, .04, .13), (0, -.06, .04), m2, .02); [box(h, (.018, .05, .018), (-.20 - .05 * i, -.02, .585), st, .003, (0, .6, 0)) for i in range(4)]; box(h, (.15, .07, .05), (-.24, .02, .575), L_('stuff', '#fff4e0', 1., 20, 1.), .02)      # one ear; where the other one was, a bit of stuffing
    P(cyl('eye', .068, .035, blackm(), 22), h, (.165, -.292, .36), (X90, 0, 0)); ball(h, (.188, -.318, .385), .016, glow('lw_gl', '#ffffff', 3.)); [box(h, (.13, .02, .022), (-.165, -.297, .36), st, .005, (0, a, 0)) for a in (.78, -.78)]      # one eye, one cross of thread
    j = joint('bj', h, (0, -.375, .105)); box(j, (.13, .03, .05), (0, 0, 0), mat('lw_mouth', '#5a1e1a', .6), .015); a = []
    for s in (-1, 1): q = joint('ba', r, (s * .30, -.02, .66)); box(q, (.20, .22, .46), (0, 0, -.19), m, .085, seg=5); box(q, (.17, .05, .12), (0, -.09, -.36), m2, .03); a.append(q)
    lg = []
    for s in (-1, 1): q = joint('bl', r, (s * .18, -.06, .14)); box(q, (.24, .46, .24), (0, -.18, 0), m, .09, seg=5); box(q, (.16, .03, .16), (0, -.42, .01), m2, .05); lg.append(q)
    ta = box(r, (.16, .16, .16), (0, .25, .2), m, .06); BR.update(h=h, j=j, a=a, l=lg, e=e); return r
def bear(p, rz=0., t=0., voice=0., s=.95, head=(0, 0, 0), arms=(0, 0), tilt=(0, 0), legs=0.):
    """the Bear: p = where he sits; voice 0..1 opens his mouth; arms = how far each one is lifted"""
    r = need('bear_', _bear); r.location = p; r.rotation_euler = Euler((tilt[0], tilt[1], rz)); r.scale = (s,) * 3; b = .03 * math.sin(t * 1.7); BR['h'].rotation_euler = (head[0] + b - .05 * voice, head[1] + .04 * math.sin(t * 1.1), head[2]); BR['j'].scale = (1 - .15 * voice, 1, .25 + 2.3 * voice); BR['e'].rotation_euler = (0, .10 * math.sin(t * 3.1) * (voice > .1), 0)
    for q, a, sg in zip(BR['a'], arms, (-1, 1)): q.rotation_euler = (-.25 - a * 1.9 + .06 * math.sin(t * 2 + sg) * (voice > .1), sg * (-.16 - .2 * a), 0)
    for q, sg in zip(BR['l'], (-1, 1)): q.rotation_euler = (legs, 0, sg * .22)
    return r
# ---------------------------------------------------------------- the knight who lost his head
KN = {}
def _knight():
    r = grp('knight'); m, m2, d = steel(), steel2(), mat('lw_dark', '#14161f', .6); box(r, (1.05, .66, 1.05), (0, 0, 1.95), m, .17, seg=5); box(r, (.90, .10, .80), (0, -.33, 1.98), m2, .10, seg=4); box(r, (.10, .06, .78), (0, -.40, 1.98), gold(), .02); [box(r, (.96 - i * .04, .62, .16), (0, 0, 1.36 - i * .13), (m2, m)[i % 2], .05) for i in range(3)]; P(cyl('kn', .27, .16, m2, 26), r, (0, 0, 2.52)); P(cyl('kn2', .22, .17, d, 26), r, (0, 0, 2.525)); P(torus(.26, .035, gold(), 28, 8), r, (0, 0, 2.60))
    for s in (-1, 1): box(r, (.36, .40, .52), (s * .25, 0, .85), m, .09, seg=4); ball(r, (s * .25, -.20, .58), .15, m2); box(r, (.34, .38, .46), (s * .25, 0, .32), m, .08, seg=4); box(r, (.36, .62, .18), (s * .25, -.10, .09), m2, .07, seg=4)
    a = []
    for s in (-1, 1): q = joint('ka', r, (s * .68, 0, 2.30)); ball(q, (0, 0, .02), (.27, .28, .24), m); box(q, (.27, .28, .50), (0, 0, -.34), m2, .08, seg=4); f = joint('kf', q, (0, 0, -.60)); ball(f, (0, 0, 0), .16, gold()); box(f, (.25, .26, .44), (0, 0, -.26), m, .08, seg=4); box(f, (.27, .28, .22), (0, 0, -.56), m2, .08, seg=4); a.append((q, f))
    KN['a'] = a; return r
def knight(x, y, rz=0., arms=((0, 0), (0, 0)), t=0.):
    r = need('knight', _knight); r.location = (x, y, .01 * math.sin(t * 2)); r.rotation_euler = (0, 0, rz); r.scale = (1.12,) * 3
    for (q, f), (u, v), s in zip(KN['a'], arms, (-1, 1)): q.rotation_euler = (-u, -s * .10, 0); f.rotation_euler = (-v, s * .25 * (v > .3), 0)
    return r
def _helm():
    r = grp('helm'); m = steel(); P(cyl('he', .34, .52, m, 34, .33), r, (0, 0, .28)); ball(r, (0, 0, .54), (.33, .33, .24), m); P(torus(.35, .03, gold(), 34, 8), r, (0, 0, .05)); v = joint('hv', r, (0, 0, .40)); box(v, (.58, .20, .17), (0, -.26, 0), steel2(), .06, seg=4); box(v, (.46, .04, .045), (0, -.365, .02), mat('lw_dark', '#14161f', .6), .01); [ball(v, (s * .11, -.385, .02), (.035, .012, .022), glow('lw_eye', '#fff4c8', 4.)) for s in (-1, 1)]; [box(r, (.02, .03, .10), (s * .09, -.33, .18), mat('lw_dark', '#14161f', .6), .005) for s in (-1, 0, 1)]
    [box(r, (.10, .15, .30), (0, .02 + i * .13, .86 - abs(i - 1) * .07), L_('plume', '#e8283a', .95, 30, 1.), .05, (-.25 - i * .32, 0, 0), seg=4) for i in range(4)]; return r
def helm(p, rot=(0, 0, 0), s=1.12): r = need('helm', _helm); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
MARB = ('#ff5a5a', '#ffb52e', '#4ad07a', '#3aa0ff', '#b06af0', '#ff8ac0', '#38d8d0', '#ffe060')
def _marbles():
    r = grp('marb'); R = random.Random(8)
    for i in range(26): ball(r, (0, 0, 0), .085, mat('mb%d' % (i % 8), MARB[i % 8], .04, 0., MARB[i % 8], .18), 'mb')
    return r
def marbles(c, t, n=26, spread=.62, roll=0.):
    r = need('marbles', _marbles); r.location = c; R = random.Random(3)
    for i, o in enumerate(r.children): a = i * 2.39996; d = .15 + spread * math.sqrt(i / 26); o.location = (d * math.cos(a) * 1.25 + roll * math.sin(t * 2 + i), d * math.sin(a) * .75, .085); o.hide_render = i >= n
    return r
# ================================================================ paper, stamps, jars
def _tag(name, lines, w, h, sizes, stamp=None, col='#f2dfb4'):
    r = grp('tag_' + name); c = card('tg', parcel(name, lines, w, h, col, sizes=sizes, stamp=stamp), w, h); P(c, r, (0, -.032, 0)); box(r, (w + .06, .05, h + .06), (0, 0, 0), paperm_(), .02); P(torus(.15, .05, brass(), 24, 8), r, (-w / 2 + .34, -.04, h / 2 - .34), (X90, 0, 0)); return r
def tag(name, p, rot=(0, 0, 0), s=1.): L = TAGS[name]; r = need('tag_' + name, lambda: _tag(name, *L)); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
RED, GRN = (196, 40, 36), (30, 130, 70)
TAGS = dict(girl=(('FOUND:', 'ONE GIRL', 'BROWN HAIR', 'BITES HER NAILS'), 5.2, 3.6, (120, 170, 100, 100)), girl2=(('FOUND:', 'ONE GIRL', 'DAY SIX'), 5.2, 3.6, (120, 170, 130)), mem=(('FOUND:', 'ONE MEMORY', "A MAN'S", 'NIGHT TRAIN'), 5.2, 3.6, (120, 128, 110, 100)),
    boy=(('FOUND:', 'ONE BOY', 'DAY 14000'), 5.2, 3.2, (130, 190, 120), None, '#d8bc84'), shelf=(('ONE RED KITE', 'DAY SEVEN'), 5.2, 3.9, (140, 110), ('SHELF', RED)), umb=(('ONE UMBRELLA', 'BLUE'), 5.2, 3.9, (128, 110), ('FOUND', GRN)), hat_=(('ONE TOP HAT', 'GREEN'), 5.2, 3.9, (140, 110), ('FOUND', GRN)), tooth=(('ONE SET OF TEETH', 'GOLD'), 5.2, 3.9, (106, 100), ('FOUND', GRN)),
    rule=(('WHAT GETS LOST', 'TOGETHER', 'STAYS TOGETHER'), 5.2, 3.6, (120, 170, 120)), shutsign=(('CLOSED.', 'EVERYBODY', 'FOUND'), 5.2, 3.8, (150, 150, 200), None, '#fff0c8'), blank=(('FOUND:', '? ? ?'), 5.2, 3.2, (130, 190)))
def _stamper(): r = grp('stamper'); box(r, (1.25, .62, .16), (0, 0, .10), mat('lw_rub', '#b8242c', .6), .03); box(r, (1.35, .72, .22), (0, 0, .28), walnut(), .06, seg=3); cone(r, (0, 0, .62), .16, .12, .5, walnut2(), 24); ball(r, (0, 0, .98), (.25, .25, .22), walnut()); P(torus(.15, .03, brass(), 24, 8), r, (0, 0, .42)); return r
def stamper(p, rot=(0, 0, 0), s=1.): r = need('stamper', _stamper); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def orbm(): return rw._firem('fire_orb')
def _halom(name, col, a, e=1.):      # soft light around a lamp: strong in the middle, nothing at the rim
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); t = N.new('ShaderNodeBsdfTransparent'); q = N.new('ShaderNodeEmission'); q.inputs[0].default_value = (*hexrgb(col), 1); q.inputs[1].default_value = e; w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .5; f = N.new('ShaderNodeMath'); f.operation = 'SUBTRACT'; f.inputs[0].default_value = 1; L.new(w.outputs['Facing'], f.inputs[1]); g = N.new('ShaderNodeMath'); g.operation = 'POWER'; L.new(f.outputs[0], g.inputs[0]); g.inputs[1].default_value = 3.6; h = N.new('ShaderNodeMath'); h.operation = 'MULTIPLY'; L.new(g.outputs[0], h.inputs[0]); h.inputs[1].default_value = a; x = N.new('ShaderNodeMixShader'); L.new(h.outputs[0], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(q.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; return m
def _orb(): r = grp('orb'); ball(r, (0, 0, 0), .15, glow('lw_orb', '#ffe08a', 5.)); ball(r, (0, 0, 0), .40, _halom('lw_h1', '#ffc848', .36, 1.4)); ball(r, (0, 0, 0), .78, _halom('lw_h2', '#ffb030', .20, 1.1)); [ball(r, (0, 0, 0), .028, glow('lw_orb2', '#fff2b0', 6.), 'sat') for _ in range(9)]; [setattr(o, 'visible_shadow', False) for o in r.children]; return r
def orb(p, t, s=1., n='orb', sp=1.):      # a memory: a small warm light with sparks going round it
    r = need('orb_' + n, _orb); r.location = V3(*p) + V3(.02 * math.sin(t * 2.3), 0, .03 * math.sin(t * 3.1)) * s; r.scale = (s * (1 + .05 * math.sin(t * 6)),) * 3
    for i, o in enumerate([o for o in r.children if o.name.startswith('sat')]): a = t * (1.4 + .13 * i) + i * 2.4; q = .38 + .10 * math.sin(i * 1.7 + t); o.location = V3(math.cos(a) * q, math.sin(a) * q, .24 * math.sin(a * 1.3 + i)) * sp
    return r
def _glassjar(key, h=1.1, R_=.46, cork=True):
    r = grp('jar' + key); g = nw.glassy('lw_jar', .04, .16); o = P(cyl('jg', R_, h, g, 40), r, (0, 0, h / 2 + .03)); o.visible_shadow = False; P(torus(R_ * .98, .025, g, 40, 8), r, (0, 0, .04)); P(cyl('jn', R_ * .80, .14, g, 36), r, (0, 0, h + .08)); P(torus(R_ * .80, .030, brass(), 36, 8), r, (0, 0, h + .05))
    l = joint('lid', r, (0, 0, h + .20)); cone(l, (0, 0, 0), R_ * .78, R_ * .84, .22, mat('li_cork', '#b8864e', .9), 30); JAR[key] = l; return r
JAR = {}
def _memjar(): r = _glassjar('mem', 1.15, .48); return r
def memjar(p, t, rz=0., s=1., lid=0., light_=1.): r = need('memjar', _memjar); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; JAR['mem'].location = (lid * .5, -lid * .1, 1.35 + lid * .55); JAR['mem'].rotation_euler = (0, lid * 1.3, 0); light_ > 0 and orb(V3(*p) + UP * (.60 * s), t, .95 * s * light_, 'mem', .72); return r
def _tuesday():      # somebody's whole Tuesday: breakfast, a window of sky, and its own small rain
    r = _glassjar('tue', 1.5, .78); w = mat('tu_w', '#fff6e0', .5); cone(r, (0, 0, .10), .72, .72, .10, mat('tu_fl', '#5ab0a8', .8), 36); box(r, (.62, .42, .05), (0, 0, .46), walnut(), .02); [box(r, (.05, .05, .32), (x, y, .30), walnut2(), .01) for x in (-.26, .26) for y in (-.16, .16)]; cone(r, (-.14, -.02, .53), .055, .065, .09, mat('tu_cup', '#e8453c', .2), 18); cone(r, (.12, -.04, .495), .10, .11, .015, w, 24); ball(r, (.12, -.04, .505), (.065, .065, .014), w); ball(r, (.12, -.04, .518), (.028, .028, .016), mat('tu_yolk', '#ffb81e', .3)); box(r, (.10, .08, .025), (-.02, .12, .50), mat('tu_toast', '#d8944a', .9), .01, (0, 0, .4)); box(r, (.20, .20, .06), (.44, .05, .30), mat('tu_ch', '#f2b84a', .6), .02); box(r, (.04, .20, .30), (.53, .05, .44), mat('tu_ch', '#f2b84a', .6), .02)
    [ball(r, (x, y, z), s, mat('tu_cl', '#8fa4c8', .9)) for x, y, z, s in ((-.22, 0, 1.22, .18), (.0, .02, 1.28, .23), (.24, 0, 1.22, .17), (.10, -.10, 1.18, .15), (-.10, .10, 1.17, .15))]; TU[:] = [box(r, (.012, .012, .10), (0, 0, 0), glow('tu_rain', '#a8d4ff', 1.6), .004) for _ in range(34)]; return r
TU = []
def tuesday(p, t, rz=0., s=1.):
    r = need('tuesday', _tuesday); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3
    for i, o in enumerate(TU): a = i * 2.39996; d = .55 * math.sqrt((i + .5) / len(TU)); o.location = (d * math.cos(a), d * math.sin(a), 1.10 - .95 * ((t * 1.3 + i * .37) % 1))
    return r
def _note(r, c, m, two=False, s=1.):
    j = joint('nt', r, c); ball(j, (-.06 * s, 0, 0), (.075 * s, .045 * s, .055 * s), m); box(j, (.018 * s, .018 * s, .26 * s), (.005 * s, 0, .13 * s), m, .004)
    if two: ball(j, (.14 * s, 0, .02 * s), (.075 * s, .045 * s, .055 * s), m); box(j, (.018 * s, .018 * s, .26 * s), (.205 * s, 0, .15 * s), m, .004); box(j, (.22 * s, .02 * s, .05 * s), (.105 * s, 0, .27 * s), m, .006, (0, -.08, 0))
    else: box(j, (.10 * s, .018 * s, .04 * s), (.05 * s, 0, .22 * s), m, .006, (0, .6, 0))
    return j
SO = []
def _song():      # half a song in a bottle
    r = grp('song'); g = nw.glassy('lw_jar', .04, .16); o = P(cyl('bo', .32, .74, g, 36), r, (0, 0, .40)); o.visible_shadow = False; P(cyl('bo2', .32, .28, g, 36, .11), r, (0, 0, .91)); P(cyl('bo3', .11, .30, g, 24), r, (0, 0, 1.19)); P(torus(.115, .028, brass(), 24, 8), r, (0, 0, 1.32)); l = joint('ck', r, (0, 0, 1.40)); cone(l, (0, 0, 0), .095, .11, .18, mat('li_cork', '#b8864e', .9), 20); JAR['song'] = l; SO[:] = [_note(r, (0, 0, 0), glow('so%d' % (i % 3), ('#6ad8ff', '#ff8ac8', '#ffd868')[i % 3], 2.6), i % 2 == 0, .8) for i in range(5)]; return r
def song(p, t, rz=0., s=1., lid=0., out=0.):
    """out 0..1: the notes rise out of the bottle and fly around"""
    r = need('song', _song); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; JAR['song'].location = (lid * .4, 0, 1.40 + lid * .45); JAR['song'].rotation_euler = (0, lid * 1.4, 0)
    for i, o in enumerate(SO):
        a = t * 1.5 + i * 1.257; c = V3(.15 * math.cos(a), .13 * math.sin(a), .25 + .10 * i + .05 * math.sin(t * 2.6 + i)); u = ease(max(0, min(1, out * 1.6 - i * .13))); f = V3(1.0 * math.cos(a * .7) * (.5 + .2 * i), -.3 + .5 * math.sin(a * .7), 1.7 + .36 * i); o.location = c.lerp(f, u); o.rotation_euler = (0, .25 * math.sin(t * 3 + i), 0); o.scale = (1 + 1.2 * u,) * 3
    return r
def _voicejar(): r = _glassjar('voice', .9, .36); return r
def voicejar(p, t, lid=0., s=1.): r = need('voicejar', _voicejar); r.location = p; r.scale = (s,) * 3; JAR['voice'].location = (lid * .45, -lid * .15, 1.10 + lid * .5); JAR['voice'].rotation_euler = (0, lid * 1.4, 0); return r
def notes(p, t, lt, n=12, s=1.3, spread=1.6):      # notes flying out of an open jar
    r = need('notes', lambda: (lambda g: ([_note(g, (0, 0, 0), glow('so%d' % (i % 3), ('#6ad8ff', '#ff8ac8', '#ffd868')[i % 3], 2.6), i % 2 == 0, 1.) for i in range(16)], g)[1])(grp('notes'))); r.location = p
    for i, o in enumerate([o for o in r.children if o.name.startswith('nt')]): u = lt * 1.5 - i * .07; v = max(0, min(1, u / 1.3)); a = i * 2.4; o.location = (spread * v * math.cos(a), -.5 * v + .3 * math.sin(a) * v, 2.6 * v ** .8 + .2 * math.sin(t * 5 + i)); o.scale = (s * min(1, v * 4),) * 3; o.rotation_euler = (0, .4 * math.sin(t * 6 + i), 0); [setattr(q, 'hide_render', u <= 0 or i >= n) for q in o.children_recursive]
    return r
# ---------------------------------------------------------------- the case: exactly her size
def round_pts(p, n=2):      # cut the corners off a flat outline
    for _ in range(n): p = [q for a, b in zip(p, p[1:] + p[:1]) for q in ((a[0] * .8 + b[0] * .2, a[1] * .8 + b[1] * .2), (a[0] * .2 + b[0] * .8, a[1] * .2 + b[1] * .8))]
    return p
def plate_with_hole(outer, hole, depth, m, bev=.03):
    c = bpy.data.curves.new('plate', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = depth; c.bevel_depth = bev; c.bevel_resolution = 3
    for pts in (outer, hole):
        sp = c.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for q, a in zip(sp.points, pts): q.co = (a[0], a[1], 0, 1)
        sp.use_cyclic_u = True
    c.materials.append(m); o = bpy.data.objects.new('plate', c); sc.collection.objects.link(o); o.rotation_euler = (X90, 0, 0); return o
GIRL = [(.06, .30), (.50, .30), (.50, 1.06), (.56, .98), (.88, .98), (.88, 2.16), (.30, 2.22), (.30, 2.30), (.66, 2.30), (.66, 3.30), (.54, 3.46)]; GIRL = [(.06, 1.0)] + GIRL + [(-x, z) for x, z in reversed(GIRL)] + [(-.06, 1.0)]
def _case():
    r = grp('case'); W_, H_, D_ = 2.5, 4.0, .95; m, v = mat('cs_out', '#9c4430', .42), L_('cs_vel', '#3f6be0', .98, 40, 1.)
    box(r, (W_, .12, H_), (0, D_ / 2, H_ / 2), m, .05); [box(r, (.14, D_, H_), (s * W_ / 2, 0, H_ / 2), m, .05) for s in (-1, 1)]; [box(r, (W_, D_, .14), (0, 0, z), m, .05) for z in (.07, H_ - .07)]; [box(r, (.22, .24, .22), (sx * W_ / 2, sy * D_ / 2, z), brass(), .05) for sx in (-1, 1) for sy in (-1, 1) for z in (.10, H_ - .10)]
    w = W_ / 2 - .10; o = plate_with_hole([(-w, .16), (w, .16), (w, H_ - .16), (-w, H_ - .16)], round_pts(GIRL), .24, v, .045); o.parent = r; o.location = (0, .06, 0)
    box(r, (W_ - .2, .04, H_ - .2), (0, D_ / 2 - .08, H_ / 2), L_('cs_deep', '#16245c', .98, 40, .8), .0)
    l = joint('clid', r, (-W_ / 2 - .05, -D_ / 2, 0)); box(l, (.12 + W_, .16, H_), (W_ / 2, -.10, H_ / 2), m, .05); [box(l, (W_ * .9, .03, .12), (W_ / 2, -.19, z), walnut2(), .01) for z in (.9, 3.1)]; [box(l, (.20, .06, .30), (W_ - .12, -.20, z), brass(), .03) for z in (1.2, 2.8)]; box(l, (W_ * .9, .05, H_ * .94), (W_ / 2, .0, H_ / 2), v, .02); CS[:] = [l]; return r
CS = []
def case(x=0., y=3., rz=0., open_=1., mitten=True):
    r = need('case', _case); r.location = (x, y, 0); r.rotation_euler = (0, 0, rz); CS[0].rotation_euler = (0, 0, -2.05 * open_)
    if mitten: q = need('casemit', lambda: _mitten()); q.matrix_world = r.matrix_basis @ T(V3(.74, .10, 1.42)); q.scale = (1.5,) * 3
    return r
def mitten(p, rot=(0, 0, 0), s=1.5): q = need('mitprop', lambda: _mitten()); q.location = p; q.rotation_euler = rot; q.scale = (s,) * 3; return q
def mitten2(p, rot=(0, 0, 0), s=1.5): q = need('mitprop2', lambda: _mitten()); q.location = p; q.rotation_euler = rot; q.scale = (s,) * 3; return q
def _backroom():
    r = grp('backroom'); R = random.Random(21); m = mat('bk_w', '#4a6a78', .85); box(r, (12, .3, 9), (0, 4.6, 4.5), m, .02); [box(r, (.3, 12, 9), (s * 5.2, 0, 4.5), m, .02) for s in (-1, 1)]; P(_plane(mat('bk_f', '#8a5a3a', .7), 30), r, (0, 0, 0)); [box(r, (.06, 12, .02), (x, 0, .01), mat('bk_f2', '#5a3520', .8), .0) for x in np.linspace(-5, 5, 13)]
    for x0, n in ((-3.6, 3), (3.5, 3)):
        for i in range(n):
            z = 0
            for l in range(3 - i % 2): w, h = R.uniform(1.1, 1.6), R.uniform(.8, 1.3); j = joint('bx', r, (x0 + R.uniform(-.2, .2), 3.3 - i * 1.6, z)); j.rotation_euler = (0, 0, R.uniform(-.2, .2)); j.scale = (w, 1.3, h); i_box(j, (0, 0, 0), R); z += h * .74
    for i in range(9): a = R.choice((i_umb, i_boot, i_case, i_lampj, i_trump, i_globe, i_teddy, i_books)); j = joint('it', r, (R.choice((-2.3, 2.3)) + R.uniform(-.4, .4), R.uniform(-.5, 3.6), 0)); j.scale = (1.2,) * 3; j.rotation_euler = (0, 0, R.uniform(-.6, .6)); a(j, (0, 0, 0), R)
    [nw.P(curve([(x0, 0, 0), (x0 * .5, .0, -.35), (0, 0, -.9)], .012, mat('bk_web', '#d8e0e8', .9)), r, (s * 4.9, 4.3, 8.6)) for s in (-1, 1) for x0 in (-s * 1.2, -s * .7)]; return r
def backroom(k=.75): need('backroom', _backroom); look('lback', k)
def _bed():      # Mr Pym's folding bed
    r = grp('fbed'); [box(r, (.07, 3.4, .07), (s * .62, 0, .62), steel(), .02) for s in (-1, 1)]; [P(cyl('bl', .035, .95, steel(), 10), r, (s * .62, y, .32), (.55 * q, 0, 0)) for s in (-1, 1) for y in (-1.3, 1.3) for q in (-1, 1)]; box(r, (1.2, 3.3, .18), (0, 0, .74), mat('fb_m', '#e8e0cc', .9), .08, seg=3); box(r, (1.28, 2.1, .12), (0, -.55, .86), L_('fb_b', '#77849a', .95, 50, .7), .06, seg=3); box(r, (.95, .55, .20), (0, 1.25, .92), mat('fb_p', '#ffffff', .9), .09, seg=4); box(r, (.5, .5, .55), (1.05, 1.1, .28), walnut(), .04); i_lampj(r, (1.05, 1.1, .56), random.Random(1)); return r
def fbed(x, y, rz=0.): r = need('fbed', _bed); r.location = (x, y, 0); r.rotation_euler = (0, 0, rz); return r
def _ledger(): r = grp('ledger'); [box(r, (1.7, .14, 2.3), (s * .86, 0, 0), paperm_(), .05, (0, 0, s * .06)) for s in (-1, 1)]; box(r, (3.6, .10, 2.5), (0, .10, 0), mat('ld_c', '#7a2230', .6), .04); R = random.Random(2); ink = mat('ld_i', '#3a3a5a', .8); [box(r, (R.uniform(.7, 1.3), .012, .035), (s * .86, -.085 - .0, .95 - i * .17), ink, .002, (0, 0, s * .06)) for s in (-1,) for i in range(12)]; c = card('rl', parcel('ruleb', ('RULE 9', 'WHAT GETS LOST', 'TOGETHER', 'STAYS TOGETHER'), 3.2, 4.4, '#f4e6c4', sizes=(80, 56, 76, 56)), 1.55, 2.13); P(c, r, (.86, -.088, 0), (0, 0, .06)); return r
def ledger(p, rot=(0, 0, 0), s=1.): r = need('ledger', _ledger); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _shelfsign(): r = grp('ivy_sign'); box(r, (2.9, .14, 1.15), (0, 0, 0), walnut2(), .08, seg=3); box(r, (2.66, .10, .92), (0, -.06, 0), brass(), .05, seg=3); _letters(r, 'IV \u00b7 Y', (0, -.13, -.01), .72, mat('sg_i', '#2a140c', .5)); [P(cyl('sc', .05, .03, walnut2(), 14), r, (s * 1.2, -.12, z), (X90, 0, 0)) for s in (-1, 1) for z in (-.34, .34)]; return r
def shelfsign(p, rot=(0, 0, 0), s=1.): r = need('ivysign', _shelfsign); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _lantern(): r = grp('lantern'); cone(r, (0, 0, .05), .24, .24, .10, brass(), 24); cone(r, (0, 0, .36), .20, .20, .50, nw.glassy('lw_jar', .04, .16), 24); [cone(r, (.20 * math.cos(a), .20 * math.sin(a), .36), .015, .015, .52, brass(), 6) for a in (0, X90, PI, -X90)]; cone(r, (0, 0, .68), .25, .07, .16, brass(), 24); P(torus(.17, .018, brass(), 24, 6), r, (0, 0, .88), (X90, 0, 0)); o = P(rw.drop('lnf', .17, .34, 'fire_ln'), r, (0, 0, .14)); LNF[:] = [o]; l = bpy.data.lights.new('lnl', 'POINT'); l.energy = 60; l.color = hexrgb('#ffb454'); l.shadow_soft_size = .15; q = bpy.data.objects.new('lnl', l); sc.collection.objects.link(q); P(q, r, (0, 0, .36)); q.visible_glossy = False; LNF.append(l); return r
LNF = []
def lantern(p, t, s=1., rot=(0, 0, 0), e=60): r = need('lantern', _lantern); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; rw.lick(LNF[0], t, .7); LNF[1].energy = e * (1 + .08 * math.sin(t * 17)); return r
# ================================================================ past the keys, past the kites
def _keyone(r, c, s, m): j = joint('key', r, c); P(torus(.13 * s, .035 * s, m, 20, 8), j, (0, 0, -.13 * s), (X90, 0, 0)); box(j, (.055 * s, .05 * s, .52 * s), (0, 0, -.50 * s), m, .012); [box(j, (.13 * s, .05 * s, .06 * s), (.08 * s, 0, z * s), m, .01) for z in (-.60, -.71)]; box(j, (.008, .008, 6.), (0, 0, 3.), mat('lw_string', '#fff0c8', .8), .001); return j
KY, KT = [], []
def _keys():
    r = grp('keys'); R = random.Random(5); KY[:] = [(_keyone(r, (R.uniform(-2.7, 2.7), R.uniform(0, 22), R.uniform(3.4, 7.0)), R.uniform(.9, 2.2), (brass(), steel(), gold2())[i % 3]), R.uniform(0, 6)) for i in range(64)]; return r
def keys(t, y=0.): r = need('keyset', _keys); r.location = (0, y, 0); [setattr(j, 'rotation_euler', (.05 * math.sin(t * 2 + p), .07 * math.sin(t * 1.6 + p), p)) for j, p in KY]; return r
def _kite(r, c, s, c1, c2, rot):
    j = joint('kite', r, c); j.rotation_euler = rot; j.scale = (s,) * 3; m, m2 = mat('kt' + c1[1:], c1, .6), mat('kt' + c2[1:], c2, .6)
    for a, b, q in (((0, .9), (.62, .12), m), ((.62, .12), (0, -1.0), m2), ((0, -1.0), (-.62, .12), m), ((-.62, .12), (0, .9), m2)): me = bpy.data.meshes.new('kq'); me.from_pydata([(0, -.06, .12), (a[0], 0, a[1]), (b[0], 0, b[1])], [], [(0, 1, 2)]); me.materials.append(q); o = bpy.data.objects.new('kq', me); sc.collection.objects.link(o); P(o, j, (0, 0, 0))
    box(j, (.03, .03, 1.9), (0, .02, -.05), walnut2(), .005); box(j, (1.24, .03, .03), (0, .02, .12), walnut2(), .005); tl = [box(j, (.20, .03, .10), (0, 0, 0), (m, m2)[i % 2], .02) for i in range(7)]; return j, tl
def _kites(): r = grp('kites'); R = random.Random(12); KT[:] = [(*_kite(r, (R.uniform(-2.3, 2.3), 1.5 + i * 2.3, R.uniform(4.0, 6.4)), R.uniform(.9, 1.5), PAL[(i * 3) % 8], PAL[(i * 3 + 2) % 8 if i % 4 else 8], (R.uniform(-.5, -.2), R.uniform(-.6, .6), 0)), R.uniform(0, 6)) for i in range(10)]; return r
def kites(t, y=0.):
    r = need('kiteset', _kites); r.location = (0, y, 0)
    for j, tl, p in KT:
        z0 = j.get('z0') or j.location.z; j['z0'] = z0; j.location.z = z0 + .25 * math.sin(t * 1.3 + p); j.rotation_euler.y = .35 * math.sin(t * .9 + p)
        for i, o in enumerate(tl): o.location = (.14 * math.sin(t * 5 - i * .9 + p), .02 + i * .05, -1.15 - i * .22); o.rotation_euler = (0, .5 * math.sin(t * 5 - i * .9 + p), 0)
    return r
# ================================================================ the night train (runs along y, nose towards -y)
TR = {}
def _train(n=5):
    r = grp('train'); red, navy, crm = mat('tn_red', '#c8282e', .22), mat('tn_navy', '#1c2c60', .3), mat('tn_crm', '#ffe9bc', .35); win = glow('tn_win', '#ffcf70', 2.4); dk = mat('tn_dk', '#1c1a26', .5)
    L = 7.4; TR['doors'] = []
    for c in range(n):
        y = 4.2 + c * (L + .5); box(r, (2.7, L, 2.5), (0, y, 2.15), red, .28, seg=5); box(r, (2.74, L * .985, .16), (0, y, 1.50), crm, .04); box(r, (2.5, L * .98, .42), (0, y, 3.42), navy, .18, seg=4); box(r, (2.3, L * .9, .5), (0, y, .72), dk, .06); [P(cyl('wl', .38, 2.5, dk, 26), r, (0, y + q * L * .32, .42), (0, X90, 0)) for q in (-1, 1)]; [P(cyl('wl2', .24, 2.56, brass(), 22), r, (0, y + q * L * .32, .42), (0, X90, 0)) for q in (-1, 1)]; c and box(r, (1.2, .7, 1.7), (0, y - L / 2 - .25, 1.9), dk, .06)
        for s in (-1, 1):
            for i in range(5):
                if i == 2: continue
                yy = y + (i - 2) * 1.28; box(r, (.06, .92, .98), (s * 1.345, yy, 2.42), crm, .10, seg=4); box(r, (.06, .74, .80), (s * 1.365, yy, 2.42), win, .08, seg=4); box(r, (.07, .04, .8), (s * 1.375, yy, 2.42), crm, .0)
            box(r, (.05, 1.02, 2.0), (s * 1.345, y, 2.0), glow('tn_in', '#ffdf98', 2.2), .05); d = joint('dr', r, (s * 1.37, y, 2.0)); [box(d, (.06, .50, 2.0), (0, q * .25, 0), red, .04) for q in (-1, 1)]; [box(d, (.07, .30, .62), (0, q * .25, .42), win, .05) for q in (-1, 1)]; s < 0 and TR['doors'].append(d)
        ht = joint('ht', r, (0, y, 3.62)); box(ht, (1.2, 1.5, .12), (0, 0, 0), brass(), .04)
    y = .42; box(r, (2.5, 1.3, 2.3), (0, y, 2.05), red, .5, seg=6); box(r, (2.2, 1.0, .45), (0, y + .1, 3.30), navy, .18, seg=4); [box(r, (.82, .10, .66), (s * .52, -.20, 2.66), glow('tn_win2', '#ffe2a0', 1.6), .12, seg=4) for s in (-1, 1)]; P(cyl('lp1', .50, .34, brass(), 36), r, (0, -.30, 1.66), (X90, 0, 0)); P(cyl('lp2', .41, .06, glow('tn_lamp', '#fff0b8', 9.), 36), r, (0, -.49, 1.66), (X90, 0, 0)); [P(cyl('lp3', .17, .2, brass(), 24), r, (s * .86, -.22, 1.10), (X90, 0, 0)) for s in (-1, 1)]; [P(cyl('lp4', .13, .05, glow('tn_lamp', '#fff0b8', 9.), 24), r, (s * .86, -.34, 1.10), (X90, 0, 0)) for s in (-1, 1)]; box(r, (2.3, .5, .4), (0, -.1, .55), steel2(), .10, seg=4); [box(r, (.08, .5, .42), (x, -.32, .42), steel(), .02, (.5, 0, 0)) for x in np.linspace(-1, 1, 9)]; box(r, (1.7, .08, .30), (0, -.22, 3.20), mat('lw_sign', '#12303e', .5), .05); _letters(r, 'NIGHT TRAIN', (0, -.28, 3.20), .22, glow('lw_sign_l', '#ffd070', 2.6)); h = ball(r, (0, -.8, 1.66), 1.5, _halom('tn_h', '#ffe0a0', .55, 1.6)); h.visible_shadow = False; return r
def train(x, y, z=0., doors=0., t=0.):
    r = need('train', _train); r.location = (x, y, z + .02 * math.sin(t * 31)); r.rotation_euler = (0, .004 * math.sin(t * 23), 0)
    for d in TR['doors']: a, b = d.children[0], d.children[1]; [setattr(o.location, 'y', (-1 if 'y' and i % 2 == 0 else 1) * (.25 + .48 * doors)) for i, o in enumerate(d.children)]
    return r
def _rails(): r = grp('rails'); [box(r, (.12, 120, .16), (s * .9, 20, .10), steel(), .03) for s in (-1, 1)]; [box(r, (2.5, .34, .10), (0, y, .04), walnut2(), .03) for y in np.arange(-20, 70, 1.1)]; return r
def rails(x=0., z=0.): r = need('rails', _rails); r.location = (x, 0, z); return r
def _umbs():
    r = grp('umbs'); R = random.Random(31); U = []
    for i in range(34):
        j = joint('u', r, (0, 0, 0)); m, m2 = mat('uo%d' % (i % 9), PAL[i % 9], .45), mat('uo%d' % ((i + 4) % 9), PAL[(i + 4) % 9], .45); k = i % 5
        if k < 3:      # open umbrellas: eight panels
            n = 10; V = [(0, 0, .46)] + [(.80 * math.cos(a) * q, .80 * math.sin(a) * q, h) for q, h in ((.5, .36), (1., .02)) for a in np.linspace(0, math.tau, n, endpoint=False)]; F2 = [(0, 1 + a, 1 + (a + 1) % n) for a in range(n)] + [(1 + a, 1 + n + a, 1 + n + (a + 1) % n, 1 + (a + 1) % n) for a in range(n)]; me = bpy.data.meshes.new('um'); me.from_pydata(V, [], F2); me.materials.append(m); me.materials.append(m2)
            for p in me.polygons: p.material_index = (p.index % n) % 2
            o = bpy.data.objects.new('um', me); sc.collection.objects.link(o); P(o, j, (0, 0, 0)); cone(j, (0, 0, -.10), .018, .018, 1.25, steel(), 8); P(torus(.08, .024, walnut(), 14, 6, ), j, (.08, 0, -.72), (X90, 0, 0)); cone(j, (0, 0, .52), .02, .0, .12, brass(), 8)
        elif k == 3: i_boot(j, (0, 0, -.3), R)
        else: [i_hat, i_ball, i_teddy, i_case][i % 4](j, (0, 0, -.3), R)
        U.append((j, R.uniform(-2.6, 2.6), R.uniform(-3, 16), R.uniform(0, 1), R.uniform(0, 6), 1.5 if k < 3 else 3.2)); UM[:] = U
    return r
UM = []
def umbrellas(t, lt, y=0., top=9.5, v=1.):      # they rain out of the train, turning slowly
    need('umbs', _umbs)
    for j, x, yy, ph, a, sp in UM:
        z = top - ((lt * sp * v + ph * top) % (top + 1.)); z = top * (1 - ph) + top * .8 - lt * sp * 1.6 * v; z = z if z > -.4 else -9; j.location = (x + .3 * math.sin(t * 1.3 + a), y + yy, z); j.rotation_euler = (.35 * math.sin(t * 1.7 + a), .35 * math.cos(t * 1.4 + a), t * .8 + a); j.scale = (1.15,) * 3
# ================================================================ the station in the snow
snow_ = lambda: mat('st_snow', '#f4f8ff', .75)
def _pine(r, x, y, s, R): cone(r, (x, y, .4 * s), .14 * s, .12 * s, .9 * s, walnut2(), 8); [(cone(r, (x, y, (1.0 + i * .72) * s), (1.05 - i * .24) * s, .10 * s, 1.1 * s, mat('st_pine', '#2a6a6a', .85), 9), cone(r, (x, y, (1.16 + i * .72) * s), (.86 - i * .22) * s, .06 * s, .86 * s, snow_(), 9)) for i in range(3)]
def _station():
    r = grp('station'); R = random.Random(9); P(_plane(snow_(), 90), r, (0, 0, -1.25)); box(r, (11.6, 70, 1.3), (-4.4, 14, -.65), mat('st_br', '#9a5a48', .8), .04); box(r, (11.8, 70, .12), (-4.4, 14, .0), mat('st_pl', '#c8d0e4', .55), .04); box(r, (.5, 70, .05), (.85, 14, .065), mat('st_y', '#ffc83a', .6), .01)
    for i in range(46): ball(r, (R.uniform(-9, .2), R.uniform(-8, 40), .04), (R.uniform(.4, 1.3), R.uniform(.4, 1.3), R.uniform(.06, .16)), snow_())
    for y in (-1.5, 7.5, 16.5, 25.5):      # lamp posts
        cone(r, (-3.0, y, 2.6), .07, .07, 5.2, mat('st_ir', '#1e2638', .5, .5), 12); box(r, (.60, .60, .74), (-3.0, y, 5.5), glow('st_lamp', '#ffdc90', 3.4), .09, seg=3); box(r, (.84, .84, .14), (-3.0, y, 5.95), mat('st_ir', '#1e2638', .5, .5), .04); ball(r, (-3.0, y, 6.06), (.42, .42, .16), snow_()); q = ball(r, (-3.0, y, 5.5), 1.25, _halom('st_h', '#ffcf80', .35, 1.2)); q.visible_shadow = False; l = bpy.data.lights.new('stl', 'POINT'); l.energy = 420; l.color = hexrgb('#ffcf8a'); l.shadow_soft_size = .4; o = bpy.data.objects.new('stl', l); sc.collection.objects.link(o); P(o, r, (-3.0, y, 5.0)); o.visible_glossy = False
    b = mat('st_wall', '#e8b46a', .8); box(r, (4.2, 13, 5.2), (-7.9, 12, 2.6), b, .05); rw.prism(r, (-7.9, 12, 5.2), 13, 4.2, 2.3, mat('st_roof', '#4a5a8a', .7)); rw.prism(r, (-7.9, 12, 5.36), 13.1, 4.4, 2.4, snow_()); [(box(r, (.1, 1.5, 1.9), (-5.78, y, 2.7), glow('tn_win', '#ffcf70', 2.4), .04), box(r, (.14, 1.7, .14), (-5.76, y, 1.68), walnut(), .03), box(r, (.14, .10, 1.9), (-5.74, y, 2.7), walnut(), .02)) for y in (7.4, 10.4, 13.6, 16.6)]; box(r, (.2, 4.6, 1.0), (-5.70, 12, 4.55), navy_(), .05); t = text('SNOW HILL', .62, glow('lw_sign_l', '#ffd070', 2.6), .02); P(t, r, (-5.58, 12, 4.55), (X90, 0, X90))
    for y in (3.2, 20.): box(r, (.8, 2.4, .12), (-4.2, y, .95), walnut(), .04); box(r, (.12, 2.4, .9), (-4.6, y, 1.5), walnut(), .04); [box(r, (.7, .14, .9), (-4.2, y + q, .45), mat('st_ir', '#1e2638', .5, .5), .03) for q in (-1, 1)]; ball(r, (-4.2, y, 1.03), (.45, 1.1, .10), snow_())
    for i in range(40): x = R.uniform(7.5, 24); _pine(r, x, R.uniform(-6, 52), R.uniform(1.2, 2.3), R)
    [ball(r, (x, y, -2.), s, snow_()) for x, y, s in ((16, 30, (12, 20, 5)), (24, 4, (11, 16, 6)), (4, 62, (26, 10, 8)))]; ic = card('ice', mat('st_ice', '#a8d8f8', .03), 1.9, 1.5); P(ic, r, (-.05, .4, .072), (-X90, 0, 0)); return r
navy_ = lambda: mat('tn_navy', '#1c2c60', .3)
FL_ = []
def _flakes(): r = grp('flakes'); R = random.Random(17); FL_[:] = [(ball(r, (0, 0, 0), R.uniform(.022, .060), glow('st_fl', '#ffffff', .9)), V3(R.uniform(-5.5, 6.5), R.uniform(-9, 14), R.uniform(0, 9)), R.uniform(0, 6), R.uniform(.8, 1.5)) for _ in range(190)]; [setattr(o[0], 'visible_shadow', False) for o in FL_]; return r
def flakes(t, c=(0, 0, 0), v=1.1): r = need('flakes', _flakes); r.location = c; [setattr(o, 'location', (p.x + .35 * math.sin(t * .9 + q), p.y + .2 * math.cos(t * .7 + q), (p.z - v * s_ * t) % 9)) for o, p, q, s_ in FL_]; return r
_camF, FLS = cam_at, {}
def cam_at(c, *a, **k):      # a snowflake shrinks away before it gets close to the lens (one became a big white ball)
    _camF(c, *a, **k); g = REG.get('flakes'); o0 = g[0].location if g else None
    for o, *_ in (FL_ if g else ()): b = FLS.setdefault(o.name, tuple(o.scale)); d = (o0 + o.location - c.location).length; q = max(.001, min(1, (d - 2.6) / 1.9)); o.scale = tuple(x * q for x in b)
def station(k=1., w='lsnow', t=0., snow=True): need('station', _station); rails(3.0, -1.2); look(w, k); snow and flakes(t)
# ================================================================ small things for Part 1
def _teeth():
    r = grp('teeth'); g, w = mat('te_g', '#f06a7a', .25), mat('te_w', '#fffaf0', .15); TE.clear()
    for i in range(7):
        j = joint('te', r, ((i % 3 - 1) * 1.15 + (.2 if i > 2 else 0), (i // 3) * 1.1, 0)); up = joint('up', j, (0, .30, .36)); lo = joint('lo', j, (0, 0, .16))
        for q, zz in ((up, -1), (lo, 1)):
            box(q, (.86, .60, .17), (0, -.30 if q is up else 0, 0), g, .08, seg=4); [box(q, (.13, .13, .17), ((x - 2.5) * .145, (-.30 if q is up else 0) - .245 + .05 * abs(x - 2.5) * .5, zz * .13), w, .035) for x in range(6)]
        box(j, (.20, .30, .12), (-.22, -.05, .03), mat('te_f', '#ffc83a', .4), .05); box(j, (.20, .30, .12), (.22, -.05, .03), mat('te_f', '#ffc83a', .4), .05); k = joint('kk', j, (.50, .05, .22)); P(torus(.11, .03, brass(), 16, 6), k, (.10, 0, 0), (X90, 0, 0)); TE.append((j, up, k))
    return r
TE = []
def teeth(p, t, s=1.):
    r = need('teeth', _teeth); r.location = p; r.scale = (s,) * 3
    for i, (j, u, k) in enumerate(TE): q = abs(math.sin(t * 11 + i * 1.3)); u.rotation_euler = (-.62 * q, 0, 0); j.location.z = .10 * abs(math.sin(t * 9 + i * 2.1)); j.rotation_euler = (0, 0, .28 * math.sin(t * 3 + i * 2)); k.rotation_euler = (t * 9 + i, 0, 0)
    return r
def _sock(r, c, c1, c2, s, rz):
    j = joint('so', r, c); j.rotation_euler = (0, 0, rz); j.scale = (s,) * 3; m, m2 = L_('so' + c1[1:], c1, .95, 40, .8), L_('so' + c2[1:], c2, .95, 40, .8); box(j, (.40, .24, .92), (0, 0, -.42), m, .11, seg=4); box(j, (.42, .26, .18), (0, 0, .0), m2, .06, seg=3); [box(j, (.41, .25, .09), (0, 0, -.28 - i * .22), m2, .03) for i in range(2)]; box(j, (.66, .25, .34), (.15, 0, -.92), m, .13, seg=4); box(j, (.18, .26, .30), (.42, 0, -.92), m2, .11, seg=4); box(j, (.07, .10, .22), (0, -.12, .16), walnut(), .02); return j
SK_ = []
def _socks():
    r = grp('socks'); box(r, (10, .3, 14), (0, .5, 7), teal(), .02); SK_.clear()
    for l in range(7): box(r, (10, .10, .10), (0, .22, 1.25 + l * 1.62), brass(), .03); [SK_.append((_sock(r, (-4.2 + i * 1.05 + (.5 if l % 2 else 0), .05, 1.15 + l * 1.62), PAL[(i * 3 + l * 2) % 9], PAL[(i * 5 + l + 4) % 9], .98, 0), i * 1.7 + l)) for i in range(9)]
    return r
def socks(t): r = need('socks', _socks); [setattr(j, 'rotation_euler', (0, .09 * math.sin(t * 2.2 + p), .10 * math.sin(t * 1.3 + p))) for j, p in SK_]; return r
def _broom(): r = grp('broom'); cone(r, (0, 0, 1.3), .045, .045, 2.9, mat('br_h', '#d8a060', .5), 10); box(r, (.72, .26, .20), (0, 0, -.18), mat('br_b', '#c8452e', .5), .05); [box(r, (.10, .20, .52), ((i - 3) * .11, 0, -.50), mat('br_s', '#e8c070', .9), .02, (0, (i - 3) * .07, 0)) for i in range(7)]; return r
def broom(p, rot=(0, 0, 0), s=1.): r = need('broom', _broom); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _ejar(key, word): r = _glassjar(key, 1.25, .52); box(r, (.86, .05, .40), (0, -.53, .58), paperm_(), .02); P(text(word, .215 * min(1, 7.6 / len(word)), mat('lw_bt', '#2a1810', .6), .004), r, (0, -.562, .58), (X90, 0, 0)); return r
def ejar(key, word, p, s=1., rz=0.): r = need('ej' + key, lambda: _ejar('e' + key, word)); r.location = p; r.scale = (s,) * 3; r.rotation_euler = (0, 0, rz); JAR['e' + key].location = (0, 0, 1.45); return r
def plank(z=1.0, y=0., d=2.4): r = need('plank', lambda: box(grp('plank'), (9, 2.4, .22), (0, 0, -.11), walnut(), .05, seg=3).parent); r.location = (0, y, z); r.scale = (1, d / 2.4, 1); return r
def shards(c, lt, n='sh', col='#ffe9a8', e=3.): need('shd' + n, lambda: Burst(glow('shm' + n, col, e), 44, 5, (.03, .11))).set(c, max(0, lt), 4.2, 6.5, 0)
def dustm(c=(0, 0, 2.5), t=0., s=(3.5, 2.5, 4.5), size=.022): motes('dust', 'amber').set(c, s, t, size, .03)
# ================================================================ Parts 2 and 3
def _shelfwall(seed, gap, free):      # a stretch of shelf seen from the front; gap = one place as high as a girl; free = (x0, x1) kept empty on the eye-level board
    r = grp('sw%d' % seed); R = random.Random(seed); W_ = 9.; box(r, (W_, .12, 12), (0, 2.9, 6), teal2(), .01); [box(r, (.16, 1.9, 12), (s * x, 2.0, 6), walnut(), .05) for s in (-1, 1) for x in (1.15, 4.4)]
    for z in (.08, 3.95, 5.9, 7.85, 9.8): box(r, (W_, 1.9, .14), (0, 2.0, z), walnut(), .03); box(r, (W_, .10, .24), (0, 1.05, z), walnut2(), .03)
    if gap: [box(r, (3.2, 1.9, .14), (s * 2.78, 2.0, 2.05), walnut(), .03) for s in (-1, 1)]; [box(r, (3.2, .10, .24), (s * 2.78, 1.05, 2.05), walnut2(), .03) for s in (-1, 1)]
    else: box(r, (W_, 1.9, .14), (0, 2.0, 2.05), walnut(), .03); box(r, (W_, .10, .24), (0, 1.05, 2.05), walnut2(), .03)
    for z in (.16, 2.13, 4.03, 5.98, 7.93):
        for x in np.arange(-4., 4.01, 1.0):
            if gap and abs(x) < 1.2 and z < 3.9 or z == 2.13 and any(a < x < b for a, b in free): continue
            j = joint('it', r, (x + R.uniform(-.1, .1), 1.75, z)); j.scale = (R.uniform(1.0, 1.25),) * 3; j.rotation_euler = (0, 0, R.uniform(-.3, .3)); ITEMS[R.randrange(len(ITEMS))](j, (0, 0, 0), R)
    return r
WALLS = dict(ivy=(44, True, ()), ivy2=(44, True, ((-2.5, -1.2), (1.2, 2.5))), bear=(71, False, ((-1.6, 1.6),)))
def shelfwall(n): return need('sw_' + n, lambda: _shelfwall(*WALLS[n]))
def hug(k, t, voice=0., s=.60, head=(0, 0, 0), arms=(0, 0), side=0., up=1.02, out=.44):      # she carries the Bear in front of her, in both arms
    b = hs(k); z = k.root.rotation_euler.z; f, g = fwd(z), rgt(z); p = V3(b.x, b.y, k.root.location.z) + f * out + UP * up + g * side; r = bear(p, z, t, voice, s, head, arms, tilt=(.08, 0), legs=-.5); reach(k, 'L', p + UP * .34 + f * .20 - g * .28, (.9, -.2, -.6)); reach(k, 'R', p + UP * .20 + f * .22 + g * .28, (-.9, -.2, -.6)); return r
SIL = lambda: slab([(x, z) for x, z in round_pts([(-.30, 0), (.30, 0), (.30, .42), (.11, .48), (.11, .52), (.28, .52), (.30, 1.0), (.18, 1.08), (-.18, 1.08), (-.30, 1.0), (-.28, .52), (-.11, .52), (-.11, .48), (-.30, .42)])], .01, .005, mat('lw_sil', '#3a1c14', .9), 'sil')
def winsil(p, rz=-X90, s=1.): r = need('winsil', lambda: (lambda g: (P(SIL(), g, (0, 0, 0), (X90, 0, 0)), [box(g, (.13, .03, .16), (q * .42, 0, .55), mat('lw_sil', '#3a1c14', .9), .04) for q in (-1, 1)], g)[2])(grp('winsil'))); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; return r
def _puff(): r = grp('puff'); [ball(r, (0, 0, 0), .2, snow_(), 'pf') for _ in range(22)]; return r
def puff(c, lt, s=1.):      # a cloud of snow where somebody falls
    r = need('puff', _puff); r.location = c
    for i, o in enumerate(r.children): a = i * 2.4; u = max(0, lt); v = 1 - math.exp(-u * 4); o.location = (math.cos(a) * 1.5 * v * s, math.sin(a) * 1.0 * v * s, (.25 + .6 * ((i * 37) % 10) / 10) * v * s - .5 * u * u); q = .30 * s * max(0., 1 - u / .9) * (1 if u > 0 else 0); o.scale = (max(.001, q),) * 3
    return r
def warm(p, tgt, e=40, size=.4): light(3, p, tgt, e, '#ffb84a', size)
def _old(): r = grp('oldtag'); P(_tag('oldt', *TAGS['boy']), r, (0, 0, 0)); return r      # the paper under Mr Pym's collar
def collartag(k, t, q=1.):      # very old paper, tucked behind the top of his coat; q = how far it has come out
    b = need('oldtag', _old); h = hs(k); f, g = fwd(k.root.rotation_euler.z), rgt(k.root.rotation_euler.z); b.location = h + f * (.50 + .05 * q) + UP * (-.66 - .20 * q) + g * .03; b.rotation_euler = (-.22, .06 * math.sin(t * 2), k.root.rotation_euler.z + .06); b.scale = (.105 + .02 * q,) * 3; return b
def _shutter():
    r = grp('shut'); [box(r, (WW * 2 + .2, .10, .30), (0, 0, .16 + i * .33), (teal(), teal2())[i % 2], .05, seg=3) for i in range(12)]; box(r, (WW * 2 + .2, .16, .16), (0, 0, .05), brass(), .04); return r
def shutter(q, sign=False, t=0.):      # q = 1: the window is closed
    r = need('shut', _shutter); r.location = (0, WY - .02, CZ + .12 + (1 - q) * 3.9); r.scale = (1, 1, 1)
    if sign: a = .10 * math.exp(-t * 1.5) * math.sin(t * 7); tag('shutsign', (0, WY - .30, CZ + 2.05 + (1 - q) * 3.9), (0, a, 0), .46)
