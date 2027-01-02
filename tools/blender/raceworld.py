# raceworld: everything THE HUNDRED-YEAR RACE needs: a world that is only drawn around the torch (white paper with pencil lines everywhere else), runners, scarves, torch, landscapes, a town with a crowd.
# The road runs along y. Runners run towards -y (towards the camera) and stay near y = 0; the landscape slides past them (scroll).
from storykit import *; import storykit as _sk
globals().update({k: v for k, v in vars(_sk).items() if not k.startswith('__')})
F_ = lambda n, c, r=.85, s=90, k=.4: fabric('rw_' + n, c, r, s, k)
def trio(h, a, b, c, ca='#fff0dc', cb='#b8ccf0', cc='#ffd8a0', s=1.): nw.trio(h, a, b, c, ca, cb, cc, s)
WORLDS.update(
    rpaper=(('#ffffff', '#ffffff', '#ffffff', '#ffffff', 0.), 1.15, (.9, '#fff4e4', 46, 200, 12)),
    rdawn=(('#ffb27a', '#ffd9a8', '#7cb8ea', '#fff0e0', .75), .95, (2.6, '#ffc88a', 20, 150, 3)),
    rday=(('#d8f2ff', '#8ad0f8', '#2f86e0', '#ffffff', .85), 1.0, (3.0, '#fff0cc', 44, 215, 2)),
    rhaze=(('#fff6e0', '#ffeec8', '#bfe2ff', '#ffffff', .6), 1.25, (2.6, '#fff0cc', 34, 20, 4)),
    rstorm=(('#5a6a88', '#3c4862', '#232b40', '#6a7690', .7), .62, (.5, '#a8c0ff', 50, 205, 20)),
    rnight=(('#5a62c0', '#2c3a92', '#141c58', '#5a68b8', .4), 1.35, (1.3, '#a8b8ff', 40, 205, 4)),
    rsea=(('#fff0c8', '#a8e4f4', '#3a9ae0', '#ffffff', .85), 1.05, (3.0, '#fff0cc', 38, 160, 2)),
    rwed=(('#ffe8dc', '#bfe6f8', '#5aaeea', '#ffffff', .8), 1.05, (2.8, '#fff0d4', 40, 215, 3)))
# ================================================================ the drawn world
def _egroup():
    g = bpy.data.node_groups.new('ERASE', 'ShaderNodeTree'); [g.interface.new_socket(n, in_out='OUTPUT', socket_type=t) for n, t in (('Fac', 'NodeSocketFloat'), ('Obj', 'NodeSocketFloat'), ('Color', 'NodeSocketColor'), ('ObjColor', 'NodeSocketColor'), ('Paper', 'NodeSocketFloat'))]
    N, L = g.nodes, g.links; out = N.new('NodeGroupOutput')
    def V(n, v): x = N.new('ShaderNodeValue'); x.name = n; x.outputs[0].default_value = v; return x.outputs[0]
    def M(op, *a, clamp=False):
        x = N.new('ShaderNodeMath'); x.operation = op; x.use_clamp = clamp
        for i, q in enumerate(a):
            if isinstance(q, (int, float)): x.inputs[i].default_value = q
            else: L.new(q, x.inputs[i])
        return x.outputs[0]
    geo = N.new('ShaderNodeNewGeometry'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], sp.inputs[0]); X, Y, Z = sp.outputs
    cb = N.new('ShaderNodeCombineXYZ'); L.new(X, cb.inputs[0]); L.new(M('SUBTRACT', Y, V('scroll', 0.)), cb.inputs[1]); L.new(Z, cb.inputs[2]); PS = cb.outputs[0]
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; nz.inputs['Detail'].default_value = 3; L.new(PS, nz.inputs['Vector']); n = M('MULTIPLY', M('SUBTRACT', nz.outputs['Fac'], .5), V('amp', 3.2))
    E = []
    for i in ('', '2'):
        dx = M('SUBTRACT', X, V('cx' + i, 0.)); dy = M('SUBTRACT', Y, V('cy' + i, 0.)); ux, uy = V('ux' + i, 0.), V('uy' + i, -1.); s = M('ADD', M('MULTIPLY', dx, ux), M('MULTIPLY', dy, uy)); lat = M('ABSOLUTE', M('SUBTRACT', M('MULTIPLY', dx, uy), M('MULTIPLY', dy, ux)))
        e = M('MAXIMUM', M('SUBTRACT', s, V('front' + i, 500. if not i else -500.)), M('SUBTRACT', M('MULTIPLY', s, -1.), V('back' + i, 500.))); E.append(M('MAXIMUM', e, M('SUBTRACT', lat, V('side' + i, 500.))))
        r = M('SQRT', M('ADD', M('MULTIPLY', dx, dx), M('MULTIPLY', dy, dy))); E.append(M('SUBTRACT', r, V('R' + i, -500.)))
    hx, hy = M('SUBTRACT', X, V('hx', 0.)), M('SUBTRACT', Y, V('hy', 0.)); hole = M('SUBTRACT', V('hR', -500.), M('SQRT', M('ADD', M('MULTIPLY', hx, hx), M('MULTIPLY', hy, hy))))
    e = M('ADD', M('MAXIMUM', M('MINIMUM', M('MINIMUM', E[0], E[1]), M('MINIMUM', E[2], E[3])), hole), n)
    def sm(x, a, b): q = N.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; L.new(x, q.inputs[0]); [setattr(q.inputs[1 + i], 'default_value', w) if isinstance(w, (int, float)) else L.new(w, q.inputs[1 + i]) for i, w in enumerate((a, b))]; return q.outputs[0]
    fac = sm(e, 0., .55)
    oi = N.new('ShaderNodeObjectInfo'); n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 3.; L.new(PS, n2.inputs['Vector']); fd = M('SUBTRACT', M('MULTIPLY', M('SUBTRACT', 1., oi.outputs['Alpha']), 1.7), n2.outputs['Fac']); of = sm(fd, -.02, .10); has = M('GREATER_THAN', M('SUBTRACT', 1., oi.outputs['Alpha']), .004); of = M('MULTIPLY', of, has)
    # pencil: slanted hatching plus dark outlines
    lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5;
    mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.5, .6, .8); L.new(PS, mp.inputs[0]); wv_ = N.new('ShaderNodeTexWave'); wv_.inputs['Scale'].default_value = 2.1; wv_.inputs['Distortion'].default_value = 1.2; wv_.inputs['Detail'].default_value = 1.; L.new(mp.outputs[0], wv_.inputs['Vector']); hatch = M('MULTIPLY', sm(wv_.outputs['Fac'], .80, .97), M('SUBTRACT', 1., M('MULTIPLY', sm(lw.outputs['Facing'], .80, .93), .9)))
    sn = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sn.inputs[0]); edge = M('MULTIPLY', sm(lw.outputs['Facing'], .72, .86), M('SUBTRACT', 1., sm(M('ABSOLUTE', sn.outputs[2]), .86, .96))); ink = M('MAXIMUM', M('MULTIPLY', hatch, .55), edge)
    def colr(k): mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (1, 1, 1, 1); mx.inputs[7].default_value = (.05, .06, .10, 1); L.new(k, mx.inputs[0]); return mx.outputs[2]
    near = M('MULTIPLY', M('SUBTRACT', 1., sm(e, V('ink0', .8), V('ink1', 4.2))), V('ink', 1.)); L.new(M('MAXIMUM', fac, of), out.inputs['Fac']); L.new(of, out.inputs['Obj']); L.new(colr(M('MULTIPLY', ink, M('MAXIMUM', near, M('MULTIPLY', of, sm(oi.outputs['Alpha'], .02, .25))))), out.inputs['Color']); L.new(colr(M('MULTIPLY', ink, sm(oi.outputs['Alpha'], .0, .25))), out.inputs['ObjColor']); L.new(V('paper', 1.15), out.inputs['Paper'])
    return g
EG = []
def erasable(m, pos=True):
    """whatever wears this material turns into paper outside the drawn zone (pos) or when its object fades (fade())"""
    if m is None or not m.use_nodes or m.get('er'): return
    nt = m.node_tree; o = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None)
    if not o or not o.inputs['Surface'].links: return
    if not EG: EG.append(_egroup())
    src = o.inputs['Surface'].links[0].from_socket; g = nt.nodes.new('ShaderNodeGroup'); g.node_tree = EG[0]; em = nt.nodes.new('ShaderNodeEmission'); mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(g.outputs['Color' if pos else 'ObjColor'], em.inputs[0]); nt.links.new(g.outputs['Paper'], em.inputs[1]); nt.links.new(g.outputs['Fac' if pos else 'Obj'], mx.inputs[0]); nt.links.new(src, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs['Surface']); m['er'] = 1; m.cycles.emission_sampling = 'NONE'
def drawn(r, pos=True):
    for o in [r, *r.children_recursive]:
        for s in getattr(o, 'material_slots', []): erasable(s.material, pos)
    return r
def ez(**k):
    if not EG: EG.append(_egroup())
    for a, v in k.items(): EG[0].nodes[a].outputs[0].default_value = v
def hole(x=0, y=0, R=-500.): ez(hx=x, hy=y, hR=R)
def zone(front=500., back=500., side=500., c=(0, 0), R=-500., d=(0, -1), amp=3.2): ez(front=front, back=back, side=side, cx=c[0], cy=c[1], R=R, ux=d[0], uy=d[1], amp=amp)
def zone2(front=-500., back=500., side=500., c=(0, 0), R=-500., d=(0, 1)): ez(front2=front, back2=back, side2=side, cx2=c[0], cy2=c[1], R2=R, ux2=d[0], uy2=d[1])
def fade(r, a):      # one person or thing turns into a drawing and disappears: a = 1 whole ... 0 gone
    o = r.root if hasattr(r, 'root') else r
    for q in [o, *o.children_recursive]: q.color = (1, 1, 1, a)
# ================================================================ the runners
class Runner(Person):
    def _build(self, r):
        super()._build(r); o = self.o; B = lambda k, w='head': r.bind_world(k, w); hc = r.head_c; hw, hh = self.HW, self.HH; neck, mid = B('neck'), B('mid'); self.extra = getattr(self, 'extra', {})
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        if o.get('scarf'):
            m = F_('scarf_' + o['scarf'], o['scarf'], .9, 60, .5); [on(rbox('sc', .40 - i * .03, .36 - i * .02, .085, .035, m, 3), 'neck', (0, neck.y + .01, neck.z + .03 + i * .065), (.06 * (i - .5), .05 * (1 - 2 * i), 0)) for i in range(2)]; on(rbox('sck', .13, .09, .13, .04, m, 3), 'neck', (.10, neck.y + .20, neck.z + .04))
        if o.get('crown'):     # a paper birthday crown
            m = mat('crownp', '#ffc928', .75); n = 9; V, F2 = [], []
            for i in range(n * 2): a = math.tau * i / (n * 2); R_ = .275; V += [(math.cos(a) * R_, math.sin(a) * R_ * .93, 0), (math.cos(a) * R_ * 1.06, math.sin(a) * R_ * .99, .20 if i % 2 else .09)]
            for i in range(n * 2): j = (i + 1) % (n * 2); F2.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
            me = bpy.data.meshes.new('crown'); me.from_pydata(V, [], F2); c = bpy.data.objects.new('crown', me); sc.collection.objects.link(c); me.materials.append(m); s = c.modifiers.new('s', 'SOLIDIFY'); s.thickness = .012; on(c, 'head', hc + Vector((0, 0, hh / 2 + .015)), (-.08, .05, 0), 'crown')
            for i in range(n): a = math.tau * (i * 2 + 1) / (n * 2); on(rbox('cd', .045, .045, .045, .02, mat('crd%d' % (i % 3), ('#ff4a6a', '#2fb4f0', '#3ccf7a')[i % 3], .6), 3), 'head', hc + Vector((math.cos(a) * .285, math.sin(a) * .265, hh / 2 + .075)), (0, 0, a), 'crown')
        if o.get('party'): on(cyl('ph', .17, .36, mat('partyh', o['party'], .55), 20, .012), 'head', hc + Vector((.02, 0, hh / 2 + .19)), (-.10, .10, 0), 'party'); [on(torus(.155 - i * .05, .012, mat('partys', '#ffffff', .6), 20, 6), 'head', hc + Vector((.02 + .008 * i, .004 * i, hh / 2 + .05 + i * .11)), (-.10, .10, 0), 'party') for i in range(3)]; on(rbox('pp', .09, .09, .09, .04, mat('partyp', '#ffe04a', .8), 4), 'head', hc + Vector((.04, .02, hh / 2 + .38)), key='party')
        if o.get('band'): on(rbox('bd', hw + .11, hw * .9 + .11, .085, .03, mat('bandm', o['band'], .8), 3), 'head', hc + Vector((0, 0, hh * .36)))
        if o.get('fcap'): m = mat('fcapm', o['fcap'], .9); on(rbox('fc', hw + .10, hw * .95 + .08, .13, .055, m, 4), 'head', hc + Vector((0, .01, hh / 2 + .015))); on(rbox('fc2', hw * .8, .20, .04, .018, m, 3), 'head', hc + Vector((0, -hw * .45 - .09, hh / 2 - .03)), (.12, 0, 0))
        if o.get('shawl'): m = F_('shawlm', o['shawl'], .9, 60, .5); on(rbox('sh', .66, .42, .20, .08, m, 4), 'chest', (0, mid.y, neck.z - .05)); [on(rbox('sh2', .30, .05, .30, .03, m, 3), 'chest', (s * .09, mid.y - .175, neck.z - .20), (0, s * .5, 0)) for s in (-1, 1)]
_R = dict(mood='calm', shoes='#f4efe2', jacket='plain', weave=70, weave_k=.5, per=56)
CAST.update(
    kit=dict(_R, name='kit', scale=1.9, coat='#18b0a0', trim='#0f6f78', inner='#fff2d8', pants='#2c3f78', shoes='#ffffff', hair2=('#2a120a', '#8a4a22'), hair_kind='bob', eye='#c8781c', brow='#3a1a0e', skin='#eab48a', jacket='knit', scarf='#e8262a', crown=1, seed=3),
    finn=dict(_R, name='finn', scale=2.34, coat='#e8dcc4', trim='#b8603a', inner='#fff2d8', pants='#4a5a78', hair2=('#2a120a', '#b0682e'), hair_kind='messy', eye='#c8781c', brow='#3a1a0e', skin='#d88a62', jacket='plain', scarf='#e8262a', seed=6),
    mum=dict(_R, name='mum', scale=2.2, coat='#c83a8a', trim='#3ac0c8', inner='#ffe87a', pants='#3a3a9a', hair2=('#2a120a', '#8a4a22'), hair_kind='bob', eye='#c8781c', brow='#3a1a0e', skin='#e2a47c', jacket='rain', scarf='#e8262a', band='#3ac0c8', seed=8),
    grandpa=dict(_R, name='grandpa', scale=2.28, coat='#7a5a3a', trim='#4a3422', inner='#f4ead6', pants='#4a4038', shoes='#3a2a1e', hair2=('#1a0e08', '#5a3018'), hair_kind='neat', eye='#c8781c', brow='#2a140a', skin='#e0a078', jacket='plain', scarf='#e8262a', fcap='#6a5a44', seed=4),
    ggma=dict(_R, name='ggma', scale=1.98, coat='#fff6e6', trim='#b88a5a', inner='#fff6e6', pants='#fff6e6', shoes='#5a3a28', hair2=('#2a120a', '#7a3f1e'), hair_kind='bob', eye='#c8781c', brow='#3a1a0e', skin='#eab48a', jacket='dress', vest='#8a9ac0', scarf='#e8262a', band='#8a9ac0', seed=5),
    oli=dict(_R, name='oli', scale=1.74, coat='#ff8a2a', trim='#2f6fd8', inner='#fff2d8', pants='#3a6a4a', shoes='#2f6fd8', hair2=('#8a5a1e', '#ffdc8a'), hair_kind='messy', eye='#2f8ae0', brow='#a8742e', skin='#f8cca6', jacket='knit', party='#f0488a', seed=7),
    jun=dict(_R, name='jun', scale=1.96, coat='#f4f0e8', trim='#28345a', inner='#c8d8f0', pants='#28345a', hair2=('#0c0a10', '#2c2a3a'), hair_kind='neat', eye='#3a2a1e', brow='#15101a', skin='#edbf94', jacket='rain', scarf='#2a7af0', seed=5),
    junp=dict(_R, name='junp', scale=2.3, coat='#28345a', trim='#c8d8f0', inner='#f4f0e8', pants='#f4f0e8', hair2=('#0c0a10', '#3a3848'), hair_kind='neat', eye='#3a2a1e', brow='#15101a', skin='#e2b088', jacket='plain', scarf='#2a7af0', seed=11),
    oldw=dict(_R, name='oldw', scale=1.9, coat='#7a5aa0', trim='#4a3468', inner='#efe2f4', pants='#4a3468', shoes='#3a2a3a', hair2=('#b8b0b8', '#ffffff'), hair_kind='bob', eye='#5a7a98', brow='#e0d8de', skin='#dca886', jacket='dress', vest='#6a4a90', shawl='#c8a8d8', old=True, freckles=False, seed=9))
RUN = ('kit', 'finn', 'mum', 'grandpa', 'ggma', 'jun', 'junp')
def who(n):
    def mk(): k = Runner(CAST[n]); drawn(k.root, n not in RUN); return k
    return need('p_' + n, mk)
def at(n, x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., **f): k = who(n); k.root.scale = (CAST[n]['scale'],) * 3; stand(k, x, y, rz, clip, t, z, **f); return k
def run(n, t, x=0., y=0., rz=0., v=1., clip='Sprint_Loop', z=0., **f): k = at(n, x, y, rz, clip, t * v, z, **f); return k
# ---------------------------------------------------------------- scarves that fly
class Tails:
    def __init__(self, col):
        m = F_('scarf_' + col, col, .9, 60, .5); drawn_ = []; self.o = [[rbox('tl', .36 - .006 * i, .075, .27, .03, m, 3) for i in range(11)] for _ in range(2)]; [erasable(m, False)]
    def set(self, k, t, wind=1., d=None, amp=1.):
        """wind 1 = flying straight back, 0 = hanging down"""
        bpy.context.view_layer.update(); s = k.root.scale.x; z = k.root.rotation_euler.z; n = k.cur.arm.matrix_world @ k.cur.bone('neck').head; b = -fwd(z); p0 = n + b * (.20 * s) + UP * (.03 * s); dr = (Vector(d) if d else b * 1. + UP * .16).normalized(); hang = (b * .22 - UP).normalized()
        for j, seg in enumerate(self.o):
            p = p0 + rgt(z) * ((-.08 + .16 * j) * s); L = .25 * s * (1. - .18 * j); q = p
            for i, o in enumerate(seg):
                u = (i + 1) / len(seg); w = wind * min(1, .55 + u); dv = hang.lerp(dr, w).normalized(); wob = (rgt(z) * math.sin(t * 11 - i * .75 + j * 1.9) * .46 + UP * math.sin(t * 9 - i * .6 + j) * .40) * u * amp * (.15 + .85 * wind); q2 = q + (dv + wob).normalized() * L; dd = q2 - q
                o.location = (q + q2) / 2; o.rotation_euler = dd.to_track_quat('Z', 'Y').to_euler(); o.scale = (s / 1.9, s / 1.9, L / .27 * 1.16); o.hide_render = False; q = q2
def tails(k, t, wind=1., d=None, amp=1.):
    c = CAST[k.name]['scarf']; T_ = need('tails_' + k.name, lambda: Tails(c)); T_.set(k, t, wind, d, amp); return T_
# ---------------------------------------------------------------- fire: one drop, white-gold in the middle, orange at the rim and the tip
def _firem(name):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; N, L = T.nodes, T.links; N.clear(); o = N.new('ShaderNodeOutputMaterial'); e = N.new('ShaderNodeEmission'); g = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Generated'], sp.inputs[0]); lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L.new(sp.outputs[2], a.inputs[0]); a.inputs[1].default_value = .75; a.inputs[2].default_value = -.22; b = N.new('ShaderNodeMath'); b.operation = 'MULTIPLY_ADD'; L.new(lw.outputs['Facing'], b.inputs[0]); b.inputs[1].default_value = .85; L.new(a.outputs[0], b.inputs[2])
    c = N.new('ShaderNodeValToRGB'); R = c.color_ramp; R.elements[0].position = .0; R.elements[0].color = (1., .86, .36, 1); R.elements[1].position = 1.; R.elements[1].color = (.95, .16, .0, 1); q = R.elements.new(.30); q.color = (1., .62, .06, 1); q = R.elements.new(.62); q.color = (1., .34, .0, 1); L.new(b.outputs[0], c.inputs[0]); L.new(c.outputs[0], e.inputs[0])
    st = N.new('ShaderNodeMapRange'); L.new(b.outputs[0], st.inputs[0]); st.inputs[1].default_value = 0; st.inputs[2].default_value = .8; st.inputs[3].default_value = 2.3; st.inputs[4].default_value = 1.15; L.new(st.outputs[0], e.inputs[1]); L.new(e.outputs[0], o.inputs[0]); return m
def drop(name, w, h, m='fire', n=22, k=16):
    """a flame w wide and h high, standing on z = 0"""
    V, F_ = [], []
    for j in range(k + 1):
        u = j / k; r = w / 2 * (math.sin(PI * min(1, u / .34) / 2) ** .7 if u < .34 else math.cos(X90 * (u - .34) / .66) ** 1.25); V += [(max(r, .0008) * math.cos(i * math.tau / n), max(r, .0008) * math.sin(i * math.tau / n), u * h) for i in range(n)]
    for j in range(k): F_ += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F_); me.polygons.foreach_set('use_smooth', [True] * len(F_)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(_firem(m)); o.visible_shadow = False; DROPS[o.name] = (np.array(V), h); return o
DROPS = {}
def lick(o, t, a=1., ph=0.):      # the fire bends and stretches: always from the root to the tip
    V, h = DROPS[o.name]; W = V.copy(); u = V[:, 2] / h; W[:, 0] += a * h * .16 * u ** 1.6 * np.sin(t * 13 - u * 3.2 + ph); W[:, 1] += a * h * .12 * u ** 1.6 * np.sin(t * 10.3 - u * 2.6 + 1.3 + ph); W[:, 2] *= 1 + a * .13 * math.sin(t * 17 + ph); g = 1 + a * .07 * np.sin(t * 21 - u * 5 + ph); W[:, 0] *= g; W[:, 1] *= g
    o.data.vertices.foreach_set('co', W.astype(np.float32).ravel()); o.data.update()
# ---------------------------------------------------------------- the torch
WORDS = ('THIS LIGHT DRAWS THE WORLD.', 'IT ONLY WORKS WHEN IT MOVES.', 'FIRST PRIZE: A REST')
def _torch(n):
    r = grp('torch' + n); st = mat('tc_steel', '#d8b070', .28, 1.); dk = mat('tc_dark', '#7a4a24', .45, .6); P(cyl('th', .085, 1.05, st, 28, .11), r, (0, 0, .30)); [P(torus(.10 + .012 * i, .022, dk, 28, 8), r, (0, 0, -.18 + i * .30)) for i in range(4)]; P(cyl('tb', .12, .10, dk, 24), r, (0, 0, -.26)); P(cyl('tc', .13, .26, st, 28, .24), r, (0, 0, .92)); P(torus(.24, .028, dk, 32, 8), r, (0, 0, 1.05)); fl = joint('fl', r, (0, 0, 1.08)); L = []
    L.append((P(drop('fl_' + n, .42, 1.02), fl, (0, 0, -.06)), 0, 0))
    L += [(P(drop('flt', .10, .20), fl, (0, 0, .5)), .55, .2) for _ in range(3)]; [erasable(s.material, False) for o in r.children_recursive for s in o.material_slots if not s.material.name.startswith('fire')]; FL[n] = (fl, L); return r
FL = {}
def torch(n, p, rot=(0, 0, 0), t=0., flame=1., s=1.):
    r = need('torch_' + n, lambda: _torch(n)); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; fl, L = FL[n]; fl.scale = (max(.01, flame),) * 3; fl.rotation_euler = Euler((-rot[0], -rot[1], 0)) if not isinstance(rot, Euler) else (0, 0, 0)
    for i, (o, z, h) in enumerate(L):
        if i < 1: lick(o, t, 1., len(n))
        else: u = (t * 1.9 + i / 3) % 1; o.location = (.10 * math.sin(i * 2.4 + t * 5), .10 * math.cos(i * 2.4), .55 + .85 * u); o.scale = (1 - u,) * 3
    return r
def flamepos(n): bpy.context.view_layer.update(); return FL[n][0].matrix_world.translation.copy()
BANDS = (('THIS LIGHT', 'DRAWS THE', 'WORLD.'), ('IT ONLY', 'WORKS WHEN', 'IT MOVES.'), ('FIRST PRIZE:', 'A REST'))
def _scratch():      # the words in the metal, three bands between the rings
    r = grp('scr'); m = mat('scrm', '#2c1608', .9)
    for b, L_ in enumerate(BANDS):
        for j, w in enumerate(L_):
            z = .57 - .30 * b + (.078 if len(L_) > 2 else .045) - .078 * j; R_ = .085 + .025 * (z + .225) / 1.05 + .001
            for i, ch in enumerate(w):
                if ch == ' ': continue
                a = (i - (len(w) - 1) / 2) * .235 - X90; P(text(ch, .066, m, .003), r, (R_ * math.cos(a), R_ * math.sin(a), z), (X90, 0, a + X90))
    return r
def bigtorch(t, p=(0, 0, 3), rot=(0, 0, 0), turn=0., flame=1., s=1.25):      # the torch for close-ups, with its words
    r = torch('big', p, rot, t, flame, s); q = need('scr', _scratch); q.location = p; q.scale = (s,) * 3; q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = Euler(rot).to_quaternion() @ Quaternion((0, 0, 1), turn); return r
def hs(k): h = H(k); b = k.root.scale.x * 1.62 + k.root.location.z; return V3(h.x, h.y, b + .35 * (h.z - b))      # the head without most of its bobbing
def carry(k, t, s='L', flame=1., up=1., n=None, size=1.):
    """the torch held high in front; up 0..1 = how high the arm is"""
    x = 1 if s == 'L' else -1; arm(k, s, (x * .62, .35, lerp(-.75, .10, up)), (x * .10, .55, lerp(.2, .95, up))); p = hand(k, s); z = k.root.rotation_euler.z; n = n or k.name; q = k.root.scale.x / 1.9 * size; torch(n, p + UP * (-.10 * q), (.14 * math.cos(z), .14 * math.sin(z), 0), t, flame, q); return p
def tlight(n, e=26, col='#ff9a3a', size=.5, tgt=None, off=(0, -.25, .2)): p = flamepos(n); light(3, p + Vector(off), tgt if tgt is not None else p + V3(0, 1, -1.2), e, col, size); return p
# ================================================================ the crowd: simple block people
SK = ('#f6caa6', '#e0a078', '#b87a4e', '#8a5636', '#f0c090'); HC = ('#3a1e12', '#1a1216', '#c88a3a', '#8a3a1a', '#d8d0c8', '#5a3a2a'); CC = ('#ef4a4a', '#2f86e0', '#ffc02e', '#35b36a', '#a05ad0', '#ff8a3a', '#28b0b8', '#f06aa8')
def _fmat(i, mood, mouth):
    nm = 'folk_%d_%s_%s' % (i % 10, mood, mouth); m = bpy.data.materials.get(nm)
    if m: return m
    fn = sk.face2('folk%d' % (i % 10), SK[i % 5], ('#4a3020', '#2f6fb0', '#3a7a4a')[i % 3], ('#2a1a14', '#5a3a20')[i % 2], mood, 0., (0, 0), mouth, i % 3 == 0, i % 10 == 9); m = bpy.data.materials.new(nm); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; x = nt.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(fn, check_existing=True); nt.links.new(x.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .55; return m
class Folk:
    """body, head, two arms on shoulders; moods: cheer / beg / sad"""
    def __init__(self, i, kind=None):
        R = random.Random(i * 7 + 1); self.i = i; self.root = r = joint('folk%d' % i, None, (0, 0, 0)); c = mat('fk_c%d' % (i % 8), CC[i % 8], .8); c2 = mat('fk_c%d' % ((i * 3 + 2) % 8), CC[(i * 3 + 2) % 8], .8); p = mat('fk_p%d' % (i % 3), ('#3a4a78', '#5a4438', '#4a4a5a')[i % 3], .9); s = mat('fk_s%d' % (i % 5), SK[i % 5], .55); h = mat('fk_h%d' % (i % 6), HC[i % 6], .8); self.h = R.uniform(.86, 1.08) * (.72 if i % 7 == 5 else 1.)
        if kind == 'bride': c = c2 = mat('fk_wh', '#ffffff', .7); self.h = .98
        if kind == 'groom': c = mat('fk_bl', '#20243a', .6); c2 = mat('fk_wh', '#ffffff', .7); self.h = 1.05
        if kind == 'drum': c = mat('fk_red', '#d8282c', .7); c2 = mat('fk_gold', '#ffc83a', .5); self.h = 1.02
        if kind == 'bride' or (kind is None and i % 4 == 1): P(cyl('sk', .78 if kind == 'bride' else .62, 1.5, c, 20, .40), r, (0, 0, .78))
        else: [box(r, (.37, .38, 1.15), (a * .23, 0, .66), p, .06) for a in (-1, 1)]
        [box(r, (.38, .58, .20), (a * .23, -.08, .10), mat('fk_sh', '#3a2a24', .6), .07) for a in (-1, 1)]; box(r, (1.0, .58, 1.22), (0, 0, 1.80), c, .10, seg=3); box(r, (1.03, .61, .16), (0, 0, 1.62), c2, .04)
        hd = joint('fh', r, (0, 0, 2.42)); self.hd = hd; box(hd, (.92, .82, .82), (0, 0, .44), s, .14, seg=4); self.f = {}; self.fc = card('ff', _fmat(i, 'calm', 'laugh'), .90, .80); P(self.fc, hd, (0, -.415, .44)); box(hd, (.97, .88, .26), (0, .02, .86), h, .10, seg=3); box(hd, (.97, .22, .62), (0, .38, .56), h, .08, seg=3)
        if i % 4 == 1 or kind == 'bride': [box(hd, (.16, .50, .80), (a * .47, .12, .36), h, .06) for a in (-1, 1)]
        if kind == 'bride': P(cyl('vl', .62, 1.2, nw.glassy('veilg', .55, .05), 20, .40), hd, (0, .30, .34)); [box(hd, (.14, .14, .14), (-.36 + a * .18, -.28, 1.0), mat('fk_fl%d' % (a % 2), ('#ffffff', '#ff8ab0')[a % 2], .7), .05) for a in range(5)]
        elif kind == 'groom': box(hd, (.70, .66, .50), (0, 0, 1.18), c, .05); box(hd, (1.0, .94, .07), (0, 0, .97), c, .02)
        elif kind == 'drum': box(hd, (.80, .74, .46), (0, 0, 1.18), c, .08); box(hd, (.84, .16, .07), (0, -.40, .97), c2, .02); box(hd, (.16, .16, .34), (0, -.3, 1.52), c2, .05)
        elif kind == 'del':      # everybody who was ever late: a delivery cap, a box on the back
            k1 = mat('fk_c%d' % ((i * 3 + 4) % 8), CC[(i * 3 + 4) % 8], .6); box(hd, (1.0, .92, .32), (0, .01, 1.0), k1, .13, seg=4); box(hd, (.86, .42, .07), (0, -.58, .88), k1, .03, (.14, 0, 0)); P(cyl('fpz', .15, .04, mat('fk_gold', '#ffc83a', .5), 18), hd, (0, -.47, 1.02), (X90, 0, 0)); box(r, (.86, .46, .80), (0, .54, 1.86), mat('fk_c%d' % ((i * 5 + 1) % 8), CC[(i * 5 + 1) % 8], .7), .08, seg=3)
        elif kind == 'q': pass      # people of The Queue: lineworld gives them hats, bags and umbrellas
        elif kind == 'win':      # winter: a woollen hat with a bobble, a scarf
            k1, k2 = mat('fk_c%d' % ((i + 4) % 8), CC[(i + 4) % 8], .9), mat('fk_cr', '#fff0d8', .9); box(hd, (1.0, .92, .40), (0, .01, 1.0), k1, .15, seg=4); box(hd, (1.04, .96, .18), (0, .01, .84), k2, .07, seg=3); box(hd, (.28, .28, .28), (0, 0, 1.30), k2, .11, seg=3); box(r, (1.02, .78, .24), (0, -.02, 2.42), k1, .09, seg=3); box(r, (.26, .12, .70), (.26, -.36, 2.06), k1, .05)
        elif i % 3 == 0: P(cyl('ph', .30, .66, mat('fk_c%d' % ((i + 4) % 8), CC[(i + 4) % 8], .6), 16, .02), hd, (.04, 0, 1.28), (0, .10, 0))
        self.a = []
        for a in (-1, 1): j = joint('fa', r, (a * .64, 0, 2.28)); box(j, (.30, .32, .96), (0, 0, -.42), c, .07); box(j, (.27, .28, .26), (0, 0, -1.0), s, .08); self.a.append(j)
        if kind == 'drum': d = joint('drum', r, (0, -.72, 1.35)); self.dr = d; P(cyl('dm', .55, .62, mat('fk_red', '#d8282c', .7), 28), d, (0, 0, 0)); [P(torus(.555, .045, mat('fk_gold', '#ffc83a', .5), 32, 8), d, (0, 0, q * .30)) for q in (-1, 1)]; P(cyl('dt', .53, .02, mat('fk_wh', '#ffffff', .7), 28), d, (0, 0, .32)); [P(cyl('stk', .035, .75, oak_(), 8), self.a[q], (0, -.24, -1.15), (1.2, 0, 0)) for q in (0, 1)]
        if kind == 'cand': P(cyl('hc', .09, .75, mat('ck_c%d' % (i % 3), ('#ff5a7a', '#4ab8f0', '#ffd23a')[i % 3], .6), 12), self.a[1], (0, -.05, -1.35)); P(drop('hf', .26, .52, 'fire_ck'), self.a[1], (0, -.05, -1.72), (PI, 0, 0))
        drawn(r); [erasable(_fmat(i, *q)) for q in (('calm', 'laugh'), ('sad', 'small'))]
    def set(self, x, y, rz=0., t=0., act='cheer', mood=None, mouth=None, a=1.):
        r = self.root; i = self.i; ph = i * 1.7; j = abs(math.sin(t * 6.5 + ph)) * .22 if act == 'cheer' else abs(math.sin(t * 11 + ph)) * .30 if act == 'dash' else 0; r.location = (x, y, j); r.rotation_euler = Euler((.16 if act == 'dash' else 0, .10 * math.sin(t * 11 + ph) if act == 'dash' else 0, rz)); r.scale = (self.h,) * 3; visible(r, True); w = math.sin(t * 9 + ph)
        R_ = {'cheer': ((2.75 + .22 * w, .18), (2.75 - .22 * w, -.18)), 'wave': ((.15, .1), (2.7 + .3 * w, -.25)), 'beg': ((1.35 + .05 * w, -.42), (1.35 - .05 * w, .42)), 'still': ((.05, .08), (.05, -.08)), 'drum': ((1.05 + .35 * max(0, math.sin(t * 15)), -.28), (1.05 + .35 * max(0, -math.sin(t * 15)), .28)), 'look': ((1.25, -.35), (1.25, .35)), 'light': ((.15, .1), (2.55 + .05 * w, -.15)), 'dash': ((.9 * w, .15), (2.5 + .12 * w, -.15)), 'clap': ((1.5, -.35 - .18 * w), (1.5, .35 + .18 * w))}[act]
        for q, (u, v) in zip(self.a, R_): q.rotation_euler = (u, v, 0) if act != 'cheer' else (0, v + (2.75 if v > 0 else -2.75) + .2 * w, 0)
        self.hd.rotation_euler = (.05 * math.sin(t * 5 + ph) if act == 'cheer' else {'beg': -.12, 'look': .35, 'still': 0., 'drum': .1}.get(act, 0), 0, .06 * math.sin(t * 4 + ph)); mo = mood or ('calm' if act in ('cheer', 'wave', 'drum', 'clap', 'light', 'dash') else 'sad'); mu = mouth or ('laugh' if mo == 'calm' else 'small'); m = _fmat(i, mo, mu); erasable(m); self.fc.data.materials[0] = m; fade(r, a); return self
oak_ = lambda: mat('r_oak', '#b87a3e', .6)
FW = {}
def _fw(f): FW[f.root.name] = f; return f.root
def folk(i, *a, kind=None, **k): return FW[need('folk_%d%s' % (i, kind or ''), lambda: _fw(Folk(i, kind))).name].set(*a, **k)

# ================================================================ the scrolling world
def scr(y):      # how far the world has moved past the runner
    ez(scroll=y); g = _sgroup(); g.nodes['scroll'].outputs[0].default_value = y; SCR[0] = y; return y
SCR = [0.]
def _sgroup():
    g = bpy.data.node_groups.get('SCROLL')
    if g: return g
    g = bpy.data.node_groups.new('SCROLL', 'ShaderNodeTree'); g.interface.new_socket('P', in_out='OUTPUT', socket_type='NodeSocketVector'); N, L = g.nodes, g.links; o = N.new('NodeGroupOutput'); p = N.new('ShaderNodeNewGeometry'); v = N.new('ShaderNodeValue'); v.name = 'scroll'; c = N.new('ShaderNodeCombineXYZ'); L.new(v.outputs[0], c.inputs[1]); m = N.new('ShaderNodeVectorMath'); m.operation = 'SUBTRACT'; L.new(p.outputs['Position'], m.inputs[0]); L.new(c.outputs[0], m.inputs[1]); L.new(m.outputs[0], o.inputs[0]); return g
def _gmat(name, road, edge, g1, g2, W=3.4, rough=.9, brick=0., wet=0.):
    """ground: a road along y between two meadows"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; b = N['Principled BSDF']; s = N.new('ShaderNodeGroup'); s.node_tree = _sgroup(); P_ = s.outputs[0]
    def noise(sc_, d=4): n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc_; n.inputs['Detail'].default_value = d; L.new(P_, n.inputs['Vector']); return n.outputs['Fac']
    def ramp(f, a, b_, c0=0., c1=1.): r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L.new(f, r.inputs[0]); r.inputs[1].default_value = a; r.inputs[2].default_value = b_; r.inputs[3].default_value = c0; r.inputs[4].default_value = c1; return r.outputs[0]
    def mix(f, a, b_):
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; L.new(f, x.inputs[0])
        for i, c in ((6, a), (7, b_)):
            if isinstance(c, str): x.inputs[i].default_value = (*hexrgb(c), 1)
            else: L.new(c, x.inputs[i])
        return x.outputs[2]
    def math_(op, a, b_):
        x = N.new('ShaderNodeMath'); x.operation = op
        for i, q in enumerate((a, b_)):
            if isinstance(q, (int, float)): x.inputs[i].default_value = q
            else: L.new(q, x.inputs[i])
        return x.outputs[0]
    sp = N.new('ShaderNodeSeparateXYZ'); L.new(P_, sp.inputs[0]); ax = math_('ABSOLUTE', sp.outputs[0], 0); ax = math_('ADD', ax, math_('MULTIPLY', math_('SUBTRACT', noise(.9), .5), 0. if brick else 1.5)); rc = mix(ramp(noise(1.6), .35, .65), road, edge); gr = mix(ramp(noise(.35), .38, .62), g1, g2); gr = mix(ramp(noise(6.), .5, .75, 0, .35), gr, edge if brick else g2)
    if brick:
        bt = N.new('ShaderNodeTexBrick'); bt.inputs['Scale'].default_value = brick; bt.inputs['Mortar Size'].default_value = .035; bt.inputs['Mortar Smooth'].default_value = .5; bt.inputs['Color1'].default_value = (*hexrgb(road), 1); bt.inputs['Color2'].default_value = (*hexrgb(edge), 1); bt.inputs['Mortar'].default_value = (*[c * .45 for c in hexrgb(edge)], 1); L.new(P_, bt.inputs['Vector']); rc = bt.outputs['Color']
    L.new(mix(ramp(ax, W - .12, W + .12), rc, gr), b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if wet: L.new(ramp(noise(.5, 2), .50, .56, rough, .05), b.inputs['Roughness'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .08; L.new(noise(5.), bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); erasable(m); return m
def _plane(m, s=260.): me = bpy.data.meshes.new('gr'); me.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new('gr', me); sc.collection.objects.link(o); return o
class Tiles:
    """one stretch of landscape, repeated along the road and moved by the scroll"""
    def __init__(self, name, build, Ln, n=6, lead=2, **k):
        b = set(bpy.data.objects); r = grp('t_' + name); build(r, **k); new = [o for o in bpy.data.objects if o not in b]; [drawn(o) for o in new]; c = bpy.data.collections.new('TILE_' + name)
        for o in new:
            for q in list(o.users_collection): q.objects.unlink(o)
            c.objects.link(o)
        self.L, self.lead, self.e = Ln, lead, []
        for i in range(n): e = bpy.data.objects.new('ti_%s%d' % (name, i), None); e.instance_type = 'COLLECTION'; e.instance_collection = c; sc.collection.objects.link(e); self.e.append(e)
    def set(self, y=None, x=0.):
        y = SCR[0] if y is None else y
        for i, e in enumerate(self.e): e.location = (x, (y % self.L) + (i - self.lead) * self.L, 0)
def tiles(name, build, Ln, n=6, lead=2, y=None, **k): t = need('tl_' + name, lambda: Tiles(name, build, Ln, n, lead, **k)); t.set(y); return t
def cloudmesh(name, boxes, r=None): o = box_cloud(name, boxes, color_attr_mat('bxm', .8)); o.parent = r; return o
def ball(r, c, s, m, name='ball'):      # a soft round bush or tree crown
    me = bpy.data.meshes.get('ballm')
    if not me: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); q = bpy.context.object; me = q.data; me.name = 'ballm'; [setattr(p, 'use_smooth', True) for p in me.polygons]; bpy.data.objects.remove(q)
    o = bpy.data.objects.new(name, me.copy()); o.data.materials.append(m); sc.collection.objects.link(o); o.parent = r; o.location = c; o.scale = s if isinstance(s, tuple) else (s,) * 3; return o
def prism(r, c, L_, W_, H_, m, over=.35):      # a gable roof, ridge along y
    w, l = W_ / 2 + over, L_ / 2 + over; me = bpy.data.meshes.new('prism'); me.from_pydata([(-w, -l, 0), (w, -l, 0), (0, -l, H_), (-w, l, 0), (w, l, 0), (0, l, H_)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]); me.materials.append(m); o = bpy.data.objects.new('prism', me); sc.collection.objects.link(o); o.parent = r; o.location = c; b = o.modifiers.new('b', 'BEVEL'); b.width = .12; b.segments = 2; return o
# ---------------------------------------------------------------- landscapes
def _tufts(r, Ln, n, cols, x0=3.6, x1=16., h=.6, seed=1, fl=()):
    R = random.Random(seed); B = []
    for i in range(n):
        x = (x0 + (x1 - x0) * R.random() ** 1.7) * (1 if i % 2 else -1); y = R.uniform(0, Ln); c = R.choice(cols)
        for _ in range(3): q = h * R.uniform(.6, 1.3); B.append((x + R.uniform(-.14, .14), y + R.uniform(-.14, .14), q / 2, .075, .075, q, R.uniform(0, 1.5), c))
        if fl and R.random() < .35: B.append((x, y, h * 1.25, .17, .17, .15, R.random(), R.choice(fl)))
    return cloudmesh('tufts', B, r)
def _tree(r, x, y, s, m1, seed=0):
    R = random.Random(seed); P(cyl('tr', .28 * s, 2.6 * s, mat('r_bark', '#7a4a2c', .9), 10, .18 * s), r, (x, y, 1.2 * s)); [ball(r, (x + R.uniform(-.7, .7) * s, y + R.uniform(-.7, .7) * s, (2.9 + .75 * i) * s), (1.35 - .22 * i) * s * R.uniform(.9, 1.1), m1) for i in range(4)]
G1 = lambda: mat('r_leaf1', '#4fa63a', .8); G2 = lambda: mat('r_leaf2', '#82c23c', .8); G3 = lambda: mat('r_leaf3', '#2f7f4a', .85)
def _meadow(r, Ln=36., trees=1):
    _tufts(r, Ln, 300, ('#5fae3a', '#86c646', '#3f8f38', '#b7d85a'), h=.55, fl=('#ffffff', '#ffd23a', '#ff6a8a')); R = random.Random(5)
    for s in (-1, 1):
        for i in range(9): y = i * 4.; box(r, (.26, .26, 1.5), (s * 5.2, y, .7), mat('r_fence', '#c08a54', .85), .05, (0, R.uniform(-.05, .05), 0))
        [box(r, (.10, Ln, .20), (s * 5.2, Ln / 2, z), mat('r_fence', '#c08a54', .85), .03) for z in (.55, 1.1)]
    if trees: [_tree(r, x, y, q, m, i) for i, (x, y, q, m) in enumerate(((-9, 6, 1.5, G1()), (11, 17, 1.8, G2()), (-14, 24, 2.1, G3()), (8.5, 31, 1.3, G1()), (19, 4, 2.4, G3())))]
def _hills(front=1):
    r = grp('hills'); R = random.Random(8)
    for i, (d, h, cs) in enumerate(((58, 11, ('#7fc04a', '#96cf58')), (95, 22, ('#5fae6a', '#6fbf86')), (150, 42, ('#7ab8c8', '#8ac4dc')))):
        for s in (-1, 1):
            for k in range(7): ball(r, ((k - 3) * d * .46 + R.uniform(-5, 5), s * (d + R.uniform(-6, 6)), -h * .25), (d * .33, d * .20, h * R.uniform(.7, 1.1)), mat('r_hill%d%d' % (i, k % 2), cs[k % 2], .95))
    return drawn(r)
def _corn(r, Ln=18.):
    R = random.Random(3); B = []
    for s in (-1, 1):
        for row in range(9):
            for i in range(int(Ln / .85)):
                x = s * (3.9 + row * .95) + R.uniform(-.14, .14); y = (i + .5) * .85 + R.uniform(-.2, .2); h = R.uniform(4.2, 5.2); g = R.choice(('#5f9c2e', '#78b43a', '#4c8a2c')); B.append((x, y, h / 2, .12, .12, h, 0, g))
                for j in range(5): a = R.uniform(0, 3.1); B.append((x + .28 * math.cos(a) * (-1) ** j, y + .28 * math.sin(a) * (-1) ** j, h * (.28 + .14 * j), .85, .11, .07, a, R.choice(('#7fbf3e', '#94cf4a', '#68a834'))))
                if row < 5 or i % 2: B.append((x + .14, y - .1, h * .60, .20, .20, .58, .4, '#ffcf3a')); B.append((x + .14, y - .1, h * .60 - .24, .25, .25, .28, .4, '#a8d05a')); B.append((x, y, h + .2, .16, .16, .5, .7, '#e8c070'))
    cloudmesh('corn', B, r)
def _storm(r, Ln=36.):
    _tufts(r, Ln, 240, ('#3c5a44', '#4c6a4a', '#2c4a3c'), h=.7); d = mat('r_dbark', '#3a2c2c', .9); R = random.Random(2)
    for x, y, s in ((-7, 5, 1.), (8, 14, 1.2), (-10, 24, 1.3), (6.6, 31, .9)):
        j = joint('bt', r, (x, y, 0)); j.rotation_euler = (.28, .10 if x < 0 else -.10, 0); P(cyl('bt', .34 * s, 5.4 * s, d, 10, .14 * s), j, (0, 0, 2.5 * s))
        for i in range(6): a = R.uniform(0, 6.28); P(cyl('br', .11 * s, 2.3 * s, d, 8, .03), j, (.6 * math.cos(a) * s, .6 * math.sin(a) * s + .3, (3. + .42 * i) * s), (.9 * math.sin(a) - .5, .9 * math.cos(a), 0))
        ball(j, (0, 1., 5.2 * s), (1.5 * s, 1.9 * s, 1.1 * s), mat('r_dleaf', '#2f4a44', .9))
class Rain:
    def __init__(self, n=420, seed=4): R = np.random.default_rng(seed); self.p = R.uniform((-9, -11, 0), (9, 16, 13), (n, 3)); self.o = box_cloud('rain', [(0, 0, 0, 1, 1, 1, 0, '#ffffff')] * n, glow('rainm', '#b8d4ff', .8)); self.B = np.array([[x, y, z] for z in (-.5, .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]) * (.022, .03, .95); self.B[:, 1] += self.B[:, 2] * -.45
    def set(self, t, eye=None, near=2.8):      # eye: no drops right in front of the lens (one of them fills the picture for one frame and looks like a fault)
        p = self.p.copy(); p[:, 2] = (p[:, 2] - t * 26) % 13; p[:, 1] = (p[:, 1] + t * 12 + 11) % 27 - 11; V = (self.B[None] + p[:, None]).astype(np.float32)
        if eye is not None: q = np.array(eye); d = np.min([np.linalg.norm(p + np.array((0, -.45 * z, z)) - q, axis=1) for z in (-.5, -.25, 0, .25, .5)], 0); V[d < near] = (0, 0, -50)
        self.o.data.vertices.foreach_set('co', V.ravel()); self.o.data.update(); return self
RT = [None]      # the time of the rain in this shot (cam_at clears the drops near the lens)
def rain(t, eye=None): RT[0] = t; return need('rain', lambda: Rain()).set(t, eye)
_cam0 = cam_at
def cam_at(*a, **k):
    _cam0(*a, **k)
    if RT[0] is not None: rain(RT[0], a[0].location)
def _wedding(r, Ln=30.):
    _tufts(r, Ln, 160, ('#6abb42', '#8fd050', '#4ea03a'), x0=9, h=.5, fl=('#ffffff', '#ffb0c8')); w = mat('r_cloth', '#ffffff', .8); g = mat('r_goldc', '#ffc83a', .35, .6); pk = mat('r_pink', '#ff8ab4', .7); rd = mat('r_rose', '#ff4a78', .7); lf = G1(); R = random.Random(6)
    for i in range(3):                       # flower arches over the road
        y = 4 + i * 10.
        for a in np.linspace(0, PI, 22): ball(r, (4.7 * math.cos(a), y + R.uniform(-.2, .2), .4 + 6.4 * math.sin(a)), R.uniform(.38, .58), R.choice((w, pk, rd, lf, lf)))
    for s in (-1, 1):
        for i in range(3):
            y = 9 + i * 10. ; P(cyl('tb', 1.5, 1.7, w, 28, 1.25), r, (s * 7.6, y, .85)); P(cyl('ck', .7, .5, w, 24), r, (s * 7.6, y, 1.95)); P(cyl('ck2', .48, .45, pk, 24), r, (s * 7.6, y, 2.4)); P(cyl('ck3', .28, .4, w, 24), r, (s * 7.6, y, 2.8)); ball(r, (s * 7.6, y, 3.1), .16, rd)
            for q in range(5): a = q * 1.256; box(r, (.62, .62, .12), (s * 7.6 + 2.2 * math.cos(a), y + 2.2 * math.sin(a), 1.05), g, .03); box(r, (.62, .1, 1.1), (s * 7.6 + 2.45 * math.cos(a), y + 2.45 * math.sin(a), 1.65), g, .04, (0, 0, a + X90))
        cv = [(s * 4.9, y_, 6.2 - 1.3 * math.sin(PI * ((y_ - 4) % 10) / 10)) for y_ in np.linspace(4, 34, 31)]; P(curve(cv, .035, g), r, (0, 0, 0)); [ball(r, (x, y_, z - .18), .13, glow('r_bulb', '#ffe0a0', 2.5)) for x, y_, z in cv[::2]]
    box(r, (3.2, Ln, .04), (0, Ln / 2, .02), mat('r_carpet', '#e83a5a', .9), .01)
HCOL = ('#ff8a5c', '#ffd24a', '#5cc0e8', '#f27aa8', '#8ad06a', '#b494ec', '#ffb04a', '#5ad0b8')
def _house(r, s, y, w, d, h, c, seed):
    """a friendly town house beside the road; s = side, its front looks at x = 0"""
    R = random.Random(seed); x0 = s * 7.6; m = mat('r_h' + c, c, .82); wh = mat('r_trim', '#fff8ea', .7); gl = mat('r_win', '#8ad0f0', .12, .2, '#ffe0a0', .25); rf = mat('r_roof%d' % (seed % 3), ('#c8483a', '#8a4a3a', '#3a6a8a')[seed % 3], .75); dr = mat('r_door%d' % (seed % 3), ('#2f6f9a', '#a83a3a', '#3a8a5a')[seed % 3], .5); xc = x0 + s * d / 2
    box(r, (d, w, h), (xc, y, h / 2), m, .10); box(r, (d + .2, w + .2, .5), (xc, y, .25), mat('r_stone', '#b8a890', .9), .06); box(r, (d + .24, w + .24, .28), (xc, y, h), wh, .06); prism(r, (xc, y, h + .1), w, d, 2.6, rf) if seed % 2 else [prism(r, (xc, y, h + .1), d, w, 2.8, rf).__setattr__('rotation_euler', (0, 0, X90))]
    f = x0 - s * .03; box(r, (.16, 1.7, 3.3), (f, y - w * .22, 1.9), wh, .05); box(r, (.20, 1.35, 3.0), (f - s * .02, y - w * .22, 1.8), dr, .05); ball(r, (f - s * .16, y - w * .22 + .45, 1.8), .09, mat('r_goldc', '#ffc83a', .35, .6))
    for z in np.arange(2.3, h - 1., 2.9):
        for q in ((.24,) if z < 3 else (-.24, .24)):
            box(r, (.16, 1.75, 1.95), (f, y + w * q, z + .2), wh, .05); box(r, (.18, 1.4, 1.6), (f - s * .02, y + w * q, z + .2), gl, .03); box(r, (.20, .09, 1.6), (f - s * .03, y + w * q, z + .2), wh, .02); box(r, (.20, 1.4, .09), (f - s * .03, y + w * q, z + .2), wh, .02); [box(r, (.14, .55, 1.9), (f - s * .02, y + w * q + e * 1.18, z + .2), dr, .04) for e in (-1, 1)]; box(r, (.42, 1.8, .34), (f - s * .25, y + w * q, z - .95), mat('r_fence', '#c08a54', .85), .04); [ball(r, (f - s * .28, y + w * q + (e - 2) * .36, z - .68), .22, mat('r_fl%d' % (e % 3), ('#ff4a6a', '#ffd23a', '#ffffff')[e % 3], .8)) for e in range(5)]
    if seed % 2: [box(r, (1.5, w * .16, .12), (f - s * .75, y + w * (-.40 + .16 * e), 4.0), (wh, rf)[e % 2], .03, (0, s * .32, 0)) for e in range(6)]
def _town(r, Ln=32.):
    R = random.Random(9); y = 0.
    for s in (-1, 1):
        y = .2; i = 0
        for w in ((8., 7., 9., 7.6) if s < 0 else (7.4, 9., 7.2, 8.)): i += 1; _house(r, s, y + w / 2, w - .1, 6.5, R.choice((7.2, 8.6, 10.)), HCOL[(i * 2 + (s > 0) * 3 + i // 3) % 8], i + (s > 0) * 4)  ; y += w + .05
        box(r, (1.9, Ln, .24), (s * 6.6, Ln / 2, .10), mat('r_stone', '#b8a890', .9), .04)
        for y_ in (4., 20.): P(cyl('lp', .09, 5.2, mat('r_iron', '#28303c', .5, .5), 12), r, (s * 5.8, y_, 2.7)); box(r, (.55, .55, .75), (s * 5.8, y_, 5.5), glow('r_lamp', '#ffe0a0', 2.), .08); box(r, (.75, .75, .14), (s * 5.8, y_, 5.95), mat('r_iron', '#28303c', .5, .5), .04)
    fl = [mat('fk_c%d' % i, CC[i], .8) for i in range(6)]
    for k, y_ in enumerate((2., 10., 18., 26.)):      # bunting across the street
        pts = [(x, y_ + .6 * math.sin(x * .4 + k), 8.2 - 1.5 * (1 - (x / 7.6) ** 2)) for x in np.linspace(-7.6, 7.6, 25)]; P(curve(pts, .03, mat('r_trim', '#fff8ea', .7)), r, (0, 0, 0))
        for i, (x, yy, z) in enumerate(pts[1:-1:2]): me = bpy.data.meshes.new('fl'); me.from_pydata([(-.48, 0, 0), (.48, 0, 0), (0, .06, -1.05)], [], [(0, 1, 2)]); me.materials.append(fl[(i + k) % 6]); o = bpy.data.objects.new('fl', me); sc.collection.objects.link(o); P(o, r, (x, yy, z), (.2, 0, 0))
def _nightside(r, Ln=36.): _tufts(r, Ln, 260, ('#2c5a5a', '#3a6a5a', '#1f4a52'), h=.6); [_tree(r, x, y, q, mat('r_nleaf', '#1f4a4a', .9), i) for i, (x, y, q) in enumerate(((-8, 8, 1.6), (9, 20, 1.9), (-12, 30, 2.)))]
def _boat(r, x, y, s, c, rz=0., mast=1):
    b = joint('boat', r, (x, y, 0)); b.rotation_euler = (0, .03, rz); m = mat('bt' + c, c, .5); w = mat('r_trim', '#fff8ea', .7); d = mat('r_fence', '#c08a54', .85); box(b, (2.3 * s, 5.6 * s, 1.3 * s), (0, 0, .55 * s), m, .42 * s, seg=4); box(b, (2.45 * s, 5.8 * s, .22 * s), (0, 0, 1.12 * s), w, .10 * s, seg=3); box(b, (1.7 * s, 4.6 * s, .2 * s), (0, 0, 1.20 * s), d, .06)
    if mast: P(cyl('ms', .08 * s, 7 * s, d, 10), b, (0, -.4 * s, 4.4 * s)); me = bpy.data.meshes.new('sail'); me.from_pydata([(0, -.2 * s, 2. * s), (0, 2.9 * s, 2.2 * s), (0, -.2 * s, 7.6 * s)], [], [(0, 1, 2)]); me.materials.append(w); o = bpy.data.objects.new('sail', me); sc.collection.objects.link(o); o.parent = b; q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .06
    else: box(b, (1.3 * s, 1.5 * s, 1.5 * s), (0, .6 * s, 1.95 * s), w, .12); box(b, (1.5 * s, 1.7 * s, .16 * s), (0, .6 * s, 2.75 * s), m, .05)
    return b
def _harbour(r, Ln=34.):
    y = .2; R = random.Random(4)
    for i, w in enumerate((8., 8.8, 7.8, 8.6)): _house(r, 1, y + w / 2, w - .1, 6.5, (7.2, 9.6, 8.2, 10.)[i], HCOL[(i * 3 + 1) % 8], i + 1); y += w + .1
    _boat(r, -12.5, 6, 1., '#e8483a', .1); _boat(r, -13.5, 17, 1.15, '#2f7ad0', -.08, 0); _boat(r, -12., 28, .95, '#ffc23a', .05); d = mat('r_bark', '#7a4a2c', .9); rp = mat('r_rope', '#e8d8b0', .9)
    for i in range(9): P(cyl('po', .26, 2.2, d, 12), r, (-7.6, 1 + i * 3.8, .6)); P(curve([(-7.6, 1 + i * 3.8 + q * 3.8, 1.45 - .5 * math.sin(PI * q)) for q in np.linspace(0, 1, 9)], .06, rp), r, (0, 0, 0))
    for q, (x, yy) in enumerate(((-6., 5), (-6.3, 6.1), (5.9, 12), (-6.1, 21), (5.8, 27))): P(cyl('br', .48, 1.15, mat('r_fence', '#c08a54', .85), 20), r, (x, yy, .58)); [P(torus(.49, .035, mat('r_iron', '#28303c', .5, .5), 24, 6), r, (x, yy, z)) for z in (.25, .9)]
    for q, (x, yy) in enumerate(((-5.9, 12.5), (5.7, 20))): box(r, (1.3, 1.6, .8), (x, yy, .4), mat('r_fence', '#c08a54', .85), .05); [ball(r, (x + R.uniform(-.4, .4), yy + R.uniform(-.55, .55), .9), .20, mat('fk_c%d' % (e % 3), CC[e % 3], .8)) for e in range(9)]
def _water():
    m = bpy.data.materials.new('waterm'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .10; g = N.new('ShaderNodeGroup'); g.node_tree = _sgroup(); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .7; n.inputs['Detail'].default_value = 5; L.new(g.outputs[0], n.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[0].color = (*hexrgb('#0f7fb8'), 1); r.color_ramp.elements[1].position = .68; r.color_ramp.elements[1].color = (*hexrgb('#3fd0e0'), 1); L.new(n.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .5; q.inputs['Distance'].default_value = .4; L.new(n.outputs['Fac'], q.inputs['Height']); L.new(q.outputs[0], b.inputs['Normal']); erasable(m)
    me = bpy.data.meshes.new('wat'); me.from_pydata([(-300, -260, .06), (-7.9, -260, .06), (-7.9, 260, .06), (-300, 260, .06)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new('wat', me); sc.collection.objects.link(o); return o
def _planet():       # the whole world, seen from above
    r = grp('planet'); m = bpy.data.materials.new('planetm'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .6; tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .11; n.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], n.inputs['Vector']); cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp; e.elements[0].position = .0; e.elements[0].color = (*hexrgb('#1a7fc8'), 1); e.elements[1].position = .80; e.elements[1].color = (*hexrgb('#ffffff'), 1)
    for p_, c in ((.44, '#2f9fe0'), (.485, '#5fd0e8'), (.49, '#f4dc98'), (.51, '#7cc848'), (.58, '#4fa63a'), (.66, '#c8a060')): q = e.elements.new(p_); q.color = (*hexrgb(c), 1)
    L.new(n.outputs['Fac'], cr.inputs[0]); L.new(cr.outputs[0], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Distance'].default_value = .9; bp.inputs['Strength'].default_value = .6; L.new(n.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); erasable(m); bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=20); o = bpy.context.object; o.data.materials.append(m); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; P(o, r, (0, 0, 0)); R = random.Random(12); cw = mat('cloudw', '#ffffff', .95); CLD[:] = []
    for i in range(16): a, h = R.uniform(0, 6.28), R.uniform(.15, .97); d = V3(math.cos(a) * math.sqrt(1 - h * h), math.sin(a) * math.sqrt(1 - h * h), h); j = joint('cl', r, d * 21.2); j.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); [ball(j, (q * 1.1 - 1.6, R.uniform(-.3, .3), 0), (R.uniform(.7, 1.15), R.uniform(.6, .9), .38), cw) for q in range(4)]; CLD.append(j)
    return r
CLD = []
# ---------------------------------------------------------------- the cake with long candles
def _cake():
    r = grp('cake'); w = mat('ck_cream', '#fff4e0', .6); p = mat('ck_pink', '#ff8ab4', .6); ck = mat('ck_choc', '#8a4a2a', .7); P(cyl('tb', 2.0, .16, mat('r_oak', '#b87a3e', .6), 32), r, (0, 0, 2.30)); P(cyl('tl', 1.9, 2.2, mat('r_cloth', '#ffffff', .8), 36, 1.75), r, (0, 0, 1.15)); [P(cyl('c%d' % i, R_, .62, m, 40), r, (0, 0, 2.72 + i * .62)) for i, (R_, m) in enumerate(((1.45, ck), (1.08, p)))]; [P(torus(R_, .10, w, 40, 8), r, (0, 0, z)) for R_, z in ((1.44, 3.03), (1.07, 3.65), (1.46, 2.46))]
    for i in range(16): a = i * math.tau / 16; ball(r, (1.30 * math.cos(a), 1.30 * math.sin(a), 3.08), .12, mat('ck_ch', '#ff3a50', .4))
    C = []
    for i in range(10): a = i * math.tau / 10 + .1; q = (.78 * math.cos(a), .78 * math.sin(a)); P(cyl('cd', .05, .85, mat('ck_c%d' % (i % 3), ('#ff5a7a', '#4ab8f0', '#ffd23a')[i % 3], .6), 12), r, (*q, 4.08)); f = P(drop('cf%d' % i, .15, .36, 'fire_ck'), r, (*q, 4.51)); C.append(f)
    CK['f'] = C; drawn(r); return r
CK = {}
def cake(x, y, t=0., lit=10., s=1., rz=0., a=1.):
    r = need('cake', _cake); r.location = (x, y, 0); r.scale = (s,) * 3; r.rotation_euler = (0, 0, rz); fade(r, a)
    for i, f in enumerate(CK['f']): u = max(0, min(1, lit - i)); f.scale = (max(.001, u),) * 3; lick(f, t, .8, i * 2.1)
    return r
# ---------------------------------------------------------------- places, ready to run through
V_ = 12.5       # how fast the world passes a runner
def place(n, t, k=1., v=V_, y0=0., sky=None):
    """n = meadow, corn, storm, wedding, town, night, sea, void; t = seconds of running"""
    scr(y0 + t * v); need('hills', _hills) if n not in ('void', 'storm') else None; W = dict(meadow='rdawn', corn='rday', storm='rstorm', wedding='rwed', town='rday', night='rnight', sea='rsea', void='rpaper')[n]; look(sky or W, k)
    g = dict(meadow=('#d8a868', '#c08a50', '#6ab240', '#8ccc4c'), corn=('#c89a5c', '#a87a44', '#7a8a34', '#8a9a3c'), storm=('#5a5048', '#463e3a', '#3a5444', '#4a6450'), wedding=('#e8d0a0', '#d0b080', '#74c048', '#94d458'), town=('#d0b890', '#b89c78', '#c8b08c', '#b8a080'), night=('#5a5a7a', '#48486a', '#24484e', '#2c5a58'), sea=('#c8965c', '#b07c46', '#f4dca8', '#ecd090'), void=('#ffffff',) * 4)[n]
    need('gr_' + n, lambda: _plane(_gmat('gr_' + n, *g, brick=.9 if n == 'town' else .5 if n == 'sea' else 0, wet=n == 'storm') if n != 'void' else paperm()))
    if n == 'meadow': tiles('meadow', _meadow, 36.)
    if n == 'corn': tiles('corn', _corn, 18., 7, 2)
    if n == 'storm': tiles('storm', _storm, 36.); rain(t)
    if n == 'wedding': tiles('wedding', _wedding, 30.)
    if n == 'town': tiles('town', _town, 32., 5, 2)
    if n == 'night': tiles('night', _nightside, 36.)
    if n == 'sea': tiles('harbour', _harbour, 34., 5, 2); need('water', _water)
def paperm():
    m = bpy.data.materials.get('paperm')
    if m: return m
    m = mat('paperm', '#ffffff', .95, 0., '#ffffff', .72); return m
def _nosky():      # every sky is whole again: a faded sky used to stay white for all later shots under the same sky
    for w in bpy.data.worlds:
        r = w.node_tree.nodes.get('RW_R') if w.node_tree else None
        if r: r.inputs[3].default_value = r.inputs[4].default_value = 0.
def clear(): clear9(); _nosky(); RT[0] = None; zone(); zone2(); hole(); ez(ink=1., ink0=.8, ink1=4.2, paper=1.15); [setattr(o, 'color', (1, 1, 1, 1)) for n, (r, c) in REG.items() if n.startswith('p_') for o in [r.root, *r.root.children_recursive]]

smooth = ease
# ---------------------------------------------------------------- helpers for the part files
def skyfade(front=0., back=0.):
    """the sky turns into paper too: front = towards -y (where she runs to), back = behind her"""
    w = sc.world; nt = w.node_tree; x = nt.nodes.get('RW_MIX'); bg = nt.nodes['Background']
    if not x:
        src = bg.inputs[0].links[0].from_socket; x = nt.nodes.new('ShaderNodeMix'); x.name = 'RW_MIX'; x.data_type = 'RGBA'; x.inputs[7].default_value = (1, 1, 1, 1); nt.links.new(src, x.inputs[6]); nt.links.new(x.outputs[2], bg.inputs[0]); tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); r = nt.nodes.new('ShaderNodeMapRange'); r.name = 'RW_R'; r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = -.35; r.inputs[2].default_value = .35; nt.links.new(sp.outputs['Y'], r.inputs[0]); nt.links.new(r.outputs[0], x.inputs[0])
    nt.nodes['RW_R'].inputs[3].default_value = front; nt.nodes['RW_R'].inputs[4].default_value = back
def rcam(t, loc, look_, lens=34, sh=.05, f=2.4, roll=0., bob=.10): b = math.sin(t * 17) * bob * .5; cam_at(cam, Vector(loc) + shake(t, sh, 5) + UP * b, Vector(look_) + UP * b * .4, lens, roll + .010 * math.sin(t * 8.5), None, f)
def kit(t, x=0., y=0., rz=0., flame=1., up=1., clip='Sprint_Loop', v=1., wind=1., n='kit', s='L', tr=True, **f):
    """somebody running with the torch and the flying scarf"""
    k = run(n, t, x, y, rz, v, clip, **({'mood': 'determined', 'mouth': 'small' if math.sin(t * 9) > 0 else 'open'} | f)); tr and carry(k, t, s, flame, up); tails(k, t, wind); return k
def crowd(t, n=16, act='cheer', x0=4.0, gap=1.5, a=None, face=None, v=V_, first=0, shift=.32, **k):
    """people on both sides of the street, moving past with the world; a(i, y) = how whole each one still is"""
    L_ = gap * (n // 2)
    for i in range(n):
        s = 1 if i % 2 else -1; y = (SCR[0] + (i // 2) * gap + .7 * (i % 3)) % L_ - L_ * shift; folk(first + i, s * (x0 + .75 * ((i * 5) % 3)), y, s * (-.95 if face is None else face) * 1., t, act if isinstance(act, str) else act(i), a=1. if a is None else a(i, y), **k)
def confetti(t, k=1., c=(0, -1, 3), sp=(9, 9, 8), n=5):
    for i in range(n): need('conf%d' % i, lambda: Motes(mat('cf%d' % i, CC[i], .7), 46, i + 3)).set((c[0], c[1], c[2] - 2.5), (sp[0], sp[1], -sp[2]) if 0 else sp, 7 - t * .9, .10 * k, .22)
def dust(t, y=.6, x=0, k=1., col='#e8cfa0'): need('dst' + col, lambda: Motes(mat('dstm' + col, col, .95), 60, 5)).set((x, y + 1.6, -.1), (.9, 2.4, 1.1), t * 2.2, .10 * k, .5)
def spark(t, c, t0=0., n='sp', e=5., a=1.6): need('sprk' + n, lambda: Burst(glow('sprkm', '#ffc040', e), 46, 7, (.03, .10))).set(c, max(0, t - t0), a * 2.2, 5, 0)
def prints(y0, n=12, gap=1.5, a=1.):       # footprints on the paper
    r = need('prints', lambda: _prints(n, gap)); r.location = (0, y0, 0); return r
def _prints(n, gap):
    r = grp('prints'); m = mat('printm', '#8a90a0', .9)
    for i in range(n): box(r, (.26, .52, .012), ((-1) ** i * .24, i * gap, .012), m, .05, (0, 0, .1 * (-1) ** i)); box(r, (.24, .2, .012), ((-1) ** i * .24, i * gap + .42, .012), m, .05)
    return r
def warmface(k, e=55, off=(1.5, -2.4, .5)): h = H(k); light(3, h + V3(*off), h, e, '#ffb56a', .8)      # the torch on her face
def _chair():
    r = grp('chair'); m = mat('ch_wood', '#c8823e', .6); c = mat('ch_cush', '#e83a5a', .85); box(r, (1.5, 1.4, .18), (0, 0, 1.30), m, .06); box(r, (1.3, 1.2, .18), (0, -.02, 1.45), c, .08); [box(r, (.17, .17, 1.3), (x * .62, y * .56, .65), m, .05) for x in (-1, 1) for y in (-1, 1)]; [box(r, (.17, .17, 2.0), (x * .62, .60, 2.2), m, .05) for x in (-1, 1)]; [box(r, (1.3, .11, .24), (0, .60, 2.05 + .45 * i), m, .05) for i in range(3)]; return drawn(r)
def chair(x, y, rz=0., z=0.): r = need('chair', _chair); r.location = (x, y, z); r.rotation_euler = (0, 0, rz); return r
