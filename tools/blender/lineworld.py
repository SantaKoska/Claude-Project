# lineworld: everything THE QUEUE needs: a line of hundreds of people over real hills, a green door in a white wall, a country seen from above, a meadow with one tree, an ice cream van by the sea.
# People in the line face -y when rz = 0. A line is a path p(s); everybody looks along it towards s = 0, the door.
from pizzaworld import *; import pizzaworld as _pw
globals().update({k: v for k, v in vars(_pw).items() if not k.startswith('__')})
L_ = lambda n, c, r=.85, s=90, k=.4: fabric('ln_' + n, c, r, s, k)
WORLDS.update(
    qday=(('#cfeaf8', '#7cc0f0', '#2f74d0', '#ffffff', .75), 1.05, (3.1, '#fff0d0', 46, 208, 2)),
    qmorn=(('#ffe8c0', '#a8d4f0', '#4a8ae0', '#fff6e4', .7), 1.05, (2.9, '#ffe0a8', 30, 206, 3)),
    qeve=(('#ffcf8a', '#f09a8a', '#5a6ac8', '#ffe0c0', .8), 1.05, (2.7, '#ffc078', 20, 212, 4)),
    qtop=(('#bfe4f8', '#8accf4', '#4a90e0', '#ffffff', .2), 1.05, (3.0, '#fff2d8', 50, 200, 3)),
    qold=(('#f4e0b8', '#dcc498', '#a8946c', '#fff0d0', .5), 1.05, (2.6, '#ffe6b8', 38, 208, 3)),
    qsea=(('#ffe4b0', '#8ad8f0', '#3a8ae0', '#ffffff', .6), 1.1, (3.2, '#ffe8c0', 36, 206, 2)))
white_ = lambda: mat('ln_white', '#fff6e6', .85); gdoor = lambda: mat('ln_door', '#1f9a58', .38); gdoor2 = lambda: mat('ln_door2', '#2fb06a', .38); rope_ = lambda: L_('rope', '#d8342c', .8, 50, .8)
# ================================================================ people
class Ln(Pz):
    """o['ruck'] rucksack, o['ticket'], o['shorts'] skin below the knee, o['straw'] straw hat, o['lhat'] a lady's hat with a flower, o['whistle'], o['bigcap'], o['paperhat'], o['medal']"""
    def _build(self, r):
        super()._build(r); o = self.o; n = self.name; B = lambda k, w='head': r.bind_world(k, w); hc = r.head_c; hw, hh = self.HW, self.HH; mid, neck, hips = B('mid'), B('neck'), B('hips'); fy = mid.y - .145; by = mid.y + .15; cz = (mid.z + neck.z) / 2; top = hc.z + hh / 2
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        if o.get('shorts'):
            sk = mat('sho_' + n, o['skin'], .5); w = L_('sock', '#fff6e6', .95, 60, .6)
            for s in 'LR': a, b = B('sh' + s), B('ft' + s); c = a.lerp(b, .46); on(rbox('shk', .20, .20, abs(a.z - b.z) * .82, .05, sk, 4), 'sh' + s, c); on(rbox('shs', .212, .212, .13, .04, w, 3), 'sh' + s, a.lerp(b, .84)); on(rbox('shh', .235, .235, .06, .025, L_('sh' + n, o['pants'], .9, 60, .5), 3), 'sh' + s, a.lerp(b, .03))
        if o.get('ruck'):
            m, m2 = L_('ruck', o['ruck'], .9, 60, .6), mat('ruck2', '#7a4a28', .6); on(rbox('rk', .44, .22, .46, .08, m, 5), 'chest', (0, by + .12, cz - .02)); on(rbox('rk2', .46, .24, .16, .07, m, 4), 'chest', (0, by + .125, cz + .17)); on(rbox('rk3', .26, .08, .20, .04, m, 4), 'chest', (0, by + .25, cz - .10)); [on(rbox('rk4', .045, .02, .22, .008, m2), 'chest', (s * .12, by + .245, cz + .10)) for s in (-1, 1)]; [on(rbox('rks', .065, .03, .42, .012, m2), 'chest', (s * .155, fy - .008, cz + .03)) for s in (-1, 1)]
            on(cyl('roll', .075, .46, L_('roll', '#e8a83a', .9, 50, .6), 18), 'chest', (0, by + .12, cz + .30), (0, X90, 0))
        if o.get('ticket'): st = mat('tk_s', '#fff0d0', .8); [on(rbox('tks', .010, .010, .20, .004, st), 'chest', (s * .05, fy - .030, neck.z - .10), (0, s * .32, 0)) for s in (-1, 1)]; on(rbox('tk', .15, .014, .095, .008, mat('tk_c', '#ffd84a', .7)), 'chest', (0, fy - .036, neck.z - .235)); on(text('11', .068, mat('tk_i', '#a02018', .7), .003), 'chest', (0, fy - .046, neck.z - .235), (X90, 0, 0))
        if o.get('straw'): m = L_('straw', '#eec870', .95, 26, 1.); on(cyl('sw', .46, .035, m, 40), 'head', (0, hc.y, top - .01), (.05, .03, 0)); on(cyl('sw2', .245, .20, m, 32, .20), 'head', (0, hc.y, top + .10), (.05, .03, 0)); on(cyl('sw3', .25, .05, L_('strb', '#3a7ac8', .9, 50, .4), 32), 'head', (0, hc.y, top + .03), (.05, .03, 0))
        if o.get('lhat'):
            m = L_('lhat', o['lhat'], .9, 50, .6); on(cyl('lh', .37, .03, m, 40), 'head', (0, hc.y, top + .0), (-.06, .10, 0)); on(cyl('lh2', .25, .19, m, 32, .21), 'head', (0, hc.y + .01, top + .10), (-.06, .10, 0)); on(cyl('lh3', .255, .05, L_('lhb', '#fff0d8', .9, 50, .4), 32), 'head', (0, hc.y, top + .035), (-.06, .10, 0)); c = Vector((.17, hc.y - .20, top + .07)); [on(nw_ball(.045, mat('lhf', '#ffd23a', .6)), 'head', c + Vector((.05 * math.cos(a), -.01, .05 * math.sin(a)))) for a in np.linspace(0, math.tau, 5, endpoint=False)]; on(nw_ball(.04, mat('lhf2', '#e8502a', .6)), 'head', c + Vector((0, -.03, 0)))
        if o.get('bigcap'):
            m = L_('bcap', o['bigcap'], .8, 60, .5); g = gold2(); on(cyl('bc', .27, .13, m, 40, .29), 'head', (0, hc.y, top + .05)); on(cyl('bc2', .43, .10, m, 44, .40), 'head', (0, hc.y + .01, top + .155), (-.10, 0, 0)); on(cyl('bc3', .276, .045, g, 40), 'head', (0, hc.y, top + .02)); on(rbox('bc4', hw * .92, .22, .03, .014, mat('bcp', '#16141e', .15), 3), 'head', (0, hc.y - hw * .5 - .06, top - .035), (.25, 0, 0)); on(cyl('bc5', .065, .025, g, 20), 'head', (0, hc.y - .30, top + .12), (X90 - .2, 0, 0)); on(nw_ball(.03, mat('bcj', '#e0243a', .1)), 'head', (0, hc.y - .318, top + .125))
            [on(rbox('ep', .17, .22, .045, .02, g, 3), 'chest', (s * .24, mid.y, neck.z - .0), (0, s * .15, 0)) for s in (-1, 1)]; [on(cyl('bu', .024, .02, g, 14), 'chest', (x, fy - .03, neck.z - .06 - i * .085), (X90, 0, 0)) for x in (-.075, .075) for i in range(4)]
        if o.get('whistle'): st = mat('wh_s', '#ffd23a', .6); [on(rbox('whs', .012, .012, .26, .004, st), 'chest', (s * .05, fy - .036, neck.z - .12), (0, s * .32, 0), 'whi') for s in (-1, 1)]; on(rbox('wh', .085, .045, .045, .018, steel(), 3), 'chest', (0, fy - .055, neck.z - .26), key='whi'); on(cyl('wh2', .032, .05, steel(), 18), 'chest', (-.03, fy - .055, neck.z - .275), (X90, 0, 0), 'whi')
        if o.get('paperhat'): m = mat('phat', '#ffffff', .8); on(rbox('pa', hw + .02, .16, .15, .03, m, 3), 'head', (0, hc.y - .02, top + .06), (-.05, 0, 0)); on(rbox('pa2', hw + .03, .17, .035, .01, mat('phat2', '#ff6a9a', .6), 2), 'head', (0, hc.y - .02, top + .025), (-.05, 0, 0))
_Q = dict(mood='calm', shoes='#5a3a28', jacket='plain', weave=70, weave_k=.5, per=54, freckles=False, nostrap=1)
CAST.update(
    bo=dict(_Q, name='bo', scale=1.72, coat='#1fa89a', trim='#ffd23e', inner='#fff2d8', pants='#7a5232', shoes='#3a2a2a', hair2=('#a86a24', '#ffdc86'), hair_kind='neat', eye='#3a7ad8', brow='#a06a28', skin='#f8cda8', jacket='knit', shorts=1, ruck='#8a4a8c', ticket=1, freckles=True, seed=4),
    gdad=dict(_Q, name='gdad', scale=2.14, coat='#6a7a3e', trim='#4a5628', inner='#fff2d8', pants='#5a4a40', hair2=('#a8a4a0', '#ffffff'), hair_kind='neat', eye='#3a7ad8', brow='#f0ece4', skin='#f0b890', jacket='coat', scarf='#c8402e', fcap='#7a6a50', moust='#f4f0ea', old=True, hrad=.0016, seed=4),
    gma=dict(_Q, name='gma', scale=1.96, coat='#e0607a', trim='#a83a54', inner='#fff2d8', pants='#e0607a', shoes='#a83a54', hair2=('#6a3a1a', '#c88a4a'), hair_kind='bob', eye='#5a8a4a', brow='#6a3a1a', skin='#f4c09a', jacket='dress', vest='#fff2d8', seed=6),
    gyou=dict(_Q, name='gyou', scale=2.14, coat='#6a7a3e', trim='#4a5628', inner='#fff2d8', pants='#5a4a40', hair2=('#a86a24', '#ffdc86'), hair_kind='neat', eye='#3a7ad8', brow='#a06a28', skin='#f0b890', jacket='plain', scarf='#c8402e', fcap='#7a6a50', seed=4),
    ward=dict(_Q, name='ward', scale=2.26, coat='#a8242e', trim='#e8b848', inner='#fff2d8', pants='#2a2c40', shoes='#16141e', hair2=('#2a1a14', '#5a3a2a'), hair_kind='neat', eye='#5a6a7a', brow='#2a1a14', skin='#f0a684', jacket='coat', bigcap='#a8242e', whistle=1, moust='#3a2218', mood='determined', seed=4),
    oldy=dict(_Q, name='oldy', scale=1.84, coat='#f4ecd8', trim='#c8b48a', inner='#fff8ea', pants='#8a7a5a', shoes='#6a4426', hair2=('#d8d4cc', '#ffffff'), beard2=('#d8d4cc', '#ffffff'), hair_kind='old', eye='#4a9ac0', brow='#ffffff', skin='#eab896', jacket='plain', vest='#6a9a5a', straw=1, old=True, hrad=.0016, seed=5, per=64),
    young=dict(_Q, name='young', scale=2.14, coat='#f4ecd8', trim='#c8b48a', inner='#fff8ea', pants='#8a7a5a', shoes='#6a4426', hair2=('#3a2414', '#8a5a34'), hair_kind='neat', eye='#4a9ac0', brow='#3a2414', skin='#f0c09c', jacket='plain', vest='#6a9a5a', straw=1, seed=5),
    lady=dict(_Q, name='lady', scale=2.06, coat='#f0902a', trim='#b85a14', inner='#fff2d8', pants='#b85a14', shoes='#7a3418', hair2=('#7a2a14', '#d86a34'), hair_kind='bob', eye='#3a9a6a', brow='#7a2a14', skin='#f8cca8', jacket='rain', lhat='#f0902a', seed=8),
    tdad=dict(_Q, name='tdad', scale=2.2, coat='#3a66b8', trim='#274a8c', inner='#e8f0ff', pants='#4a4a5c', shoes='#2a2430', hair2=('#16100e', '#4a342c'), hair_kind='neat', eye='#7a5a34', brow='#16100e', skin='#c8875c', jacket='plain', tie='#e8453c', mood='shock', seed=9),
    twa=dict(_Q, name='twa', scale=1.42, coat='#e8453c', trim='#ffd23e', inner='#fff2d8', pants='#e8453c', shoes='#ffffff', hair2=('#1a100c', '#4a2a20'), hair_kind='bob', eye='#7a5030', brow='#1a100c', skin='#9a6240', jacket='dress', vest='#ffd23e', seed=8),
    twb=dict(_Q, name='twb', scale=1.42, coat='#3a8ae0', trim='#ffd23e', inner='#fff2d8', pants='#274a8c', shoes='#ffffff', hair2=('#1a100c', '#4a2a20'), hair_kind='neat', eye='#7a5030', brow='#1a100c', skin='#9a6240', jacket='knit', seed=7),
    icel=dict(_Q, name='icel', scale=2.04, coat='#ffb0c8', trim='#ffffff', inner='#ffffff', pants='#ffb0c8', shoes='#ffffff', hair2=('#16100e', '#4a2c28'), hair_kind='bob', eye='#7a4a2a', brow='#16100e', skin='#b87a50', jacket='plain', apron='#ffffff', paperhat=1, seed=9))
LNP = ('bo', 'gdad', 'gma', 'gyou', 'ward', 'oldy', 'young', 'lady', 'tdad', 'twa', 'twb', 'icel')
def who(n): return need('p_' + n, lambda: Ln(CAST[n])) if n in LNP else _pw.who(n)
def at(n, x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., **f): k = who(n); k.root.scale = (CAST[n]['scale'],) * 3; stand(k, x, y, rz, clip, t, z, **f); return k
# ---------------------------------------------------------------- the line
QC = ('#e8605a', '#f0a040', '#4aa8b8', '#7a6ad0', '#e884a8', '#5ab87a', '#c87a4a', '#4a72c8', '#d8b04a', '#8a9a5a')
def _dress(F, i):      # hats, bags, umbrellas: everybody has been waiting for a while
    R = random.Random(i * 31 + 7); hd = F.hd; r = F.root; c = QC[(i * 3 + 1) % 10]; m = mat('qh' + c[1:], c, .85); d = mat('qh_d', '#3a3240', .8); k = i % 7
    if k == 0: P(cyl('b1', .58, .06, d, 26), hd, (0, 0, 1.0)); ball(hd, (0, 0, 1.05), (.42, .42, .36), d); P(cyl('b2', .43, .10, m, 26), hd, (0, 0, 1.07))
    elif k == 1: box(hd, (1.02, .96, .40), (0, .04, .92), m, .18, seg=4); box(hd, (.30, .10, .22), (0, -.42, .02), m, .05)
    elif k == 2: box(hd, (1.0, .94, .22), (0, .02, 1.0), m, .09, seg=3); box(hd, (.80, .30, .07), (0, -.56, .95), m, .03, (.12, 0, 0))
    elif k == 3: P(cyl('s1', .78, .05, mat('qh_s', '#f0cc78', .9), 30), hd, (0, 0, .98), (.05, .04, 0)); P(cyl('s2', .42, .30, mat('qh_s', '#f0cc78', .9), 26, .36), hd, (0, 0, 1.14)); P(cyl('s3', .43, .09, m, 26), hd, (0, 0, 1.05))
    elif k == 4: box(hd, (1.0, .92, .40), (0, .01, 1.0), m, .15, seg=4); box(hd, (.26, .26, .26), (0, 0, 1.30), mat('fk_cr', '#fff0d8', .9), .10, seg=3)
    elif k == 5: P(cyl('be', .56, .16, m, 26, .50), hd, (.05, 0, 1.02), (0, .14, 0)); P(cyl('be2', .03, .12, m, 8), hd, (.06, 0, 1.14))
    j = (i * 5 + 2) % 6; aL, aR = F.a
    if j in (0, 3): c2 = mat('qb%d' % (i % 4), ('#8a5230', '#5a6a8a', '#a8402e', '#4a6a4a')[i % 4], .6); box(aR, (.26, .86, .62), (.06, -.02, -1.46), c2, .07, seg=3); [box(aR, (.28, .10, .64), (.06, y, -1.46), mat('qb_s', '#3a2418', .6), .02) for y in (-.26, .24)]
    elif j == 1: u = joint('um', r, (.72, -.10, 0)); P(cyl('u1', .025, 2.6, d, 8), u, (0, 0, 2.5)); P(cyl('u2', 1.05, .55, m, 8, .03), u, (0, 0, 3.75))
    elif j == 2: box(r, (.72, .34, .86), (0, .46, 1.95), mat('qr%d' % (i % 3), ('#3f8a5a', '#c8583a', '#4a5a9a')[i % 3], .85), .12, seg=3); P(cyl('ro', .15, .84, mat('qr_r', '#e0b050', .9), 14), r, (0, .46, 2.50), (0, X90, 0))
    elif j == 4: box(r, (1.02, .78, .22), (0, -.02, 2.42), m, .09, seg=3); box(r, (.26, .12, .78), (.26, -.36, 2.02), m, .05)
NV = 16
def qmesh(i):      # one person of the line as one single mesh, so that hundreds of them cost nothing
    n = 'qp%d' % i; me = bpy.data.meshes.get(n)
    if me: return me
    import bmesh; b0 = set(bpy.data.objects); F = Folk(i, 'q'); _dress(F, i); F.set(0, 0, 0, 0, 'still', mood=('calm', 'sad', 'calm')[i % 3], mouth=('small', 'small', 'laugh')[i % 3]); R = random.Random(i); F.a[0].rotation_euler = (R.uniform(-.15, .25), .08, 0); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); M_ = []; new = [o for o in bpy.data.objects if o not in b0]
    for o in new:
        if o.type not in ('MESH', 'CURVE'): continue
        q = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); q.transform(o.matrix_world); ix = []
        for s in (o.material_slots or []):
            if s.material not in M_: M_.append(s.material)
            ix.append(M_.index(s.material))
        for p in q.polygons: p.material_index = ix[min(p.material_index, len(ix) - 1)] if ix else 0
        while len(q.uv_layers) > 1: q.uv_layers.remove(q.uv_layers[-1])
        if q.uv_layers: q.uv_layers[0].name = 'u'
        bm.from_mesh(q); bpy.data.meshes.remove(q)
    me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in M_]; [bpy.data.objects.remove(o) for o in new]; return me
class Line:
    """n people on a path; set(path, gap, s0, t) puts number j at path(s0 + j * gap)"""
    def __init__(self, name, n, seed=1, s=1.):
        R = random.Random(seed); self.r = grp('line_' + name); self.o = []; self.n = n; k = -1
        for j in range(n):
            q = R.randrange(NV); q = (q + 1) % NV if q == k else q; k = q; o = bpy.data.objects.new('ql', qmesh(q)); sc.collection.objects.link(o); o.parent = self.r; h = R.uniform(.90, 1.08) * s * (.70 if R.random() < .12 else 1); o.scale = (h,) * 3; o['h'] = h; o['ph'] = R.uniform(0, 6.28); o['dx'] = R.uniform(-.10, .10); self.o.append(o)
    def set(self, path, gap=1.15, s0=0., t=0., n=None, hop=.0, skip=(), turn=0.):
        n = self.n if n is None else n
        for j, o in enumerate(self.o):
            if j >= n or j in skip: o.hide_render = True; continue
            s = s0 + j * gap; p = path(s); q = path(s + .25); d = q - p; L_2 = math.hypot(d.x, d.y) + 1e-6; rz = math.atan2(-d.x, d.y) + turn; w = math.sin(t * 2.2 + o['ph']); o.location = (p.x + d.y / L_2 * o['dx'], p.y - d.x / L_2 * o['dx'], p.z + abs(math.sin(t * 6.5 + o['ph'])) * hop); o.rotation_euler = (.0, .025 * w, rz + .06 * math.sin(t * 1.1 + o['ph'] * 2)); o.hide_render = False
        return self
def line(name, n, seed=1, s=1.): need('line_' + name, lambda: (LNS.__setitem__(name, Line(name, n, seed, s)), LNS[name].r)[1]); return LNS[name]
LNS = {}
# ---------------------------------------------------------------- land with a path
def sstep(a, b, x): q = np.clip((x - a) / (b - a), 0, 1); return q * q * (3 - 2 * q)
def field(name, fz_, x0, x1, y0, y1, nx, ny, col, rough=.95):
    """a landscape: heights fz_(X, Y), colours col(X, Y, Z) -> rgb arrays (srgb hex mixes done by mixc)"""
    X, Y = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(y0, y1, ny + 1)); Z = fz_(X, Y); V = np.stack([X, Y, Z], 2).reshape(-1, 3); i = np.arange(nx * ny); a = (i // nx) * (nx + 1) + i % nx; Fc = np.stack([a, a + 1, a + nx + 2, a + nx + 1], 1); me = bpy.data.meshes.new(name); me.from_pydata(V.tolist(), [], Fc.tolist()); C = col(X, Y, Z).reshape(-1, 3); A = me.color_attributes.new('col', 'FLOAT_COLOR', 'POINT'); A.data.foreach_set('color', np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth', [True] * len(Fc)); me.materials.append(color_attr_mat('bxm', .8)); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
def mixc(a, b, k): a, b = [np.array(hexrgb(c)) if isinstance(c, str) else c for c in (a, b)]; return a * (1 - k[..., None]) + b * k[..., None]
def nz(X, Y, f=1., s=0.): return .5 + .25 * (np.sin(X * f + s) * np.cos(Y * f * 1.13 + s * 2) + np.sin(X * f * .47 - Y * f * .61 + s * 3) + .6 * np.sin(X * f * 1.9 + Y * f * 1.3 + s) * .8)
def hx(s): return 15 * math.sin((s - 6) * .047) * float(sstep(6, 42, s)) + 9 * math.sin(s * .021) * float(sstep(60, 120, s))
def hz_(X, Y): u = sstep(9, 44, Y); return u * (3.4 + 4.6 * np.sin(X * .055 + 1.2) * np.cos(Y * .052) + 4.2 * np.sin(Y * .075 - X * .03 + .6)) + sstep(70, 190, Y) * (30 + 15 * np.cos(X * .05 + 1.) * np.sin(Y * .05 + X * .02)) + .12 * np.sin(X * .9) * np.cos(Y * .8) * sstep(4, 12, np.abs(X) + 3)
def hpath(s): x = hx(s); return V3(x, s, float(hz_(np.array(x), np.array(s))))
def _hcol(X, Y, Z):
    px = np.vectorize(hx)(Y); d = np.abs(X - px); n = nz(X, Y, .22); c = mixc('#5fae3a', '#9ad04c', sstep(.35, .65, n)); c = mixc(c, '#e8c04a', (nz(X, Y, .09, 2.) > .74) * .55); c = mixc(c, '#3f8f4a', sstep(.60, .74, nz(X, Y, .5, 5.)) * .5); c = mixc(c, '#8a8a90', sstep(20, 27, Z)); c = mixc(c, '#ffffff', sstep(28, 31, Z + 3 * nz(X, Y, .5))); return mixc(c, '#e8cc94', 1 - sstep(1.0, 1.7, d))
def _hland():
    r = grp('hland'); o = field('hland', hz_, -110, 110, -14, 210, 260, 280, _hcol); o.parent = r; R = random.Random(4)
    for i in range(70):
        y = R.uniform(8, 120); x = hx(y) + R.choice((-1, 1)) * R.uniform(4.5, 34); z = float(hz_(np.array(x), np.array(y)))
        if z < 20: s = R.uniform(.8, 1.7); P(cyl('tr', .28 * s, 2.2 * s, mat('r_bark', '#7a4a2c', .9), 8, .18 * s), r, (x, y, z + s)); [ball(r, (x + R.uniform(-.5, .5) * s, y + R.uniform(-.5, .5) * s, z + (2.4 + .8 * k) * s), (1.25 - .25 * k) * s, (G1, G2, G3)[i % 3]()) for k in range(3)]
    tf = cloudmesh('htuft', [(x, y, float(hz_(np.array(x), np.array(y))) + .18, .07, .07, .45, R.uniform(0, 2), R.choice(('#5fae3a', '#86c646', '#ffffff', '#ffd23a', '#ff6a8a', '#4f9a34'))) for x, y in ((R.choice((-1, 1)) * R.uniform(2.2, 16), R.uniform(-8, 34)) for _ in range(1500)) if abs(x - hx(y)) > 1.5]); tf.parent = r; return r
def hland(t=0., k=1., n=190, s0=0., w='qday', hop=0., gap=1.15, skip=()): need('hland', _hland); look(w, k); return line('hills', 190, 3).set(hpath, gap, s0, t, n, hop, skip)
def post_(r, x, y, z=0., h=.92): cone(r, (x, y, z + h / 2), .06, .075, h, brass(), 14); ball(r, (x, y, z + h + .05), .11, brass()); cone(r, (x, y, z + .04), .24, .18, .08, brass(), 20)
def _rope(name, pts, z=.0, sag=.22):
    r = grp('rope_' + name)
    for a, b in zip(pts, pts[1:]): a, b = V3(*a, z), V3(*b, z); P(curve([a.lerp(b, u) + UP * (.86 - sag * math.sin(PI * u)) for u in np.linspace(0, 1, 9)], .05, rope_()), r, (0, 0, 0))
    [post_(r, *p, z) for p in pts]; return r
def rope(name, pts, z=0.): return need('rope_' + name, lambda: _rope(name, pts, z))
# ---------------------------------------------------------------- the white wall with the green door. People face +y here
DR = {}
def _gate():
    r = grp('gate'); P(_plane(mat('gt_g', '#7cc24a', .95), 60), r, (0, 0, -.02)); box(r, (3.4, 30, .06), (0, -12, .0), mat('gt_p', '#ecd29c', .9), .02); w = white_(); [box(r, (9, .7, 5.2), (s * 5.75, 3.35, 2.6), w, .06) for s in (-1, 1)]; box(r, (2.6, .7, 1.2), (0, 3.35, 4.6), w, .04); tl = mat('gt_t', '#d8643c', .7); [box(r, (.52, 1.25, .16), (x, 3.35, 5.28 + .03 * (i % 2)), tl, .07, seg=3) for i, x in enumerate(np.arange(-10, 10.1, .5))]
    fr = mat('gt_f', '#f8e4bc', .7); [box(r, (.28, .9, 4.0), (s * 1.28, 3.30, 2.0), fr, .06) for s in (-1, 1)]; box(r, (2.84, .9, .30), (0, 3.30, 4.05), fr, .07); d = joint('gd', r, (-1.14, 3.20, 0)); DR['d'] = d; box(d, (2.28, .16, 3.9), (1.14, 0, 1.96), gdoor(), .05, seg=3); [box(d, (.05, .18, 3.8), (x, 0, 1.96), gdoor2(), .01) for x in (.38, .76, 1.14, 1.52, 1.90)]; [box(d, (2.2, .20, .24), (1.14, -.02, z), gdoor2(), .04) for z in (.7, 3.2)]; ball(d, (1.98, -.20, 1.85), .13, brass()); [P(cyl('hg', .05, .5, steel2(), 10), d, (.05, -.12, z)) for z in (.7, 3.2)]
    R = random.Random(3); [ball(r, (x + R.uniform(-.2, .2), 2.75 + R.uniform(-.1, .1), .35), (.55, .4, .5), (G1, G2)[i % 2]()) for i, x in enumerate((-9, -8, -7, -5.9, -4.8, -3.8, 3.6, 4.6, 5.7, 6.9, 8, 9))]; [ball(r, (R.choice((-1, 1)) * R.uniform(3.2, 9), 2.3 + R.uniform(-.1, .2), .7 + R.uniform(-.3, .3)), .12, mat('gt_fl%d' % (i % 3), ('#ff5a7a', '#ffd23a', '#ffffff')[i % 3], .7)) for i in range(44)]
    for i in range(26): a = R.uniform(-2.2, 2.2); q = 5.0 - .9 * abs(a); ball(r, (2.9 + a, 2.96, R.uniform(3.2, 5.2)), (.34, .18, .30), (G1, G3)[i % 2]())
    ball(r, (-2.1, 2.9, 3.7), .2, glow('gt_l', '#ffe8a8', 2.5)); cone(r, (-2.1, 2.95, 3.98), .24, .05, .14, blackm(), 16); box(r, (2.3, .9, .10), (0, 2.5, .05), L_('gmat', '#8a5a3a', .98, 30, 1.), .03)
    return r
def gate(k=1., open_=0., w='qday'): need('gate', _gate); look(w, k); DR['d'].rotation_euler = (0, 0, 1.9 * open_)
backs = lambda s: V3(0, 1.0 - s, 0)      # the line in front of the door, seen from behind: number 0 stands at y = 1
fronts = lambda s: V3(0, s, 0)
# ---------------------------------------------------------------- the country from above: a ring of people
RR = 44.; RGS = {}
def _rz(X, Y): d = np.hypot(X, Y); return 2.2 * nz(X, Y, .13, 1.) * sstep(9, 24, d) * (1 - sstep(38, 42, d) * (1 - sstep(46, 50, d))) + sstep(56, 90, d) * 9 * nz(X, Y, .09, 3.) - sstep(80, 100, d) * 14
def _rcol(X, Y, Z):
    d = np.hypot(X, Y); n = nz(X, Y, .22); c = mixc('#6ab83e', '#a2d650', sstep(.35, .65, n)); cx, cy = np.floor(X / 13 + .25 * np.sin(Y * .11)), np.floor(Y / 11 + .25 * np.sin(X * .13)); q = (np.abs(np.sin(cx * 12.9898 + cy * 78.233) * 43758.5453) % 1); far = sstep(50, 54, d); c = mixc(c, '#e8c85a', far * (q > .72) * .85); c = mixc(c, '#4f9a44', far * ((q > .45) & (q < .60)) * .8); c = mixc(c, '#c8a06a', far * ((q > .30) & (q < .38)) * .7); rv = np.abs(Y - 20 * np.sin(X * .06) - 62); c = mixc(c, '#3fa4e8', 1 - sstep(2.6, 3.4, rv)); rv2 = np.abs(X + 62 - 9 * np.sin(Y * .08)); c = mixc(c, '#3fa4e8', 1 - sstep(2.2, 3.0, rv2)); return mixc(c, '#ecd29c', 1 - sstep(1.1, 1.9, np.abs(d - RR)))
def _ringland():
    r = grp('ringland'); o = field('ringland', _rz, -100, 100, -100, 100, 300, 300, _rcol); o.parent = r; P(_plane(mat('rl_sea', '#3a98e0', .2), 600), r, (0, 0, -6)); R = random.Random(5)
    for i in range(120):
        a = R.uniform(0, math.tau); d = R.choice((R.uniform(14, 38), R.uniform(50, 84), R.uniform(50, 84))); x, y = d * math.cos(a), d * math.sin(a); z = float(_rz(np.array(x), np.array(y))); s = R.uniform(.7, 1.4) * (.55 if d < 40 else 1.3); ball(r, (x, y, z + 1.0 * s), (1.3 * s, 1.3 * s, 1.5 * s), (G1, G2, G3)[i % 3]())
    for a, c in ((.9, '#e8605a'), (2.5, '#f0a040'), (4.2, '#4aa8b8'), (5.3, '#e884a8'), (3.3, '#7a6ad0')):      # villages
        for k in range(7): x, y = 62 * math.cos(a) + R.uniform(-7, 7), 62 * math.sin(a) + R.uniform(-7, 7); z = float(_rz(np.array(x), np.array(y))); w = R.uniform(1.8, 3); box(r, (w, w * 1.2, w), (x, y, z + w / 2), mat('rl_h' + c[1:], c, .8) if k % 2 else white_(), .06); _pw._lw.rw.prism(r, (x, y, z + w), w * 1.2, w, w * .55, mat('rl_r', '#b84a34', .8), .15)
    return r
def ringp(s, R_=RR): a = -PI / 2 + s / R_; return V3(R_ * math.cos(a), R_ * math.sin(a), 0)
def _ringdoor(): r = grp('ringdoor'); j = joint('rd', r, (0, -RR, 0)); j.rotation_euler = (0, 0, X90); w = white_(); [box(j, (3.4, .5, 3.6), (s * 2.9, 0, 1.8), w, .06) for s in (-1, 1)]; box(j, (2.4, .5, .8), (0, 0, 3.9), w, .04); box(j, (2.2, .36, 3.4), (0, 0, 1.7), gdoor(), .05); [box(j, (.6, .9, .16), (x, 0, (3.68 if abs(x) > 1.2 else 4.38)), mat('gt_t', '#d8643c', .7), .05) for x in np.arange(-4.4, 4.5, .55)]; return r
RN = 300
def ringland(t=0., k=1., w='qtop', fn=None, door=True, n=RN, people=True):
    """fn(j, u) -> (x, y, z, rz) moves everybody; without it they stand in the ring"""
    need('ringland', _ringland); look(w, k); door and need('ringdoor', _ringdoor)
    if not people: return
    L = line('ring', RN, 8); gap = math.tau * RR / RN
    if fn is None: return L.set(ringp, gap, 1.1, t, n)
    for j, o in enumerate(L.o): x, y, z, rz = fn(j, j / RN); o.location = (x, y, z); o.rotation_euler = (0, 0, rz); o.hide_render = False
    return L
# ---------------------------------------------------------------- the middle: one tree
def _midtree():
    r = grp('midtree'); bk = mat('r_bark', '#7a4a2c', .9); R = random.Random(6); cone(r, (0, 0, 2.6), 1.0, .62, 5.4, bk, 16); [cone(r, (1.1 * math.cos(a), 1.1 * math.sin(a), .35), .42, .16, 1.7, bk, 10, (-.95 * math.sin(a), .95 * math.cos(a), 0)) for a in np.linspace(0, math.tau, 7, endpoint=False)]; [cone(r, (1.4 * math.cos(a), 1.4 * math.sin(a), 5.6), .34, .14, 3.4, bk, 10, (-.8 * math.sin(a), .8 * math.cos(a), 0)) for a in np.linspace(.3, math.tau + .3, 5, endpoint=False)]
    for i in range(34): a = R.uniform(0, math.tau); d = 4.1 * math.sqrt(R.random()); s = R.uniform(1.1, 1.8); ball(r, (d * math.cos(a), d * math.sin(a), 7.4 + (1 - d / 4.4) * 2.8 + R.uniform(-.5, .5)), (s, s, s * .85), (G1, G2, G3)[i % 3]())
    for i in range(90): a = R.uniform(0, math.tau); h = R.uniform(-.2, 1); q = math.sqrt(1 - min(1, h * h)); ball(r, (5.1 * q * math.cos(a), 5.1 * q * math.sin(a), 7.9 + 3.3 * h), R.uniform(.14, .26), mat('mt_f%d' % (i % 2), ('#ffffff', '#ff9ac0')[i % 2], .7))
    B = []
    for i in range(2600):
        a = R.uniform(0, math.tau); d = 2.0 + 17 * R.random() ** .7; x, y = d * math.cos(a), d * math.sin(a)
        if y < -1.5 and abs(x) < 1.0: continue
        h = R.uniform(.5, 1.0); z = float(_rz(np.array(x), np.array(y))); B.append((x, y, z + h / 2, .06, .06, h, R.uniform(0, 2), R.choice(('#4f9a34', '#6ab83e', '#86c646'))))
        if i % 2: B.append((x, y, z + h + .05, .20, .20, .13, R.uniform(0, 2), R.choice(('#ffffff', '#ffd23a', '#ff5a7a', '#8a6af0', '#ff9a3a', '#4ab0f0'))))
    o = cloudmesh('midfl', B); o.parent = r; box(r, (1.5, .9, .62), (1.55, -1.3, .28), mat('mt_st', '#b8b0a8', .9), .25, (0, 0, .3), seg=4); return r
def middle(t=0., k=1., w='qmorn', people=True): ringland(t, k, w, None, False, RN, people); need('midtree', _midtree)
