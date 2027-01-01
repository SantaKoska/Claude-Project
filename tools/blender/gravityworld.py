# gravityworld: everything THE GRAVITY BILL needs: a small sunny street, a family house that tears out of the ground, a city above the clouds, a tower with one dial, and a morning when it snows houses.
# A person hanging upside down: flip(k, x, y, z). z is then the height of the feet, the head is below.
from lineworld import *; import lineworld as _ln
globals().update({k: v for k, v in vars(_ln).items() if not k.startswith('__')})
L_ = lambda n, c, r=.85, s=90, k=.4: fabric('gv_' + n, c, r, s, k)
WORLDS.update(
    gday=(('#d4ecf8', '#86c8f4', '#3a7cd8', '#ffffff', .8), 1.05, (3.0, '#fff0d0', 44, 210, 2)),
    gnight=(('#8a7ad0', '#3a3e9c', '#141a50', '#a090e0', .5), 1.0, (1.1, '#b8c4ff', 42, 210, 4)),
    gsky=(('#6a6ad0', '#2c349a', '#0e1448', '#8a80e0', .25), 1.05, (1.4, '#c0ccff', 44, 212, 4)),
    gskyd=(('#ffe0c0', '#9ac8f4', '#4a84dc', '#fff4e4', .5), 1.05, (2.8, '#ffe8c4', 36, 208, 3)),
    gfall=(('#cfe8fa', '#8cc8f4', '#5a9ae8', '#ffffff', .3), 1.1, (2.9, '#fff2d8', 48, 205, 3)),
    groom_=(('#ffe8cc', '#d8c8b8', '#8a8a9a', '#ffe8cc', .0), .80, (.8, '#ffe4c0', 50, 205, 9)),
    groomn=(('#5a6ab0', '#3a4684', '#20284e', '#5a6ab0', .0), .85, (.3, '#b8c4ff', 50, 205, 9)),
    gtow=(('#d8e0ec', '#a0b0c8', '#5a6a8a', '#d8e0ec', .0), .75, (.6, '#e8f0ff', 50, 205, 9)),
    gtown=(('#8a9ad8', '#6070b8', '#3a4690', '#8a9ad8', .0), 1.25, (1.5, '#ccd6ff', 50, 205, 6)),
    gmorn=(('#ffd8a0', '#ffb0a0', '#6a90e8', '#fff0d8', .7), 1.1, (3.1, '#ffd8a0', 24, 160, 3)))
iron = lambda: mat('gv_iron', '#4a5260', .34, .9); iron2 = lambda: mat('gv_iron2', '#2c323e', .45, .9); rope2 = lambda: L_('rope', '#e0b878', .9, 40, .9); soilm = lambda: mat('gv_soil', '#7a4a2c', .95); soil2 = lambda: mat('gv_soil2', '#5a3520', .95); grassm = lambda: mat('gt_g', '#7cc24a', .95)
# ================================================================ people
class Gv(Ln):
    """o['wool'] woolly hat, o['pan'] a saucepan as a helmet, o['gown'] dressing gown, o['ironshoes'], o['topper'], o['mono'] an eyeglass, o['shawl2'], o['headsc'] headscarf"""
    def _build(self, r):
        super()._build(r); o = self.o; n = self.name; B = lambda k, w='head': r.bind_world(k, w); hc = r.head_c; hw, hh = self.HW, self.HH; mid, neck, hips = B('mid'), B('neck'), B('hips'); fy = mid.y - .145; cz = (mid.z + neck.z) / 2; top = hc.z + hh / 2
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        if o.get('wool'):
            m, m2 = L_('wool', o['wool'], .95, 40, 1.), L_('wool2', '#fff2d8', .95, 40, 1.); on(rbox('wo', hw + .09, hw * .95 + .10, .22, .10, m, 6), 'head', (0, hc.y + .01, top + .03)); on(rbox('wo2', hw + .11, hw * .95 + .12, .10, .045, m2, 5), 'head', (0, hc.y + .01, top - .055)); on(nw_ball(.085, m2), 'head', (.02, hc.y + .02, top + .20))
            [on(rbox('wo3', .065, .15, .20, .03, m, 4), 'head', (s * (hw / 2 + .035), hc.y + .02, hc.z + .05)) for s in (-1, 1)]
        if o.get('pan'): m = mat('pan_', '#c8d0dc', .16, .95); on(cyl('pn', .285, .24, m, 36), 'head', (0, hc.y + .01, top + .07), (-.10, .06, 0), 'pan'); on(torus(.287, .016, m, 36, 8), 'head', (0, hc.y + .0, top - .05), (-.10, .06, 0), 'pan'); on(rbox('pn2', .055, .46, .035, .015, mat('pan_h', '#2a2430', .5), 3), 'head', (.05, hc.y + .48, top + .12), (.10, 0, 0), 'pan'); [on(rbox('pn3', .03, .03, .34, .01, L_('pst', '#c8402e', .9, 40, .6)), 'head', (s * (hw / 2 + .03), hc.y - .04, hc.z + .0), key='pan') for s in (-1, 1)]; on(rbox('pn4', hw + .07, .05, .03, .012, L_('pst', '#c8402e', .9, 40, .6)), 'head', (0, hc.y - .04, hc.z - hh / 2 - .01), key='pan')
        if o.get('gown'):
            m, m2 = L_('gown', o['gown'], .95, 30, 1.), L_('gown2', '#ffe0a0', .95, 30, 1.); on(rbox('gw', .60, .36, .34, .07, m, 5), 'hips', (0, mid.y + .01, hips.z - .15)); [on(rbox('gw2', .11, .03, .46, .012, m2, 3), 'chest', (s * .085, fy - .018, cz - .02), (0, -s * .30, 0)) for s in (-1, 1)]; on(rbox('gw3', .62, .385, .075, .03, m2, 3), 'mid', (0, mid.y + .005, mid.z - .09)); [on(rbox('gw4', .05, .03, .24, .012, m2, 3), 'hips', (.05 + s * .035, fy - .065, hips.z - .05), (0, s * .2, 0)) for s in (-1, 1)]
        if o.get('ironshoes'):
            for s in 'LR': f = B('ft' + s); c = (f.x, f.y - .10, f.z - .01); on(rbox('is', .25, .44, .20, .05, iron(), 4), 'ft' + s, c, key='iron'); on(rbox('is2', .28, .48, .06, .02, iron2(), 3), 'ft' + s, (c[0], c[1], c[2] - .09), key='iron'); [on(cyl('is3', .018, .02, steel(), 8), 'ft' + s, (c[0] + x, c[1] - .225, c[2] + .0), (X90, 0, 0), 'iron') for x in (-.07, 0, .07)]; [on(rbox('is4', .20, .018, .018, .006, L_('lace', '#e8dcc0', .9, 40, .6)), 'ft' + s, (c[0], c[1] - .06 + i * .06, c[2] + .105), (0, 0, .25 * (-1) ** i), 'iron') for i in range(3)]
        if o.get('topper'): m = L_('topp', o['topper'], .6, 60, .4); on(cyl('tp', .36, .03, m, 40), 'head', (0, hc.y, top + .0)); on(cyl('tp2', .225, .52, m, 36, .25), 'head', (0, hc.y, top + .26)); on(cyl('tp3', .232, .07, L_('topb', '#a8242e', .6, 50, .4), 36), 'head', (0, hc.y, top + .05))
        if o.get('mono'): on(torus(.082, .012, gold2(), 26, 8), 'head', (.105, hc.y - hw * .5 - .005, hc.z + .035), (X90, 0, 0)); on(rbox('mc', .008, .008, .34, .003, gold2()), 'head', (.19, hc.y - hw * .5 + .0, hc.z - .12), (0, .12, 0))
        if o.get('headsc'): m = L_('hsc', o['headsc'], .9, 50, .5); on(rbox('hs', hw + .09, hw * .95 + .08, .18, .08, m, 5), 'head', (0, hc.y + .02, top + .0)); [on(rbox('hs2', .07, .36, .40, .03, m, 4), 'head', (s * (hw / 2 + .03), hc.y + .05, hc.z + .06)) for s in (-1, 1)]; on(rbox('hs3', .16, .08, .10, .04, m, 4), 'head', (0, hc.y - hw * .35, hc.z - hh / 2 - .03))
_Q = dict(mood='calm', shoes='#5a3a28', jacket='plain', weave=70, weave_k=.5, per=54, freckles=False, nostrap=1)
_T = dict(_Q, name='theo', scale=1.80, coat='#f0b428', trim='#d8502a', inner='#fff2d8', pants='#3a5a8a', shoes='#c8402e', hair2=('#4a2414', '#a8582c'), hair_kind='messy', eye='#3a9a78', brow='#4a2414', skin='#f0c09a', jacket='knit', freckles=True, seed=7)
CAST.update(
    theo=dict(_T, wool='#d8502a'), theop=dict(_T, name='theop', wool='#d8502a', pan=1),
    gmum=dict(_Q, name='gmum', scale=2.12, coat='#3aa88a', trim='#ffd060', inner='#fff2d8', pants='#4a4a78', shoes='#5a3a28', hair2=('#4a2414', '#b8622e'), hair_kind='bob', eye='#3a9a78', brow='#4a2414', skin='#f4c6a2', jacket='knit', seed=5),
    gdadt=dict(_Q, name='gdadt', scale=2.26, coat='#5a78b8', trim='#3a5488', inner='#fff2d8', pants='#6a5240', shoes='#3a2418', hair2=('#2a1810', '#6a4028'), hair_kind='neat', eye='#7a5a34', brow='#2a1810', skin='#e8b088', jacket='plain', moust='#3a2418', seed=9),
    lopez=dict(_Q, name='lopez', scale=2.12, coat='#a83a5a', trim='#7a2440', inner='#fff2d8', pants='#e8dcc8', shoes='#c87a3a', hair2=('#1a1210', '#4a3a34'), hair_kind='neat', eye='#6a4a2a', brow='#1a1210', skin='#c8885c', jacket='plain', gown='#a83a5a', moust='#1a1210', seed=3),
    gran=dict(_Q, name='gran', scale=1.94, coat='#6a8ad8', trim='#4a62a8', inner='#fff2d8', pants='#6a8ad8', shoes='#8a4a5a', hair2=('#c8c4cc', '#ffffff'), hair_kind='bob', eye='#3a9a78', brow='#e8e4e8', skin='#f0c8a8', jacket='dress', vest='#f0e4ff', shawl='#ff9a6a', glasses=1, old=True, hrad=.0016, seed=8),
    ounce=dict(_Q, name='ounce', scale=2.30, coat='#3a3450', trim='#a89058', inner='#e8e0f0', pants='#2a2638', shoes='#2c323e', hair2=('#7a7684', '#c8c4d4'), hair_kind='neat', eye='#8a9ab0', brow='#5a5664', skin='#ead4c8', jacket='coat', tie='#a8242e', topper='#2a2638', mono=1, ironshoes=1, mood='determined', old=True, hrad=.0016, seed=6),
    ouncen=dict(_Q, name='ouncen', scale=2.30, coat='#3a3450', trim='#a89058', inner='#e8e0f0', pants='#2a2638', shoes='#f0a0a8', hair2=('#7a7684', '#c8c4d4'), hair_kind='neat', eye='#8a9ab0', brow='#5a5664', skin='#ead4c8', jacket='coat', tie='#a8242e', mono=1, mood='shock', old=True, hrad=.0016, seed=6),
    coll=dict(_Q, name='coll', scale=2.34, coat='#4a5468', trim='#2c3444', inner='#e8e8ee', pants='#343c4c', shoes='#2c323e', hair2=('#16141a', '#3a3640'), hair_kind='neat', eye='#6a7a8a', brow='#16141a', skin='#e0b8a0', jacket='coat', tie='#16141a', topper=None, bigcap='#4a5468', ironshoes=1, mood='determined', seed=11))
GVP = ('theo', 'theop', 'gmum', 'gdadt', 'lopez', 'gran', 'ounce', 'ouncen', 'coll')
def who(n): return need('p_' + n, lambda: Gv(CAST[n])) if n in GVP else _ln.who(n)
def at(n, x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., **f):
    k = who(n); s = CAST[n]['scale']; k.root.scale = (s * .88, s * .9, s * 1.06) if n in ('ounce', 'ouncen') else (s,) * 3; stand(k, x, y, rz, clip, t, z, **f); k.root.rotation_euler.x = k.root.rotation_euler.y = 0; return k
def flip(k, x=None, y=None, z=None, a=PI, fwd=0.):
    """turn a person over: a = PI hangs upside down with the feet at height z; fwd leans it"""
    rz = k.root.rotation_euler.z; k.root.rotation_mode = 'XYZ'; k.root.rotation_euler = (fwd, a, rz)
    if z is not None: k.root.location = (k.root.location.x if x is None else x, k.root.location.y if y is None else y, z)
    return k
def floaty(k, t, z=0., a=.10, ph=0.): k.root.location.z += z + .10 * math.sin(t * 1.3 + ph); k.root.rotation_euler.y = a * math.sin(t * .9 + ph); k.root.rotation_euler.x = .5 * a * math.cos(t * .8 + ph); return k
def line_(name, a, b, r=.035, sag=.0, m=None):      # a rope between two points that move
    o = need('ro_' + name, lambda: cyl('ro', r, 1., m or rope2(), 8)); a, b = V3(*a), V3(*b); d = b - a; o.location = (a + b) / 2; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.scale = (1, 1, d.length); return o
# ---------------------------------------------------------------- animals
CATP = {}
def _cat():
    r = grp('cat'); m, w, b = L_('cat', '#f08a2a', .9, 30, .8), mat('cat_w', '#fff2e0', .8), blackm(); box(r, (.44, .92, .42), (0, 0, .62), m, .16, seg=5); box(r, (.30, .60, .12), (0, -.05, .42), w, .05, seg=3); h = joint('ch', r, (0, -.50, .90)); CATP['h'] = h; box(h, (.60, .50, .52), (0, 0, 0), m, .16, seg=5); [cone(h, (s * .19, .02, .32), .12, .01, .22, m, 4) for s in (-1, 1)]; box(h, (.30, .08, .18), (0, -.24, -.12), w, .05, seg=3); box(h, (.08, .05, .05), (0, -.285, -.05), mat('cat_n', '#e0607a', .5), .02)
    for s in (-1, 1): box(h, (.15, .04, .15), (s * .15, -.245, .06), mat('cat_e', '#c8f04a', .2), .05, seg=3); box(h, (.05, .03, .12), (s * .15, -.268, .05), b, .015); box(h, (.17, .05, .05), (s * .15, -.262, .145), m, .015, (0, s * .22, 0)); [box(h, (.30, .012, .012), (s * .32, -.24, -.10 + i * .05), w, .004, (0, -s * (.1 - .15 * i), 0)) for i in range(2)]
    for i, y in enumerate((-.25, .0, .22)): box(r, (.46, .09, .30), (0, y, .72), mat('cat_s', '#c85a14', .9), .05, seg=3)
    CATP['l'] = [joint('cl', r, (x, y, .46)) for x in (-.14, .14) for y in (-.32, .32)]; [(box(j, (.14, .15, .42), (0, 0, -.20), m, .05, seg=3), box(j, (.15, .19, .10), (0, -.03, -.40), w, .04, seg=3)) for j in CATP['l']]; tl = joint('tl', r, (0, .44, .74)); CATP['t'] = tl; P(curve([(0, 0, 0), (0, .25, .10), (0, .36, .36), (0, .28, .62)], .055, m), tl, (0, 0, 0)); return r
def cat(p, t=0., rot=(0, 0, 0), s=1., splay=0., look_=0.): r = need('cat', _cat); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; [setattr(j, 'rotation_euler', ((-1 if i % 2 == 0 else 1) * 1.0 * splay + .12 * math.sin(t * 9 + i) * splay, (1 if i < 2 else -1) * .9 * splay, 0)) for i, j in enumerate(CATP['l'])]; CATP['t'].rotation_euler = (.3 * math.sin(t * 3), .4 * math.sin(t * 2.3), 0); CATP['h'].rotation_euler = (0, 0, look_); return r
def _cow():
    r = grp('cow'); w, b, p = mat('cow_w', '#fffaf2', .75), mat('cow_b', '#2a2430', .75), mat('cow_p', '#f4a8b0', .6); box(r, (1.0, 1.9, .95), (0, 0, 1.25), w, .24, seg=5); [box(r, (1.02, d, h), (0, y, z), b, .14, seg=4) for y, z, d, h in ((-.35, 1.45, .55, .5), (.5, 1.2, .5, .62))]; h = joint('cwh', r, (0, -1.15, 1.75)); box(h, (.66, .62, .66), (0, 0, 0), w, .18, seg=5); box(h, (.60, .30, .34), (0, -.34, -.18), p, .12, seg=4); [box(h, (.08, .03, .08), (s * .13, -.49, -.17), b, .02) for s in (-1, 1)]; [ball(h, (s * .17, -.30, .12), .07, b) for s in (-1, 1)]; [ball(h, (s * .15, -.355, .15), .022, white_()) for s in (-1, 1)]; [box(h, (.30, .08, .16), (s * .44, .05, .14), b, .05, (0, s * .3, 0)) for s in (-1, 1)]; [cone(h, (s * .20, .05, .40), .06, .02, .20, mat('cow_h', '#e8d8b0', .5), 10) for s in (-1, 1)]; box(h, (.3, .1, .3), (0, -.28, .22), b, .05)
    [box(r, (.24, .26, .85), (x, y, .42), w, .06) for x in (-.32, .32) for y in (-.68, .68)]; [box(r, (.25, .27, .18), (x, y, .09), b, .04) for x in (-.32, .32) for y in (-.68, .68)]; box(r, (.5, .5, .2), (0, .45, .72), p, .09); box(r, (.07, .07, .8), (0, 1.0, 1.1), w, .02, (.15, 0, 0)); ball(r, (0, 1.06, .68), .10, b); P(torus(.12, .03, brass(), 16, 6), h, (0, -.15, -.42), (X90, 0, 0)); return r
def cow(p, rot=(0, 0, 0), s=1., n='a'): r = need('cow' + n, _cow); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
# ---------------------------------------------------------------- houses that can fly
GC = ('#f07a5a', '#ffd05a', '#5ab8e0', '#8ad07a', '#f090b8', '#b89af0', '#f0f0e0', '#ffa84a')
def _hut(r, c, seed=0, w=4.2, d=3.6, h=3.4, soil=True, lit=False, face=True):
    """a house with its front at -y and a lump of garden under it"""
    R = random.Random(seed * 7 + 3); m, wh, rf = mat('hu_' + c[1:], c, .82), white_(), mat('hu_r%d' % (seed % 4), ('#c8452e', '#3a6a8a', '#8a4a6a', '#4a8a5a')[seed % 4], .7); gl = glow('hu_lit', '#ffd070', 3.2) if lit else mat('hu_gl', '#8ad0f0', .12, .2, '#ffe0a0', .25); nosamp(gl)
    box(r, (w, d, h), (0, 0, h / 2), m, .10); box(r, (w + .2, d + .2, .4), (0, 0, .2), mat('sc_s', '#b8a890', .9), .06); _pw._lw.rw.prism(r, (0, 0, h), d, w, 2.2, rf, .4); box(r, (.6, .6, 1.5), (w * .27, .5, h + 1.5), mat('hu_ch', '#b05a3a', .9), .05); f = -d / 2
    box(r, (1.3, .16, 2.3), (-w * .22, f, 1.15), wh, .05); box(r, (1.05, .2, 2.1), (-w * .22, f - .02, 1.05), mat('hu_d%d' % (seed % 3), ('#2f6fb8', '#c8402e', '#3a8a5a')[seed % 3], .45), .05); ball(r, (-w * .22 + .38, f - .15, 1.05), .07, brass()); wins = [(w * .25, 1.5, 1.15)] + [(x, h + .55, .85) for x in (0,)]
    for x, z, q in wins: box(r, (q + .26, .16, q + .26), (x, f, z), wh, .05); box(r, (q, .2, q), (x, f - .02, z), gl, .03); box(r, (.07, .24, q), (x, f - .02, z), wh, .01); box(r, (q, .24, .07), (x, f - .02, z), wh, .01)
    box(r, (1.5, .36, .28), (w * .25, f - .2, .78), mat('r_fence', '#c08a54', .85), .04); [ball(r, (w * .25 - .55 + i * .28, f - .22, 1.0), .15, mat('hu_f%d' % (i % 3), ('#ff4a6a', '#ffd23a', '#ffffff')[i % 3], .8)) for i in range(5)]; [box(r, (.16, q * .9, .9), (s * (w / 2), 0, 1.7), wh, .04) for s in (-1, 1) for q in (1.1,)]; [box(r, (.20, .8, .7), (s * (w / 2 + .01), 0, 1.7), gl, .03) for s in (-1, 1)]
    if soil:      # the root of the tooth
        box(r, (w + 1.3, d + 1.3, .5), (0, 0, -.22), grassm(), .16, seg=3); [box(r, (w + 1.1 - i * .8, d + 1.1 - i * .7, .8), (R.uniform(-.15, .15), R.uniform(-.15, .15), -.75 - i * .65), (soilm(), soil2())[i % 2], .26, (0, 0, R.uniform(-.1, .1)), seg=3) for i in range(4)]; ball(r, (0, 0, -3.3), (.9, .8, .8), soilm())
        for i in range(9): x, y = R.uniform(-1.6, 1.6), R.uniform(-1.3, 1.3); z = -2.2; P(curve([(x, y, z), (x + R.uniform(-.3, .3), y + R.uniform(-.3, .3), z - .7), (x + R.uniform(-.5, .5), y + R.uniform(-.4, .4), z - R.uniform(1.2, 2.2))], .045, soil2()), r, (0, 0, 0))
        P(curve([(1.1, -.4, -1.6), (1.1, -.5, -2.9), (1.5, -.5, -3.2)], .10, mat('hu_pi', '#8a98a8', .4, .8)), r, (0, 0, 0)); [ball(r, (s * (w / 2 + .38), f - .1, .3), (.34, .34, .38), (G1, G2)[seed % 2]()) for s in (-1, 1)]
    return r
def hut(n, c, p, rot=(0, 0, 0), s=1., seed=0, soil=True, lit=False): r = need('hut_' + n, lambda: (lambda g: (_hut(g, c, seed, soil=soil, lit=lit), g)[1])(grp('hut_' + n))); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
HMOD = []
def _hmods(lit=False):      # six houses as modules, for the street, the sky and the morning
    for i in range(6): _asmod('hh%d%d' % (i, lit), lambda: _hut(grp('hm%d%d' % (i, lit)), GC[i], i, 3.8 + .3 * (i % 3), 3.4, 2.9 + .5 * (i % 2), True, lit))
def houses(name, L, lit=False):
    """L = [(module, x, y, z, rot, scale)]"""
    _hmods(lit); r = grp('hs_' + name); E = []
    for i, x, y, z, rot, s in L: e = inst(MOD['hh%d%d' % (i % 6, lit)], r, (x, y, z), 0, s); e.rotation_euler = rot; E.append(e)
    HSE[name] = E; return r
HSE = {}
# ---------------------------------------------------------------- the street
def _gstreet():
    r = grp('gstreet'); P(_plane(grassm(), 160), r, (0, 0, -.03)); box(r, (120, 5.0, .06), (0, -4.2, .0), mat('gs_r', '#c8b8a8', .9), .02); box(r, (120, 1.3, .16), (0, -1.1, .04), mat('gs_p', '#ecdcc0', .9), .04); [box(r, (1.5, .12, .07), (x, -4.2, .0), white_(), .01) for x in range(-40, 41, 4)]
    for x in range(-27, 28, 9): cone(r, (x + 4.4, -1.2, 1.9), .07, .09, 3.8, iron2(), 10); ball(r, (x + 4.4, -1.2, 3.95), .26, glow('gs_l', '#ffe8b0', 2.2)); cone(r, (x + 4.4, -1.2, 4.25), .32, .06, .18, iron2(), 14)
    R = random.Random(3); [_tree(r, x, y, s, (G1, G2, G3)[i % 3](), i) for i, (x, y, s) in enumerate(((-13, 8, 1.6), (13.5, 9, 1.8), (4.6, 10, 1.5), (-4.5, 11, 1.7), (22, 10, 1.9), (-23, 9, 1.7)))]; [ball(r, (R.uniform(-60, 60), R.uniform(40, 90), -4), (R.uniform(14, 22), R.uniform(8, 12), R.uniform(9, 15)), mat('r_hill0%d' % (i % 2), ('#7fc04a', '#96cf58')[i % 2], .95)) for i in range(12)]; return r
def street_(k=1., w='gday', own=True, lit=False, z=0., rot=(0, 0, 0)):
    """the small street; own = the family's yellow house in the middle, z lifts it out"""
    need('gstreet', _gstreet); _hmods(lit); need('hs_st%d' % lit, lambda: houses('st%d' % lit, [(i * 5 + 2, x, 2.6, .02, (0, 0, 0), 1.05) for i, x in enumerate((-28.4, -21.4, -14.4, -7.4, 7.4, 14.4, 21.4, 28.4))], lit)); look(w, k)
    if own: return hut('own%d' % lit, '#ffcf4a', (0, 2.4, .02 + z), rot, 1.12, 1, True, lit)
def _hole(): r = grp('ghole'); P(cyl('gh', 3.3, .05, soil2(), 9), r, (0, 2.4, .02)); R = random.Random(4); [box(r, (R.uniform(.4, .9),) * 3, (3.1 * math.cos(a), 2.4 + 2.9 * math.sin(a), .12), soilm(), .12, (R.random(), R.random(), 0)) for a in np.linspace(0, math.tau, 20, endpoint=False)]; P(cyl('gh2', 2.7, .06, mat('gh_d', '#2a1810', .95), 9), r, (0, 2.4, .035)); return r
def ghole(): return need('ghole', _hole)
# ---------------------------------------------------------------- the room. The floor is z = 0, the ceiling z = 6.2
RM = {}
def _groom():
    r = grp('groom'); wl = mat('gr_w', '#f4c89a', .9); wl2 = mat('gr_w2', '#c87a52', .8); fl = mat('gr_f', '#b8794a', .6); tr = mat('gr_t', '#fff0d8', .7); box(r, (14, 12, .3), (0, 0, -.15), fl, .02); [box(r, (.03, 12, .31), (x, 0, -.145), mat('gr_f2', '#8a5430', .7), .005) for x in np.arange(-7, 7.1, .9)]; box(r, (14, 12, .3), (0, 0, 6.35), mat('gr_c', '#fff4e0', .9), .02)
    for x0, x1 in ((-7, .7), (3.7, 7)): box(r, (x1 - x0, .3, 6.2), ((x0 + x1) / 2, 5.0, 3.1), wl, .02)
    box(r, (3.0, .3, 1.7), (2.2, 5.0, .85), wl, .01); box(r, (3.0, .3, 1.5), (2.2, 5.0, 5.45), wl, .01); [box(r, (14, .36, 1.1), (0, 4.98, .55), wl2, .03)]; box(r, (14, .42, .14), (0, 4.94, 1.14), tr, .04); [box(r, (.3, 12, 6.2), (s * 6.6, 0, 3.1), wl, .02) for s in (-1, 1)]
    [box(r, (.22, .5, 3.3), (2.2 + s * 1.5, 4.9, 3.2), tr, .05) for s in (-1, 1)]; [box(r, (3.34, .56, .26), (2.2, 4.9, z), tr, .05) for z in (1.68, 4.72)]; box(r, (.10, .2, 3.0), (2.2, 5.0, 3.2), tr, .02); box(r, (3.0, .2, .10), (2.2, 5.0, 3.2), tr, .02); [box(r, (.5, .16, 3.5), (2.2 + s * 1.85, 4.72, 3.15), L_('curt', '#e86a5a', .95, 40, .8), .10, seg=3) for s in (-1, 1)]; box(r, (5.0, .2, .3), (2.2, 4.72, 4.98), L_('curt', '#e86a5a', .95, 40, .8), .08)
    box(r, (2.2, .24, 4.1), (-3.3, 4.86, 2.05), tr, .05); box(r, (1.85, .26, 3.85), (-3.3, 4.82, 1.95), mat('gr_d', '#2f8fa0', .45), .06, seg=3); ball(r, (-2.6, 4.62, 1.9), .12, brass()); [box(r, (1.3, .30, 1.3), (-3.3, 4.80, z), mat('gr_d2', '#3fa4b4', .45), .08) for z in (1.1, 2.9)]; box(r, (1.9, .9, .06), (-3.3, 4.0, .04), L_('gmat', '#8a5a3a', .98, 30, 1.), .03); return r
def _gtable(): r = grp('gtable'); w = mat('gt_w', '#a8683a', .5); box(r, (2.9, 1.7, .16), (0, 0, 1.75), w, .05); [box(r, (.18, .18, 1.7), (x, y, .85), w, .04) for x in (-1.25, 1.25) for y in (-.65, .65)]; return r
def gtable(p=(0, 1.4, 0), rot=(0, 0, 0)): r = need('gtable', _gtable); r.location = p; r.rotation_euler = rot; return r
def _piano(): r = grp('piano'); b = mat('pi_b', '#3a2030', .2); box(r, (2.6, .9, 2.5), (0, 0, 1.25), b, .07); box(r, (2.6, .7, .22), (0, -.65, 1.25), b, .05); box(r, (2.35, .42, .08), (0, -.72, 1.40), white_(), .02); [box(r, (.07, .26, .08), (-1.05 + i * .165, -.66, 1.46), blackm(), .01) for i in range(13) if i % 7 not in (2, 6)]; [box(r, (.16, .16, 1.2), (s * 1.15, -.85, .6), b, .03) for s in (-1, 1)]; return r
def piano(p, rot=(0, 0, 0), s=1.): r = need('piano', _piano); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _sofa(c): r = grp('sofa'); m, m2 = L_('sofa' + c[1:], c, .95, 30, .9), L_('sofa2' + c[1:], '#ffe0a0', .95, 30, .9); box(r, (3.0, 1.3, .55), (0, 0, .55), m, .16, seg=4); box(r, (3.0, .45, 1.25), (0, .55, 1.05), m, .18, seg=4); [box(r, (.42, 1.35, .95), (s * 1.45, 0, .72), m, .17, seg=4) for s in (-1, 1)]; [box(r, (1.18, 1.0, .24), (s * .62, -.08, .88), m2, .10, seg=4) for s in (-1, 1)]; [box(r, (.16, .16, .3), (x, y, .15), walnut(), .03) for x in (-1.3, 1.3) for y in (-.45, .45)]; return r
def sofa(p, rot=(0, 0, 0), s=1., c='#3a9a8a'): r = need('sofa' + c, lambda: _sofa(c)); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _glamp(): r = grp('glamp'); cone(r, (0, 0, 5.75), .018, .018, 1.0, blackm(), 6); cone(r, (0, 0, 5.1), .55, .14, .42, mat('gl_s', '#e8605a', .5), 28); ball(r, (0, 0, 4.92), .18, glow('gl_b', '#ffe0a0', 6.)); return r
def groom(k=1., w='groom_', lvl=3, lamp=True, table=True):
    """lvl: 3 = everything is there, 2 = no piano, 1 = no sofa, 0 = an empty room"""
    need('groom', _groom); look(w, k); need('grg', lambda: P(_plane(grassm(), 90), grp('grg_'), (0, 52, -1))); _hmods(False); need('grv', lambda: houses('grv', [(3, -2.5, 19, -.9, (0, 0, 0), 1.), (5, 5.8, 20, -.9, (0, 0, 0), 1.05), (0, 13, 21, -.9, (0, 0, 0), 1.)])); light(3, (0, -3.5, 5.9), (0, 1.5, 0), (420 if w == 'groom_' else 240) * k, '#fff0dc' if w == 'groom_' else '#a8b8ff', 4.5)
    lamp and need('glamp', _glamp)
    if lvl >= 3: piano((-3.9, .8, 0), (0, 0, X90 - .12), .95)
    if lvl >= 2: sofa((3.7, 1.3, 0), (0, 0, -1.15), .95, '#3a9a8a')
    if lvl >= 1 and table: gtable()
# ---------------------------------------------------------------- paper
def _gp(d, W, H_, s, y, size, col, hand_=False): d.text((W / 2, y * H_), s, font=fnt(size, hand_), fill=col, anchor='mm')
def _env(kind):
    c = dict(white=('#fff6e4', (60, 48, 90)), red=('#c4161a', (255, 236, 220)), sun=('#ffd23a', (120, 50, 20)))[kind]
    def dr(d, W, H_):
        k = W / 288; d.rectangle((8 * k, 8 * k, W - 8 * k, H_ - 8 * k), outline=c[1], width=int(5 * k))
        if kind == 'white': d.text((24 * k, 24 * k), 'CITY OF GRAVITY', font=fnt(int(17 * k)), fill=c[1]); _gp(d, W, H_, 'YOUR BILL', .46, int(44 * k), c[1]); _gp(d, W, H_, 'WATER · LIGHT · GRAVITY', .68, int(17 * k), (200, 60, 40)); d.ellipse((W - 62 * k, 20 * k, W - 22 * k, 60 * k), outline=(200, 60, 40), width=int(5 * k))
        if kind == 'red': _gp(d, W, H_, 'LAST NOTICE', .36, int(38 * k), c[1]); _gp(d, W, H_, 'GRAVITY ENDS AT MIDNIGHT', .62, int(17.5 * k), c[1]); d.line((40 * k, .78 * H_, W - 40 * k, .78 * H_), fill=c[1], width=int(4 * k))
        if kind == 'sun': _gp(d, W, H_, 'SUNLIGHT', .36, int(50 * k), (190, 40, 20)); _gp(d, W, H_, 'FIRST PAYMENT', .62, int(25 * k), c[1]); _gp(d, W, H_, 'FRIDAY', .80, int(30 * k), c[1])
    r = grp('env_' + kind); box(r, (1.84, .07, 1.16), (0, .045, 0), mat('env_' + kind, c[0], .7), .03); P(picture('env' + kind, 1.80, 1.12, dr, 460, .30, c[0]), r, (0, .004, 0)); return r
def env(kind, p, rot=(0, 0, 0), s=1.): r = need('env_' + kind, lambda: _env(kind)); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _postc():
    def dr(d, W, H_): d.rectangle((0, 0, W, H_ * .45), fill='#8ad4f4'); d.rectangle((0, H_ * .45, W, H_ * .74), fill='#2f8fd8'); d.rectangle((0, H_ * .74, W, H_), fill='#f8dc9a'); d.ellipse((W * .72, H_ * .06, W * .90, H_ * .06 + W * .18), fill='#ffd23a'); d.pieslice((W * .10, H_ * .46, W * .46, H_ * .92), 180, 360, fill='#e8453c'); d.line((W * .28, H_ * .6, W * .28, H_ * .95), fill='#fff8ea', width=10); _gp(d, W, H_, 'Seaside!', .22, int(W * .15), '#c83a4a', True)
    r = grp('postc'); box(r, (1.46, .05, 1.02), (0, .035, 0), cream(), .02); P(picture('postc', 1.40, .96, dr, 420, .30), r, (0, .004, 0)); return r
def postc(p, rot=(0, 0, 0), s=1.): r = need('postc', _postc); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
# ================================================================ second half: small things
def _mug(): r = grp('mug'); m = mat('mg', '#3a8ad8', .25); P(cyl('mg', .16, .30, m, 24), r, (0, 0, 0)); P(cyl('mg2', .135, .02, mat('mg_t', '#8a4a1e', .15), 24), r, (0, 0, .145)); P(torus(.10, .028, m, 16, 8), r, (.20, 0, 0), (X90, 0, 0)); return r
def mug(p, rot=(0, 0, 0), s=1.): r = need('mug', _mug); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
SP = []
def _soup():
    r = grp('soup'); m = mat('so_m', '#f07a1e', .08); P(cyl('bw', .30, .26, mat('bw_m', '#4a9ae0', .2), 32, .52), r, (0, 0, .13)); R = random.Random(5); SP[:] = [(ball(r, (0, 0, 0), q, m), R.uniform(-.34, .34), R.uniform(-.34, .34), R.uniform(0, 1), q) for q in [R.uniform(.07, .24) for _ in range(22)]]; P(cyl('sf', .47, .03, m, 32), r, (0, 0, .24)).name = 'soupf'; return r
def soup_(p, t, u, s=1.):
    """u seconds after the gravity went: the soup leaves the bowl in round drops"""
    r = need('soup', _soup); r.location = p; r.scale = (s,) * 3; f = bpy.data.objects.get('soupf'); f.scale = (max(.02, 1 - u * 1.4),) * 2 + (1,)
    for i, (o, x, y, d, q) in enumerate(SP): v = max(0, u - d * .7); o.location = (x * (1 + .5 * v) + .06 * math.sin(t * 2 + i), y * (1 + .5 * v), .25 + 1.05 * v ** 1.25); w = 1 + .14 * math.sin(t * 9 + i * 2); k = min(1, v * 4); o.scale = (q * w * k + .001, q * k / w + .001, q * w * k + .001)
def _bill():     # the long list that the machine prints
    def dr(d, W, H_):
        k = W / 300; n = int(H_ / (34 * k))
        for i in range(n): y = (i + .5) * 34 * k; d.text((16 * k, y), 'OUNCE', font=fnt(int(17 * k)), fill=(60, 50, 70), anchor='lm'); d.text((W - 16 * k, y), 'UNPAID', font=fnt(int(22 * k)), fill=(214, 40, 34), anchor='rm'); d.line((12 * k, y + 16 * k, W - 12 * k, y + 16 * k), fill=(200, 190, 170), width=int(2 * k))
    r = grp('bill'); P(picture('bill', 1.5, 5.1, dr, 260, .3, '#fff8ea'), r, (0, 0, -2.55)); return r
def bill_(p, rot=(0, 0, 0), s=1.): r = need('bill', _bill); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _hammer(): r = grp('hammer'); cone(r, (0, 0, .30), .05, .06, 1.0, walnut(), 12); box(r, (.24, .54, .24), (0, 0, .86), iron(), .05, seg=3); return r
def hammer_(p, rot=(0, 0, 0), s=1.): r = need('hammer', _hammer); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _fball(): r = grp('fball'); w = mat('fb_w', '#fffdf6', .35); ball(r, (0, 0, 0), .34, w); [P(cyl('fb', .11, .02, blackm(), 5), r, V3(*d).normalized() * .335, V3(*d).to_track_quat('Z', 'Y').to_euler()) for d in ((0, -1, .2), (.9, -.3, .3), (-.9, -.3, .1), (.4, -.5, -.9), (-.4, -.6, .95), (0, 1, 0), (.5, .3, 1))]; return r
def fball(p, t=0., s=1.): r = need('fball', _fball); r.location = p; r.rotation_euler = (t * 1.3, t * .7, 0); r.scale = (s,) * 3; return r
def _snowb(): r = grp('snowb'); m = L_('snow', '#ffffff', .95, 20, 1.); R = random.Random(3); ball(r, (0, 0, 0), 1., m); [ball(r, V3(R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1)).normalized() * .93, R.uniform(.10, .20), m) for _ in range(60)]; return r
def snowb(p, s=1., rot=(0, 0, 0), n='a'): r = need('snowb' + n, _snowb); r.location = p; r.scale = (s,) * 3; r.rotation_euler = rot; return r
def _babyb():      # a basket with a baby: the only heavy thing in the sky
    r = grp('babyb'); w = mat('bb_w', '#c88a48', .85); P(cyl('bk', .58, .46, w, 26, .74), r, (0, 0, .23)); [P(torus(.60 + i * .045, .045, mat('bb_w2', '#a86a30', .85), 30, 8), r, (0, 0, .04 + i * .13)) for i in range(4)]; P(curve([(-.72, 0, .42), (-.55, 0, 1.0), (0, 0, 1.25), (.55, 0, 1.0), (.72, 0, .42)], .05, w), r, (0, .25, 0)); box(r, (1.1, .9, .30), (0, -.02, .48), L_('bbl', '#8ad0f0', .95, 30, .9), .14, seg=4); h = joint('bbh', r, (0, -.05, .84)); BBY['h'] = h; sk = mat('bb_s', '#d89a70', .5); box(h, (.54, .46, .48), (0, 0, 0), sk, .16, seg=5); [ball(h, (s * .12, -.235, .03), .048, blackm()) for s in (-1, 1)]; [ball(h, (s * .135, -.262, .05), .014, white_()) for s in (-1, 1)]; [ball(h, (s * .19, -.215, -.08), (.05, .02, .035), mat('bb_c', '#f08a7a', .7)) for s in (-1, 1)]; P(curve([(-.07, -.238, -.08), (0, -.245, -.115), (.07, -.238, -.08)], .014, mat('bb_m', '#8a3028', .6)), h, (0, 0, 0)); P(curve([(0, 0, .22), (.05, -.02, .33), (-.02, -.03, .38)], .025, mat('bb_h', '#2a1810', .8)), h, (0, 0, 0))
    f = joint('bbf', r, (.34, -.42, .58)); BBY['f'] = f; box(f, (.16, .16, .30), (0, 0, .08), sk, .06, seg=4); box(f, (.16, .24, .13), (0, -.05, .24), sk, .055, seg=4); P(torus(.105, .030, mat('bb_r', '#ff4a78', .5), 18, 8), f, (0, 0, .06)); [ball(f, (s * .13, -.07, .08), (.10, .04, .07), mat('bb_r', '#ff4a78', .5)) for s in (-1, 1)]; return r
BBY = {}
def babyb(p, t=0., rot=(0, 0, 0), s=1.): r = need('babyb', _babyb); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; BBY['h'].rotation_euler = (.06 * math.sin(t * 2), .12 * math.sin(t * 1.7), .1 * math.sin(t * 1.1)); BBY['f'].rotation_euler = (.3 * math.sin(t * 5), .2 * math.sin(t * 4), 0); return r
def _tincan(): r = grp('tincan'); P(cyl('tc', .17, .34, steel(), 24), r, (0, 0, 0)); [P(torus(.172, .012, steel(), 24, 6), r, (0, 0, z)) for z in (-.15, -.05, .05, .15)]; P(cyl('tc2', .15, .01, blackm(), 24), r, (0, 0, .172)); return r
def tincan(p, rot=(0, 0, 0), s=1.): r = need('tincan', _tincan); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _ishoes():      # his two iron shoes, big, with long laces
    r = grp('ishoes')
    for s in (-1, 1): box(r, (.80, 1.5, .20), (s * .55, 0, .10), iron2(), .06, seg=3); box(r, (.72, .85, .55), (s * .55, -.30, .44), iron(), .22, seg=5); box(r, (.70, .72, 1.0), (s * .55, .34, .66), iron(), .18, seg=5); P(cyl('ih', .26, .06, blackm(), 24), r, (s * .55, .36, 1.16)); [P(cyl('ib', .05, .05, steel(), 10), r, (s * .55 + x, -.74, .30), (X90, 0, 0)) for x in (-.2, 0, .2)]; [P(curve([(s * .55 - .24, y, .70 + i * .10), (s * .55, y + .06, .80 + i * .10), (s * .55 + .24, y + .10, .72 + i * .10)], .030, L_('lace', '#e8dcc0', .9, 40, .6)), r, (0, 0, 0)) for i, y in enumerate((-.34, -.18, -.02))]
    return r
def ishoes(p, rz=0., s=1.): r = need('ishoes', _ishoes); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; return r
# ---------------------------------------------------------------- the city above the clouds
CC_ = {}
def _cloudfloor(r, z=-9., n=90, sp=46., seed=3):
    w = mat('cf_w', '#eef0ff', .95); R = random.Random(seed); [ball(r, (R.uniform(-sp, sp), R.uniform(-14, sp * 1.5), z + R.uniform(-1.5, 1.)), (R.uniform(4, 9), R.uniform(4, 8), R.uniform(2, 3.6)), w) for _ in range(n)]
SKY = []
def _gcity():
    r = grp('gcity'); _cloudfloor(r); R = random.Random(12); L = []
    P_ = [(-7.5, 7, -2.0), (7.8, 8, -.6), (-2.2, 15, 3.2), (-13, 17, 2.4), (12.5, 17, 3.8), (4.6, 21, 8.4), (-7.5, 25, 9.2), (18, 27, 8.8), (-20, 28, 7.2), (.6, 33, 14.4), (11.5, 34, 15.0), (-12.5, 36, 16.5), (23, 40, 17), (-26, 42, 14), (-3.5, 45, 22), (8, 48, 25), (16, 52, 23), (-17, 52, 24), (3, 30, .6), (-16, 33, 0), (19, 20, -2.4), (27, 32, 1.5), (-27, 24, -1.5), (-9, 48, 31), (12, 60, 33), (-2, 58, 36)]
    _hmods(True); houses('city', [(i, x, y, z, (R.uniform(-.06, .06), R.uniform(-.09, .09), R.uniform(-.35, .35)), R.uniform(.9, 1.15)) for i, (x, y, z) in enumerate(P_)], True); ro, pl = rope2(), mat('gc_pl', '#b8804a', .8); CC_['P'] = P_
    for a, b in ((0, 2), (2, 1), (2, 5), (3, 2), (1, 4), (5, 9), (6, 9), (6, 11), (4, 7), (9, 10), (10, 15), (14, 9), (11, 17), (3, 8)):      # bridges and washing lines
        p, q = V3(*P_[a]), V3(*P_[b]); d = (q - p); d.z *= .8; p = p + d.normalized() * 2.9 + UP * .2; q = q - d.normalized() * 2.9 + UP * .2
        if (a + b) % 3:
            N = int((q - p).length / .55); ang = math.atan2(d.y, d.x); S = []
            for i in range(N): u = (i + .5) / N; c = p.lerp(q, u) - UP * .7 * math.sin(PI * u); box(r, (.42, 1.1, .09), c, pl, .02, (0, 0, ang))
            for s in (-1, 1): off = V3(-math.sin(ang), math.cos(ang), 0) * .5 * s; P(curve([p.lerp(q, u) - UP * .7 * math.sin(PI * u) + off + UP * .8 for u in np.linspace(0, 1, 12)], .03, ro), r, (0, 0, 0))
        else:
            P(curve([p.lerp(q, u) + UP * (1.6 + .5 * math.sin(PI * u)) for u in np.linspace(0, 1, 12)], .03, ro), r, (0, 0, 0))      # the washing floats upwards
            for i in range(7): u = .14 + i * .12; c = p.lerp(q, u) + UP * (1.6 + .5 * math.sin(PI * u)); m = mat('wa%d' % (i % 5), ('#ff6a7a', '#ffffff', '#ffd23a', '#4ab8f0', '#8ad07a')[i % 5], .9); box(r, (.62, .05, .78), c + UP * .42, m, .03, (0, .1 * (-1) ** i, math.atan2(d.y, d.x))); [box(r, (.22, .06, .30), c + UP * .66 + V3(s * .36, 0, 0), m, .03, (0, s * .5, 0)) for s in (-1, 1) if i % 2 == 0]
    for i in range(40): a, b = P_[R.randrange(18)], P_[R.randrange(18)]; u = R.random(); c = V3(*a).lerp(V3(*b), u) + V3(R.uniform(-2, 2), R.uniform(-2, 2), R.uniform(0, 3)); ball(r, c, .15, glow('gc_l%d' % (i % 3), ('#ffc860', '#ff9a5a', '#ffe8a0')[i % 3], 7.)); P(cyl('ls', .015, .9, ro, 5), r, c - UP * .5)
    m = ball(r, (-15, 80, 47), 7.5, glow('gc_moon', '#fff2cc', 2.6)); R2 = random.Random(5); [ball(r, (R2.uniform(-70, 70), 95, R2.uniform(-4, 90)), R2.uniform(.10, .30), glow('gc_st', '#ffffff', 5.)) for _ in range(150)]; return r
def gcity(t=0., k=1., w='gsky'): _hmods(True); need('gcity', _gcity); look(w, k)
def _balc():     # a balcony: planks, a rail, things tied to it
    r = grp('balc'); pl = mat('gc_pl', '#b8804a', .8); w = mat('bl_w', '#f6ead2', .7); [box(r, (.56, 4.4, .16), (-3.9 + i * .6, 0, -.08), pl, .03) for i in range(14)]; box(r, (8.6, .3, .36), (0, -2.1, -.24), walnut(), .05); box(r, (8.6, 3.6, 2.2), (0, .2, -1.5), soilm(), .5, seg=3); [ball(r, (x, .2, -2.8), (1.4, 1.2, .9), soil2()) for x in (-2.4, 0, 2.4)]
    box(r, (9.4, .4, 6.4), (0, 2.4, 3.0), mat('bl_wall', '#e88a5a', .85), .05); box(r, (1.9, .2, 3.9), (-2.4, 2.16, 1.9), w, .05); box(r, (1.55, .24, 3.6), (-2.4, 2.14, 1.8), mat('bl_d', '#2f8fa0', .45), .05); box(r, (1.9, .2, 1.9), (1.9, 2.16, 2.7), w, .05); gl = glow('hu_lit', '#ffd070', 3.2); box(r, (1.6, .24, 1.6), (1.9, 2.14, 2.7), gl, .03); box(r, (.08, .28, 1.6), (1.9, 2.14, 2.7), w, .01); box(r, (1.6, .28, .08), (1.9, 2.14, 2.7), w, .01); [box(r, (9.8, 1.0, .22), (0, 2.0, 6.2), mat('hu_r0', '#c8452e', .7), .06)]
    [ball(r, (x, 1.7, 5.6 + .25 * math.sin(x * 2)), .15, glow('gc_l%d' % (i % 3), ('#ffc860', '#ff9a5a', '#ffe8a0')[i % 3], 7.)) for i, x in enumerate(np.linspace(-4.2, 4.2, 9))]; return r
def balc(t=0., k=1., w='gsky', back=True): need('balc', _balc); gcity(t, k, w) if back else look(w, k)
def _clouds2(): r = grp('clouds2'); R = random.Random(6); w = mat('cl_w', '#ffffff', .9); CL2[:] = []; [(lambda j, n: ([ball(j, ((q - n / 2) * 1.3 + R.uniform(-.3, .3), R.uniform(-.5, .5), R.uniform(-.2, .5)), R.uniform(.8, 1.4), w) for q in range(n)], CL2.append((j, V3(R.choice((-1, 1)) * R.uniform(5, 18), R.uniform(4, 40), R.uniform(0, 40)), R.uniform(.8, 1.7)))))(joint('c2', r, (0, 0, 0)), R.randint(3, 5)) for _ in range(16)]; return r
CL2 = []
def clouds2(t, v=6.): need('clouds2', _clouds2); [(setattr(j, 'location', (p.x, p.y, (p.z + v * t) % 40 - 18)), setattr(j, 'scale', (s,) * 3)) for j, p, s in CL2]
# ---------------------------------------------------------------- the town from above, with the tower in the middle
def _gtop():
    r = grp('gtop'); P(_plane(grassm(), 500), r, (0, 0, 0)); R = random.Random(9); rd = mat('gs_r', '#c8b8a8', .9); [box(r, (5, 400, .1), (x, 0, .05), rd, .01) for x in (-44, -15, 15, 44)]; [box(r, (400, 5, .1), (0, y, .06), rd, .01) for y in (-44, -15, 15, 44)]
    L = []
    for gx in range(-4, 5):
        for gy in range(-4, 5):
            if abs(gx) <= 0 and abs(gy) <= 0: continue
            for q in range(3): x, y = gx * 29 + (q - 1) * 7.2, gy * 29 + R.uniform(-4, 4); (abs(x) > 9 or abs(y) > 9) and L.append((R.randrange(6), x, y, .0, (0, 0, R.choice((0, X90, PI, -X90))), R.uniform(1., 1.25)))
    houses('top', L); [ball(r, (R.uniform(-130, 130), R.uniform(-130, 130), 1.5), R.uniform(1.4, 2.8), (G1, G2, G3)[i % 3]()) for i in range(130)]; _tower(r); return r
def _tower(r):      # one tower, one turning light
    st, s2 = mat('tw_s', '#8a94a8', .7), mat('tw_s2', '#6a7488', .7); P(cyl('tw', 4.6, 30, st, 12, 3.4), r, (0, 0, 15)); [P(cyl('tw2', 4.7 - z * .04, .7, s2, 12), r, (0, 0, z)) for z in (1, 9, 17, 25)]; P(cyl('tw3', 5.2, 1.2, s2, 12), r, (0, 0, 30.4)); P(cyl('tw4', 4.3, 5.0, st, 12), r, (0, 0, 33.5)); [box(r, (1.9, .5, 2.6), (4.25 * math.cos(a), 4.25 * math.sin(a), 33.4), glow('tw_w', '#ffe8a0', 2.6), .1, (0, 0, a + X90)) for a in np.linspace(0, math.tau, 6, endpoint=False) + X90]; P(cyl('tw5', 5.3, 3.8, iron2(), 12, .5), r, (0, 0, 37.9)); ball(r, (0, 0, 41.0), .9, glow('tw_l', '#ff5a4a', 9.)); box(r, (2.2, .5, 3.4), (0, -4.5, 1.7), iron2(), .1)
def gtop(t=0., k=1., w='gfall'): _hmods(False); need('gtop', _gtop); look(w, k)
# ---------------------------------------------------------------- his room: a window, a machine, one dial
TW = {}
CEIL = 9.5
def _groomt():
    r = grp('groomt'); w, w2, tr = mat('tr_w', '#6a88a8', .85), mat('tr_w2', '#3f5a7a', .7), mat('tr_t', '#c8a860', .4, .8); fl = mat('tr_f', '#4a5468', .5); box(r, (13, 12, .3), (0, 0, -.15), fl, .02); [box(r, (1.55, 1.55, .32), (-5.6 + i * 1.6, -5.2 + j * 1.6, -.145), mat('tr_f2', '#5f6b84', .45), .02) for i in range(8) for j in range(8) if (i + j) % 2]; box(r, (13, 12, .3), (0, 0, CEIL + .15), mat('tr_c', '#8aa4c0', .9), .02); [box(r, (13, .22, .30), (0, y, CEIL - .15), mat('tr_w2', '#3f5a7a', .7), .04) for y in (-3, 0, 3)]
    [box(r, (4.6, .4, CEIL + .2), (s * 4.3, 5.2, CEIL / 2), w, .03) for s in (-1, 1)]; box(r, (4.2, .4, 1.7), (0, 5.2, .85), w, .02); box(r, (4.2, .4, CEIL - 5.6), (0, 5.2, (CEIL + 5.8) / 2), w, .02); [box(r, (.4, 12, CEIL + .2), (s * 6.2, 0, CEIL / 2), w, .03) for s in (-1, 1)]; box(r, (13, .5, .9), (0, 5.05, .45), w2, .04); [box(r, (.3, .6, 4.5), (s * 2.1, 5.05, 3.75), tr, .06) for s in (-1, 1)]; [box(r, (4.5, .6, .3), (0, 5.05, z), tr, .06) for z in (1.6, 5.85)]
    P(_plane(mat('tr_sky', '#8cc8f4', .9), 200), r, (0, 60, -30)); return r
def _machine():
    r = grp('machine'); m, br = mat('mc_m', '#b83a34', .35, .2), brass(); box(r, (4.6, 1.8, 4.4), (0, 0, 2.2), m, .22, seg=5); box(r, (4.9, 2.0, .5), (0, 0, .25), iron2(), .08); box(r, (4.9, 2.0, .35), (0, 0, 4.45), br, .10); [ball(r, (x, -.92, z), .09, br) for x in (-2.1, 2.1) for z in (.9, 1.7, 2.5, 3.3, 4.0)]; [P(cyl('pp', .30, CEIL - 4.4, br, 20), r, (x, .2, (CEIL + 4.4) / 2)) for x in (-1.5, 1.5)]; [P(torus(.32, .06, br, 20, 8), r, (x, .2, z)) for x in (-1.5, 1.5) for z in (4.8, 6.4, 8.0)]
    P(cyl('df', 1.38, .12, cream(), 48), r, (0, -.95, 2.45), (X90, 0, 0)); P(torus(1.40, .11, br, 48, 10), r, (0, -.98, 2.45), (X90, 0, 0)); lab = (('PAID', -.95, '#2a7a3a'), ('UNPAID', 0, '#c8301e'), ('EVERYONE', .95, '#2a2430'))
    for s, a, c in lab: p = (1.02 * math.sin(a), -1.03, 2.45 + 1.02 * math.cos(a) * .88); P(text(s, .27 if s != 'EVERYONE' else .22, mat('ml_' + s, c, .6), .01), r, p, (X90, a * .6, 0)); P(cyl('mk', .05, .05, mat('ml_' + s, c, .6), 12), r, (.70 * math.sin(a), -1.03, 2.45 + .70 * math.cos(a)), (X90, 0, 0))
    h = joint('dial', r, (0, -1.06, 2.45)); TW['dial'] = h; P(cyl('dk', .30, .24, iron(), 28), h, (0, -.06, 0), (X90, 0, 0)); box(h, (.16, .18, .74), (0, -.16, .17), redm(), .05, seg=3); ball(h, (0, -.20, .54), .155, redm()); box(r, (1.9, .25, .16), (0, -.95, .80), blackm(), .03); [ball(r, (x, -.95, 4.08), .14, glow('ml_l%d' % i, c, 4.)) for i, (x, c) in enumerate(((-1.6, '#5af08a'), (1.6, '#ff5a4a')))]; P(text('GRAVITY', .40, cream(), .03), r, (0, -.96, 4.10), (X90, 0, 0)); return r
def machine(p=(0, 2.2, 0), dial=-.95, rot=(0, 0, 0)): r = need('machine', _machine); r.location = p; r.rotation_euler = rot; TW['dial'].rotation_euler = (0, dial, 0); return r
def dialtip(): bpy.context.view_layer.update(); return TW['dial'].matrix_world @ V3(0, -.25, .54)
def _desk2(): r = grp('desk2'); w = mat('dk_w', '#5a3448', .35); box(r, (3.4, 1.5, .2), (0, 0, 1.75), w, .05); [box(r, (.8, 1.3, 1.65), (s * 1.2, 0, .83), w, .05) for s in (-1, 1)]; [box(r, (.6, .05, .36), (s * 1.2, -.66, z), mat('dk_w2', '#7a4a60', .35), .03) for s in (-1, 1) for z in (.45, .95, 1.4)]; [box(r, (.9, .65, .05), (-.3 + .1 * i, -.1, 1.88 + .05 * i), cream(), .01, (0, 0, .2 * i)) for i in range(4)]; P(cyl('ink', .12, .22, blackm(), 18), r, (1.1, -.2, 1.96)); return r
def towroom(t=0., k=1., w='gtow', dial=-.95, mach=True, mp=(0, 2.9, 0), desk=True):
    need('groomt', _groomt); look(w, k)
    if desk: d = need('desk2', _desk2); d.location = (-4.1, 1.6, 0); d.rotation_euler = (0, 0, .9)
    if mach: machine(mp, dial)
SB = []
def _snowburst(): r = grp('snowburst'); R = random.Random(4); m = mat('li_snow', '#ffffff', .8); SB[:] = [(ball(r, (0, 0, 0), q, m), V3(R.gauss(0, 1), -abs(R.gauss(0, 1)) * .8 - .1, R.gauss(0, 1)).normalized() * R.uniform(3, 11), q) for q in [R.uniform(.06, .42) for _ in range(90)]]; return r
def snowburst(c, lt, g=5.): need('snowburst', _snowburst); [(setattr(o, 'location', V3(*c) + v * max(0, lt) * (1 - .25 * min(1, lt)) - UP * .5 * g * max(0, lt) ** 2), setattr(o, 'scale', (q,) * 3)) for o, v, q in SB]
def _fountain(): r = grp('fount'); st = mat('fo_s', '#d8d0c0', .7); P(cyl('f1', 2.6, .7, st, 32), r, (0, 0, .35)); P(cyl('f2', 2.3, .05, mat('fo_w', '#4ab8f0', .05), 32), r, (0, 0, .70)); P(torus(2.5, .18, st, 40, 10), r, (0, 0, .72)); cone(r, (0, 0, 1.4), .36, .24, 1.6, st, 16); P(cyl('f3', .30, .30, st, 24, 1.1), r, (0, 0, 2.2)); P(cyl('f4', 1.0, .04, mat('fo_w', '#4ab8f0', .05), 28), r, (0, 0, 2.34)); wm = nw.glassy('fo_g', .30, .05); [P(curve([(.9 * math.cos(a), .9 * math.sin(a), 2.34), (1.3 * math.cos(a), 1.3 * math.sin(a), 2.2), (1.55 * math.cos(a), 1.55 * math.sin(a), 1.4), (1.65 * math.cos(a), 1.65 * math.sin(a), .72)], .07, wm), r, (0, 0, 0)) for a in np.linspace(0, math.tau, 10, endpoint=False)]; return r
def fountain(p, s=1.): r = need('fount', _fountain); r.location = p; r.scale = (s,) * 3; return r
DN = []
def _downs():     # it snows houses
    r = grp('downs'); R = random.Random(15); _hmods(False)
    for i in range(44): e = inst(MOD['hh%d0' % (i % 6)], r, (0, 0, 0), 0, 1.); DN.append((e, V3(R.choice((-1, 1)) * R.uniform(2.5, 26), R.uniform(8, 62), R.uniform(0, 34)), R.uniform(0, 6.28), R.uniform(.85, 1.1)))
    return r
def downs(t, v=1.2, z0=0., x0=0.): _hmods(False); need('downs', _downs); [(setattr(e, 'location', (x0 + p.x * (1 + p.y * .018) + .8 * math.sin(t * .7 + a), p.y, z0 + (p.z - v * t) % 34)), setattr(e, 'rotation_euler', (.10 * math.sin(t * .8 + a), .14 * math.sin(t * .6 + a * 2), a * .2 + .15 * math.sin(t * .4 + a))), setattr(e, 'scale', (s,) * 3)) for e, p, a, s in DN]
def ups(t, L, v=0.):      # people on their way up: L = [(i, x, y, z, rz)]
    for i, x, y, z, rz in L: r = folk(i, x, y, rz, t, 'cheer' if i % 3 else 'beg', mood='sad' if i % 2 else 'calm', mouth='small'); r.location = (x, y, z + v * t); r.rotation_euler = (.35 * math.sin(t * 1.1 + i), .55 * math.sin(t * .9 + i * 2), rz)
# ================================================================ Parts 2 and 3
def tie(k, n, to, z=0., r=.045):
    """a rope round somebody's waist, and the other end to a point"""
    bpy.context.view_layer.update(); b = k.cur.arm.matrix_world @ k.cur.bone('hips').head; kid = CAST.get(k.name, {}).get('scale', 2.) < 1.9; o = need('belt_' + n, lambda: (lambda g: ([P(torus(.42 if kid else .52, .045, rope2(), 32, 8), g, (0, 0, j * .10)) for j in (-1, 0, 1)], g)[1])(grp('belt_' + n))); o.location = b; o.rotation_mode = 'XYZ'; o.rotation_euler = (k.root.rotation_euler.x, k.root.rotation_euler.y % PI if abs(k.root.rotation_euler.y) < 2 else k.root.rotation_euler.y - PI, 0); line_('t_' + n, b + V3(0, -.05, 0), to, r); return b
def _swing(): r = grp('swing'); box(r, (1.15, .46, .10), (0, 0, 0), walnut(), .03); [P(torus(.07, .02, steel(), 14, 6), r, (s * .50, 0, -.10), (X90, 0, 0)) for s in (-1, 1)]; return r
def swing(t, x=0., y=0., z0=0., L=3.2, A=.34, w=2.2, **f):
    """a swing that hangs upwards: the ropes end at z0 on the ground, the seat is L above it, the child hangs from it head down"""
    a = A * math.sin(t * w); p = V3(x, y + L * math.sin(a), z0 + L * math.cos(a)); r = need('swing', _swing); r.location = p; r.rotation_euler = (-a, 0, 0); k = at('theo', 0, 0, 0, 'Sitting_Idle_Loop', t, **f); flip(k, x, p.y, p.z - .1, PI, a); seat(k, p.z - .22); [line_('sw%d' % i, p + V3(s * .50, 0, -.05), (x + s * .56, y, z0), .030) for i, s in enumerate((-1, 1))]
    for s, x_ in (('L', -.53), ('R', .53)): q = p.lerp(V3(x, y, z0), .42); reach(k, s, V3(x + x_, q.y - .03, q.z), (0, -.2, -1))
    return k
def _bowler(): r = grp('bowler'); m = L_('bowl', '#3a2a24', .8, 60, .5); P(cyl('bo', .46, .05, m, 36), r, (0, 0, 0)); ball(r, (0, 0, .05), (.31, .31, .32), m); P(cyl('bo2', .318, .09, L_('bowb', '#d8502a', .8, 60, .5), 36), r, (0, 0, .09)); return r
def bowler(p, rot=(0, 0, 0), s=1.): r = need('bowler', _bowler); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _pitch():     # a football pitch on a flying lump of garden
    r = grp('pitch'); box(r, (15, 13, .5), (0, 3.5, -.25), grassm(), .2, seg=3); [box(r, (1.5, 13.02, .02), (-6.0 + i * 3., 3.5, .005), mat('pt_g2', '#9ad85c', .95), .005) for i in range(5)]; [box(r, (14.2 - i * 2.2, 12 - i * 1.8, 1.4), (.1 * (-1) ** i, 3.5, -1.1 - i * 1.15), (soilm(), soil2())[i % 2], .5, seg=3) for i in range(5)]; P(torus(1.9, .05, white_(), 48, 6), r, (0, 1.6, .02)); box(r, (14, .12, .03), (0, 1.6, .02), white_(), .01); [box(r, (.14, .14, 2.9), (x, 8.8, 1.45), white_(), .04) for x in (-2.4, 2.4)]; box(r, (4.94, .14, .14), (0, 8.8, 2.9), white_(), .04); n = nw.glassy('pt_n', .35, .5); [box(r, (.03, .03, 2.8), (-2.2 + i * .44, 9.1, 1.4), mat('pt_n2', '#e8ecf4', .8), .005) for i in range(11)]; [box(r, (4.6, .03, .03), (0, 9.1, .3 + i * .42), mat('pt_n2', '#e8ecf4', .8), .005) for i in range(7)]; return r
def pitch(): return need('pitch', _pitch)
def _lbox(r, x, c, s=1., full=True):
    j = joint('lbx', r, (x, 0, 0)); j.scale = (s,) * 3; m = mat('lb_' + c[1:], c, .35); cone(j, (0, 0, .75), .09, .09, 1.5, walnut(), 12); box(j, (.84, .62, .70), (0, 0, 1.85), m, .10, seg=4); ball(j, (0, 0, 2.18), (.42, .31, .22), m); box(j, (.56, .05, .13), (0, -.30, 2.02), blackm(), .02); box(j, (.10, .30, .05), (.50, 0, 2.25), mat('lb_f', '#ffd23a', .4), .02, (0, .5 if full else 0, 0))
    if full: [box(j, (.44, .46, .03), (-.05 + .06 * i, -.44, 2.00 + .03 * i), (cream(), mat('env_red', '#e02a2a', .7))[i % 2], .006, (.30 - .22 * i, 0, .14 * (-1) ** i)) for i in range(4)]; [box(j, (.52, .36, .03), (.2 * (-1) ** i, -.30 - .1 * i, .03 + .035 * i), (cream(), mat('env_red', '#e02a2a', .7))[(i + 1) % 2], .006, (0, 0, .4 * i)) for i in range(5)]
def lboxes(p, rz=0., s=1.): r = need('lboxes', lambda: (lambda g: (_lbox(g, -1.5, '#3a8ad8'), _lbox(g, -.25, '#c8402e'), _lbox(g, .95, '#3aa86a'), _lbox(g, 1.95, '#ff8ac0', .58, False), g)[4])(grp('lboxes'))); r.location = p; r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; return r
def _holec():     # clouds with a hole in the middle, seen from above
    r = grp('holec'); w = mat('cf_w', '#eef0ff', .95); R = random.Random(8); [ball(r, (q * math.cos(a), q * math.sin(a), R.uniform(-2, 2)), (R.uniform(6, 9), R.uniform(6, 9), R.uniform(3, 5)), w) for q, n in ((23, 16), (31, 18), (40, 20), (50, 22)) for a in np.linspace(0, math.tau, n, endpoint=False) + q]; return r
def holec(z=70., s=1.): r = need('holec', _holec); r.location = (0, 0, z); r.scale = (s,) * 3; return r
def _church(): r = grp('church'); w, rf = mat('ch_w', '#fff4e0', .85), mat('ch_r', '#4a6a9a', .7); box(r, (4.4, 7, 4.2), (0, 2, 2.1), w, .08); _pw._lw.rw.prism(r, (0, 2, 4.2), 7, 4.4, 2.8, rf, .35); box(r, (2.3, 2.3, 7.4), (0, -2, 3.7), w, .08); cone(r, (0, -2, 9.3), 1.85, .03, 4.0, rf, 4, (0, 0, PI / 4)); box(r, (1.1, .2, 2.1), (0, -3.15, 1.05), walnut(), .08); P(cyl('cc', .55, .1, gold2(), 30), r, (0, -3.2, 5.6), (X90, 0, 0)); P(cyl('cc2', .46, .12, cream(), 30), r, (0, -3.22, 5.6), (X90, 0, 0)); box(r, (.05, .06, .34), (0, -3.32, 5.72), blackm(), .01); box(r, (.24, .06, .05), (.10, -3.32, 5.6), blackm(), .01); box(r, (5.6, 8.4, .5), (0, 1.4, -.2), grassm(), .15); [box(r, (4.8 - i, 7.4 - i * 1.3, .9), (0, 1.4, -.8 - i * .75), (soilm(), soil2())[i % 2], .3, seg=3) for i in range(4)]; [box(r, (.7, .08, 1.5), (s * 1.6, -1.52, 2.2), glow('hu_lit', '#ffd070', 3.2), .2) for s in (-1, 1)]; return r
def church(p, rot=(0, 0, 0), s=1.): r = need('church', _church); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def fschool(p, rot=(0, 0, 0), s=1.):      # the school with its lump of ground
    r = need('fschool', lambda: (lambda g: (_school(g, (0, 0, 0), 1.), box(g, (13, 7, .5), (0, .5, -.25), grassm(), .2), [box(g, (11.5 - i * 1.8, 6 - i, 1.1), (0, .5, -.9 - i * .95), (soilm(), soil2())[i % 2], .4, seg=3) for i in range(4)], g)[3])(grp('fschool'))); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _gcar(c):
    r = grp('gcar'); m = mat('gc_' + c[1:], c, .25, .1); box(r, (1.9, 3.9, .75), (0, 0, .75), m, .22, seg=5); box(r, (1.65, 2.1, .75), (0, .15, 1.40), m, .24, seg=5); gl = mat('gc_gl', '#a8e0f8', .08); box(r, (1.45, 2.14, .50), (0, .15, 1.42), gl, .12); box(r, (1.69, 1.5, .50), (0, .15, 1.42), gl, .12); [P(cyl('cw', .38, .28, blackm(), 24), r, (x, y, .40), (0, X90, 0)) for x in (-.9, .9) for y in (-1.2, 1.2)]; [P(cyl('cw2', .20, .31, steel(), 18), r, (x, y, .40), (0, X90, 0)) for x in (-.9, .9) for y in (-1.2, 1.2)]; [ball(r, (s * .62, -1.94, .80), (.17, .06, .15), glow('gc_h', '#fff0b8', 3.)) for s in (-1, 1)]; box(r, (1.7, .12, .16), (0, -1.95, .50), steel(), .05); return r
def gcar(p, rot=(0, 0, 0), s=1., c='#e8453c'): r = need('gcar' + c, lambda: _gcar(c)); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
RISE = {}
def rising(t, z0=0., v=2., seed=4, n=14, R0=4., R1=17., y0=3., y1=34., H_=34., cows=True):
    """the whole town on its way up, past the camera: people, houses, cows, cars, the church, the school"""
    _hmods(False); k = 'rise%d' % seed
    def mk():
        r = grp(k); R = random.Random(seed); E = []
        for i in range(n): s = R.choice((-1, 1)); y = R.uniform(y0 + 7, y1); E.append((inst(MOD['hh%d0' % (i % 6)], r, (0, 0, 0), 0, 1.), V3(s * R.uniform(R0 + 2, R1) * (1 + y * .016), y, R.uniform(0, H_)), R.uniform(0, 6.28), R.uniform(.9, 1.1)))
        RISE[k] = E; return r
    need(k, mk); g = lambda p: z0 + (p.z + v * t) % H_ - H_ / 2
    for e, p, a, s in RISE[k]: e.location = (p.x, p.y, g(p)); e.rotation_euler = (.16 * math.sin(t * .8 + a), .22 * math.sin(t * .6 + a * 2), a * .2 + .2 * math.sin(t * .4 + a)); e.scale = (s,) * 3
    R = random.Random(seed + 9); c = [(1, V3(R.choice((-1, 1)) * R.uniform(R0 - 1.2, R0 + 2.5), y0 + R.uniform(0, 8), R.uniform(0, H_ * .6))) for _ in range(7)]
    for i, (_, p) in enumerate(c): z = z0 + (p.z + v * 1.15 * t) % (H_ * .6) - H_ * .3; r = folk((1, 3, 5, 7, 4, 10, 2)[i], p.x, p.y, .6 * math.sin(i), t, 'cheer' if i % 2 else 'beg', mood='sad' if i % 2 else 'calm', mouth='small'); q = FW['folk%d' % (1, 3, 5, 7, 4, 10, 2)[i]].root; q.location = (p.x, p.y, z); q.rotation_euler = (.5 * math.sin(t * 1.1 + i), .7 * math.sin(t * .9 + i * 2), .6 * math.sin(i))
    if cows: [cow((x, y, z0 + (z + v * 1.1 * t) % (H_ * .7) - H_ * .35), (.3 * math.sin(t + i), .4 * math.sin(t * .8 + i), i * 1.3 + .2 * math.sin(t * .5)), 1., 'abc'[i]) for i, (x, y, z) in enumerate(((-R0 - .5, y0 + 2, 3), (R0 + 1.5, y0 + 5, 11), (-R0 - 3.5, y0 + 9, 18)))]
def fsnow(t, c=(0, 0, 0), v=1.4): return flakes(t, c)

def herd(t, z0=0., v=2.4, n=34):      # four hundred cows, more or less
    _asmod('cow', _cow)
    def mk(): r = grp('herd'); R = random.Random(21); HRD[:] = [(inst(MOD['cow'], r, (0, 0, 0), 0, 1.), V3(R.choice((-1, 1)) * R.uniform(1.5, 15), R.uniform(6, 30), R.uniform(0, 30)), R.uniform(0, 6.28)) for _ in range(n)]; return r
    need('herd', mk)
    for e, p, a in HRD: e.location = (p.x * (.7 + p.y * .03), p.y, z0 + (p.z + v * t) % 30 - 15); e.rotation_euler = (.5 * math.sin(t * .8 + a), .6 * math.sin(t * .6 + a * 2), a + .2 * t)
HRD = []
def fshoes(x, y, rz=0., s=.52): return ishoes((x, y, 0), rz, s)
def laces(t, x, y, top, sway=.05):      # his shoelaces reach from the floor to the ceiling
    for i, s in enumerate((-1, 1)):
        o = need('lace%d' % i, lambda: curve([(.05 * math.sin(j * 1.1), .04 * math.cos(j * 1.3), j / 16) for j in range(17)], .012, L_('lace', '#e8dcc0', .9, 40, .6))); o.location = (x + s * .29, y - .15, .55); d = V3(*top) + V3(s * .22, 0, 0) - V3(*o.location); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.scale = (3., 3., d.length)
