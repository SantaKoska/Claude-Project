# Inside EP5 (no meter, free ride): path-traced Cycles film. Reuses the auto and the road of auto31.py.
# python3 tools/blender/meter05.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
import os, sys
__file__ = os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__), 'auto31.py')).read().split("S = json.load(")[0])
from PIL import Image, ImageDraw, ImageFont
B5 = os.path.join(ROOT, 'build', 'inside05'); EV = json.load(open(os.path.join(B5, 'ev.json'))); T = EV['t']; END = EV['end']; c.transparent_max_bounces = 20
for i_ in INST: i_.instance_type = 'NONE'
def empty(n, loc=(0, 0, 0), par=None): e = bpy.data.objects.new(n, None); sc.collection.objects.link(e); e.location = loc; e.parent = par; return e
def kids(e): return [q for c_ in e.children for q in [c_] + kids(c_)]
def vis(e, on): [setattr(q, 'hide_render', not on) for q in kids(e) + [e]]
FB = os.path.join(ROOT, 'assets', 'fonts_ttf', 'baloo-chettan-2-800-full.ttf'); FI = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; RQ = ImageFont.Layout.RAQM
INKc, YELc, REDc, LIMc, WHT = (18, 20, 26), (255, 206, 30), (214, 30, 26), (190, 242, 60), (244, 243, 238)
def im_(w, h, bg): im = Image.new('RGB', (w, h), bg); return im, ImageDraw.Draw(im)
def tx(d, xy, s, z, col, f=FI, a='mm'): d.text(xy, s, font=ImageFont.truetype(f, z, layout_engine=RQ), fill=col, anchor=a)
def fit(d, xy, s, z, wmax, col, f=FB):
    while d.textlength(s, font=ImageFont.truetype(f, z, layout_engine=RQ)) > wmax: z -= 4
    tx(d, xy, s, z, col, f)
def pic(name, im, rough=.4, coat=.25, emit=0.):
    p = os.path.join(B5, 'tex_%s.png' % name); q = p + '.%d.png' % os.getpid(); im.save(q); os.replace(q, p); m = mat(name, (1, 1, 1), 0, rough, coat); nt = m.node_tree; x = nt.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(p); I = nt.nodes['Principled BSDF'].inputs; nt.links.new(x.outputs[0], I['Base Color'])
    if emit: nt.links.new(x.outputs[0], I['Emission Color']); I['Emission Strength'].default_value = emit
    M[name] = m; return name
def sheet(w, h, m, par, nx=2, ny=2, nm='sheet'):   # a picture standing in the y-z plane, read from +x
    me = bpy.data.meshes.new(nm); V = [(0, (i / (nx - 1) - .5) * w, j / (ny - 1) * h) for j in range(ny) for i in range(nx)]; F = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    me.from_pydata(V, [], F); uv = me.uv_layers.new()
    for l_ in me.loops: v = V[l_.vertex_index]; uv.data[l_.index].uv = (v[1] / w + .5, v[2] / h)
    return add(me, m, nm, par)
def panel(w, h, d_, name, side, par, w_=.02):   # a thick block with a picture on its +x face, standing on its origin
    e = empty('panel', (0, 0, 0), par); box((d_, w, h), (-d_ / 2 - .004, 0, h / 2), side, w_, e); s_ = sheet(w - w_ * 2, h - w_ * 2, name, e); s_.location = (.002, 0, w_); return e
M.update(redp=mat('redp5', (.72, .03, .025), 0, .38, .4), paper=mat('paper', (.80, .78, .72), 0, .65, .1, .05, 40), limep=mat('limep5', (.40, .86, .03), 0, .45, .3, emit=.2), ledoff=mat('ledoff', (.040, .007, .006), 0, .35, .2), ledon=mat('ledon', (1, .05, .015), 0, .3, emit=3.2), ledg=mat('ledg', (.15, 1, .12), 0, .3, emit=2.2), scrn=mat('scrn', (.010, .010, .012), 0, .12, .9),
         case=mat('case', (.055, .058, .065), 0, .42, .35, .10, 90), bez=mat('bez', (.20, .21, .23), .8, .35, 0, .05, 60), lead=mat('lead', (.42, .43, .45), 1, .42, 0, .25, 60), cable=mat('cable', (1, .42, .03), 0, .4, emit=.8), pulse=mat('pulse', (.55, 1, .05), 0, .3, emit=9), stickb=mat('stickb', (.78, .76, .70), 0, .8))
def xray(name, col, a=.72):
    m = thin_glass(name); N = m.node_tree.nodes; [setattr(q.inputs[0], 'default_value', (*col, 1)) for q in N if q.type == 'BSDF_TRANSPARENT']; M[name] = m; return m
xray('xb', (.70, .80, .88)); xray('xy', (.98, .88, .52))
# ---------------------------------------------------------------- the sticker of the 2025 order
im, d = im_(1400, 620, YELc); d.rounded_rectangle([22, 22, 1378, 598], 40, outline=INKc, width=16); fit(d, (700, 195), 'മീറ്റർ ഇട്ടില്ലെങ്കിൽ', 190, 1260, INKc); fit(d, (700, 430), 'യാത്ര സൗജന്യം', 250, 1260, REDc); pic('stk', im, .45, .35, .10)
WS = Vector((.675, 0, 1.31)); WN = Vector((math.cos(.42), 0, math.sin(.42))); WU = Vector((-math.sin(.42), 0, math.cos(.42))); SW, SH = .90, .40
def curl(o, p, h=SH, r=.045):   # p 0 flat, 1 rolled down from its upper edge
    s0 = h * (1 - p); me = o.data; base = o['z0'] if 'z0' in o else None
    for v, z in zip(me.vertices, base):
        if z <= s0 or p <= 0: v.co.x = 0; v.co.z = z
        else: a = (z - s0) / r; v.co.x = r * (1 - math.cos(a)) + .0016 * a; v.co.z = s0 + r * math.sin(a)
    me.update()
def sticker(par, ny=40):
    e = empty('stick', WS + WN * .022 - WU * .20, par); e.rotation_euler = (0, -.42, 0); o = sheet(SW, SH, 'stk', e, 3, ny, 'stk'); o['z0'] = [v.co.z for v in o.data.vertices]; return e, o
STK, STKO = sticker(AUTO)
# ---------------------------------------------------------------- the fare meter, replacing the plain box of EP31
for o in AUTO.children:
    if (o.location - Vector((.53, .30, 1.17))).length < .06: o.hide_render = True; o['dead'] = 1
MET = empty('met', (.55, .30, 1.185), AUTO); MET.rotation_euler = (0, .10, .16)   # its face looks at -x, towards the seats; a little up and inwards
box((.10, .27, .165), (0, 0, 0), 'case', .016, MET); box((.012, .255, .150), (-.052, 0, 0), 'bez', .008, MET); box((.008, .236, .078), (-.0575, 0, .026), 'scrn', .004, MET); box((.008, .150, .038), (-.0575, .043, -.046), 'scrn', .004, MET)
tube([(0, 0, -.08), (.03, 0, -.14), (.09, 0, -.20)], .018, 'black', MET)
SEGS = dict(zip('0123456789- ', ('abcdef', 'bc', 'abged', 'abgcd', 'fgbc', 'afgcd', 'afgcde', 'abc', 'abcdefg', 'abcdfg', 'g', '')))
def digit(y, z, h, par):   # seven-segment digit; +y is the reader's left
    w = h * .52; t_ = h * .125; x = -.0625; D = {}; L_ = lambda n, yy, zz, horiz: D.__setitem__(n, box((.0016, w - t_ * .9 if horiz else t_, t_ if horiz else h / 2 - t_ * .75), (x, y + yy, z + zz), 'ledoff', 0, par))
    L_('a', 0, h / 2, 1); L_('g', 0, 0, 1); L_('d', 0, -h / 2, 1); L_('f', w / 2, h / 4, 0); L_('b', -w / 2, h / 4, 0); L_('e', w / 2, -h / 4, 0); L_('c', -w / 2, -h / 4, 0); return D
FARE = [digit(y, .026, .046, MET) for y in (.045, .010, -.037, -.072)]; FDOT = box((.0016, .007, .007), (-.0625, -.0135, .003), 'ledoff', 0, MET); DIST = [digit(y, -.046, .021, MET) for y in (.058, .030)]; DDOT = box((.0016, .004, .004), (-.0625, .0445, -.0565), 'ledoff', 0, MET)
label('₹', .050, (-.062, .091, .026), (P2, 0, -P2), 'white', MET, .0006); label('KM', .021, (-.062, .001, -.046), (P2, 0, -P2), 'white', MET, .0006); label('FARE METER', .0115, (-.0585, .07, .0705), (P2, 0, -P2), 'white', MET, .0005)
for k, m in enumerate(('red', 'limep')): cyl(.0095, .012, (-.061, -.062 - .034 * k, -.046), m, (0, P2, 0), MET, 28, .002)
FLAG = empty('flag', (-.01, -.10, .088), MET); box((.016, .085, .034), (0, .0, .019), 'redp', .004, FLAG); label('FOR HIRE', .0145, (-.0088, 0, .019), (P2, 0, -P2), 'white', FLAG, .0005)
tube([(-.045, .132, -.02), (-.055, .147, -.035), (-.050, .150, -.060), (-.045, .136, -.075)], .0014, 'chrome', MET); cyl(.0105, .006, (-.056, .149, -.050), 'lead', (0, P2, .3), MET, 32, .0015)
def setm(fare=None, km=None):
    def put_(D, ch, on): [o.data.materials.__setitem__(0, on if k in SEGS[ch] else M['ledoff']) for k, o in D.items()]
    s_ = ('%05.2f' % fare).replace('.', '') if fare is not None else '    '; k_ = ('%03.1f' % km).replace('.', '') if km is not None else '  '
    if fare is not None and fare < 10: s_ = ' ' + s_[1:]
    [put_(D, ch, M['ledon']) for D, ch in zip(FARE, s_)]; [put_(D, ch, M['ledg']) for D, ch in zip(DIST, k_)]; FDOT.data.materials[0] = M['ledon' if fare is not None else 'ledoff']; DDOT.data.materials[0] = M['ledg' if km is not None else 'ledoff']
# ---------------------------------------------------------------- the see-through auto: a wire from the front wheel to the meter
WIRE = empty('wire', (0, 0, 0), AUTO); WP = [Vector(p) for p in ((1.02, .075, .215), (1.00, .11, .40), (.90, .16, .62), (.80, .21, .84), (.70, .26, 1.00), (.60, .295, 1.08), (.565, .30, 1.12))]; tube(WP, .009, 'cable', WIRE); cyl(.060, .018, (1.02, .062, .205), 'cable', (P2, 0, 0), WIRE, 40, .003); MAG = empty('mag', (1.02, .078, .205), WIRE); ball((.042, 0, 0), (.016, .012, .016), 'pulse', MAG, 20)
def along(u):
    L_ = [(b - a).length for a, b in zip(WP, WP[1:])]; s_ = max(0., min(.9999, u)) * sum(L_)
    for i, q in enumerate(L_):
        if s_ <= q: return WP[i].lerp(WP[i + 1], s_ / q)
        s_ -= q
    return WP[-1]
PUL = [ball((0, 0, 0), (.026, .026, .026), 'pulse', WIRE, 20) for _ in range(3)]
SKIN = [(o, o.data.materials[0]) for o in AUTO.children if o.type == 'MESH' and not o.get('dead') and o.data.materials and o.data.materials[0].name in ('black', 'yellow') and max(o.dimensions) > .44 and not (abs(o.location.z - .34) < .01)]
def ghost(on): [o.data.materials.__setitem__(0, (M['xb'] if m.name == 'black' else M['xy']) if on else m) for o, m in SKIN]
# ---------------------------------------------------------------- the order, the calendar, the certificate (the lot), the kilometre tiles (the road)
def cal(name, mon, day, sub): im, d = im_(800, 860, WHT); d.rectangle([0, 0, 800, 240], fill=REDc); tx(d, (400, 124), mon, 150, (255, 255, 255)); tx(d, (400, 500), day, 430, INKc); tx(d, (400, 780), sub, 92, (120, 120, 124)); return pic(name, im, .45, .2, .08)
cal('m1', 'MARCH', '1', '2025'); cal('m10', 'MARCH', '10', '2025'); CAL1 = panel(1.5, 1.61, .26, 'm1', 'paper', None); CAL10 = panel(1.5, 1.61, .26, 'm10', 'paper', None)
im, d = im_(900, 1240, WHT); d.rectangle([26, 26, 874, 1214], outline=(70, 100, 150), width=10); tx(d, (450, 120), 'CERTIFICATE', 92, (30, 50, 90)); tx(d, (450, 215), 'OF FITNESS', 92, (30, 50, 90)); tx(d, (450, 300), 'SPECIMEN', 40, (150, 150, 155))
for k in range(8): d.rounded_rectangle([90, 400 + 66 * k, (810 if k % 3 else 620), 420 + 66 * k], 9, fill=(176, 182, 194))
d.ellipse([560, 960, 780, 1180], outline=(70, 100, 150), width=12); tx(d, (670, 1070), 'FIT', 82, (70, 100, 150)); pic('cert', im, .5, .15, .06); CERT = panel(1.25, 1.72, .05, 'cert', 'paper', None, .006)
XX = empty('xx', (.05, 0, .92), CERT); [box((.05, 1.62, .17), (0, 0, 0), 'redp', .02, XX, (s * .86, 0, 0)) for s in (-1, 1)]
ORD = panel(2.3, 1.02, .08, 'stk', 'stickb', None, .01); im, d = im_(1100, 300, REDc); d.rounded_rectangle([16, 16, 1084, 284], 30, outline=(255, 255, 255), width=12); fit(d, (550, 158), 'പിൻവലിക്കും', 210, 980, (255, 255, 255)); pic('wdr', im, .4, .3, .15); WDR = panel(1.75, .48, .06, 'wdr', 'redp', None, .008)
PLI = empty('pli', (LOT + 1.25, 0, 0)); box((.62, 1.75, 1.02), (0, 0, .51), 'laterite', .03, PLI)
ROW = [empty('row%d' % k, (LOT, (k - 3) * 2.02, 0)) for k in range(8)]; RST = []
for e in ROW: e.instance_type = 'NONE'; e.instance_collection = ACOL; h_ = empty('hs', (0, 0, 0), e); s_, o_ = sticker(h_, 2); RST.append(s_)
KMS = [(0, 6, '₹30', '1.5 km', 'lime'), (6, 10, '+₹15', '1 km', 'grey2'), (10, 14, '+₹15', '1 km', 'lime'), (14, 18, '+₹15', '1 km', 'grey2'), (18, 20, '+₹7.50', '½ km', 'lime')]; M['grey2'] = paint('sun2', (.95, .46, .02)); KT = []
for k, (a_, b_, s1, s2, m) in enumerate(KMS):
    im, d = im_(760, 560, LIMc if m == 'lime' else YELc); fit(d, (380, 220), s1, 300 if k < 1 else 240, 690, INKc, FI); tx(d, (380, 450), s2, 120, INKc); pic('k%d' % k, im, .4, .3, .22); e = empty('kt', ((a_ + b_) / 2, 3.9, 0)); q = panel(2.75 if k < 4 else 2.1, 2.03 if k < 4 else 1.55, .14, 'k%d' % k, 'limep', e, .02); q.rotation_euler = (0, 0, -P2); q.location = (0, 0, 2.1); cyl(.04, 2.1, (0, .07, 1.05), 'steel', par=e, seg=20, w=0); KT.append((e, q, box((b_ - a_ - .06, 1.7, .008), ((a_ + b_) / 2, 1.5, .007), m, 0)))
bpy.ops.object.light_add(type='SPOT'); HLAMP = bpy.context.object; HLAMP.data.energy = 900; HLAMP.data.spot_size = math.radians(58); HLAMP.data.spot_blend = .7; HLAMP.data.color = (1, .82, .55); HLAMP.parent = AUTO; HLAMP.location = (1.36, 0, .80); HLAMP.rotation_euler = Vector((1, 0, -.16)).to_track_quat('-Z', 'Y').to_euler()
_sun = (SUN.data.energy, tuple(SUN.data.color), SUN.rotation_euler.copy(), bg.inputs['Strength'].default_value)
def night(on):
    SUN.data.energy = 1.5 if on else _sun[0]; SUN.data.color = (.45, .62, 1) if on else _sun[1]; bg.inputs['Strength'].default_value = .016 if on else _sun[3]; HLAMP.hide_render = not on
def fill(loc, tgt, e, size): FILL.hide_render = False; FILL.location = loc; FILL.data.energy = e; FILL.data.size = size; FILL.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def metcam(x, v, e, wide=0.):    # the passenger's look at the meter
    AUTO.location.z *= .10; AUTO.rotation_euler = [q * .10 for q in AUTO.rotation_euler]; fill((x + .0, 1.5 + .05, 1.42), (x + .55, 1.8, 1.17), 4.5, .4)
    look((x + lerp(-.05, .01, e), 1.5 + lerp(.19, .225, e), 1.262), (x + .55, 1.5 + lerp(.288, .296, e), 1.222), 40, 4, (x + .49, 1.8, 1.18))
S = [0, T[4], T[8], T[12], T[14], T[17], T[19], T[21], T[24], T[27], T[31], T[34], T[39], T[42], T[43], T[45]]
def bounce(u): return 1 - math.exp(-7 * u) * math.cos(16 * u) if u > 0 else 0.
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n)
    ride = n in (1, 2, 8, 11, 12, 13, 14, 15, 16); [setattr(o, 'hide_render', not ride) for o in PASS]; lot50 = n == 6; row = n in (3, 5)
    for i_ in INST: i_.instance_type = 'COLLECTION' if lot50 else 'NONE'; i_.hide_render = not lot50
    INST0.instance_type = 'COLLECTION' if lot50 else 'NONE'; INST0.hide_render = not lot50
    for k, e_ in enumerate(ROW): e_.instance_type = 'COLLECTION' if row else 'NONE'; vis(e_, row); vis(RST[k], row)
    vis(STK, False); [vis(q, False) for q in (CAL1, CAL10, CERT, ORD, WDR, WIRE, PLI)]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0); FILL.hide_render = True; night(n == 14); ghost(n == 8); setm(); FLAG.rotation_euler = (0, 0, 0)
    FILL.data.color = (1, .85, .7)
    for q in KT: vis(q[0], n == 12); q[2].hide_render = n != 12
    if n == 1:      # the sticker on the windscreen; on "ten days" it rolls down and drops
        x = -8 + .55 * v; drive(x, 1.5); pe = ramp(t, T[3] + .30, .62); fl = max(0, t - T[3] - .86); vis(STK, fl < .8); curl(STKO, pe); STK.location = WS + WN * (.022 + 2.6 * fl) - WU * .20 + Vector((0, 0, -.35 * fl - 4.9 * fl * fl)); STK.rotation_euler = (0, -.42 + 3 * fl, 0)
        look((x + lerp(3.55, 2.95, e), 1.5 + lerp(-1.15, -.62, e), lerp(1.34, 1.42, e)), (x + .25, 1.49, lerp(1.22, 1.31, e)), 36, 4, (x + .72, 1.45, 1.3)); fill((x + 4, .2, 2.6), (x + .6, 1.5, 1.2), 30, 1.4)
    elif n == 2:    # the meter, dark; the passenger looks at it
        x = -30 + 4 * v; drive(x, 1.5); metcam(x, v, e, .06); (T[7] - .1 <= t) and setm(None, None)
    elif n == 3:    # 1 March: the calendar, then a sticker on every auto
        drive(0, 1.5); on = t >= T[9]; CAL1.location = (LOT + 2.55, -4.0, .0); CAL1.rotation_euler = (0, 0, -.42); vis(CAL1, True); k0 = ramp(t, a - .25, .5); CAL1.scale = (1, 1, max(.02, (.6 + .4 * bounce(v * 1.2 + .25)) * (1 - ramp(t, T[10] - .12, .30)))); t > T[10] + .16 and vis(CAL1, False)
        for k, q in enumerate(RST): tk = T[10] + .15 + k * .17; w_ = ramp(t, tk, .22); vis(q, w_ > 0); q.scale = (1,) * 3; q.location = WS + WN * (.022 + .5 * (1 - w_)) - WU * .20
        w_ = ramp(t, T[10] - .25, 1.5); look((LOT + lerp(lerp(5.8, 5.5, e), 5.0, w_), lerp(lerp(-6.6, -6.0, e), -2.9, w_), lerp(1.75, 1.55, w_)), (LOT + lerp(2.3, .6, w_), lerp(-3.9, .25, w_), lerp(.98, 1.12, w_)), lerp(34, 30, w_), 6, (LOT + lerp(2.5, 1., w_), lerp(-4., -1, w_), 1.))
    elif n == 4:    # no sticker, no fitness certificate
        drive(LOT - 400 + 0, 1.5); AUTO.location = (LOT - .6, 0, 0); AUTO.rotation_euler = (0, 0, 0); vis(CERT, True); CERT.location = (LOT + 1.75, -.10, .03); CERT.rotation_euler = (0, -.06, -.10); w_ = ramp(t, T[13] + .55, .16); vis(XX, w_ > 0); XX.scale = (1, lerp(1.9, 1, w_), lerp(1.9, 1, w_)); XX.location.x = lerp(1.0, .05, w_)
        look((LOT + lerp(6.0, 5.3, e), lerp(-1.25, -.75, e), 1.35), (LOT + 1.5, -.02, 1.0), 36, 5, (LOT + 1.75, 0, .9))
    elif n == 5:    # most autos never carried it: along the row, one in eight has one
        drive(0, 1.5); [vis(q, k == 1) for k, q in enumerate(RST)]; [setattr(q, 'location', WS + WN * .022 - WU * .20) for q in RST]; y = lerp(-3.9, 5.2, sm(u * .96 + .02)); look((LOT + 5.1, y - 1.6, 1.5), (LOT + .5, y, 1.02), 31, 6, (LOT + 1, y, 1.))
    elif n == 6:    # the strike: fifty autos standing still
        drive(0, 1.5)
        for i, (gx, gy) in enumerate(GR): o = INST0 if i == 0 else INST[i - 1]; o.location = (LOT + gx, gy, 0); o.scale = (1, 1, 1)
        AUTO.location = (0, 0, 0); AUTO.rotation_euler = (0, 0, 0); look((LOT + lerp(25, 27.5, e), lerp(-6.5, -3.5, e), lerp(9, 15, e)), (LOT + lerp(3, 0, e), lerp(.4, 0, e), 0), 31, 11)
    elif n == 7:    # thirty rupees on the road, the driver behind them
        drive(0, 1.5)
        for k in range(3): show(COINS[k], True); dr = ramp(t, a + .12 + .22 * k, .38); COINS[k].location = (-1.05 + .92 * k, -.55, .40 + (1 - dr) * 3.2); COINS[k].rotation_euler = (0, 0, (1 - dr) * 3 + .10 * math.sin(v * 1.1 + k)); dr < .01 and show(COINS[k], False)
        w_ = ramp(t, T[20] - .35, 1.1); look((lerp(lerp(-1.9, -.9, e), .1, w_), lerp(-5.5, -3.0, w_), lerp(1.15, 1.45, w_)), (lerp(-.05, .06, w_), .6, lerp(.85, 1.22, w_)), lerp(37, 44, w_), 3.5, (0, lerp(-.55, 1.5, w_), .6))
    elif n == 8:    # see-through auto: one turn of the wheel, one signal to the meter
        x = -20 + 2.3 * v; drive(x, 1.5); AUTO.location.z *= .3; vis(WIRE, True); th = x / .205; MAG.rotation_euler = (0, th, 0); km = .3 + .9 * u; setm(30., km)
        for k, q in enumerate(PUL): ph = (th / (2 * math.pi)) % 1; uu = (ph + k) / 1.6; q.hide_render = uu > 1; q.location = along(uu)
        strip(LIME, -60, x); w_ = ramp(t, T[22] - .2, 1.5); look((x + lerp(3.0, -.28, w_), 1.5 + lerp(3.7, 2.62, w_), lerp(1.35, 1.36, w_)), (x + lerp(.25, .70, w_), 1.62, lerp(.92, .90, w_)), lerp(33, 34, w_), 6, (x + .8, 1.75, .8)); fill((x + 2.5, 5.2, 3), (x + .5, 1.5, .8), 60, 2.)
    elif n == 9:    # the empty way back, the meter dark
        x = lerp(4, -7, u); drive(x, -1.5, True); strip(LIME, -40, 8); strip(REDL, x, 8); look((x + lerp(-2.9, -1.2, e), -5.9 + .5 * u, lerp(1.75, 1.45, u)), (x + lerp(-.12, .3, e), -1.5, .84), lerp(34, 42, e), 3, (x + .6, -1.8, .9))
    elif n == 10:   # 10 March: the order falls
        drive(0, 1.5); AUTO.location = (LOT - 4.6, 2.6, 0); AUTO.rotation_euler = (0, 0, -.45); vis(CAL10, True); CAL10.location = (LOT + 1.35, -.02, 1.02); vis(PLI, True); CAL10.rotation_euler = (0, 0, .10); vis(ORD, True); w_ = ramp(t, T[29] - .15, .30); f_ = min(1., max(0, t - T[30] - .95) / .55) ** 2
        ORD.location = (LOT + 2.15, 0, .02); ORD.rotation_euler = (0, -.05 + f_ * (P2 + .04), -.06); CAL10.scale = (1, 1, .6 + .4 * bounce(v * 1.2 + .25)); ORD.scale = (1, 1, 1); w2 = ramp(t, T[30] + .05, .15); vis(WDR, w2 > 0); WDR.parent = ORD; WDR.location = (lerp(1.2, .05, w2), 0, .27); WDR.rotation_euler = (-.14, 0, 0)
        look((LOT + lerp(8.3, 7.5, e), lerp(-1.0, -.35, e), lerp(1.55, 1.7, e)), (LOT + 1.6, .02, 1.36), 34, 6, (LOT + 2.1, 0, .8))
    elif n == 11:   # the rate is still there: the meter wakes up
        x = -50 + 4 * v; drive(x, 1.5); metcam(x, v, e); on = t >= T[32] + .05; FLAG.rotation_euler = (1.45 * ramp(t, T[32] - .25, .35), 0, 0); on and setm(30., 0.)
    elif n == 12:   # five kilometres, priced piece by piece (4 m of road = 1 km)
        tt = [(T[34], 0), (T[35] + .5, 6.), (T[37], 6.6), (T[38] + .6, 17.), (b, 20.)]; x = next(lerp(p[1], q[1], sm((t - p[0]) / (q[0] - p[0])) * .35 + .65 * (t - p[0]) / (q[0] - p[0])) for p, q in zip(tt, tt[1:]) if t <= q[0] + 1e-6) if t < b else 20.
        drive(x, 1.5); on_ = (T[34] + .25, T[37] + .1, T[37] + .62, T[38] + .15, T[38] + .62)
        for k, (e_, q, st) in enumerate(KT): g = bounce((t - on_[k]) * 1.3); vis(e_, g > .02); e_.scale = (1, 1, max(.02, g)); st.hide_render = t < on_[k]
        look((x + lerp(.6, -.2, e), lerp(-4.6, -5.6, e), lerp(1.5, 1.8, e)), (x + lerp(.35, -.9, e), 2.4, lerp(1.95, 2.1, e)), 25, 7, (x, 1.2, 1))
    elif n == 13:   # the meter climbs to 82.50
        x = -70 + 4 * v; drive(x, 1.5); metcam(x, v, e); FLAG.rotation_euler = (1.45, 0, 0); k_ = ramp(t, a + .1, T[41] - .1 - a); km = lerp(1.5, 5, k_); setm(30 + 15 * (km - 1.5) if k_ < 1 else 82.5, km)
    elif n == 14:   # night
        x = -10 + 4.2 * v; drive(x, 1.5); look((x + 4.3 + .2 * v, -1.1, .95), (x + .5, 1.45, .98), 34, 3, (x + 1.1, 1.4, .8)); fill((x + .2, 1.5, 1.62), (x - .4, 1.5, .7), 7, .5); FILL.data.color = (1, .72, .42)
    elif n == 15:   # beyond the town
        x = 34 + 5.5 * v; drive(x, 1.5); look((x - 6.0, -1.9, 2.7), (x + 1.6, 1.25, 1.35), 28, 9, (x - 1, 1.5, 1.2))
    else:           # the question: the auto comes to us
        x = -14 + 1.9 * v; drive(x, 1.5); look((x + lerp(5.0, 3.6, e), 1.5 + lerp(-2.2, -1.15, e), lerp(1.05, 1.34, e)), (x + .25, 1.49, lerp(1.02, 1.17, e)), lerp(33, 36, e), 4, (x + .72, 1.45, 1.1)); fill((x + 4, .2, 2.6), (x + .6, 1.5, 1.2), 30, 1.4)
    if row: AUTO.location = (0, 0, 0); AUTO.rotation_euler = (0, 0, 0)   # the instances carry the source's own position
    for o in AUTO.children:
        if o.get('dead'): o.hide_render = True
    return info
INST0 = bpy.data.objects.new('i0', None); sc.collection.objects.link(INST0); INST0.instance_collection = ACOL
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); mw = AUTO.matrix_world; P = dict(seat=mw @ Vector((-.8, 0, .9)), driver=mw @ Vector((.05, 0, 1.4)), meter=MET.matrix_world @ Vector((-.05, 0, .09)), sensor=mw @ Vector((1.02, .09, .23)), roof=mw @ Vector((-.3, 0, 1.78)))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
L_ = [int(x) for x in os.environ['LIST'].split(',')] if os.environ.get('LIST') else range(F0, F1 + 1, ST)
import time
for f in L_:
    j = os.path.join(OUT, 'a%05d.json' % f)
    if os.path.exists(j) and not os.environ.get('FORCE'): continue
    t0 = time.time(); inf = state(f / FPS); sc.render.filepath = os.path.join(OUT, 'f%05d.jpg' % f); bpy.ops.render.render(write_still=True); json.dump(anchors(inf), open(j, 'w')); print('frame', f, round(time.time() - t0, 1), flush=True)
