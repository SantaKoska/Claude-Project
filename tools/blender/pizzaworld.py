# pizzaworld: everything IF I'M LATE, I'M THE PIZZA needs: a tiny pizza shop, a night town under a mountain that is a monster, a volcano, the sea floor, a giant's door, a street inside a stomach, and a lot of cheese.
from lostworld import *; import lostworld as _lw
globals().update({k: v for k, v in vars(_lw).items() if not k.startswith('__')})
FONT_H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'caveat-brush-latin-400-normal.woff2')
L_ = lambda n, c, r=.85, s=90, k=.4: fabric('pz_' + n, c, r, s, k)
WORLDS.update(
    pnight=(('#ff9c86', '#7a5cd0', '#23246e', '#e08ac8', .55), 1.05, (1.3, '#ffb0a0', 30, 200, 4)),
    pshop=(('#ffe8cc', '#b8c8c8', '#4a6a80', '#ffe8cc', .0), .80, (.6, '#ffe4c0', 60, 200, 9)),
    pvolc=(('#ff8a3a', '#a0304a', '#2c1236', '#ffa05a', .7), .95, (1.0, '#ff9a5a', 30, 160, 5)),
    psea=(('#5ae0e0', '#1f8ac4', '#0f4488', '#7af0f0', .25), 1.1, (1.5, '#c8fff4', 70, 200, 8)),
    pgiant=(('#ffe2b8', '#ffb0b4', '#7a90e8', '#fff4e8', .85), 1.0, (2.6, '#ffe0b0', 34, 210, 3)),
    pbig=(('#ffb08a', '#8a6ad8', '#2a2c86', '#f0a0c8', .6), 1.15, (1.9, '#ffc8a0', 32, 205, 4)),
    pstom=(('#ffeee6', '#f6d8d4', '#e4bcc4', '#ffeee6', .0), .62, (.5, '#fff0e4', 70, 200, 10)),
    pdark=(('#5a2a48', '#3a1a38', '#1c0e24', '#5a2a48', .0), .55, (.15, '#ffc0c0', 60, 200, 10)),
    pdawn=(('#ffd890', '#ff9c8c', '#6a8ae8', '#fff2dc', .85), 1.1, (3.0, '#ffd49a', 24, 158, 3)))
orange, cream = lambda: mat('pz_or', '#f65c0c', .35), lambda: mat('pz_cr', '#fff0d2', .6)
red_, tom = lambda: mat('pz_red', '#d8302a', .4), lambda: mat('pz_tom', '#c8281e', .35)
cardb = lambda: mat('pz_card', '#d8a266', .8); cheesem = lambda: mat('pz_ch', '#ffbe2e', .28); crustm = lambda: mat('pz_cru', '#d8903e', .7)
pink = lambda n=0: mat('pz_pk%d' % n, ('#f08aa4', '#e26e8c', '#f7a8ba', '#c8506e')[n], .22)
def glowy(m, e=.3, col=None):      # a material that also shines a little by itself
    for q in m.node_tree.nodes:
        if q.type == 'BSDF_PRINCIPLED': q.inputs['Emission Color'].default_value = (*hexrgb(col), 1) if col else q.inputs['Base Color'].default_value; q.inputs['Emission Strength'].default_value = e
    m.cycles.emission_sampling = 'NONE'; return m
pinks = lambda n=0: glowy(mat('pz_ps%d' % n, ('#f48aa8', '#ea7494', '#fba8be', '#c8506e')[n], .22), .17)
chm = lambda: glowy(mat('ch_w', '#ffb80a', .12), .30, '#ffb400')
def chwm():      # the wave: deep orange at the foot, bright yellow at the crest
    if 'ch_wave' in bpy.data.materials: return bpy.data.materials['ch_wave']
    m = bpy.data.materials.new('ch_wave'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; g = nt.nodes.new('ShaderNodeNewGeometry'); x = nt.nodes.new('ShaderNodeSeparateXYZ'); r = nt.nodes.new('ShaderNodeMapRange'); c = nt.nodes.new('ShaderNodeValToRGB'); r.inputs['From Min'].default_value = 0; r.inputs['From Max'].default_value = 8.5
    c.color_ramp.elements[0].color = (*hexrgb('#d85a00'), 1); c.color_ramp.elements[1].color = (*hexrgb('#ffe060'), 1); e = c.color_ramp.elements.new(.55); e.color = (*hexrgb('#ffa408'), 1); nt.links.new(g.outputs['Position'], x.inputs[0]); nt.links.new(x.outputs['Z'], r.inputs['Value']); nt.links.new(r.outputs[0], c.inputs[0]); nt.links.new(c.outputs[0], b.inputs['Base Color']); nt.links.new(c.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .16; b.inputs['Roughness'].default_value = .13; m.cycles.emission_sampling = 'NONE'; return m
def picture(name, w, h, draw, k=160, emit=.22, bg='#f7ead0'):
    """a card whose picture is drawn by draw(ImageDraw, W, H)"""
    def mk():
        from PIL import Image, ImageDraw; im = Image.new('RGB', (int(w * k), int(h * k)), tuple(int(255 * v ** (1 / 2.2)) for v in hexrgb(bg))); draw(ImageDraw.Draw(im), *im.size); return imgmat('pz_' + name, im, emit)
    return card('pic', bpy.data.materials.get('pz_' + name) or mk(), w, h)
def fnt(s, hand_=False): from PIL import ImageFont; return ImageFont.truetype(FONT_H if hand_ else FONT, s)
# ================================================================ people
class Pz(_lw.Soul):
    """o['helmet'] a delivery helmet, o['chefhat'], o['moust'], o['apron'], o['cap'] a cap with a peak, o['satchel'], o['watch']"""
    def _build(self, r):
        super()._build(r); o = self.o; n = self.name; B = lambda k, w='head': r.bind_world(k, w); hc = r.head_c; hw, hh = self.HW, self.HH; mid, neck, hips = B('mid'), B('neck'), B('hips'); fy = mid.y - .145; cz = (mid.z + neck.z) / 2
        def on(ob, k, c, rot=(0, 0, 0), key=None):
            r.attach(ob, k, T(Vector(c)) @ Euler(rot).to_matrix().to_4x4())
            if key: self.extra.setdefault(key, []).append(ob)
            return ob
        if o.get('helmet'):
            m, w = mat('hl_' + n, o['helmet'], .16), mat('hl_w', '#fff6e4', .3); z = hc.z + hh * .5
            on(rbox('hl', hw + .15, hw * .95 + .17, .24, .105, m, 6), 'head', (0, hc.y + .01, z + .02), key='helm'); on(rbox('hl2', hw + .15, .24, hh * .78, .10, m, 5), 'head', (0, hc.y + hw * .40, hc.z + .06), key='helm'); [on(rbox('hl3', .085, .30, hh * .62, .038, m, 4), 'head', (s * (hw / 2 + .045), hc.y + .08, hc.z + .10), key='helm') for s in (-1, 1)]
            D_ = (hw * .95 + .17) / 2; cy = hc.y + .01; [on(curve([(x, cy - D_ - .004, z - .07), (x, cy - D_ + .012, z + .07), (x, cy - D_ * .62, z + .136), (x, cy, z + .146), (x, cy + D_ * .62, z + .136), (x, cy + D_ - .012, z + .07), (x, cy + D_ + .004, z - .10)], .0145, w), 'head', (0, 0, 0), key='helm') for x in (-.055, .055)]; on(rbox('hlv', hw + .10, .13, .035, .016, w, 3), 'head', (0, hc.y - hw * .5 - .07, z - .055), (.16, 0, 0), key='helm'); on(torus(.032, .012, steel(), 16, 6), 'head', (hw / 2 + .092, hc.y + .02, hc.z + .02), (0, X90, 0), 'helm'); on(torus(.032, .012, steel(), 16, 6), 'head', (-hw / 2 - .092, hc.y + .02, hc.z + .02), (0, X90, 0), 'helm')
            pz = cyl('hp', .062, .016, cheesem(), 22); on(pz, 'head', (.0, hc.y - hw * .5 - .088, z + .055), (X90 - .12, 0, 0), 'helm'); [on(cyl('hpp', .014, .018, tom(), 10), 'head', (x, hc.y - hw * .5 - .092, z + .055 + q), (X90 - .12, 0, 0), 'helm') for x, q in ((-.022, .016), (.024, .006), (-.002, -.026))]
        if o.get('chefhat'):
            w = L_('hat', '#ffffff', .9, 60, .5); z = hc.z + hh / 2; on(cyl('ch', .262, .16, w, 32, .27), 'head', (0, hc.y, z + .05)); [on(nw_ball(.155 + .02 * (i % 2), w), 'head', (.17 * math.cos(a), hc.y + .17 * math.sin(a), z + .27 + .03 * (i % 2))) for i, a in enumerate(np.linspace(0, math.tau, 7, endpoint=False))]; on(nw_ball(.22, w), 'head', (0, hc.y, z + .38))
        if o.get('moust'):
            c = mat('mo_' + n, o['moust'], .85); y = hc.y - hw * .475 - .035; [on(rbox('mo', .030, .040, .115 - .006 * abs(i), .013, c, 3), 'head', (i * .026, y - .004 * (i % 2), hc.z - .072 - .010 * (i % 2)), (0, i * .07, 0)) for i in range(-5, 6)]; [on(rbox('br', .13, .035, .045, .016, c, 3), 'head', (s * .105, y, hc.z + .135), (0, s * .30, 0)) for s in (-1, 1)]
        if o.get('apron'):
            w = L_('apr', o['apron'], .92, 60, .5); on(rbox('ap', .36, .022, .30, .01, w, 3), 'chest', (0, fy - .035, cz - .02)); on(rbox('ap2', .46, .026, .34, .012, w, 3), 'hips', (0, fy - .045, hips.z - .05), (.03, 0, 0)); on(rbox('ap3', .47, .030, .035, .012, L_('apr2', '#d8302a', .8, 60, .4), 3), 'mid', (0, fy - .052, mid.z - .06)); [on(rbox('ap4', .03, .02, .20, .006, w), 'chest', (s * .12, fy - .03, neck.z - .06), (0, -s * .25, 0)) for s in (-1, 1)]; on(rbox('apk', .22, .012, .12, .01, w, 3), 'hips', (0, fy - .066, hips.z - .01), (.03, 0, 0)); [on(nw_ball(.026, tom()), 'chest', (x, fy - .052, cz + q)) for x, q in ((-.10, .05), (.07, -.06))]
        if o.get('cap'):
            m = mat('cap_' + n, o['cap'], .6); z = hc.z + hh / 2; on(rbox('cp', hw + .09, hw * .95 + .10, .16, .07, m, 5), 'head', (0, hc.y + .01, z + .03)); on(rbox('cp2', hw * .86, .20, .032, .014, mat('capp_' + n, o.get('capp', o['cap']), .35), 3), 'head', (0, hc.y - hw * .5 - .08, z - .035), (.18, 0, 0)); on(rbox('cp3', .10, .02, .075, .02, gold2(), 3), 'head', (0, hc.y - hw * .5 - .045, z + .045), (-.1, 0, 0))
        if o.get('satchel'): m = mat('satch', '#8a5228', .55); on(rbox('st', .055, .022, .66, .008, m), 'chest', (0, fy - .022, cz - .03), (0, .66, 0)); on(rbox('st2', .24, .11, .22, .03, m, 3), 'hips', (-.27, mid.y, hips.z - .03)); on(rbox('st3', .25, .12, .10, .02, mat('satch2', '#6a3c1c', .5), 3), 'hips', (-.27, mid.y - .005, hips.z + .04))
def nw_ball(s, m): o = bpy.data.objects.new('b', _unit_ball().copy()); sc.collection.objects.link(o); o.data.materials.append(m); o.data.transform(Matrix.Scale(s, 4)); return o
def _unit_ball():
    me = bpy.data.meshes.get('unitball')
    if me: return me
    import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=3, radius=1); me = bpy.data.meshes.new('unitball'); b.to_mesh(me); [setattr(p, 'use_smooth', True) for p in me.polygons]; return me
_E = '#d8981e'      # Nia's eyes are her father's eyes
CAST.update(
    nia=dict(name='nia', scale=1.84, coat='#f8701a', trim='#fff0d2', inner='#3a4a8a', pants='#33407c', shoes='#f4f0e8', hair2=('#0e0a0c', '#3a221c'), hair_kind='bob', eye=_E, brow='#1a100c', skin='#b9784c', jacket='rain', helmet='#f24a06', mood='calm', freckles=False, seed=8, per=54),
    niah=dict(name='niah', scale=1.84, coat='#f8701a', trim='#fff0d2', inner='#3a4a8a', pants='#33407c', shoes='#f4f0e8', hair2=('#0e0a0c', '#3a221c'), hair_kind='bob', eye=_E, brow='#1a100c', skin='#b9784c', jacket='rain', apron='#fff6e6', mood='calm', freckles=False, seed=8, per=54),
    grub=dict(name='grub', scale=1.50, coat='#fffaf0', trim='#d8302a', inner='#fffaf0', pants='#3a3a48', shoes='#2a2024', hair2=('#2a1410', '#5a2c1c'), hair_kind='neat', eye='#3a8a4a', brow='#2a1410', skin='#f6b490', jacket='plain', nostrap=1, scarf='#d8302a', chefhat=1, moust='#3a1c12', mood='calm', freckles=False, seed=4, per=40),
    pdad=dict(name='pdad', scale=2.26, coat='#3a66b8', trim='#274a8c', inner='#fff0d2', pants='#4a4a5c', shoes='#3a2a24', hair2=('#120c0c', '#3c2620'), beard2=('#120c0c', '#46302a'), hair_kind='neat', eye=_E, brow='#1a100c', skin='#a5683f', jacket='plain', nostrap=1, apron='#fff6e6', mood='calm', freckles=False, seed=6, per=54),
    post=dict(name='post', scale=2.16, coat='#2c4a9a', trim='#ffc83a', inner='#e8f0ff', pants='#25356a', shoes='#20202c', hair2=('#8a4a1e', '#e0a05a'), hair_kind='neat', eye='#4a9a8a', brow='#8a4a1e', skin='#f6c8a4', jacket='plain', cap='#2c4a9a', capp='#1a1e38', satchel=1, mood='shock', freckles=True, seed=5, per=50))
def who(n): return need('p_' + n, lambda: (Pz if n in ('nia', 'niah', 'grub', 'pdad', 'post') else _lw.Soul)(CAST[n]))
def at(n, x=0., y=0., rz=0., clip='Idle_Loop', t=0., z=0., **f):
    k = who(n); s = CAST[n]['scale']; k.root.scale = (s * 1.18, s * 1.18, s) if n == 'grub' else (s,) * 3; stand(k, x, y, rz, clip, t, z, **f); return k
# ================================================================ eyes for monsters
def _hemi(r, m):
    import bmesh; b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=40, v_segments=24, radius=r); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z < -1e-4], context='VERTS'); me = bpy.data.meshes.new('hemi'); b.to_mesh(me); [setattr(p, 'use_smooth', True) for p in me.polygons]; me.materials.append(m); o = bpy.data.objects.new('hemi', me); sc.collection.objects.link(o); return o
class Eye:
    """a round eye looking towards -y; set(look=(x, z) -1..1, lid 0 open .. 1 shut, low = lower lid, pupil size)"""
    def __init__(self, parent, c, R, iris, lid, white='#fffaf2', glow_=0.):
        self.R = R; j = joint('eye', parent, c); self.j = j; ball(j, (0, 0, 0), R, mat('ey_w' + white[1:], white, .12)); b = joint('ir', j, (0, 0, 0)); self.b = b
        im, pm = (glow('ey_g' + iris[1:], iris, glow_) if glow_ else mat('ey_' + iris[1:], iris, .18)), mat('ey_p', '#140c12', .08); q = ball(b, (0, -R * .60, 0), (R * .58, R * .46, R * .58), im); ball(b, (0, -R * .60, 0), (R * .64, R * .435, R * .64), mat('ey_d' + iris[1:], tuple_dark(iris), .2)); self.p = ball(b, (0, -R * .80, 0), (R * .32, R * .31, R * .32), pm); ball(b, (-R * .20, -R * 1.02, R * .24), R * .115, glow('ey_h', '#ffffff', 3.)); ball(b, (R * .17, -R * 1.04, -R * .18), R * .05, glow('ey_h', '#ffffff', 3.))
        self.u, self.l = P(_hemi(R * 1.07, lid), j, (0, 0, 0)), P(_hemi(R * 1.06, lid), j, (0, 0, 0))
    def set(self, look=(0, 0), lid=.15, low=.0, pupil=1., tilt=0.):
        self.b.rotation_euler = (-look[1] * .50, 0, look[0] * .55); self.u.rotation_euler = (lerp(-.95, 1.35, lid), tilt, 0); self.l.rotation_euler = (PI + lerp(.95, -.10, low), 0, 0); self.p.scale = tuple(self.R * q * pupil for q in (.32, .31, .32)) if False else self.p.scale; self.j['o'] = 1
def tuple_dark(c): a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; return '#%02x%02x%02x' % tuple(int(v * .45) for v in a)
# ================================================================ pizza things
def _pizza(R_=.62, onions=False):
    r = grp('pizza'); P(torus(R_, .075, crustm(), 40, 12), r, (0, 0, .06)); P(cyl('ch', R_, .09, cheesem(), 40), r, (0, 0, .05)); Q = random.Random(4); [P(cyl('pp', .105, .03, tom(), 20), r, (R_ * .62 * math.cos(a) * q, R_ * .62 * math.sin(a) * q, .105)) for a, q in [(i * 1.05, 1.1) for i in range(6)] + [(.5, .35), (3.4, .4)]]; [box(r, (.07, .035, .02), (Q.uniform(-.4, .4), Q.uniform(-.4, .4), .105), mat('pz_ba', '#3f9a4a', .7), .008, (0, 0, Q.uniform(0, 3))) for _ in range(9)]; return r
def pizza(p, rot=(0, 0, 0), s=1., n=0): r = need('pizza%d' % n, _pizza); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _logo(d, W, H):
    d.rectangle((0, 0, W, H), fill='#e2b077'); c = W // 2; R = int(W * .33); d.ellipse((c - R, c - R, c + R, c + R), fill='#d8302a'); R = int(W * .28); d.ellipse((c - R, c - R, c + R, c + R), fill='#ffd060'); [d.ellipse((c + x * W - 18, c + y * W - 18, c + x * W + 18, c + y * W + 18), fill='#c8281e') for x, y in ((-.12, -.08), (.1, -.12), (.02, .03), (-.1, .13), (.14, .1))]; d.text((c, H * .90), 'GRUB\'S', font=fnt(int(W * .15)), fill='#a02018', anchor='mm')
def _pbox():
    r = grp('pbox'); box(r, (1.5, 1.5, .20), (0, 0, .10), cardb(), .03, seg=2); l = joint('pl', r, (0, .75, .20)); box(l, (1.52, 1.52, .05), (0, -.76, .025), cardb(), .015); c = picture('logo', 1.4, 1.4, _logo, 200); P(c, l, (0, -.76, .054), (-X90, 0, 0)); r['l'] = l.name; return r
def pbox(p, rot=(0, 0, 0), open_=0., s=1., n=0): r = need('pbox%d' % n, _pbox); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; bpy.data.objects[r['l']].rotation_euler = (-1.9 * open_, 0, 0); return r
def _stack(n, seed=1):
    r = grp('stack'); R = random.Random(seed); J = []
    for i in range(n): j = joint('sb', r, (R.uniform(-.06, .06), R.uniform(-.06, .06), i * .255)); box(j, (1.5, 1.5, .235), (0, 0, .12), cardb(), .03, (0, 0, R.uniform(-.12, .12)), seg=2); box(j, (1.505, 1.505, .05), (0, 0, .175), mat('pz_st%d' % (i % 3), ('#d8302a', '#d8302a', '#f0a02c')[i % 3], .7), .01, (0, 0, R.uniform(-.1, .1))); J.append(j)
    j = joint('sb', r, (0, 0, n * .255)); P(picture('logo', 1.4, 1.4, _logo, 200), j, (0, 0, .012), (-X90, 0, 0)); J.append(j); return r
def stack(n, p, t=0., sway=0., s=1., key=0, rz=0.):      # a tower of boxes that leans
    r = need('stack%d_%d' % (n, key), lambda: _stack(n, key + 1)); r.location = p; r.scale = (s,) * 3; r.rotation_euler = (0, 0, rz)
    for i, j in enumerate(r.children): j.location.x = j.get('x0', j.location.x) if 'x0' in j else j.location.x; j['x0'] = j.get('x0', j.location.x); j.location.x = j['x0'] + sway * (i / 10) ** 2 * math.sin(t * 2.3 + i * .05)
    return r
def _slipd(d, W, H):
    for i in range(0, W, 40): d.polygon(((i, 0), (i + 20, 22), (i + 40, 0)), fill='#b8a888')
    d.text((W * .10, H * .06), 'ORDER', font=fnt(int(W * .13)), fill='#d8302a'); d.line((W * .08, H * .20, W * .92, H * .20), fill='#d8302a', width=7); y = H * .25
    for l, s in (('1 small pizza.', .150), ('NO onions!', .175), ('', .06), ('The Big One', .130), ('Stomach,', .130), ('2nd floor', .130)): d.text((W * .09, y), l, font=fnt(int(W * s), True), fill='#1c2450'); y += W * s * 1.12
    d.ellipse((W * .62, H * .70, W * .90, H * .84), fill='#d8dcb0'); d.ellipse((W * .10, H * .88, W * .26, H * .95), fill='#d8dcb0')
slime = lambda: mat('pz_sl', '#8ae05a', .06)
def _slip():
    r = grp('slip'); w, h, n = 2.0, 3.1, 26; me = bpy.data.meshes.new('slip'); V = [(x * w / 2, 0, -i * h / n) for i in range(n + 1) for x in (-1, 1)]; me.from_pydata(V, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]); uv = me.uv_layers.new(); [setattr(uv.data[l], 'uv', ((me.loops[l].vertex_index % 2), 1 - (me.loops[l].vertex_index // 2) / n)) for l in range(len(me.loops))]; c = picture('slip', w, h, _slipd, 260); me.materials.append(c.data.materials[0]); bpy.data.objects.remove(c); o = bpy.data.objects.new('slipm', me); sc.collection.objects.link(o); o.parent = r; [setattr(p, 'use_smooth', True) for p in me.polygons]; r['m'] = o.name
    for x, z, s in ((-.7, -2.95, .17), (.1, -3.05, .22), (.72, -2.9, .14), (.95, -1.2, .10), (-.98, -1.9, .12)): ball(r, (x, -.03, z), (s, s * .5, s * 1.3), slime())
    r['d'] = ','.join(c.name for c in r.children if c.name != o.name); return r
def slip(p, rot=(0, 0, 0), s=1., un=1., t=0., wave=.06):      # un = how far it has unrolled
    r = need('slip', _slip); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; me = bpy.data.objects[r['m']].data; n = 26; h = 3.1 / n; y = z = a = 0.
    for i in range(n + 1):
        for k in (0, 1): me.vertices[2 * i + k].co = ((k * 2 - 1), y + wave * math.sin(t * 2 + i * .35) * (i / n), z)
        if i >= un * n: a += .95
        y -= math.sin(a) * h * (.8 if a else 1); z -= math.cos(a) * h * (.8 if a else 1)
    me.update(); [setattr(bpy.data.objects[q], 'hide_render', un < .98) for q in r['d'].split(',')]; return r
def _contract(pg):
    def dr(d, W, H):
        d.rectangle((18, 18, W - 18, H - 18), outline='#8a5228', width=7); d.text((W / 2, H * .075), 'CONTRACT', font=fnt(int(W * .115)), fill='#2a1810', anchor='mm'); d.text((W / 2, H * .145), 'PAGE %s' % ('ONE', 'TWO')[pg], font=fnt(int(W * .065)), fill='#a02018', anchor='mm'); y = H * .25
        for l, s in ((('IF YOU ARE', .095), ('LATE,', .17), ('YOU ARE', .095), ('THE PIZZA.', .15)), (('IF THE FOOD', .095), ('IS BAD,', .17), ('YOU SEND', .11), ('IT BACK.', .17)))[pg]: d.text((W / 2, y + W * s * .5), l, font=fnt(int(W * s)), fill=('#2a1810', '#a02018')[s > .12], anchor='mm'); y += W * s * 1.18
        [d.line((W * .1, y + i * W * .06 + 26, W * (.9 if i % 3 else .7), y + i * W * .06 + 26), fill='#c8b490', width=6) for i in range(3)]
        if pg == 0: d.polygon(((W * .80, H), (W, H * .86), (W, H)), fill='#c8b490')
    r = grp('contract'); w, h = 2.4, 3.4; P(picture('con%d' % pg, w, h, dr, 260), r, (0, -.03, 0)); box(r, (w + .03, .04, h + .03), (0, 0, 0), cream(), .01)
    if pg == 0: box(r, (.50, .05, .36), (w / 2 - .25, -.045, -h / 2 + .18), cream(), .02, (0, -.62, 0)) if False else None
    return r
def contract(p, rot=(0, 0, 0), s=1., pg=0): r = need('contract%d' % pg, lambda: _contract(pg)); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _sig():
    def dr(d, W, H): d.text((W * .06, H * .10), 'THE RULE WAS MADE BY', font=fnt(int(W * .066)), fill='#2a1810'); d.line((W * .06, H * .82, W * .94, H * .82), fill='#2a1810', width=6); d.text((W * .5, H * .54), 'Grub', font=fnt(int(W * .33), True), fill='#a02018', anchor='mm')
    r = grp('sig'); P(picture('sig', 3.4, 2.0, dr, 300), r, (0, -.03, 0)); box(r, (3.44, .04, 2.04), (0, 0, 0), cream(), .01); return r
def signature(p, rot=(0, 0, 0), s=1.): r = need('sig', _sig); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _dcap(parent=None, c=(0, 0, 0), col='#2f5fb8', s=1., rot=(0, 0, 0)):      # a delivery cap
    j = joint('dcap', parent, c); j.scale = (s,) * 3; j.rotation_euler = rot; m = mat('dc' + col[1:], col, .7); box(j, (.84, .80, .34), (0, 0, .17), m, .15, seg=5); box(j, (.72, .40, .07), (0, -.52, .05), m, .03, (.14, 0, 0), seg=3); P(cyl('cpz', .15, .03, cheesem(), 20), j, (0, -.405, .20), (X90, 0, 0)); ball(j, (0, 0, .35), .05, m); return j
def _capnote():
    def dr(d, W, H): d.text((W * .5, H * .34), 'Back soon.', font=fnt(int(W * .24), True), fill='#1c2450', anchor='mm'); d.text((W * .62, H * .72), 'Dad', font=fnt(int(W * .26), True), fill='#1c2450', anchor='mm')
    r = grp('capnote'); P(picture('note', 1.5, 1.0, dr, 300), r, (0, -.02, 0)); box(r, (1.53, .03, 1.03), (0, 0, 0), cream(), .01); return r
def capnote(p, rot=(0, 0, 0), s=1.): r = need('capnote', _capnote); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _clock_():
    r = grp('watchb'); P(cyl('wc', .78, .26, orange(), 48), r, (0, 0, 0), (X90, 0, 0)); P(torus(.74, .09, steel(), 48, 12), r, (0, -.13, 0), (X90, 0, 0)); P(cyl('wf', .68, .02, mat('pz_face', '#fffaf0', .4), 48), r, (0, -.135, 0), (X90, 0, 0)); [box(r, (.03 if i % 5 else .06, .02, .09 if i % 5 else .15), (.58 * math.sin(i * math.tau / 60), -.15, .58 * math.cos(i * math.tau / 60)), blackm(), .002, (0, i * math.tau / 60, 0)) for i in range(0, 60)]; w = joint('wed', r, (0, -.146, 0)); h = joint('whd', r, (0, -.17, 0)); box(h, (.07, .03, .56), (0, 0, .24), red_(), .015); ball(h, (0, 0, 0), .07, red_()); [box(r, (.72, .18, 1.5), (0, .02, s * 1.35), blackm(), .07, (s * .35, 0, 0), seg=3) for s in (-1, 1)]; P(cyl('kn', .09, .16, steel(), 14), r, (.84, 0, 0), (0, X90, 0)); r['h'] = h.name; return r
def watch(p, m, rot=(0, 0, 0), s=1.):      # the clock on her wrist; m = minutes left of 30 (0 at the top)
    r = need('watchb', _clock_); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; bpy.data.objects[r['h']].rotation_euler = (0, -m / 30 * math.tau, 0); return r
# ================================================================ the scooter
SCO = {}
def _scooter():
    r = grp('scooter'); m, w, k, dk = orange(), cream(), blackm(), mat('pz_dk', '#2a2a38', .5); SCO['w'] = []
    for y in (-.95, .85): q = joint('whl', r, (0, y, .36)); P(torus(.30, .115, k, 32, 12), q, (0, 0, 0), (0, X90, 0)); P(cyl('hub', .20, .14, steel(), 20), q, (0, 0, 0), (0, X90, 0)); [box(q, (.15, .05, .34), (0, 0, 0), w, .01, (i * 1.05, 0, 0)) for i in range(3)]; SCO['w'].append(q)
    box(r, (.52, 1.05, .46), (0, .80, .72), m, .18, seg=5); box(r, (.56, .60, .10), (0, -.18, .40), dk, .04); box(r, (.60, .16, .95), (0, -.62, .82), m, .07, (-.22, 0, 0), seg=4); box(r, (.14, .03, .80), (0, -.72, .84), w, .01, (-.22, 0, 0)); box(r, (.34, .62, .16), (0, -.95, .66), m, .08, seg=4); box(r, (.46, .78, .16), (0, .62, 1.02), k, .07, seg=4); [box(r, (.05, .7, .05), (s * .24, .75, .50), steel(), .02) for s in (-1, 1)]
    f = joint('fork', r, (0, -.80, 1.10)); SCO['f'] = f; P(cyl('fk', .05, .95, steel(), 12), f, (0, -.06, -.28), (-.22, 0, 0)); P(cyl('hb', .035, 1.0, steel(), 12), f, (0, .08, .36), (0, X90, 0)); [P(cyl('gr', .055, .22, k, 14), f, (s * .46, .08, .36), (0, X90, 0)) for s in (-1, 1)]; P(cyl('hl', .17, .16, m, 26), f, (0, -.10, .22), (X90, 0, 0)); P(cyl('hl2', .14, .03, glow('sc_l', '#fff0b0', 8.), 26), f, (0, -.19, .22), (X90, 0, 0)); h = ball(f, (0, -.42, .22), .55, _halom('sc_h', '#ffe8a8', .5, 1.5)); h.visible_shadow = False; [P(cyl('mi', .09, .03, steel(), 16), f, (s * .44, .02, .62), (X90, 0, 0)) for s in (-1, 1)]; [P(cyl('ms', .012, .24, steel(), 6), f, (s * .44, .04, .49)) for s in (-1, 1)]
    b = joint('sbox', r, (0, 1.16, 1.12)); box(b, (.92, .80, .80), (0, 0, .42), red_(), .10, seg=4); box(b, (.95, .83, .10), (0, 0, .74), w, .04); P(picture('logo', 1.4, 1.4, _logo, 200), b, (0, .41, .40), (0, 0, PI)).scale = (.45,) * 3; [(lambda c, s=s: setattr(c, 'scale', (.45,) * 3))(P(picture('logo', 1.4, 1.4, _logo, 200), b, (s * .468, 0, .40), (0, 0, s * X90))) for s in (-1, 1)]; P(cyl('tl', .07, .04, glow('sc_t', '#ff4a3a', 4.), 14), r, (0, 1.36, .84), (X90, 0, 0)); P(cyl('ex', .07, .6, steel(), 14), r, (.28, .95, .32), (X90, 0, 0)); return r
def scooter(x, y, rz=0., t=0., v=0., z=0., pitch=0., roll=0., steer=0.):
    r = need('scooter', _scooter); r.location = (x, y, z); r.rotation_euler = Euler((pitch, roll, rz)); [setattr(q, 'rotation_euler', (t * v, 0, 0)) for q in SCO['w']]; SCO['f'].rotation_euler = (0, 0, steer); return r
def ride(t, x, y, rz=0., v=18., z=0., pitch=0., roll=0., n='nia', wob=1., **f):      # on the scooter, both hands on the bar
    b = .03 * math.sin(t * 23) * wob; r = scooter(x, y, rz, t, v, z + b, pitch + .015 * math.sin(t * 17) * wob, roll); bpy.context.view_layer.update(); k = at(n, x, y, rz, 'Sitting_Idle_Loop', t, **f); M_ = r.matrix_world; c = M_ @ V3(0, .62, 1.02); k.root.rotation_euler = Euler((pitch, roll, rz)); k.root.location = c - (M_.to_3x3() @ V3(0, 0, 1.02)) * 0 + V3(0, 0, -1.5); seat(k, c.z + .26); bpy.context.view_layer.update(); hp = k.cur.arm.matrix_world @ k.cur.bone('hips').head; k.root.location += V3(c.x - hp.x, c.y - hp.y, 0)
    bpy.context.view_layer.update(); [reach(k, s, SCO['f'].matrix_world @ V3(q * .46, .08, .40)) for s, q in (('L', 1), ('R', -1))]; return k
# ================================================================ the shop
def _neon(r, s, c, size, col, e=5., rot=(X90, 0, 0)): return P(text(s, size, glow('ne_' + col[1:], col, e), .03), r, c, rot)
def _shop():
    r = grp('shop'); R = random.Random(2); tl = checker('pz_floor', '#fff0d8', '#d84a3a', .9, .18); P(_plane(tl, 14), r, (0, 0, 0)); wall, wood = mat('pz_wall', '#2c8f94', .8), mat('pz_wood', '#9a5a30', .5); box(r, (16, .3, 9), (0, 3.6, 4.5), wall, .02); box(r, (16, .14, 2.0), (0, 3.42, 1.0), mat('pz_tile', '#f4e6c8', .25), .02); [box(r, (.05, .16, 2.0), (x, 3.40, 1.0), mat('pz_tile2', '#c8b48c', .3), .0) for x in np.arange(-7.5, 7.6, .75)]; box(r, (16, .2, .14), (0, 3.38, 2.05), wood, .04); [box(r, (.3, 12, 9), (s * 6.0, 0, 4.5), wall, .02) for s in (-1, 1)]
    # the oven
    br = mat('pz_brick', '#c8583a', .8); box(r, (3.4, 1.6, 4.6), (-3.6, 2.9, 2.3), br, .10, seg=3); [box(r, (3.44, 1.64, .05), (-3.6, 2.9, z), mat('pz_mort', '#e8b090', .9), .0) for z in np.arange(.4, 4.6, .42)]; box(r, (2.0, .3, 1.5), (-3.6, 2.15, 1.9), blackm(), .30, seg=5); box(r, (1.7, .1, 1.2), (-3.6, 2.02, 1.9), glow('pz_fire', '#ff8a2a', 3.2), .28, seg=5); [P(drop('of', .34, .7 + .2 * (i % 2), 'fire_ov'), r, (-4.15 + i * .28, 1.96, 1.42)) for i in range(5)]; box(r, (2.5, .6, .18), (-3.6, 1.95, 1.06), steel2(), .05); l = lamp3((-3.6, 1.2, 2.0), 90, '#ff9a4a', .5); P(l, r, (-3.6, 1.0, 2.0)) if l else None
    # the counter
    box(r, (5.4, 1.15, 1.35), (1.0, .55, .68), mat('pz_cnt', '#d8302a', .35), .06, seg=3); [box(r, (.07, 1.17, 1.1), (x, .55, .68), cream(), .0) for x in np.arange(-1.4, 3.7, .55)]; box(r, (5.7, 1.45, .14), (1.0, .55, 1.42), cream(), .05, seg=3); ball(r, (2.9, .25, 1.55), (.17, .17, .13), brass()); cone(r, (2.9, .25, 1.50), .21, .19, .05, blackm(), 20)
    # shelves, hook with a cap and a little lamp
    for z in (4.6, 6.0): box(r, (5.2, .8, .14), (2.2, 3.1, z), wood, .04); [cone(r, (-.1 + i * .62, 3.05, z + .36), .20, .18, .56, _c(R, .3), 18) for i in range(8)]
    _neon(r, "GRUB'S", (2.2, 3.35, 7.1), 1.05, '#ff3a2a', 3.2); w = joint('hookw', r, (.1, 3.32, 3.5)); box(w, (1.5, .10, 1.2), (0, .06, -.02), wood, .05); P(cyl('hk', .05, .34, brass(), 12), w, (0, -.16, .18), (X90, 0, 0)); _dcap(w, (0, -.34, -.16), '#2f5fb8', .78, (-.20, 0, 0)); cone(w, (0, -.30, .86), .03, .20, .20, brass(), 20); ball(w, (0, -.30, .74), .08, glow('pz_ll', '#ffe0a0', 7.)); q = ball(w, (0, -.30, .5), .7, _halom('pz_lh', '#ffd890', .40, 1.2)); q.visible_shadow = False
    l = lamp3((1.0, -.6, 6.2), 260, '#ffdca8', .8); P(l, r, (1.0, -.6, 6.2)) if l else None; [(cone(r, (x, .4, 5.6), .50, .10, .36, red_(), 30), ball(r, (x, .4, 5.42), .17, glow('pz_bl', '#ffe8b8', 6.)), cone(r, (x, .4, 7.4), .02, .02, 3.3, blackm(), 6)) for x in (-.4, 2.4)]
    b = joint('bin', r, (-1.7, .2, 0)); cone(b, (0, 0, .55), .42, .52, 1.1, steel2(), 26); P(torus(.52, .05, steel(), 30, 8), b, (0, 0, 1.1)); [ball(b, (R.uniform(-.25, .25), R.uniform(-.25, .25), 1.08), .18, cream()) for _ in range(5)]; return r
def shop(k=1.): need('shop', _shop); look('pshop', k)
# ================================================================ the town at night, and the mountain behind it
HC2 = ('#e8605a', '#f0a040', '#4aa8b8', '#7a6ad0', '#e884a8', '#5ab87a')
def _townp():
    r = grp('townp'); R = random.Random(6); P(_plane(mat('tp_rd', '#4a4468', .55), 60), r, (0, 0, 0)); box(r, (60, 5., .2), (0, 4.5, .0), mat('tp_pv', '#a890b0', .7), .05); [box(r, (1.6, .22, .03), (x, -1.6, .02), mat('tp_ln', '#ffe8c0', .7), .0) for x in np.arange(-28, 29, 3.2)]
    for i, x in enumerate((-15.5, -10., -5.1, 5.3, 10.4, 15.8)):
        w, h = R.uniform(4.2, 4.9), R.uniform(6, 9.5); m = mat('tp_h%d' % i, HC2[i], .8); y = 9; box(r, (w, 5, h), (x, y, h / 2), m, .08, seg=2); _lw.rw.prism(r, (x, y, h), 5, w, 1.9, mat('tp_r%d' % (i % 3), ('#5a3a6a', '#8a3a4a', '#3a4a7a')[i % 3], .7)) if i % 2 else box(r, (w + .4, 5.4, .4), (x, y, h + .1), cream(), .08)
        for zz in np.arange(3.3, h - .9, 1.9):
            for dx in (-1.1, 1.1): on_ = R.random() < .7; box(r, (.95, .12, 1.15), (x + dx, y - 2.52, zz), cream(), .04); box(r, (.78, .14, .98), (x + dx, y - 2.54, zz), glow('tp_w', '#ffd070', 2.3) if on_ else mat('tp_wo', '#3a3a6a', .2), .02)
        box(r, (1.2, .14, 2.2), (x, y - 2.55, 1.1), walnut2(), .05)
    # Grub's
    m = mat('tp_g', '#f4b860', .8); box(r, (4.6, 5, 4.6), (0, 8.8, 2.3), m, .08, seg=2); box(r, (5.0, 5.4, .4), (0, 8.8, 4.7), red_(), .08); box(r, (1.3, .16, 2.5), (-1.2, 6.28, 1.25), mat('tp_d', '#2f9a8a', .4), .05); box(r, (1.0, .18, 1.1), (-1.2, 6.26, 1.75), glow('tp_w', '#ffd070', 2.3), .04); box(r, (2.1, .18, 1.9), (1.0, 6.28, 1.75), cream(), .05); box(r, (1.9, .2, 1.7), (1.0, 6.26, 1.75), glow('tp_w2', '#ffcf70', 2.6), .04)
    for i in range(9): box(r, (.53, 1.5, .10), (-2.12 + i * .53, 5.65, 3.05), (red_(), cream())[i % 2], .03, (-.42, 0, 0)); P(cyl('aw', .265, .10, (red_(), cream())[i % 2], 18), r, (-2.12 + i * .53, 4.97, 2.76), (X90, 0, 0))
    _neon(r, 'PIZZA', (0, 6.1, 4.0), .92, '#ff3a2a', 4.)
    l = lamp3((0, 4.2, 3.2), 300, '#ffc070', .7); P(l, r, (0, 4.0, 3.4)) if l else None
    for x in (-7.6, 7.8): cone(r, (x, 3.2, 2.6), .07, .07, 5.2, mat('st_ir', '#1e2638', .5, .5), 10); ball(r, (x, 3.2, 5.4), .32, glow('tp_l', '#ffe0a0', 5.)); q = ball(r, (x, 3.2, 5.4), 1.3, _halom('tp_lh', '#ffcf80', .35, 1.2)); q.visible_shadow = False; l = lamp3((x, 3.0, 5.2), 260, '#ffcf8a', .5); P(l, r, (x, 2.6, 5.0)) if l else None
    return r
def town(k=1., big=True, lid=1., look_=(0, 0), t=0.):      # the Big One stands behind the houses, asleep
    need('townp', _townp); look('pnight', k)
    if big: bigone(t, c=(0, 52, -6), s=1.55, lid=lid, look_=look_, mouth=0.)
# ================================================================ the Big One: a mountain with a mouth and one eye
BG = {}
rock = lambda i=0: mat('bg_r%d' % i, ('#7a86c8', '#6a74b4', '#8c98d8', '#5a62a0')[i % 4], .8); moss = lambda i=0: mat('bg_g%d' % i, ('#4ab87a', '#3aa06a', '#62c88a')[i % 3], .85)
def _bigone():
    r = grp('bigone'); R = random.Random(8); BG['rocks'] = []
    def rk(s, c, m, b=.9, rot=(0, 0, 0)): o = box(r, s, c, m, b, rot, seg=5); return o
    # base and cheeks
    for s in (-1, 1): rk((7.5, 11, 15), (s * 10.6, 6, 7.0), rock(0), 1.8); rk((6, 9, 9), (s * 14.5, 7, 4), rock(1), 1.6); rk((4, 7, 5), (s * 9.2, .4, 1.8), rock(2), 1.2); rk((5, 7, 6), (s * 13.2, 1.5, 11.5), rock(2), 1.5)
    rk((17, 7, 2.4), (0, 2.4, .2), rock(1), 1.0)
    # the upper face
    rk((21, 11, 14), (0, 6.5, 19.5), rock(0), 2.4); rk((16, 9.5, 9), (0, 7, 29), rock(2), 2.2); rk((10, 8, 7), (0, 7.5, 35), rock(0), 2.0); rk((17, 3.4, 3.0), (0, .6, 13.4), rock(2), 1.1)      # upper lip
    for s in (-1, 1): rk((5, 8, 8), (s * 10, 6, 22), rock(1), 1.6); rk((3.4, 2.2, 4.4), (s * 6.2, .9, 18.4), rock(2), 1.0)
    # moss, snow and pines: brow and hair
    for _ in range(34): a = R.uniform(-1, 1); z = R.choice((26.3, 33.4, 14.9, 38.4)); w = {26.3: 9.5, 33.4: 6.5, 14.9: 12.5, 38.4: 3.6}[z]; ball(r, (a * w, R.uniform(.4, 5) if z < 30 else R.uniform(2.5, 8), z), (R.uniform(1.0, 2.0), R.uniform(.9, 1.7), R.uniform(.5, .9)), moss(R.randrange(3)))
    BG['brow'] = b = joint('brow', r, (0, .6, 24.2)); box(b, (11.5, 2.6, 1.7), (0, 0, 0), moss(1), .8, seg=5)
    for i in range(9): _tr(b, -5.0 + i * 1.25, -.2 + .3 * (i % 2), .6, R.uniform(.9, 1.25), i)
    for i in range(26): _tr(r, R.uniform(-7, 7), R.uniform(3.5, 9), 33.0 if i < 12 else 38.0, R.uniform(.9, 1.5), i) if abs(R.uniform(-1, 1)) < 2 else None
    for s in (-1, 1): [_tr(r, s * R.uniform(8.6, 15.5), R.uniform(2, 8), 14.2, R.uniform(.9, 1.5), i) for i in range(6)]
    BG['eye'] = Eye(r, (0, 2.6, 19.6), 3.35, '#ffb02a', rock(2))
    # the mouth
    cav, gum = mat('bg_cav', '#8a2440', .5), mat('bg_gum', '#e0607a', .25); tooth = mat('bg_t', '#fff4dc', .18); box(r, (15, .6, 12), (0, 11.2, 8), cav, .2); [box(r, (.6, 11, 12), (s * 7.4, 6, 8), cav, .2) for s in (-1, 1)]; box(r, (15, 11, .6), (0, 6.2, 12.6), cav, .2); ball(r, (0, 10.9, 7.4), (3.0, .5, 3.2), mat('bg_thr', '#1e0812', .8)); P(cyl('uv', .34, 1.6, gum, 16, .5), r, (0, 9.6, 11.2)); ball(r, (0, 9.6, 10.3), .62, gum); box(r, (14.6, 1.8, 1.0), (0, 1.3, 11.9), gum, .45, seg=4)
    BG['ut'] = [box(r, (2.35, 1.25, 2.3 + .3 * (i % 2)), (-5.7 + i * 2.28, 1.0, 10.7), tooth, .42, (0, R.uniform(-.05, .05), 0), seg=5) for i in range(6)]
    j = joint('jaw', r, (0, 0, 0)); BG['jaw'] = j; box(j, (15.2, 9.5, 5.4), (0, 4.9, 1.1), rock(2), 1.3, seg=5); box(j, (14.4, 9.0, .9), (0, 5.2, 3.6), cav, .4); box(j, (14.4, 1.8, 1.0), (0, 1.1, 3.9), gum, .45, seg=4); [box(j, (2.35, 1.25, 2.1 + .3 * ((i + 1) % 2)), (-5.7 + i * 2.28, .85, 4.9), tooth, .42, (0, R.uniform(-.05, .05), 0), seg=5) for i in range(6)]; [ball(j, (R.uniform(-6, 6), R.uniform(0, 1), -1.4), (1.4, 1.0, .7), moss(i % 3)) for i in range(7)]; tg = mat('bg_tng', '#f0506e', .22); BG['tong'] = [box(j, (4.6 - .05 * i, .95, .5), (0, 0, 0), tg, .22, seg=4) for i in range(18)]; BG['edge'] = [[box(j, (.26, .97, .53), (0, 0, 0), mat('bg_gold', '#ffc83a', .3), .08) for i in range(18)] for _ in range(2)]
    l = bpy.data.lights.new('bgl', 'POINT'); l.energy = 900; l.color = hexrgb('#ff9a8a'); l.shadow_soft_size = 1.2; o = bpy.data.objects.new('bgl', l); sc.collection.objects.link(o); P(o, r, (0, 4.5, 9.5)); o.visible_glossy = False; BG['in'] = o
    return r
def _tr(r, x, y, z, s, i=0): cone(r, (x, y, z + .3 * s), .12 * s, .12 * s, .8 * s, walnut2(), 7); [cone(r, (x, y, z + (1.0 + q * .75) * s), (.95 - q * .24) * s, .05 * s, 1.15 * s, mat('bg_p%d' % (i % 2), ('#2a8a6a', '#237458')[i % 2], .85), 9) for q in range(3)]
def toothtop(mouth=1., i=3): return V3(-5.7 + i * 2.28, .85, 4.9 + 1.2 + (1 - mouth) * 3.9)
def bigone(t, c=(0, 0, 0), s=1., rz=0., mouth=0., lid=.12, look_=(0, 0), brow=0., tongue=0., sick=0., pupil=1., talk_=0.):
    """mouth 1 = wide open; lid 1 = asleep; brow -1 sad .. 1 cross; tongue 0..1 rolled out like a carpet; sick 0..1 = green"""
    r = need('bigone', _bigone); r.location = c; r.scale = (s,) * 3; r.rotation_euler = (0, 0, rz); m = max(mouth, talk_); BG['jaw'].location.z = (1 - m) * 3.9 + .05 * math.sin(t * 1.5); BG['eye'].set((look_[0] + .05 * math.sin(t * .9), look_[1]), max(lid, 1. if (t % 3.7) < .12 and lid < .9 else 0), .10 + .25 * lid); BG['brow'].rotation_euler = (0, .03 * math.sin(t), 0); BG['brow'].location.z = 24.3 - 1.2 * max(0, brow) + 1.0 * max(0, -brow) - 1.0 * lid
    n = 18; L = 1.0 + 9.6 * tongue; y0 = 8.; z0 = 4.35; path = []
    for i in range(n):      # out over the teeth, then down to the ground
        d = i / (n - 1) * (7.2 + 9.5 * tongue); q = y0 - min(d, 8.6); o = max(0, d - 8.6); hump = 2.35 * math.exp(-((q - .9) / 1.6) ** 2) * min(1, tongue * 3); path.append(V3(0, q - o * .45, z0 + hump - o * .95 + .06 * math.sin(t * 4 + i * .6)))
    for i, o in enumerate(BG['tong']):
        a, b = path[i], path[min(n - 1, i + 1)] if i < n - 1 else path[i] * 2 - path[i - 1]; dv = b - a; ang = math.atan2(dv.z, -dv.y); o.location = a; o.rotation_euler = (-ang, 0, 0); o.scale = (1, max(.6, dv.length / .88), 1)
        for e, sd in zip(BG['edge'], (-1, 1)): e[i].location = a + V3(sd * 2.05, 0, .0); e[i].rotation_euler = (-ang, 0, 0); e[i].scale = (1, max(.6, dv.length / .88), 1); e[i].hide_render = tongue < .05
    for i, (m0, c0) in enumerate((('bg_r0', '#7a86c8'), ('bg_r1', '#6a74b4'), ('bg_r2', '#8c98d8'), ('bg_r3', '#5a62a0'))):
        mt = bpy.data.materials.get(m0); a, b = hexrgb(c0), hexrgb(('#8ac850', '#74b044', '#a4dc62', '#5a9040')[i]); mt and [setattr(nq.inputs['Base Color'], 'default_value', (*[lerp(u, v, sick) for u, v in zip(a[:3], b[:3])], 1)) for nq in mt.node_tree.nodes if nq.type == 'BSDF_PRINCIPLED' and not nq.inputs['Base Color'].is_linked]
    return r
def bigset(k=1., t=0., w='pbig', **f):      # in front of him: grass, flowers, a road that ends at his lip
    need('bigset', _bigset); look(w, k); return bigone(t, **f)
def _bigset():
    r = grp('bigset'); R = random.Random(3); P(_plane(mat('bs_g', '#4aa878', .9), 90), r, (0, 0, -1.2)); box(r, (6.0, 50, .3), (0, -26.5, -1.1), mat('bs_r', '#e8c890', .85), .1); [box(r, (.3, 1.5, .05), (0, -4 - i * 3.2, -.93), cream(), .02) for i in range(12)]; [ball(r, (R.uniform(-28, 28), R.uniform(-26, -3), -1.1), (R.uniform(.5, 1.4),) * 2 + (R.uniform(.3, .8),), moss(i % 3)) for i in range(40) if 1]; [_tr(r, s * R.uniform(6.5, 26), R.uniform(-24, -4), -1.2, R.uniform(1.2, 2.4), i) for i in range(16) for s in (-1, 1)]; j = joint('sg', r, (4.6, -5.5, -1.1)); box(j, (.16, .16, 3.0), (0, 0, 1.5), walnut(), .04); box(j, (2.9, .16, 1.1), (0, -.1, 2.9), cream(), .06); P(text('THE BIG ONE', .36, red_(), .01), j, (0, -.20, 2.9), (X90, 0, 0)); return r
# ================================================================ customers
def _mouthbox(r, c, w, h, inner='#3a1020', teeth=None):      # an open mouth on the front of something; scale its z to talk
    j = joint('mth', r, c); box(j, (w, .12, h), (0, 0, 0), mat('mb_' + inner[1:], inner, .6), h * .42, seg=5); teeth and box(j, (w * .74, .06, h * .24), (0, -.06, h * .34), mat('mb_t', '#fff6e4', .2), .03, seg=3); return j
LV, OC = {}, {}
def _volcano():
    r = grp('volcano'); R = random.Random(4); rk, rk2, lava = mat('vo_r', '#4a3048', .85), mat('vo_r2', '#5e3c54', .85), _firem('fire_lava'); lv = glow('vo_l', '#ff7a1a', 3.0); P(_plane(rk, 50), r, (0, 0, 0))
    for i in range(46): a = R.uniform(0, math.tau); d = R.uniform(4.5, 24); box(r, (R.uniform(.8, 3.2), R.uniform(.8, 3.2), R.uniform(.5, 3.4)), (d * math.cos(a), 6 + d * math.sin(a) * .9, .3), (rk, rk2)[i % 2], .25, (R.uniform(-.2, .2), R.uniform(-.2, .2), R.uniform(0, 3)), seg=2)
    [box(r, (R.uniform(.12, .5), R.uniform(3, 8), .05), (R.uniform(-9, 9), R.uniform(-3, 16), .02), lv, .02, (0, 0, R.uniform(-.9, .9))) for i in range(16)]; cone(r, (-9, 32, 7), 12, 3.2, 14, rk2, 26); cone(r, (-9, 32, 14.1), 3.0, 3.0, .4, lv, 26); [P(drop('vf', 2.6, 5.5 + i, 'fire_lava'), r, (-10.4 + i * 1.4, 31.5, 13.8)) for i in range(3)]; [box(r, (.7, .7, 12), (-9 + q * 2.2, 25.5 - q * .2, 6), lv, .3, (.64, q * .12, 0)) for q in (-1, .3)]
    cone(r, (11, 40, 6), 11, 2.4, 12, rk, 24); l = lamp3((0, 5, 1), 500, '#ff7a2a', 1.5); P(l, r, (1.5, 6, 1.0)); return r
def _lavam():
    r = grp('lavam'); rk, rk2, lv = mat('lm_r', '#5a3244', .8), mat('lm_r2', '#74404e', .8), glow('lm_l', '#ff8a1e', 2.6); box(r, (3.3, 2.2, 3.4), (0, 0, 2.5), lv, .9, seg=6); R = random.Random(7)
    for x, z, w, h in ((-1.05, 3.5, 1.1, .9), (.2, 3.75, 1.2, .7), (1.2, 3.4, .85, 1.0), (-1.2, 2.35, .85, 1.1), (1.25, 2.2, .8, 1.1), (-.55, 1.35, 1.2, .8), (.75, 1.25, 1.2, .75)): box(r, (w, .5, h), (x, -1.02, z), (rk, rk2)[R.randrange(2)], .16, seg=3)
    [box(r, (.5, 1.7, h), (s * 1.62, .1, z), (rk, rk2)[i % 2], .18, seg=3) for s in (-1, 1) for i, (z, h) in enumerate(((3.3, 1.2), (1.9, 1.3)))]; [box(r, (1.1, 1.3, .9), (s * .85, -.1, .45), rk2, .25, seg=3) for s in (-1, 1)]; box(r, (3.1, 1.9, .7), (0, .1, 4.25), rk, .3, seg=4); LV['hair'] = [P(drop('lh', .62 + .2 * (i % 2), 1.1 + .5 * (i % 2), 'fire_lava'), r, (-1.1 + i * .55, .1, 4.45)) for i in range(5)]
    LV['e'] = [Eye(r, (s * .62, -1.14, 3.05), .46, '#ffcf3a', rk) for s in (-1, 1)]; LV['m'] = _mouthbox(r, (0, -1.28, 2.0), 1.35, .8, '#40100a', True); [box(r, (.75, .3, .20), (s * .62, -1.42, 3.62), rk, .07, (0, s * .38, 0), seg=3) for s in (-1, 1)]
    LV['a'] = []
    for s in (-1, 1): a = joint('la', r, (s * 1.95, -.1, 3.3)); box(a, (.75, .75, 1.5), (s * .1, 0, -.7), rk, .22, seg=3); box(a, (.5, .5, .4), (s * .1, 0, -1.45), lv, .12); box(a, (.85, .8, .7), (s * .1, 0, -1.85), rk2, .24, seg=3); LV['a'].append(a)
    return r
def volcano(k=1.): need('volcano', _volcano); look('pvolc', k)
def lavam(t, c=(0, 3, 0), rz=0., s=1., talk_=0., arms=(.4, .4), look_=(0, -.4)):
    r = need('lavam', _lavam); r.location = V3(*c) + V3(0, 0, .05 * math.sin(t * 7) * (talk_ > .1)); r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; [o.set(look_, .22 if talk_ > .3 else .30) for o in LV['e']]; LV['m'].scale = (1 + .1 * talk_, 1, .18 + talk_); [lick(o, t, 1., i) for i, o in enumerate(LV['hair'])]; [setattr(a, 'rotation_euler', (q, s_ * .25, 0)) for a, q, s_ in zip(LV['a'], arms, (1, -1))]; return r
FP = []
def firepizza(p, t, s=1., rot=(0, 0, 0)):      # it is on fire, sir
    def mk(): r = grp('firep'); q = P(_pizza(), r, (0, 0, 0)); FP[:] = [P(drop('pf', .30 + .08 * (i % 3), .8 + .25 * (i % 2), 'fire_lava'), r, (.42 * math.cos(i * 1.05) * (i > 0), .42 * math.sin(i * 1.05) * (i > 0), .10)) for i in range(7)]; return r
    r = need('firep', mk); r.location = p; r.scale = (s,) * 3; r.rotation_euler = rot; [lick(o, t, 1., i * 1.3) for i, o in enumerate(FP)]; return r
BB = []
def _sea():
    r = grp('sea'); R = random.Random(5); P(_plane(mat('se_s', '#f0d8a0', .9), 50), r, (0, 0, 0)); [ball(r, (R.uniform(-16, 16), R.uniform(2, 30), -.3), (R.uniform(1.5, 4), R.uniform(1.5, 4), R.uniform(.5, 1.2)), mat('se_s2', '#e0c080', .9)) for _ in range(12)]; C = ('#ff6a7a', '#ff9a3a', '#c05ae0', '#ffd23a', '#3ae0a0')
    for i in range(26):
        x = R.choice((-1, 1)) * R.uniform(2.9, 13); y = R.uniform(-1, 18); m = mat('se_c%d' % (i % 5), C[i % 5], .6); h = R.uniform(1.2, 4.2)
        if i % 3 == 0: [cone(r, (x + .28 * q, y, h * (.3 + .12 * q)), .16, .20, h * (.6 + .24 * q), m, 12) for q in range(-2, 3)]
        elif i % 3 == 1: [P(curve([(x + .5 * q, y, 0), (x + .8 * q + .3, y, h * .5), (x + .5 * q - .2, y, h * 1.25)], .10, mat('se_w', '#2fae7a', .7)), r, (0, 0, 0)) for q in (-1, 0, 1)]
        else: ball(r, (x, y, .3), (R.uniform(.5, 1.1),) * 2 + (R.uniform(.5, .9),), m)
    [cone(r, (x, 9, 9), .25, 1.9, 19, _halom('se_ray%d' % 0, '#c8fff0', .10, 1.), 20, (0, a, 0)) for x, a in ((-4.5, .22), (0., .04), (4.8, -.2))]; gl = nw.glassy('se_b', .03, .25); BB[:] = [(ball(r, (0, 0, 0), R.uniform(.05, .18), gl), V3(R.uniform(-5, 5), R.uniform(-2, 9), 0), R.uniform(0, 9), R.uniform(.8, 1.6)) for _ in range(42)]; return r
def sea(t, k=1.): need('sea', _sea); look('psea', k); [setattr(o, 'location', (p.x + .2 * math.sin(t * 2 + q), p.y, (q + t * v) % 9)) for o, p, q, v in BB]
def _octo():
    r = grp('octo'); m, m2 = mat('oc_m', '#8a5ae0', .25), mat('oc_m2', '#b48af4', .35); g, g2 = L_('gown', '#e8486a', .95, 40, .9), L_('gown2', '#ffe8c0', .95, 40, .9); hd = joint('oh', r, (0, 0, 3.1)); ball(hd, (0, .1, 1.15), (1.55, 1.35, 1.65), m); [ball(hd, (x, -.95, z), (.16, .08, .16), m2) for x, z in ((-.95, 1.9), (1.05, 1.7), (.7, 2.25), (-.6, 2.3))]; OC['h'] = hd; OC['e'] = [Eye(hd, (s * .58, -.98, .95), .42, '#2fc0a0', m) for s in (-1, 1)]; OC['m'] = _mouthbox(hd, (0, -1.22, .28), .8, .42, '#401a4a')
    box(r, (2.5, 1.9, 2.3), (0, .1, 2.0), g, .55, seg=6); [box(r, (.38, .22, 2.2), (s * .34, -.92, 2.1), g2, .10, (0, s * .22, 0), seg=4) for s in (-1, 1)]; box(r, (2.6, 2.0, .28), (0, .1, 1.5), g2, .10, seg=4); ball(r, (.35, -.95, 1.45), .20, g2); cone(hd, (.45, .1, 2.65), .55, .12, .9, mat('oc_cap', '#3a66c8', .9), 20, (0, .5, 0)); ball(hd, (.95, .1, 3.05), .2, g2); OC['t'] = []
    for i in range(8): L = [ball(r, (0, 0, 0), 1., m, 'ten') for _ in range(27)]; c = joint('coin', r, (0, 0, 0)); P(cyl('co', .26, .08, gold2(), 24), c, (0, 0, 0), (X90, 0, 0)); P(cyl('co2', .19, .10, gold(), 24), c, (0, 0, 0), (X90, 0, 0)); OC['t'].append((L, c))
    return r
def octo(t, c=(0, 3, 0), rz=0., s=1., look_=(0, -.3), happy=1., up=1.):      # eight arms, eight tips
    r = need('octo', _octo); r.location = V3(*c) + V3(0, 0, .12 * math.sin(t * 2)); r.rotation_euler = (0, 0, rz); r.scale = (s,) * 3; OC['h'].rotation_euler = (.04 * math.sin(t * 3), .06 * math.sin(t * 2.2), 0); [o.set(look_, .12 + .18 * happy, .4 * happy) for o in OC['e']]; OC['m'].scale = (1, 1, .35 + .4 * abs(math.sin(t * 7)))
    for i, (L, co) in enumerate(OC['t']):
        sd = -1 if i < 4 else 1; q = i % 4; a = (1.25, .72, .22, -.35)[q] * lerp(.1, 1., up); ln = (2.5, 2.9, 2.9, 2.6)[q]; p = V3(sd * 1.05, -.25, 1.55 + .42 * (3 - q) * .6)
        for j, o in enumerate(L):
            u = j / 26; th = a + .55 * math.sin(t * 2.4 + i * 1.1 - u * 2.6) * u + .5 * u * u; p = p + V3(sd * math.cos(th), -.18, math.sin(th)) * (ln / 26); w = lerp(.30, .10, u); o.location = p; o.scale = (w, w, w)
        co.location = p + V3(0, -.10, .26); co.rotation_euler = (0, 0, t * 5 + i)
    return r
def bowl(k, s=.86):      # a glass bowl over the helmet
    r = need('bowl', lambda: (lambda g: (ball(g, (0, 0, 0), 1., nw.glassy('se_bowl', .03, .12)), P(torus(.62, .09, brass(), 40, 10), g, (0, 0, -.80)), g)[2])(grp('bowl'))); h = hs(k); r.location = h + V3(0, 0, .16); r.scale = (s * 1.05,) * 3; return r
def _giant():
    r = grp('giant'); P(_plane(mat('gi_g', '#6ac07a', .9), 60), r, (0, 0, 0)); box(r, (40, 1., 46), (0, 7.5, 23), mat('gi_w', '#e8b890', .85), .1); dm = mat('gi_d', '#7a4ac0', .5); box(r, (11, .6, 26), (0, 6.9, 13), mat('gi_f', '#fff0d2', .6), .3, seg=4); box(r, (9.6, .7, 24.6), (0, 6.7, 12.4), dm, .3, seg=4); [box(r, (7.4, .3, 6.6), (0, 6.35, z), mat('gi_d2', '#8e60d4', .5), .35, seg=4) for z in (5, 13, 21)]; ball(r, (3.9, 6.0, 9.4), .62, brass()); box(r, (12, 3.4, 1.3), (0, 5.4, .6), mat('gi_s', '#c8b8a8', .8), .2, seg=3); box(r, (8.6, 3.0, .22), (0, 2.1, .12), L_('matg', '#c86a3a', .98, 30, 1.), .08); P(text('SHHH', 1.35, mat('gi_t', '#fff0d2', .8), .02), r, (0, 1.95, .25), (0, 0, 0))
    b = joint('bell', r, (-5.9, 6.9, 3.5)); box(b, (1.5, .24, 1.9), (0, 0, 0), brass(), .2, seg=4); k = P(cyl('bb', .46, .22, mat('gi_b', '#ff4a3a', .15), 32), b, (0, -.20, .1), (X90, 0, 0)); GI['b'] = k; [box(r, (.3, .3, 1.8), (s * 9, 4, .9), cream(), .06) for s in ()]; R = random.Random(3); [(cone(r, (R.uniform(-15, 15), R.uniform(-5, 4), .5), .05, .05, 1., mat('gi_st', '#3a9a5a', .8), 6)) for _ in range(0)]; [ball(r, (s * x, 5.2, 1.0), (1.5, 1.3, 1.4), mat('gi_bu', '#3f9f5f', .9)) for s in (-1, 1) for x in (9, 11.6, 14)]; return r
GI = {}
def giant(k=1., press=0.): need('giant', _giant); look('pgiant', k); GI['b'].location.y = -.20 + .10 * press
def _slipper():
    r = grp('slipper'); m, m2, f = L_('slp', '#4a7ae0', .95, 30, 1.), L_('slp2', '#fff0d2', .98, 26, 1.), mat('sl_so', '#7a4a2c', .7); box(r, (4.6, 11, .8), (0, 0, .4), f, .38, seg=5); box(r, (4.5, 6.0, 3.4), (0, -2.3, 2.1), m, 1.3, seg=7); box(r, (4.9, 1.1, 3.0), (0, .8, 2.3), m2, .5, seg=5); ball(r, (0, -3.4, 4.1), 1.05, m2); box(r, (3.2, 4.2, 9), (0, 2.6, 5.6), mat('sl_l', '#f0b48c', .6), 1.3, seg=6); box(r, (3.9, 4.8, 4), (0, 2.6, 10.6), L_('pyj', '#f4f0ff', .9, 40, .6), .9, seg=5); [box(r, (3.95, 4.85, .5), (0, 2.6, 9.3 + i * 1.3), L_('pyj2', '#e86a8a', .9, 40, .6), .2) for i in range(3)]; return r
def slipper(p, rot=(0, 0, 0), s=1.): r = need('slipper', _slipper); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
# ================================================================ inside
RG = []
def _gullet(): r = grp('gullet'); RG[:] = [P(torus(3.1, .95, pink(i % 3), 40, 14), r, (0, 0, -i * 1.35)) for i in range(18)]; return r
def gullet(t, v=9., k=1.):      # falling: the rings rush upwards
    r = need('gullet', _gullet); look('pdark', k); [(setattr(o, 'location', (.25 * math.sin(t * 2 + i), .25 * math.cos(t * 1.6 + i), 8 - ((i * 1.35 - t * v) % 24.3))), setattr(o, 'scale', (1 + .06 * math.sin(t * 5 + i),) * 2 + (1,))) for i, o in enumerate(RG)]; return r
LM = []
def _shopfront(r, s, y, w, h, col, sign, aw, rd):
    """a little house against the stomach wall; s = side, its front looks at the street"""
    x = s * 6.1; j = joint('hs', r, (x, y, 0)); j.rotation_euler = (0, 0, -s * X90 if s > 0 else X90); m = mat('sf_' + col[1:], col, .75); box(j, (w, 3.0, h), (0, 1.5, h / 2), m, .08, seg=2); box(j, (w + .25, 3.3, .24), (0, 1.5, h), cream(), .06); box(j, (1.05, .14, 2.3), (-w * .26, -.02, 1.15), walnut2(), .05); box(j, (.75, .16, .8), (-w * .26, -.03, 1.7), glow('tp_w', '#ffd070', 2.3), .05); box(j, (w * .44, .14, 1.6), (w * .22, -.02, 1.55), cream(), .05); box(j, (w * .44 - .2, .16, 1.4), (w * .22, -.03, 1.55), glow('tp_w', '#ffd070', 2.3), .04); n = 7
    for i in range(n): box(j, (w / n, 1.1, .09), (-w / 2 + (i + .5) * w / n, -.5, 2.85), (mat('aw_' + aw[1:], aw, .6), cream())[i % 2], .03, (.42, 0, 0))
    box(j, (w * .86, .16, .72), (0, -.05, 3.62), mat('sf_s', '#3a2440', .5), .07); P(text(sign, .48, glow('sf_l', '#ffe0a0', 2.4), .02), j, (0, -.15, 3.62), (X90, 0, 0))
    if h > 5.4: [(box(j, (.95, .14, 1.2), (q * w * .25, -.02, 5.15), cream(), .05), box(j, (.75, .16, 1.0), (q * w * .25, -.03, 5.15), glow('tp_w', '#ffd070', 2.3), .04), box(j, (1.1, .4, .25), (q * w * .25, -.2, 4.48), mat('sf_fl', '#c8583a', .7), .05), [ball(j, (q * w * .25 - .35 + .35 * e, -.25, 4.72), .17, (tom(), moss(0), gold2())[e]) for e in range(3)]) for q in (-1, 1)]
def _stom():
    r = grp('stom'); R = random.Random(9); st = mat('sm_st', '#b87888', .6); P(_plane(glowy(mat('sm_f', '#d8788e', .3), .2), 40), r, (0, 0, -.06)); box(r, (6.2, 70, .1), (0, 20, .0), checker('sm_cob', '#f0c8c4', '#d8a0ac', 1.1, .35), .02); [box(r, (1.9, 70, .26), (s * 3.95, 20, .08), mat('sm_pv', '#f0c8b8', .7), .05) for s in (-1, 1)]
    for i in range(20): o = P(torus(10.2, 1.75, pinks(i % 3), 56, 16), r, (0, -9 + i * 2.9, 1.5), (X90, 0, 0)); o.scale = (1, 1.12 + .05 * math.sin(i * 2), 1)
    [ball(r, (R.choice((-1, 1)) * R.uniform(5, 8.4), R.uniform(-4, 40), R.uniform(8.6, 10.4)), R.uniform(.3, .8), pinks(2)) for _ in range(20)]; ball(r, (0, 52, 5), (14, 5, 14), pinks(1))
    F = (('#4a9ac0', "SOCKS", '#e8605a'), ('#f0a83a', 'NOODLES', '#3aa878'), ('#e8705a', 'CAFE LATE', '#ffc83a'), ('#6a6ad0', 'BOOKS', '#f06aa0'), ('#4ab08a', 'BAKERY', '#e8605a'), ('#d86aa0', 'POST', '#4a8ae0'))
    for i, (c, s_, a) in enumerate(F * 2): _shopfront(r, (-1, 1)[i % 2], 1.0 + (i // 2) * 5.6, 4.8, (6.6, 4.5, 6.2)[i % 3], c, s_, a, 0)
    for i in range(6):
        s = (-1, 1)[i % 2]; y = -1.8 + i * 5.2; cone(r, (s * 3.3, y, 1.9), .07, .07, 3.8, mat('st_ir', '#1e2638', .5, .5), 10); cone(r, (s * 3.3, y, .2), .22, .12, .4, mat('st_ir', '#1e2638', .5, .5), 14); g = ball(r, (s * 3.3, y, 4.05), .32, glow('sm_lg', '#ffe8a8', 5.)); q = ball(r, (s * 3.3, y, 4.05), 1.05, _halom('sm_lh', '#ffd890', .36, 1.2)); q.visible_shadow = False; l = lamp3((0, 0, 0), 190, '#ffd898', .4); P(l, r, (s * 3.1, y - .1, 3.9)); LM.append((g, q, l))
    for k_ in range(3):      # washing lines and flags from house to house
        y = 2.5 + k_ * 7; pts = [(-5.0 + 10 * u, y, 6.0 - 1.1 * math.sin(PI * u)) for u in np.linspace(0, 1, 9)]; P(curve(pts, .02, cream()), r, (0, 0, 0)); [box(r, (.42, .03, .5), (p[0], p[1], p[2] - .28), mat('sm_fl%d' % (i % 4), ('#ffd23a', '#4ab8e0', '#e8605a', '#5ac88a')[i % 4], .8), .02, (0, .1 * (-1) ** i, 0)) for i, p in enumerate(pts[1:-1])]
    for y in (3, 13, 24): l = lamp3((0, 0, 0), 360, '#fff0e4', 2.); P(l, r, (0, y, 8.0))
    return r
def stomach(k=1., on=99, t=0.):      # a street inside a monster; on = how many lamps are lit
    need('stom', _stom); look('pstom', k); [setattr(o, 'hide_render', False) for o in REG['stom'][0].children if o.type == 'LIGHT']
    for i, (g, h, l) in enumerate(LM): v = i < on; h.hide_render = l.hide_render = not v
    return k
def _bus():
    r = grp('bus'); m, w, gl = mat('bu_m', '#e8403a', .25), cream(), glow('bu_w', '#ffe0a0', 1.6); BU['w'] = []; box(r, (2.9, 7.6, 2.6), (0, 0, 1.95), m, .32, seg=5); box(r, (2.94, 7.5, .26), (0, 0, 1.45), w, .05); box(r, (2.6, 7.2, .3), (0, 0, 3.3), w, .13, seg=4); [box(r, (.08, 1.05, 1.0), (s * 1.44, -2.6 + i * 1.3, 2.42), gl, .10, seg=3) for s in (-1, 1) for i in range(5)]; box(r, (2.3, .08, 1.15), (0, -3.80, 2.35), gl, .14, seg=4); box(r, (1.7, .12, .42), (0, -3.80, 3.14), blackm(), .05); P(text('HOME', .34, glow('bu_t', '#ffcf3a', 4.), .01), r, (0, -3.88, 3.14), (X90, 0, 0)); [P(cyl('bl', .22, .1, glow('bu_l', '#fff4c8', 7.), 24), r, (s * .98, -3.82, 1.2), (X90, 0, 0)) for s in (-1, 1)]; box(r, (2.5, .2, .3), (0, -3.84, .78), steel(), .08, seg=3)
    for y in (-2.4, 2.4):
        for s in (-1, 1): q = joint('bw', r, (s * 1.28, y, .55)); P(cyl('t1', .56, .36, blackm(), 30), q, (0, 0, 0), (0, X90, 0)); P(cyl('t2', .28, .40, steel(), 20), q, (0, 0, 0), (0, X90, 0)); BU['w'].append(q)
    return r
BU = {}
def bus(p, rot=(0, 0, 0), t=0., v=0.): r = need('bus', _bus); r.location = p; r.rotation_euler = rot; [setattr(q, 'rotation_euler', (t * v, 0, 0)) for q in BU['w']]; return r
def onbus(t, p, rot, n=8, act='cheer', who_=(1, 2, 4, 6, 7, 8, 11, 13, 14, 16), first=0):      # people on the roof
    M_ = T(Vector(p)) @ Euler(rot).to_matrix().to_4x4()
    for i in range(n): c = M_ @ V3(-.85 + 1.7 * (i % 2), -2.9 + (i // 2) * 1.55, 3.45); f = folk(who_[(i + first) % len(who_)], c.x, c.y, rot[2], t, act, kind='del'); f.root.location.z += c.z
# ---------------------------------------------------------------- cheese
def _wavemesh(nx=44, nz=26): me = bpy.data.meshes.new('wave'); me.from_pydata([(0, 0, 0)] * ((nx + 1) * (nz + 1)), [], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]); me.materials.append(chwm()); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('wave', me); sc.collection.objects.link(o); return o
def _cheese(): r = grp('cheese'); o = _wavemesh(); o.parent = r; CH_['m'] = o.data; R = random.Random(4); fm = glowy(mat('ch_fo', '#ffe68a', .2), .25); CH_['fo'] = [(ball(r, (0, 0, 0), 1., fm, 'foam'), R.uniform(-1, 1), R.uniform(.50, .74), R.uniform(.22, .62), R.uniform(0, 6)) for _ in range(46)]; CH_['dr'] = [(ball(r, (0, 0, 0), 1., chm(), 'drp'), R.uniform(-.95, .95), R.uniform(0, 6), R.uniform(.5, 1.)) for _ in range(22)]; CH_['f'] = [(P(cyl('pep', .55, .14, tom(), 26), r, (0, 0, 0)) if i % 3 else box(r, (1.3, 1.3, .24), (0, 0, 0), cardb(), .04), R.uniform(-.92, .92), R.uniform(.05, .80), R.uniform(0, 6)) for i in range(17)]; return r
CH_ = {}
def _wp(u, v, H_, W_, t):      # a point of the wave: u across (-1..1), v from the back foot over the crest to the front foot
    h = H_ * (1 + .07 * math.sin(u * 5 + t * 2.1) + .05 * math.sin(u * 11 - t * 3)); 
    if v < .55: q = v / .55; y = 11 * (1 - q); z = h * (.5 - .5 * math.cos(PI * q)) ** .9
    else: q = (v - .55) / .45; a = q * 3.6; y = -.34 * h * math.sin(min(a, 2.2)) * 1.25 + (max(0, a - 2.2) * .12 * h); z = h * (1 - .30 * (1 - math.cos(min(a, 2.2)))) - max(0, a - 2.2) * .36 * h
    y += .5 * math.sin(u * 4 + t * 1.5) + 2.2 * u * u; z += .10 * math.sin(u * 9 + v * 14 + t * 4); return V3(u * W_, y, max(-.2, z))
def cheese(t, y, H_=6., W_=6.4):      # the wave: its crest is at y, it runs towards -y
    r = need('cheese', _cheese); r.location = (0, y, 0); nx, nz = 44, 26; co = [c for j in range(nz + 1) for i in range(nx + 1) for c in _wp(i / nx * 2 - 1, j / nz, H_, W_, t)]; CH_['m'].vertices.foreach_set('co', co); CH_['m'].update()
    for o, u, v, w_, a in CH_['fo']: k_ = w_ * (1 + .18 * math.sin(t * 5 + a)); o.location = _wp(u, v + .02 * math.sin(t * 3 + a), H_, W_, t) + V3(0, 0, .12); o.scale = (k_, k_, k_ * .8)
    for o, u, a, q_ in CH_['dr']: p = _wp(u, .80 + .1 * q_, H_, W_, t); ln = (.5 + .5 * math.sin(t * 2.2 + a)) * .9 * q_ + .35; o.location = p - V3(0, 0, ln * .7); o.scale = (.17 * q_ + .05, .17 * q_ + .05, ln)
    for o, u, v, a in CH_['f']: p = _wp(u, v, H_, W_, t); q = _wp(u, v + .03, H_, W_, t); d = q - p; o.location = p + V3(0, 0, .12); o.rotation_euler = (math.atan2(-d.z, -d.y) if v < .55 else .9, .2 * math.sin(t * 2 + a), a)
    return r
def _flood(): r = grp('flood'); me = bpy.data.meshes.new('fl'); n = 46; me.from_pydata([(0, 0, 0)] * (n + 1) ** 2, [], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]); me.materials.append(chm()); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('fl', me); sc.collection.objects.link(o); o.parent = r; CH_['fl'] = me; R = random.Random(8); CH_['ff'] = [(P(cyl('pep', .5, .14, tom(), 26), r, (0, 0, 0)) if i % 3 else box(r, (1.3, 1.3, .24), (0, 0, 0), cardb(), .04), R.uniform(-7, 7), R.uniform(-9, 26), R.uniform(0, 6)) for i in range(26)]; return r
def _fz(x, y, t): return .20 * math.sin(x * .9 + t * 2.) + .22 * math.sin(y * .7 - t * 2.4) + .08 * math.sin(x * 2.3 + y * 1.9 + t * 3)
def flood(z, t, v=0.):      # a street full of melted cheese, z = how deep
    r = need('flood', _flood); r.location = (0, 0, z); n = 46; co = [c for j in range(n + 1) for i in range(n + 1) for c in (-9 + 18 * i / n, -12 + 44 * j / n, _fz(-9 + 18 * i / n, -12 + 44 * j / n, t))]; CH_['fl'].vertices.foreach_set('co', co); CH_['fl'].update()
    for o, x, y, a in CH_['ff']: yy = (y - v * t + 9) % 35 - 9; o.location = (x, yy, _fz(x, yy, t) + .06); o.rotation_euler = (.18 * math.sin(t * 2 + a), .18 * math.cos(t * 2 + a), a)
    return _fz(0, 0, t) + z
# ---------------------------------------------------------------- second floor, and the wall of plans
def _plan(i):
    def dr(d, W, H):
        ink = '#2a3a78'; c = lambda *q: tuple(int(v * W) for v in q); d.rectangle((14, 14, W - 14, H - 14), outline='#9ab0d8', width=4)
        if i == 0: [d.line(c(x, .15, x, .8), fill=ink, width=8) for x in (.38, .62)]; [d.line(c(.38, .2 + k * .1, .62, .2 + k * .1), fill=ink, width=7) for k in range(6)]
        elif i == 1: d.ellipse(c(.28, .12, .72, .56), outline=ink, width=8); d.line(c(.34, .5, .44, .7), fill=ink, width=6); d.line(c(.66, .5, .56, .7), fill=ink, width=6); d.rectangle(c(.42, .7, .58, .82), outline=ink, width=7)
        elif i == 2: d.line(c(.2, .75, .8, .35), fill=ink, width=10); d.polygon(c(.45, .8, .55, .8, .5, .55), outline=ink, width=7); d.ellipse(c(.72, .2, .88, .36), outline=ink, width=7)
        elif i == 3: d.rectangle(c(.2, .4, .62, .6), outline=ink, width=8); d.ellipse(c(.1, .36, .28, .64), outline=ink, width=8); d.line(c(.62, .5, .85, .5), fill='#d85a2a', width=8)
        elif i == 4: [d.arc(c(.15 + k * .1, .2 + k * .05, .6 + k * .1, .7 + k * .05), 30, 300, fill=ink, width=7) for k in range(3)]
        else: d.text((W * .5, H * .42), ('Ask nicely', 'Tickle him?', 'Shout')[i % 3], font=fnt(int(W * .2), True), fill=ink, anchor='mm')
        d.line(c(.10, .12, .90, .88), fill='#d8302a', width=17); d.line(c(.90, .12, .10, .88), fill='#d8302a', width=17)
    return picture('plan%d' % i, 1.25, 1.25, dr, 260, bg='#eef4ff')
def _flat():
    r = grp('flat'); wl = mat('ft_w', '#e88a9c', .8); P(_plane(mat('ft_f', '#a86a4a', .6), 14), r, (0, 0, 0)); [box(r, (.05, 24, .02), (x, 0, .01), walnut2(), .0) for x in np.arange(-7, 7.1, .7)]; box(r, (5.4, .4, 8), (-4.1, 2.6, 4), wl, .03); box(r, (5.4, .4, 8), (4.1, 2.6, 4), wl, .03); box(r, (3, .4, 3.6), (0, 2.6, 6.3), wl, .03); [box(r, (.24, .7, 4.6), (s * 1.42, 2.5, 2.3), cream(), .06) for s in (-1, 1)]; box(r, (3.1, .7, .24), (0, 2.5, 4.6), cream(), .06); d = joint('fdoor', r, (-1.28, 2.5, 0)); box(d, (2.56, .16, 4.45), (1.28, 0, 2.24), mat('ft_d', '#3a78c0', .4), .06, seg=3); [box(d, (1.7, .08, 1.5), (1.28, -.08, z), mat('ft_d2', '#4a8ad4', .4), .08, seg=3) for z in (1.2, 3.1)]; ball(d, (2.25, -.20, 2.1), .13, brass()); FT['d'] = d; P(text('2', .7, brass(), .03), d, (1.28, -.16, 3.95), (X90, 0, 0)); b = box(r, (.34, .14, .50), (1.95, 2.36, 2.3), brass(), .07); P(cyl('bt', .09, .08, mat('gi_b', '#ff4a3a', .15), 18), r, (1.95, 2.26, 2.34), (X90, 0, 0)); box(r, (2.6, 1.5, .08), (0, 1.3, .05), L_('mat2', '#c86a3a', .98, 30, 1.), .03)
    ball(r, (2.9, 2.2, 4.5), .26, glow('sm_lg', '#ffe8a8', 5.)); cone(r, (2.9, 2.35, 4.15), .05, .05, .6, brass(), 8); l = lamp3((0, 0, 0), 130, '#ffd898', .4); P(l, r, (2.9, 1.7, 4.3))
    # the room behind the door
    box(r, (9, .3, 9), (0, 7.6, 4.5), mat('ft_b', '#f4c890', .85), .03); [box(r, (.3, 5, 9), (s * 4.4, 5.2, 4.5), mat('ft_b', '#f4c890', .85), .03) for s in (-1, 1)]; R = random.Random(5)
    for i in range(12): c = _plan(i % 8); P(c, r, (-2.7 + (i % 4) * 1.8 + R.uniform(-.1, .1), 7.40, 5.9 - (i // 4) * 1.75), (0, R.uniform(-.13, .13), 0)); c.scale = (1.22,) * 3; ball(r, c.location + V3(0, -.06, .66), .07, red_())
    l = lamp3((0, 0, 0), 240, '#ffd49a', .6); P(l, r, (0, 5.2, 7.2)); return r
FT = {}
def flat(k=1., open_=0.): need('flat', _flat); look('pstom', k); FT['d'].rotation_euler = (0, 0, 1.75 * open_)
def _exit():
    r = grp('exit'); P(torus(3.6, 1.2, pinks(1), 48, 16), r, (0, 0, 3.0), (X90, 0, 0)); P(torus(3.0, .7, pinks(3), 48, 16), r, (0, .9, 3.0), (X90, 0, 0)); ball(r, (0, 2.6, 3.0), (3.3, 1.2, 3.3), mat('ex_d', '#1c0812', .9)); [box(r, (9, 5, 16), (s * 8.6, 2, 5), pinks(0), 2.0, seg=5) for s in (-1, 1)]; box(r, (12, 5, 9), (0, 2.2, 11.3), pinks(0), 2.0, seg=5); P(_plane(mat('sm_f', '#d8788e', .3), 20), r, (0, 0, 0)); j = joint('exs', r, (0, -1.0, 7.4)); box(j, (3.6, .2, 1.3), (0, 0, 0), mat('ex_g', '#2a9a5a', .4), .10, seg=3); P(text('EXIT', .72, glow('ex_l', '#f4fff0', 2.), .02), j, (-.5, -.12, 0), (X90, 0, 0)); P(slab([(-.14, .42), (.14, .42), (.14, -.02), (.36, -.02), (0, -.46), (-.36, -.02), (-.14, -.02)], .02, .01, glow('ex_l', '#f4fff0', 2.), 'arr'), j, (1.25, -.13, 0), (X90, 0, 0)); [cone(r, (s * 1.3, -1.0, 9.4), .03, .03, 3, blackm(), 6) for s in (-1, 1)]; return r
def exitway(k=1.): need('exit', _exit); look('pstom', k)
# ---------------------------------------------------------------- the bad food
def _onions():
    r = grp('onions'); R = random.Random(3); m, m2 = mat('on_m', '#e8a04a', .25), mat('on_m2', '#c86ac0', .25)
    for i in range(90): a = R.uniform(0, math.tau); d = 2.4 * math.sqrt(R.random()); s = R.uniform(.26, .42); c = V3(d * math.cos(a), d * .8 * math.sin(a), max(0, 1.15 - d * .42) * R.uniform(.5, 1) + s * .6); ball(r, c, (s, s, s * .9), (m, m2)[i % 4 == 0]); cone(r, c + UP * s * 1.0, .06, .015, .24, mat('on_s', '#f4e0b0', .8), 7)
    return r
def onions(p, s=1.): r = need('onions', _onions); r.location = p; r.scale = (s,) * 3; return r
SX = []
def _stuff(): r = grp('stuff'); R = random.Random(11); SX[:] = [((lambda j: (_sock(j, (0, 0, .5), PAL[i % 9], PAL[(i + 4) % 9], .9, 0) if i % 3 == 0 else box(j, (.75, .45, .32), (0, 0, 0), mat('soap%d' % (i % 2), ('#8ae0d0', '#ffb0d0')[i % 2], .12), .13, seg=5) if i % 3 == 1 else [box(j, (1.2, 1.2, .2), (0, 0, 0), cardb(), .03), P(cyl('px', .5, .05, cheesem(), 24), j, (0, 0, .12))], j)[1])(joint('sx', r, (0, 0, 0))), V3(R.uniform(-4, 4), R.uniform(-2, 6), 0), R.uniform(0, 9), R.uniform(.6, 1.5)) for i in range(30)]; return r
def stuff(t, lt, c=(0, 0, 0), up=6., g=9., spread=1., s=1.):      # socks, soap and boxes flying
    need('stuff', _stuff)
    for j, p, a, v in SX: j.location = V3(*c) + V3(p.x * spread * (.25 + lt), p.y * spread * (.25 + lt), up * v * lt - .5 * g * lt * lt); j.rotation_euler = (t * 3 * v + a, t * 2 + a, a); j.scale = (s,) * 3
def splash(c, lt, n='ch', col='#ffb01e', k=1.): need('spl' + n, lambda: Burst(mat('splm' + n, col, .2), 46, 7, (.12, .42))).set(c, max(0, lt), 7.5 * k, 9., 0)
# ---------------------------------------------------------------- sunrise, and home
def _clouds(): r = grp('clouds'); R = random.Random(6); w = mat('cl_w', '#fff4e8', .9); CL[:] = [(joint('cl', r, (0, 0, 0)), V3(R.choice((-1, 1)) * R.uniform(6, 20), R.uniform(8, 42), R.uniform(-12, 14)), R.uniform(.9, 1.8)) for _ in range(15)]; [[ball(j, (R.uniform(-3, 3), R.uniform(-1, 1), R.uniform(-.4, .5)), (R.uniform(1.2, 2.2), R.uniform(1, 1.6), R.uniform(.8, 1.4)), w) for _ in range(6)] for j, _, _ in CL]; return r
CL = []
def skyhome(t, k=1., v=6.): need('clouds', _clouds); look('pdawn', k); [(setattr(j, 'location', (p.x, p.y, (p.z - v * t + 16) % 32 - 16)), setattr(j, 'scale', (s,) * 3)) for j, p, s in CL]
def _step2():
    r = grp('doorstep'); P(_plane(mat('ds_g', '#6ac07a', .9), 30), r, (0, 0, 0)); box(r, (12, .4, 9), (0, 2.6, 4.5), mat('ds_w', '#f4e0c0', .8), .03); box(r, (2.6, .3, 4.3), (0, 2.45, 2.15), mat('ds_d', '#e8605a', .5), .08, seg=3); box(r, (3.0, .24, 4.6), (0, 2.5, 2.3), cream(), .08); box(r, (1.0, .1, .22), (0, 2.26, 2.3), brass(), .05); box(r, (4.2, 2.2, .4), (0, 1.5, .2), mat('gi_s', '#c8b8a8', .8), .08); [box(r, (1.6, .2, 2.0), (s * 3.6, 2.4, 3.0), glow('tp_w', '#ffd070', 1.2), .06) for s in (-1, 1)]; [ball(r, (s * 2.7, 1.5, .8), (.7, .6, .8), moss(1)) for s in (-1, 1)]; [ball(r, (s * 2.7 + q * .4, 1.0, 1.1 + .2 * q), .17, (tom(), gold2())[q > 0]) for s in (-1, 1) for q in (-1, 0, 1)]; return r
def doorstep(k=1.): need('doorstep', _step2); look('pdawn', k)
def _letter(): r = grp('letter'); box(r, (1.3, .06, .86), (0, 0, 0), cream(), .03); [box(r, (.80, .03, .03), (s * .32, -.045, .14), mat('le_l', '#c8b090', .8), .005, (0, s * .62, 0)) for s in (-1, 1)]; ball(r, (0, -.05, -.05), (.11, .05, .11), red_()); return r
def letter(p, rot=(0, 0, 0), s=1.): r = need('letter', _letter); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def twocaps(t=0.):      # the end: two caps on the hook
    need('caps2', lambda: (lambda g: (_dcap(g, (.62, 2.9, 3.34), '#f24a06', .66, (-.20, 0, 0)), g)[1])(grp('caps2')))
# ================================================================ small things in hands
def _ice(): r = grp('icec'); cone(r, (0, 0, 0), .02, .17, .52, mat('ic_c', '#e0a050', .8), 18); ball(r, (0, 0, .34), .20, mat('ic_1', '#ff8ab0', .4)); ball(r, (.02, 0, .58), .17, mat('ic_2', '#fff4d8', .4)); ball(r, (0, 0, .76), .06, tom()); return r
def icecream(p, s=1., rot=(0, 0, 0)): r = need('icec', _ice); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def _juice(): r = grp('juice'); box(r, (.36, .26, .52), (0, 0, 0), mat('ju_m', '#ffd23a', .4), .03); box(r, (.37, .27, .16), (0, 0, .02), mat('ju_2', '#3fae5a', .5), .02); ball(r, (0, -.14, -.12), (.10, .03, .10), orange()); P(cyl('str', .02, .34, cream(), 8), r, (.08, 0, .38), (0, .18, 0)); return r
def juice(p, s=1., rot=(0, 0, 0)): r = need('juice', _juice); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def capprop(p, rot=(0, 0, 0), s=.78, col='#2f5fb8', n='a'): r = need('capprop' + n, lambda: (lambda g: (_dcap(g, (0, 0, 0), col, 1.), g)[1])(grp('capprop' + n))); r.location = p; r.rotation_euler = rot; r.scale = (s,) * 3; return r
def boxrain(t, lt, c=(0, 0, 0), sp=6., v=11., lane=None):      # four hundred pizzas; lane = (x, y, r): none of them falls through the lens there
    need('boxrain', _boxrain)
    for j, p, a in BXR:
        q = (p.z + lt * v) % 26; o = V3(*c) + V3(p.x * sp * .18, p.y * sp * .18, 15 - q)
        if lane: dx, dy = o.x - lane[0], o.y - lane[1]; e = max(.01, math.hypot(dx, dy)); k = max(1., lane[2] / e); o.x, o.y = lane[0] + dx * k, lane[1] + dy * k
        j.location = o; j.rotation_euler = (t * 2 + a, t * 1.3 + a, a)
BXR = []
def _boxrain(): r = grp('boxrain'); R = random.Random(2); BXR[:] = [((lambda j: (box(j, (1.5, 1.5, .24), (0, 0, 0), cardb(), .03), box(j, (1.51, 1.51, .05), (0, 0, .05), mat('pz_st%d' % (i % 3), ('#d8302a', '#d8302a', '#f0a02c')[i % 3], .7), .01), j)[2])(joint('br', r, (0, 0, 0))), V3(R.uniform(-3, 3), R.uniform(-2, 2), R.uniform(0, 26)), R.uniform(0, 6)) for i in range(36)]; return r
def people(t, L, act='look', **k):
    for i, x, y, rz in L: folk(i, x, y, rz, t, act, kind='del', **k)
def L2(c, a=900, b=600, w=5, ca='#fff0dc', cb='#a8c0ff'): c = V3(*c); light(0, c + V3(-5, -9, 7), c, a, ca, w); light(1, c + V3(6, 2, 7), c, b, cb, w * .8)
def bigL(c=(0, 0, 14), a=9000, b=5000): light(0, V3(-12, -24, 26), c, a, '#fff0dc', 10); light(1, V3(18, -6, 30), c, b, '#8aa8ff', 8)
def sitooth(k, mouth=1., i=3, dz=.30, t=0.): p = toothtop(mouth, i); k.root.location = V3(p.x, p.y - .2, 0); seat(k, p.z + dz + .05 * math.sin(t * 1.5)); return p
