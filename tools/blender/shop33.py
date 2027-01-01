# Split EP33 ("80% OFF" and the 30-day price rule): path-traced Cycles film. Same kit as recharge32.py (phone, prisms, coins, room), new sets.
# python3 tools/blender/shop33.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames.   The shirt mesh comes from shirt_sim.py
import os, sys
__file__ = os.path.abspath(__file__); _h = os.path.dirname(__file__); NAMES = ('SHOP', 'BLOCKS', 'TAG', 'LAW', 'PHONE', 'BOX', 'STAMP', 'BELT', 'SEW', 'RET', 'SELL', 'CEIL')
_r = open(os.path.join(_h, 'recharge32.py')).read().split('# ---------------------------------------------------------------- RING:')[0]
_i, _j = _r.index('SETS = {k: empty(k'), _r.index('# ---------------------------------------------------------------- materials'); _r = (_r[:_i] + 'SETS = {k: empty(k, (i * 500., 0, 0)) for i, k in enumerate(NAMES)}\n' + _r[_j:]).replace("'split32'", "'split33'")
exec(_r.replace("screen('scr349'", "0 and screen('scr349'").replace("; screen('scrq'", "; 0 and screen('scrq'"))
SH, BK, TG, LW, PN, BX, ST, BE, SW, RT, SE, CE = (SETS[k] for k in NAMES)
WHT, INKc, LIMc, REDc, YELc = (246, 244, 238), (26, 28, 34), (176, 246, 40), (222, 34, 30), (255, 204, 40)
def fabric(name, c1, c2): m = mat(name, c1, 0, .88, 0, .5, 60, c2); I = m.node_tree.nodes['Principled BSDF'].inputs; I['Sheen Weight'].default_value = .5; I['Sheen Roughness'].default_value = .5; M[name] = m
fabric('blue', (.012, .075, .36), (.016, .09, .42)); fabric('fred', (.50, .035, .03), (.56, .045, .035)); fabric('fgrn', (.03, .26, .12), (.035, .30, .14)); fabric('fwht', (.72, .70, .66), (.78, .76, .72)); fabric('fyel', (.78, .40, .03), (.84, .45, .04))
M.update(mbody=mat('mbody', (.012, .10, .11), .1, .26, 1., .02, 40), coral=mat('coral', (.60, .20, .12), 0, .72, 0, .1, 1.5, (.70, .26, .16)), sand=mat('sand', (.66, .46, .27), 0, .72, 0, .1, 1.5, (.74, .53, .33)), card_=mat('card_', (.42, .25, .11), 0, .8, 0, .2, 30, (.47, .29, .13)), tape=mat('tape', (.72, .52, .28), 0, .28, .5), beltm=mat('beltm', (.03, .032, .036), 0, .7, 0, .3, 30), night=mat('night', (.018, .022, .05), 0, .8, 0, .1, 2), strg=mat('strg', (.80, .76, .66), 0, .8), oak=mat('oak', (.42, .20, .075), 0, .45, .3, .2, .9, (.30, .13, .045)))
# the shirt on a hanger: origin under the middle of the hem, 9.4 wide, 8 high
_z = np.load(os.path.join(B4, 'shirt.npz')) if 'np' in globals() else __import__('numpy').load(os.path.join(B4, 'shirt.npz')); _v, _f = _z['v'], _z['f']; SHM = {}
def shirt(par, m, loc, rot=0., s=1.):
    e = empty('shirt', loc, par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3
    if m not in SHM: me = bpy.data.meshes.new('shirt_' + m); me.from_pydata(_v.tolist(), [], _f.tolist()); me.materials.append(M[m]); [setattr(p, 'use_smooth', True) for p in me.polygons]; SHM[m] = me
    o = bpy.data.objects.new('shirt', SHM[m]); sc.collection.objects.link(o); o.parent = e
    if not SHM.get('hero'):   # only the front shirt gets cloth thickness and the finer surface (memory)
        q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .05; q = o.modifiers.new('u', 'SUBSURF'); q.levels = q.render_levels = 1; bpy.context.view_layer.update(); hm = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = hm; SHM['hero'] = hm
    for i, r in ((0, .11), (1, .05), (2, .05), (3, .05))[:4 if m == 'blue' else 1]: L = [tuple(_v[k]) for k in _z['l%d' % i]]; tube(L + L[:2], r, m, e)
    tube([(-2.9, 0, 6.95), (-2.2, 0, 7.25), (-1.1, 0, 7.62), (0, 0, 7.85), (1.1, 0, 7.62), (2.2, 0, 7.25), (2.9, 0, 6.95)], .17, 'oak', e); tube([(0, 0, 7.8), (0, 0, 8.7)] + [(.42 - .42 * math.cos(a), 0, 8.7 + .42 * math.sin(a)) for a in [k * .35 for k in range(1, 11)]], .055, 'chrome', e); return e
def tag(par, name, big_, top=None, bg=WHT, fg=INKc, w=3.6, h=2.5, side='paper', emit=.12, zb=230, strike=False, string=1.6):
    """a swing tag hanging from its own origin (the string's upper end); the front shows the price"""
    k = 200; W_, H_ = int(w * k), int(h * k); im, d = im_(W_, H_, bg); d.ellipse([W_ / 2 - 17, 22, W_ / 2 + 17, 56], fill=(30, 26, 22)); d.rounded_rectangle([16, 16, W_ - 16, H_ - 16], 26, outline=tuple(int(c_ * .82) for c_ in bg), width=5)
    if top: tx(d, (W_ / 2, H_ * .31), top, int(H_ * .17), fg, FB)
    f_ = zb
    while d.textlength(big_, font=ImageFont.truetype(FI, f_)) > W_ * .88: f_ -= 6
    tx(d, (W_ / 2, H_ * (.66 if top else .58)), big_, f_, fg)
    if strike: d.line([W_ * .05, H_ * .70, W_ * .95, H_ * .50], fill=REDc, width=26)
    pic(name, im, .45, .2, emit); e = empty('tag', (0, 0, 0), par); c_ = .42; o = prism([(-w / 2, 0), (w / 2, 0), (w / 2, h - c_), (w / 2 - c_, h), (-w / 2 + c_, h), (-w / 2, h - c_)], .10, name, side, side, None, None, .02, e); o.location = (0, 0, -string - h)
    tube([(0, 0, 0), (.05, -.02, -string * .5), (0, -.06, -string - .2)], .028, 'strg', e); return e
def burst(par, name, a, b, r=1.5, bg=REDc):   # a round starburst badge
    im, d = im_(700, 700, bg); tx(d, (350, 285), a, 270, (255, 255, 255)); tx(d, (350, 490), b, 150, YELc); pic(name, im, .35, .5, .3); n = 18; return prism([((r if i % 2 else r * .88) * math.cos(TAU * i / (2 * n)), (r if i % 2 else r * .88) * math.sin(TAU * i / (2 * n))) for i in range(2 * n)], .16, name, 'redp', 'redp', None, None, .02, par)
# ---------------------------------------------------------------- SHOP: the rail
room(SH, 'coral', 'walnut', 24); tube([(-20, 0, 12.55), (20, 0, 12.55)], .13, 'chrome', SH); HERO = shirt(SH, 'blue', (0, 0, 3.45)); [shirt(SH, m, (x, .3 + .1 * i, 3.45), r) for i, (m, x, r) in enumerate((('fwht', -7.0, 1.15), ('fyel', -8.6, 1.3), ('fgrn', -10.4, 1.25), ('fred', 7.0, -1.15), ('fwht', 8.7, -1.3), ('fgrn', 10.4, -1.2)))]
BDG = burst(SH, 'b80', '80%', 'OFF', 1.75); T24 = tag(SH, 't2499', '₹2,499'); T49 = tag(SH, 't499', '₹499', None, YELc, side='limep'); T59 = tag(SH, 't599', '₹599', 'കഴിഞ്ഞ മാസം', LIMc, side='limep', w=3.9, h=2.7); STR = box((3.7, .07, .17), (0, 0, 0), 'redp', .02, SH)
# ---------------------------------------------------------------- BLOCKS: 2,000 rupees as twenty hundreds
room(BK, 'sand'); TS = 2.02; HB = []
im, d = im_(256, 256, (38, 150, 84)); d.rounded_rectangle([14, 14, 242, 242], 22, outline=(150, 230, 170), width=6); tx(d, (128, 130), '₹100', 84, (255, 255, 255)); pic('h100', im, .35, .5, .15); im, d = im_(256, 256, LIMc); tx(d, (128, 130), '₹100', 88, INKc); pic('hwin', im, .35, .5, .5); M['greenp'] = mat('greenp', (.02, .28, .09), 0, .4, .4); H10 = 10
for i in range(20): h_ = TS * .47; o = prism([(-h_, -h_), (h_, -h_), (h_, h_), (-h_, h_)], .7, 'hwin' if i == H10 else 'h100', 'limep' if i == H10 else 'greenp', 'greenp', None, None, .06, BK); o['p'] = ((i % 4 - 1.5) * TS, 0, (4.5 - i // 4) * TS + .02); HB.append(o)
# ---------------------------------------------------------------- TAG: the struck price alone in the dark, and an empty basket
box((120, 90, 1), (0, 10, -.5), 'night', 0, TG); box((120, .5, 60), (0, 26, 26), 'night', 0, TG); TGB = tag(TG, 'tbig', '₹2,499', 'MRP', WHT, INKc, 6.2, 4.3, strike=True, zb=330, string=9., emit=.25); BSK = empty('bsk', (0, .5, 0), TG)
for zz, r_ in ((.15, .80), (1.1, .88), (2.05, .96), (3., 1.04)): tube([(sx * 2.9 * r_, sy * 1.9 * r_, zz) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1), (1, -1))], .07 if zz < 3 else .12, 'chrome', BSK)
for k in range(13): x = lerp(-2.9, 2.9, k / 12); [tube([(x * .80, s * 1.52, .15), (x * 1.04, s * 1.976, 3.)], .04, 'chrome', BSK) for s in (-1, 1)]; tube([(x * .8, -1.52, .15), (x * .8, 1.52, .15)], .04, 'chrome', BSK)
for k in range(8): y = lerp(-1.9, 1.9, k / 7); [tube([(s * 2.32, y * .80, .15), (s * 3.016, y * 1.04, 3.)], .04, 'chrome', BSK) for s in (-1, 1)]
HND = tube([(3.0 * math.cos(a), 0, 3.0 + 2.7 * math.sin(a)) for a in [math.pi * k / 20 for k in range(21)]], .13, 'redp', BSK); HND.location = (0, 0, 0)
# ---------------------------------------------------------------- LAW: 1 January, and a gavel
room(LW, 'coral'); im, d = im_(800, 800, WHT); d.rectangle([0, 0, 800, 220], fill=REDc); tx(d, (400, 112), 'JANUARY', 120, (255, 255, 255)); tx(d, (400, 470), '1', 440, INKc); tx(d, (400, 725), '2027', 84, (120, 120, 124)); pic('jan1', im, .45, .2, .08); JAN = prism([(-2.5, 0), (2.5, 0), (2.5, 5.2), (-2.5, 5.2)], .9, 'jan1', 'paper', 'paper', None, None, .08, LW); JAN.location = (-.9, 2.2, 0); JAN.rotation_euler = (-.10, 0, .10)
cyl(1.75, .55, (1.9, -2.6, .28), 'oak', par=LW, w=.08, seg=64); cyl(1.45, .22, (1.9, -2.6, .66), 'oak', par=LW, w=.06, seg=64); GV = empty('gv', (6.6, -2.6, 1.55), LW)
_g = inst(turned([(0, -1.5), (.72, -1.5), (.80, -1.42), (.80, -1.12), (.70, -1.04), (.70, -.92), (.78, -.85), (.82, 0), (.78, .85), (.70, .92), (.70, 1.04), (.80, 1.12), (.80, 1.42), (.72, 1.5), (0, 1.5)], 'oak', seg=64), (-4.7, 0, .72), GV); [inst(turned([(.715, -.11), (.75, -.10), (.75, .10), (.715, .11)], 'gold', seg=64), (-4.7, 0, .72 + s * .98), GV) for s in (-1, 1)]
_g = inst(turned([(0, 0), (.17, 0), (.19, 1.2), (.24, 2.6), (.30, 4.2), (.32, 4.9), (.20, 5.1), (0, 5.15)], 'oak', seg=40), (-4.2, 0, .72), GV, (0, P2, 0))
# ---------------------------------------------------------------- PHONE: the offer page, and thirty days of prices in front of it
room(PN, 'sand'); box((5.0, 3.4, 2.7), (0, 2.6, 1.35), 'paper', .12, PN)
def page(name, line):
    w, h = 740, 1560; im, d = im_(w, h, (2, 2, 3)); d.rounded_rectangle([20, 20, w - 20, h - 20], 70, fill=(250, 250, 252)); tx(d, (74, 74), '9:41', 34, INKc, a='lm'); d.ellipse([w / 2 - 16, 52, w / 2 + 16, 84], fill=(0, 0, 0)); d.rounded_rectangle([60, 130, w - 60, 200], 30, fill=(232, 234, 240)); d.rounded_rectangle([60, 236, w - 60, 850], 36, fill=(222, 232, 248)); c_ = (26, 84, 200); q = lambda *p: d.polygon(p, fill=c_)
    q((250, 330), (330, 305), (410, 305), (490, 330), (600, 430), (530, 505), (492, 470), (492, 790), (248, 790), (248, 470), (210, 505), (140, 430)); d.ellipse([322, 268, 418, 342], fill=(222, 232, 248)); tx(d, (70, 930), 'T-SHIRT', 54, (90, 94, 104), a='lm'); tx(d, (70, 1040), '₹499', 130, INKc, a='lm'); tx(d, (420, 1052), '₹2,499', 62, (140, 142, 150), a='lm'); d.line([414, 1054, 660, 1050], fill=(140, 142, 150), width=6); d.rounded_rectangle([70, 1130, 400, 1216], 20, fill=REDc); tx(d, (235, 1174), '80% OFF', 62, (255, 255, 255))
    if line: d.rounded_rectangle([50, 1250, w - 50, 1456], 30, fill=LIMc); tx(d, (w / 2, 1302), '30 ദിവസത്തെ കുറഞ്ഞ വില', 50, INKc, FB); tx(d, (w / 2, 1392), '₹599', 100, INKc)
    else: d.rounded_rectangle([70, 1300, w - 70, 1420], 50, fill=(255, 160, 20)); tx(d, (w / 2, 1361), 'BUY', 62, INKc)
    return pic(name, im, .12, 1., .55)
page('pg0', False); page('pg1', True); PH = [phone(PN, k) for k in ('pg0', 'pg1')] if 0 else None
PHA, PHB = prism(rrect(PW, 7.8, .52), PD, 'pg0', 'body', 'body', None, (-PW / 2, 0, PW / 2, 7.8), .05, PN), prism(rrect(PW, 7.8, .52), PD, 'pg1', 'body', 'body', None, (-PW / 2, 0, PW / 2, 7.8), .05, PN)
for o in (PHA, PHB): o.location = (0, 1.6, 2.72); o.rotation_euler = (-.08, 0, 0); o.scale = (1.0,) * 3
PRC = [699] * 9 + [599] * 11 + [649] * 10; BARS = []
for i, p in enumerate(PRC): h_ = (p - 499) / 200 * 2.5 + .25; o = prism([(-.105, 0), (.105, 0), (.105, h_), (-.105, h_)], .5, 'c2', 'c2', 'c2', None, None, .03, PN); q = prism([(-.105, 0), (.105, 0), (.105, h_), (-.105, h_)], .5, 'limep', 'limep', 'limep', None, None, .03, PN) if p == 599 else None; x = (i - 14.5) * .29; o.location = (x, -2.2, .02); q and setattr(q, 'location', (x, -2.2, .02)); BARS.append((o, q, h_))
B2 = burst(PN, 'b81', '80%', 'OFF', 1.5); im, d = im_(1200, 520, LIMc); tx(d, (600, 140), '30 ദിവസത്തെ വില', 118, INKc, FB); tx(d, (600, 345), '₹599', 240, INKc); pic('c599', im, .4, .3, .35); C59 = prism(rrect(6.6, 2.86, .3), .2, 'c599', 'limep', 'limep', None, None, .03, PN)
# ---------------------------------------------------------------- BOX: the parcel opens and the 499 rupees rise out of it
room(BX, 'coral'); bw, bd, bh = 5.4, 4.4, 3.0
def parcel(par, w_, d_, h_, flaps=False, lab=True, t_='tape'):
    e = empty('pc', (0, 0, 0), par); tk = .09
    if flaps:
        [box((w_, tk, h_), (0, s * d_ / 2, h_ / 2), 'card_', .02, e) for s in (-1, 1)]; [box((tk, d_, h_), (s * w_ / 2, 0, h_ / 2), 'card_', .02, e) for s in (-1, 1)]; box((w_, d_, tk), (0, 0, tk / 2), 'card_', 0, e); F_ = []
        for s in (-1, 1): q = empty('fl', (0, s * d_ / 2, h_), e); box((w_, d_ / 2, tk), (0, -s * d_ / 4, 0), 'card_', .02, q); box((.62, d_ / 2, .012), (0, -s * d_ / 4, tk / 2 + .008), t_, 0, q); q['s'] = s; F_.append(q)
        e['f'] = 1; box((.62, .012, h_ * .45), (0, -d_ / 2 - tk / 2 - .008, h_ * .775), t_, 0, e); out = (e, F_)
    else: box((w_, d_, h_), (0, 0, h_ / 2), 'card_', .05, e); box((w_ * .13, d_ + .012, h_ + .012), (0, 0, h_ / 2), t_, .05, e); out = e
    if lab:
        if 'labl' not in M:
            im, d = im_(420, 300, WHT); r_ = random.Random(4); x = 24
            while x < 396: w2 = r_.choice((4, 7, 11)); d.rectangle([x, 150, x + w2, 276], fill=INKc); x += w2 + r_.choice((5, 8))
            [d.rectangle([24, 30 + k * 34, 24 + (330, 260, 190)[k], 48 + k * 34], fill=(120, 122, 130)) for k in range(3)]; pic('labl', im, .6, 0, .0)
        q = prism([(0, 0), (w_ * .30, 0), (w_ * .30, w_ * .214), (0, w_ * .214)], .01, 'labl', 'paper', 'paper', None, None, 0, e); q.location = (w_ * .13, -d_ / 2 - .055, h_ * .14)
    return out
PCL, FLP = parcel(BX, bw, bd, bh, True); COST = [('GST', 24), ('APP', 117), ('MAKE', 170), ('RET', 58), ('KEEP', 130)]; assert sum(v for _, v in COST) == 499
CC = ((255, 112, 30), (250, 200, 40), (40, 120, 255), (160, 60, 220), (130, 225, 40)); CS_ = []; HT = 6.3; zz = 0.
for i in range(4, -1, -1):
    v = COST[i][1]; h_ = v / 499 * HT; im, d = im_(760, max(60, int(h_ * 200)), tuple(int(q * .3) for q in CC[i])); H_ = im.size[1]; d.rounded_rectangle([12, 7, 748, H_ - 7], min(28, H_ // 4), fill=CC[i]); tx(d, (380, H_ / 2), '₹%d' % v, int(min(230, H_ * .74)), (255, 255, 255) if i in (2, 3) else (16, 20, 24)); pic('sl%d' % i, im, .2, .8, .5); o = prism([(-1.9, 0), (1.9, 0), (1.9, h_), (-1.9, h_)], 1.9, 'sl%d' % i, 'c%d' % i, 'c%d' % i, None, None, .05, BX); o['z'] = zz; o['k'] = 4 - i; zz += h_; CS_.append(o)
# ---------------------------------------------------------------- STAMP: the bill
room(ST, 'sand'); im, d = im_(900, 1200, WHT); tx(d, (450, 110), 'BILL', 120, INKc); [d.rectangle([80, 220 + k * 70, 80 + w_, 244 + k * 70], fill=(190, 190, 194)) for k, w_ in enumerate((420, 520, 360, 470))]; [d.rectangle([700, 220 + k * 70, 820, 244 + k * 70], fill=(190, 190, 194)) for k in range(4)]; d.line([80, 540, 820, 540], fill=INKc, width=6); tx(d, (80, 620), 'TOTAL', 74, INKc, a='lm'); tx(d, (820, 620), '₹499', 96, INKc, a='rm'); pic('bill0', im, .7, 0, .03)
im2 = im.copy(); q_ = Image.new('L', (900, 460), 0); d = ImageDraw.Draw(q_); d.rounded_rectangle([60, 40, 840, 420], 46, outline=255, width=26); tx(d, (450, 150), 'GST 5%', 120, 255); tx(d, (450, 310), '₹24', 170, 255); q_ = q_.rotate(7, resample=Image.BICUBIC); _n = Image.effect_noise((900, 460), 90).point(lambda v: 255 if v > 92 else 140); from PIL import ImageChops; im2.paste(Image.new('RGB', (900, 460), (205, 26, 30)), (0, 710), ImageChops.multiply(q_, _n)); pic('bill1', im2, .7, 0, .03); BL = [prism([(-3.1, 0), (3.1, 0), (3.1, 8.27), (-3.1, 8.27)], .05, k, 'paper', 'paper', None, None, 0, ST) for k in ('bill0', 'bill1')]
for o in BL: o.rotation_euler = (-P2, 0, 0); o.location = (0, -5.0, .04)
SMP = empty('smp', (0, 0, 0), ST); box((5.3, 2.7, .35), (0, 0, .30), 'rubber', .03, SMP); box((5.6, 3.0, .7), (0, 0, .82), 'oak', .12, SMP); inst(turned([(0, 1.1), (.85, 1.1), (.80, 1.35), (.42, 1.8), (.38, 2.7), (.62, 3.2), (.92, 3.8), (.95, 4.4), (.70, 4.9), (.30, 5.1), (0, 5.12)], 'oak', seg=64), (0, 0, 0), SMP)
# ---------------------------------------------------------------- BELT: parcels on their way
box((120, 90, 1), (0, 10, -.5), 'dark', 0, BE); box((120, .5, 50), (0, 20, 20), 'teal', 0, BE); box((90, 5.2, .30), (0, 0, 3.1), 'beltm', .05, BE); [box((90, .28, .75), (0, s * 2.85, 3.1), 'c1' if s < 0 else 'inox', .06, BE) for s in (-1, 1)]; [box((.5, .5, 3), (x * 8, s * 2.6, 1.4), 'inox2', .05, BE) for x in range(-5, 6) for s in (-1, 1)]; RO = [cyl(.28, 5.3, (x * 1.6, 0, 2.72), 'inox', (P2, 0, 0), BE) for x in range(-14, 15)]
box((90, 5.2, .30), (4, 9, 5.1), 'beltm', .05, BE); box((90, .28, .75), (4, 6.15, 5.1), 'c0', .06, BE); PB, PB2 = [], []; r_ = random.Random(6)
for i in range(9): s_ = (1, .8, 1.15, .9)[i % 4]; PB.append(parcel(BE, 3.6 * s_, 3.0 * s_, 2.5 * (1, 1.2, .8, 1)[i % 4], t_=('tape', 'redp', 'c2')[i % 3])); q = parcel(BE, 3.4 * s_, 2.8, 2.6 * s_, lab=False); PB2.append(q)
GT = empty('gt', (0, 0, 0), BE); [box((.7, .7, 9.4), (3.6, s * 3.5, 4.7), 'cab', .08, GT) for s in (-1, 1)]; box((1.1, 7.8, 1.1), (3.6, 0, 9.3), 'cab', .1, GT); box((.3, 6.6, .12), (3.6, 0, 8.72), 'sig', 0, GT)
# ---------------------------------------------------------------- SEW: the needle
box((120, 90, 1), (0, 10, -.5), 'walnut', 0, SW); box((120, .5, 50), (0, 20, 20), 'coral', 0, SW); box((26, 9, .9), (4, 1, .45), 'mbody', .2, SW); box((3.4, 3.0, .06), (0, 0, .92), 'chrome', .02, SW); box((9, 4.2, 4.4), (4.6, 1.2, 9.6), 'mbody', .6, SW); box((3.4, 3.6, 5.2), (0, 1.2, 9.0), 'mbody', .5, SW); box((2.6, .1, 1.1), (0, -.66, 9.6), 'c0', .05, SW); cyl(.55, .5, (0, -.8, 7.5), 'chrome', (P2, 0, 0), SW, w=.05)
NDL = empty('ndl', (0, 0, 0), SW); cyl(.27, 4.2, (0, 0, 6.4), 'chrome', par=NDL, w=.02); cyl(.40, .8, (0, 0, 4.5), 'inox', par=NDL, w=.05); cyl(.09, 2.9, (0, 0, 2.75), 'chrome', par=NDL, r2=.13); tube([(.0, -.1, 1.9), (.12, -.30, 3.4), (.28, -.5, 5.2), (.1, -.6, 7.6)], .035, 'fwht', NDL)
cyl(.2, 5, (.0, .95, 4.0), 'inox', par=SW); [box((.42, 2.6, .16), (s * .52, -.1, 1.22), 'chrome', .05, SW, (.05, 0, 0)) for s in (-1, 1)]; box((1.5, .7, .34), (0, .9, 1.38), 'chrome', .06, SW)
me = bpy.data.meshes.new('cl'); nx, ny = 90, 60; me.from_pydata([(lerp(-9, 9, i / nx), lerp(-9, 3.4, j / ny), 1.0 + .30 * (.5 + .5 * math.sin(i * .21 + j * .05)) * sm((abs(lerp(-9, 9, i / nx)) - 1.4) / 3) - .9 * sm((-lerp(-9, 3.4, j / ny) - 5) / 3)) for j in range(ny + 1) for i in range(nx + 1)], [], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]); CLT = add(me, 'blue', 'cl', SW); [setattr(p, 'use_smooth', True) for p in me.polygons]
STI = [box((.11, .36, .06), (0, 0, 1.05), 'fwht', .025, SW) for _ in range(26)]
for i, m in enumerate(('fred', 'fyel', 'fgrn', 'blue', 'fwht')): q = empty('sp', (-7.4 + i * 2.1, 9 + (i % 2), 0), SW); inst(turned([(0, 0), (1.0, 0), (1.0, .2), (.5, .3), (.35, 4.6), (0, 4.6)], 'paper', seg=40), (0, 0, 0), q); inst(turned([(.62, .32), (.92, .5), (.66, 3.9), (.35, 4.1)], m, seg=40), (0, 0, 0), q, name='x') if 0 else inst(turned([(.62, .32), (.92, .5), (.66, 3.9), (.35, 4.1)], m, seg=40), (0, 0, 0), q)
# ---------------------------------------------------------------- RET: four parcels go out, one comes back
room(RT, 'sand'); R4 = [parcel(RT, 2.5, 2.2, 2.0, t_='redp' if i == 2 else 'tape', lab=i != 2) for i in range(4)]; im, d = im_(700, 460, REDc); tx(d, (350, 160), 'RETURN', 140, (255, 255, 255)); d.line([190, 330, 560, 330], fill=(255, 255, 255), width=40); d.polygon([(110, 330), (240, 250), (240, 410)], fill=(255, 255, 255)); pic('rtn', im, .5, .1, .25); q = prism([(-.95, 0), (.95, 0), (.95, 1.25), (-.95, 1.25)], .02, 'rtn', 'redp', 'redp', None, None, 0, R4[2]); q.location = (0, -1.13, .38)
# ---------------------------------------------------------------- SELL: thirteen coins of ten
room(SE, 'coral'); SC13 = stack(SE, 2.3, -1.2, 13); [setattr(o, 'scale', (1.9,) * 3) for o in SC13]
for j, o in enumerate(SC13): o.location = (2.1 + o.location.x * .0 + rnd.uniform(-.06, .06), -1.2 + rnd.uniform(-.06, .06), .02 + j * .253)
im, d = im_(900, 600, tuple(int(q * .3) for q in CC[4])); d.rounded_rectangle([16, 16, 884, 584], 50, fill=CC[4]); tx(d, (450, 300), '₹130', 300, (16, 20, 24)); pic('s130', im, .2, .8, .45); S13_ = prism([(-2.4, 0), (2.4, 0), (2.4, 3.2), (-2.4, 3.2)], 1.5, 's130', 'c4', 'c4', None, None, .08, SE); S13_.location = (-1.9, .6, .01); S13_.rotation_euler = (0, 0, .12)
shirt(SE, 'blue', (-7.5, 11, 1.0), .25); shirt(SE, 'fyel', (7.5, 12, 1.0), -.3); tube([(-24, 11.5, 10.1), (24, 11.5, 10.1)], .12, 'chrome', SE)
# ---------------------------------------------------------------- CEIL: MRP is a ceiling
room(CE, 'sand'); [cyl(.34, 13, (s * 4.3, 1, 6.5), 'inox', par=CE, w=.05) for s in (-1, 1)]; [cyl(.9, .4, (s * 4.3, 1, .2), 'cab', par=CE, w=.08) for s in (-1, 1)]; im, d = im_(1900, 420, (196, 24, 24)); tx(d, (950, 212), 'MRP ₹2,499', 270, (255, 255, 255)); pic('mrpb', im, .35, .4, .3); BARM = prism(rrect(9.6, 2.1, .25), 1.5, 'mrpb', 'redp', 'redp', None, None, .06, CE); [box((1.1, 1.8, .9), (s * 4.3, 1, 10.9), 'chrome', .1, CE) for s in (-1, 1)]; LFT = empty('lft', (0, 0, 0), CE); q = tag(LFT, 'tlift', '₹499', None, YELc, side='limep', w=4.2, h=2.9, string=0.); q.location = (0, .6, 2.9 + .9); box((5.2, 2.2, .35), (0, .9, .7), 'inox', .08, LFT); PST = cyl(.42, 12, (0, .9, -5.5), 'chrome', par=LFT); QM = tag(CE, 't26', '₹2,600', None, REDc, (255, 255, 255), 4.2, 2.9, side='redp', string=0.)
# ---------------------------------------------------------------- lights and camera
exec(part('def area(name', 'ANC = {}')); ANC = {}; KID = {k: kids(e) for k, e in SETS.items()}
exec(open(os.path.join(_h, 'shop33_shots.py')).read())
exec(_a4[_a4.index('def anchors('):])
