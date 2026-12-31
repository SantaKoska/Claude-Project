# shadowkit: character + world kit for the second channel's story series (look of 31 Dec 2026).
# Builds on bkit (mocap rigs, posing). New here: strand hair (Cycles hair curves), painted anime eyes, stitched fabric clothes,
# a floodlit arena with a crowd, paper lanterns, and "shadow beasts" made of blocks with a glowing rim.
import bpy, math, os, random
import numpy as np
from mathutils import Vector, Matrix, Euler, Quaternion, noise
from PIL import Image, ImageDraw, ImageFilter
from bkit import *

T = Matrix.Translation
import bkit, bmesh
def rbox(name, sx, sy, sz, bev=.04, mtl=None, seg=3):
    '''fast rounded box (data API, no operators): flat faces, smooth bevels'''
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = min(bev, min(sx, sy, sz) * .49); md.segments = seg; md.limit_method = 'NONE'; md.harden_normals = True
    if mtl: me.materials.append(mtl)
    return o
bkit.rbox = rbox
# ---------------------------------------------------------------- faces
def _mix(a, b, u): return tuple(int(x + (y - x) * u) for x, y in zip(a, b))
def _rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def face2(key, skin='#f0c19a', eye='#e8951c', brow='#8d8fa0', mood='calm', blink=0., look=(0, 0), mouth='closed', freckles=True, old=False):
    fn = os.path.join(FACE_DIR, f's2_{key}_{mood}_{blink:.1f}_{look[0]:+.1f}{look[1]:+.1f}_{mouth}.png')
    if os.path.exists(fn): return fn
    S = 1536; k = S / 512; im = Image.new('RGB', (S, S), skin); sk = _rgb(skin); s = lambda *v: [int(x * k) for x in v]
    def soft(boxes, col, a, r):
        nonlocal im
        l = Image.new('RGBA', (S, S), col + (0,)); d = ImageDraw.Draw(l)
        for b in boxes: d.ellipse(s(*b), fill=col + (a,))
        im = Image.alpha_composite(im.convert('RGBA'), l.filter(ImageFilter.GaussianBlur(r * k))).convert('RGB')
    ex = (158, 354); ey = 262; ew, eh = 47, 56
    soft([(x - 62, ey + 52, x + 46, ey + 104) for x in ex], (236, 112, 92), 92, 13)
    soft([(236, 326, 276, 350)], _mix(sk, (150, 70, 50), .5), 90, 5)
    d = ImageDraw.Draw(im); rnd = random.Random(4)
    if freckles:
        for x in ex:
            for _ in range(6):
                fx, fy = x + rnd.uniform(-34, 30), ey + 76 + rnd.uniform(-12, 14); r = rnd.uniform(1.6, 2.8); d.ellipse(s(fx - r, fy - r, fx + r, fy + r), fill=_mix(sk, (150, 80, 50), .55))
    d.arc(s(244, 318, 268, 336), 25, 155, fill=_mix(sk, (120, 60, 40), .6), width=int(3 * k))
    ink = (34, 22, 30); ec = _rgb(eye)
    if old:
        wr = _mix(sk, (90, 45, 30), .42)
        for j in range(3): d.arc(s(120 + j * 14, 78 + j * 24, 392 - j * 14, 128 + j * 24), 200, 340, fill=wr, width=int(4 * k))
        for x in ex: d.arc(s(x - 44, ey + 30, x + 44, ey + 76), 25, 155, fill=wr, width=int(4 * k)); [d.line(s(x + (62 if x > 256 else -62), ey - 4 + a * 12, x + (84 if x > 256 else -84), ey - 10 + a * 20), fill=wr, width=int(3 * k)) for a in (0, 1, 2)]
        for q in (-1, 1): d.line(s(256 + q * 34, 338, 256 + q * 62, 372), fill=wr, width=int(4 * k))
    for i, x in enumerate(ex):
        o = 1 if i else -1
        if blink > .7 or mood == 'closed':
            d.arc(s(x - ew, ey - 24, x + ew, ey + 26), 15, 165, fill=ink, width=int(7 * k))
            for a in (-.8, -.1, .6): d.line(s(x + a * 40, ey + 21 - abs(a) * 7, x + a * 52 + o * 2, ey + 34 - abs(a) * 7), fill=ink, width=int(4 * k))
        else:
            sq = {'shock': 1.14, 'angry': .86, 'cocky': .82, 'determined': .92}.get(mood, 1) * (1 - blink * .8); h = eh * sq
            m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).rounded_rectangle(s(x - ew, ey - h, x + ew, ey + h), radius=int(44 * k * min(1, sq)), fill=255)
            cut = {'angry': 26, 'cocky': 20, 'determined': 18, 'sad': -18}.get(mood, 0)
            if cut:
                md = ImageDraw.Draw(m); inn, out = (x - ew - 4, x + ew + 4) if o > 0 else (x + ew + 4, x - ew - 4); top = ey - h - 6
                yi, yo = (top + 8 + cut, top + 4) if cut > 0 else (top + 4, top + 8 - cut)
                md.polygon(s(inn, top - 9, out, top - 9, out, yo, inn, yi), fill=0)
            e = Image.new('RGB', (S, S), (255, 255, 255)); q = ImageDraw.Draw(e)
            q.rectangle(s(x - 60, ey - 70, x + 60, ey - h + 17), fill=(205, 212, 232))
            px, py = x + look[0] * 17 - o * 3, ey + 3 + look[1] * 14; r = 34 if mood != 'shock' else 24
            q.ellipse(s(px - r, py - r * 1.15, px + r, py + r * 1.15), fill=_mix(ec, (20, 10, 20), .72))
            for n in range(26):
                u = n / 25; rr = r * .9; yy = py - rr * 1.1 + 2 * rr * 1.1 * u; hw = rr * math.sqrt(max(0, 1 - (2 * u - 1) ** 2))
                q.rectangle(s(px - hw, yy, px + hw, yy + 2 * rr * 1.1 / 25 + .5), fill=_mix(_mix(ec, (30, 10, 20), .45), _mix(ec, (255, 255, 210), .45), u))
            q.ellipse(s(px - r * .45, py - r * .52, px + r * .45, py + r * .52), fill=(20, 12, 22))
            q.ellipse(s(px + 5, py - 27, px + 23, py - 8), fill=(255, 255, 255)); q.ellipse(s(px - 19, py + 13, px - 10, py + 22), fill=(255, 255, 255))
            im.paste(e, (0, 0), m); d = ImageDraw.Draw(im)
            ed = np.array(m.filter(ImageFilter.MaxFilter(9))).astype(int) - np.array(m).astype(int); ol = Image.fromarray((ed > 60).astype(np.uint8) * 255); im.paste(Image.new('RGB', (S, S), ink), (0, 0), ol); d = ImageDraw.Draw(im)
            inn, out = (x - ew, x + ew) if o > 0 else (x + ew, x - ew); yi = ey - h + (cut if cut > 0 else 2); yo = ey - h + (2 if cut >= 0 else -cut)
            d.line(s(inn, yi + 4, x, min(yi, yo) + abs(yi - yo) * .5 - (5 if not cut else 0), out + o * 5, yo + 9), fill=ink, width=int(10 * k), joint='curve')
            if not old: d.line(s(out + o * 3, yo + 8, out + o * 15, yo - 3), fill=ink, width=int(6 * k))
        t = {'angry': 24, 'determined': 16, 'cocky': 15, 'sad': -18, 'shock': -7}.get(mood, 3); by = ey - eh - 30 - (16 if mood == 'shock' else 0) + (8 if mood in ('angry', 'determined') else 0)
        if mood == 'cocky' and o > 0: by -= 15
        a, b = (x - o * 42, by + t * .55), (x + o * 42, by - t * .55); n = 8
        d.polygon(s(a[0], a[1] - n, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - n - 5, b[0], b[1] - 2, b[0], b[1] + 2, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + n - 4, a[0], a[1] + n), fill=_rgb(brow))
    mx, my = 256, 392; lip = _mix(sk, (110, 40, 40), .75)
    if mouth == 'closed':
        if mood == 'cocky': d.line(s(mx - 30, my + 6, mx + 8, my + 7, mx + 40, my - 10), fill=lip, width=int(7 * k), joint='curve')
        elif mood == 'sad': d.arc(s(mx - 30, my, mx + 30, my + 30), 205, 335, fill=lip, width=int(7 * k))
        elif mood == 'shock': d.ellipse(s(mx - 13, my - 10, mx + 13, my + 18), fill=(90, 24, 34), outline=ink, width=int(4 * k))
        else: d.line(s(mx - 24, my + 2, mx, my + 4, mx + 24, my + 1), fill=lip, width=int(7 * k), joint='curve')
    else:
        w, h = {'open': (32, 26), 'wide': (52, 42), 'grin': (50, 30), 'o': (20, 26), 'small': (22, 12)}[mouth]
        m = Image.new('L', (S, S), 0); ImageDraw.Draw(m).chord(s(mx - w, my - 14 - h, mx + w, my - 14 + h), 0, 180, fill=255) if mouth in ('grin', 'open', 'wide') else ImageDraw.Draw(m).ellipse(s(mx - w, my - h, mx + w, my + h), fill=255)
        e = Image.new('RGB', (S, S), (104, 22, 36)); q = ImageDraw.Draw(e); q.rectangle(s(mx - w, my - 14 - (0 if mouth != 'o' else h), mx + w, my - 14 + h * .34), fill=(255, 255, 255)); q.ellipse(s(mx - w * .6, my - 14 + h * .55, mx + w * .6, my + h * 1.3), fill=(226, 92, 100))
        im.paste(e, (0, 0), m); ed = np.array(m.filter(ImageFilter.MaxFilter(9))).astype(int) - np.array(m).astype(int); im.paste(Image.new('RGB', (S, S), ink), (0, 0), Image.fromarray((ed > 60).astype(np.uint8) * 255))
    im.resize((1024, 1024), Image.LANCZOS).save(fn); return fn

# ---------------------------------------------------------------- materials
def fabric(name, color, rough=.85, scale=160, strength=.35, sheen=.3):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Sheen Weight'].default_value = sheen
    tc = nt.nodes.new('ShaderNodeTexCoord'); hs = []
    for ax in ('X', 'Z'):
        w = nt.nodes.new('ShaderNodeTexWave'); w.bands_direction = ax; w.inputs['Scale'].default_value = scale / 6.3; w.inputs['Distortion'].default_value = .6; nt.links.new(tc.outputs['Object'], w.inputs['Vector']); hs.append(w)
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; nt.links.new(hs[0].outputs['Fac'], mx.inputs[0]); nt.links.new(hs[1].outputs['Fac'], mx.inputs[1])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = strength; bm.inputs['Distance'].default_value = .004; nt.links.new(mx.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs[0], b.inputs['Normal'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 7; nz.inputs['Detail'].default_value = 5; nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    c = hexrgb(color); mi = nt.nodes.new('ShaderNodeMix'); mi.data_type = 'RGBA'; mi.inputs['A'].default_value = (*[x * .72 for x in c], 1); mi.inputs['B'].default_value = (*[min(1, x * 1.12) for x in c], 1); nt.links.new(nz.outputs['Fac'], mi.inputs['Factor']); nt.links.new(mi.outputs['Result'], b.inputs['Base Color'])
    return m

def hair_mat(name, root, tip, rough=.32):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .6
    hi = nt.nodes.new('ShaderNodeHairInfo'); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*hexrgb(root), 1); r.color_ramp.elements[1].color = (*hexrgb(tip), 1); r.color_ramp.elements[1].position = .85; nt.links.new(hi.outputs['Intercept'], r.inputs[0])
    hv = nt.nodes.new('ShaderNodeHueSaturation'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value = .6; mr.inputs[4].default_value = 1.35; nt.links.new(hi.outputs['Random'], mr.inputs[0]); nt.links.new(mr.outputs[0], hv.inputs['Value']); nt.links.new(r.outputs[0], hv.inputs['Color']); nt.links.new(hv.outputs[0], b.inputs['Base Color'])
    return m

def glow(name, color, e):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = (*hexrgb(color), 1); b.inputs['Emission Strength'].default_value = e; return m

def shadow_mat(name, rim, e=2.2, base='#07050c'):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*hexrgb(base), 1); b.inputs['Roughness'].default_value = .38
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .28; p = nt.nodes.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 2.2; nt.links.new(lw.outputs['Facing'], p.inputs[0])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = e; nt.links.new(p.outputs[0], mu.inputs[0]); b.inputs['Emission Color'].default_value = (*hexrgb(rim), 1); nt.links.new(mu.outputs[0], b.inputs['Emission Strength'])
    return m

# ---------------------------------------------------------------- strand hair
def strands(name, locks, mtl, per=46, pts=9, rad=.0023, seed=1):
    """locks: list of (root Vector, direction Vector, length, droop, spread, curl). Every lock is a clump of tapered strands."""
    rnd = np.random.default_rng(seed); P = []; Rr = []
    for (ro, di, L, droop, spread, curl) in locks:
        di = np.array(di, float); di /= np.linalg.norm(di); up = np.array([0, 0, 1.]) if abs(di[2]) < .9 else np.array([0, 1., 0]); a = np.cross(di, up); a /= np.linalg.norm(a); b = np.cross(di, a)
        for _ in range(per):
            th, rr = rnd.uniform(0, 6.283), spread * math.sqrt(rnd.uniform()); off = (a * math.cos(th) + b * math.sin(th)) * rr; l = L * rnd.uniform(.72, 1.08); fz = rnd.normal(0, .012, 3) * (L / .2)
            u = np.linspace(0, 1, pts)[:, None]
            c = np.array(ro) + off * (1 - u ** 1.7 * .97) + di * l * u + np.array([0, 0, -1.]) * droop * l * u ** 2.1 + a * curl * l * u ** 2 + fz * u ** 2
            P.append(c); Rr.append(rad * (1 - u[:, 0] ** 2.4 * .92) * rnd.uniform(.8, 1.25))
    h = bpy.data.hair_curves.new(name); h.add_curves([pts] * len(P)); h.attributes['position'].data.foreach_set('vector', np.concatenate(P).astype(np.float32).ravel())
    at = h.attributes.get('radius') or h.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.concatenate(Rr).astype(np.float32)); h.materials.append(mtl)
    o = bpy.data.objects.new(name, h); bpy.context.scene.collection.objects.link(o); return o

def hair_locks(style, w, h, seed=3, wind=.25):
    """head box w wide/deep, h high, centred on the origin, face towards -y"""
    r = random.Random(seed); L = []; x2, z2 = w / 2, h / 2
    def add(x, y, z, d, l, dr, sp=.03, cu=0.): L.append(((x, y, z), d, l, dr, sp, cu + r.uniform(-.12, .12)))
    if style == 'messy':      # tousled silver hair: fat pointed clumps, a side-swept fringe, a windy crown
        for i, (u, l, dx) in enumerate(((-.95, .2, -.1), (-.72, .15, .25), (-.46, .125, .5), (-.2, .15, .6), (.06, .115, .7), (.3, .15, .6), (.55, .125, .5), (.78, .17, .35), (.97, .21, .15))):
            add(u * x2 * .94, -x2 * .86, z2 - .004, (dx, -.62, .28), l, 1.0, .04, .22)
        for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .8, -x2 * .5, z2 + .004, (.45 + u * .3, -.7, .62), r.uniform(.17, .22), .85, .036, .3)
        for i in range(30): a = r.uniform(-1, 1); b = r.uniform(-.55, .95); add(a * x2 * .8, b * x2 * .8, z2 - .004, (a * .55 + .38, b * .5 + .12, r.uniform(.45, 1.)), r.uniform(.14, .24), r.uniform(.25, .65), .036, r.uniform(.1, .5))
        for s in (-1, 1):
            for row, zz in enumerate((z2 - .015, z2 - .09)):
                for i in range(6): y = -.62 + row * .1 + i * .27; add(s * (x2 + .004), y * x2, zz, (s * .3, .18, -.35 - row * .3), r.uniform(.13, .19), .5, .034, .12 * s)
        for row, zz in enumerate((z2 - .01, z2 - .1, z2 - .19)):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .93, zz, (u * .25 + .12, .42, -.3 - row * .2), r.uniform(.15, .23), .5, .038)
    elif style == 'flame':    # rival: swept straight up and back
        for i in range(62): a = r.uniform(-1, 1); b = r.uniform(-1, 1); add(a * x2 * .88, b * x2 * .9, z2 - .005, (a * .35, .38 + b * .22, 1.), r.uniform(.2, .3) * (1.12 - .3 * abs(a)), -.12, .03, .05)
        for i in range(3): add((i - 1) * .05 - .05, -x2 * .95, z2, (.15 * (i - 1), -.6, .3), .17, 1.1, .016)
        for s in (-1, 1):
            for i in range(8): y = -.7 + i * .2; add(s * x2, y * x2, z2 - .05, (s * .22, .75, .1), .17, .55, .026)
    elif style == 'old':      # the lamplighter: wild grey tufts at the sides and back, bald on top
        for s in (-1, 1):
            for row in range(4):
                for i in range(6): y = -.45 + i * .24; add(s * x2 * .99, y * x2, z2 * (.62 - row * .3), (s * .62, .35, .42 - row * .34), r.uniform(.12, .19), .45, .034, .5 * s)
        for row in range(4):
            for i in range(7): u = i / 6 * 2 - 1; add(u * x2 * .95, x2 * .9, z2 * (.62 - row * .3), (u * .4, .6, .3 - row * .3), r.uniform(.12, .2), .5, .036, .4)
    elif style == 'beard':    # rows of curling pointed locks, longest in the middle, plus a moustache
        for row in range(4):
            n = 9 - row
            for i in range(n): u = (i / (n - 1) * 2 - 1) * (.95 - row * .1); add(u * x2 * .96, -x2 * (.8 + .06 * row), -z2 * (.7 + .1 * row), (u * .25, -.4 + row * .06, -.85), r.uniform(.12, .16) + (1 - abs(u)) * .1, .2, .032, r.choice((-1, 1)) * r.uniform(.25, .55))
        for s in (-1, 1):
            for i in range(5): add(s * (.008 + i * .024), -x2 * .905, -z2 * .47 - i * .006, (s * .9, -.32, -.12), .1 + i * .008, .75, .014, .1 * s)
    return L

# ---------------------------------------------------------------- characters
class Kid(Character):
    """o adds: hair2=(root, tip), hair_kind, coat, trim, jacket kind ('rain'|'uniform'|'keeper')"""
    HW, HH = .47, .42
    def _face_png(self):
        s = self.face_state; o = self.o
        return face2(self.name, o.get('skin', '#f0c19a'), o.get('eye', '#e8951c'), o.get('brow', '#77798c'), s['mood'], s['blink'], s['look'], s['mouth'], o.get('freckles', True), o.get('old', False))
    def _build(self, r):
        o = self.o; P = lambda k, w='head': r.bind_world(k, w); n = self.name; sw, sd = .5, .29
        coat = fabric(n + '_coat', o['coat'], o.get('coat_rough', .8), o.get('weave', 150), o.get('weave_k', .35)); trim = fabric(n + '_trim', o['trim'], .7, 200, .25); pants = fabric(n + '_pants', o['pants'], .9, 190, .4)
        inner = fabric(n + '_inner', o.get('inner', '#e9e2d4'), .9, 210, .5); shoe = mat(n + '_shoe', o.get('shoes', '#3a2a24'), .45); sole = mat(n + '_sole', '#efe9dc', .7); metal = mat(n + '_metal', o.get('metal', '#c9963a'), .28, 1.)
        skin = mat(n + '_skin', o.get('skin', '#f0c19a'), .5, sss=0); stitch = mat(n + '_stitch', o.get('stitch', '#fff3cf'), .8)
        hips, mid, neck, head = P('hips'), P('mid'), P('neck'), P('head')
        def box(nm, sx, sy, sz, c, m, k='chest', bev=.02, rot=None):
            b = rbox(nm, sx, sy, sz, bev, m); M = T(Vector(c)); r.attach(b, k, M @ rot.to_matrix().to_4x4() if rot else M); return b
        cz = (mid.z + neck.z) / 2; ch = neck.z - mid.z + .03; fy = mid.y - sd / 2
        box('chest', sw, sd, ch, (0, mid.y, cz), coat, bev=.055)
        long = .34 if o['jacket'] == 'keeper' else .13
        box('abdomen', sw * 1.0, sd * 1.02, mid.z - hips.z + .1 + long * .5, (0, hips.y, (mid.z + hips.z) / 2 - long * .3), coat, 'hips', .05)
        box('belt', sw * 1.03, sd * 1.06, .055, (0, hips.y, mid.z - .1), trim, 'hips', .015); box('buckle', .085, .03, .07, (0, hips.y - sd * .53, mid.z - .1), metal, 'hips', .012)
        box('placket', .085, .02, ch * .96, (0, fy - .006, cz), trim)
        if o['jacket'] == 'rain':
            hd = rbox('hood', .43, .2, .2, .08, coat); r.attach(hd, 'chest', T((0, neck.y + .17, neck.z + .02)) @ Euler((-.35, 0, 0)).to_matrix().to_4x4())
            for s in (-1, 1): box('collar', .16, .06, .1, (s * .1, fy + .01, neck.z - .01), inner, bev=.025, rot=Euler((.25, 0, s * -.35)))
            for i in range(3): c = cyl('toggle', .017, .1, metal, 12); r.attach(c, 'chest', T((0, fy - .025, cz + .1 - i * .11)) @ Euler((0, math.pi / 2, 0)).to_matrix().to_4x4())
            for s in (-1, 1): box('stripe', .165, .012, .035, (s * .155, fy - .004, cz - .08), mat(n + '_refl', '#dff6ff', .25, .3))
            box('patch', .1, .012, .1, (.15, fy - .006, cz + .06), trim, bev=.008, rot=Euler((0, .12, 0)))
            for (dx, dz, a) in ((0, .043, 0), (0, -.043, 0), (.043, 0, 1), (-.043, 0, 1)):
                for j in (-1, 0, 1): box('st', .018, .006, .005, (.15 + dx + (0 if a else j * .028), fy - .014, cz + .06 + dz + (j * .028 if a else 0)), stitch, bev=.001, rot=Euler((0, a * math.pi / 2, 0)))
        elif o['jacket'] == 'uniform':
            for s in (-1, 1):
                box('collar', .2, .07, .15, (s * .115, neck.y - .06, neck.z + .035), coat, bev=.02, rot=Euler((.12, 0, s * -.2))); box('collart', .2, .02, .025, (s * .115, neck.y - .1, neck.z + .105), metal, bev=.006, rot=Euler((.12, 0, s * -.2)))
                box('lapel', .03, .014, ch * .95, (s * .075, fy - .008, cz), metal, bev=.005)
                for i in range(3): c = cyl('btn', .018, .014, metal, 16); r.attach(c, 'chest', T((s * .14, fy - .008, cz + .09 - i * .1)) @ Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4())
                box('epaulet', .17, sd * 1.08, .05, (s * .2, mid.y, neck.z + .005), trim, bev=.018); box('epg', .175, sd * 1.1, .014, (s * .2, mid.y, neck.z - .02), metal, bev=.004)
            box('sash', .09, .02, .62, (.0, fy - .02, cz - .04), trim, bev=.006, rot=Euler((0, .72, 0)))
        else:
            for s in (-1, 1): box('lapel', .11, .03, ch * .8, (s * .1, fy - .006, cz + .03), trim, bev=.012, rot=Euler((0, s * .22, 0)))
            box('strap', .06, .022, .66, (0, fy - .02, cz - .02), mat(n + '_leather', '#5a3420', .5), bev=.008, rot=Euler((0, -.68, 0)))
        hw, hh = self.HW, self.HH; nk = cyl('neck', .085, .12, skin); r.attach(nk, 'neck', T((0, neck.y, neck.z + .04)))
        hd = rbox('head', hw, hw * .9, hh, .075, skin, seg=5); hd.data.materials.append(self.face_mat); me = hd.data; uv = me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='f')
        for p in me.polygons:
            if p.normal.y < -.9:
                p.material_index = 1
                for li in p.loop_indices: v = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = (v.x / hw + .5, v.z / hh + .5)
        hc = Vector((0, head.y - .01, head.z + hh / 2 - .035)); r.attach(hd, 'head', T(hc)); r.head_obj = hd; r.head_c = hc
        for s in (-1, 1): e = rbox('ear', .05, .085, .1, .022, skin); r.attach(e, 'head', T(hc + Vector((s * (hw / 2 + .012), .0, -.03))))
        hm = hair_mat(n + '_hair', *o['hair2']); under = mat(n + '_under', o['hair2'][0], .8)
        if o['hair_kind'] != 'old':
            cp = rbox('hcap', hw + .012, hw * .9 + .012, .075, .036, under); r.attach(cp, 'head', T(hc + Vector((0, .006, hh / 2 - .024)))); bk = rbox('hback', hw + .014, .1, hh * .72, .04, under); r.attach(bk, 'head', T(hc + Vector((0, hw * .45 - .045, .05))))
        hr = strands(n + '_strands', hair_locks(o['hair_kind'], hw, hh, o.get('seed', 3)), hm, o.get('per', 46), rad=o.get('hrad', .0023), seed=o.get('seed', 3)); r.attach(hr, 'head', T(hc))
        if o.get('streak'): st = strands(n + '_streak', hair_locks(o['hair_kind'], hw, hh, 11)[::9], hair_mat(n + '_streakm', o['streak'][0], o['streak'][1]), 40, seed=5); r.attach(st, 'head', T(hc))
        if o.get('beard2'): bd = strands(n + '_beard', hair_locks('beard', hw, hh, 5), hair_mat(n + '_beardm', *o['beard2']), 95, rad=.0014, seed=6); r.attach(bd, 'head', T(hc))
        for s in 'LR':
            ua, fa, hn, fi = P('ua' + s), P('fa' + s), P('h' + s), P('fi' + s)
            self._limb(r, 'ua' + s, ua, fa, .165, coat); self._limb(r, 'fa' + s, fa, hn, .155, coat)
            d = (hn - fa).normalized(); q = Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()
            cu = rbox('cuff', .175, .175, .06, .02, trim); r.attach(cu, 'fa' + s, T(hn - d * .035) @ q)
            h = rbox('hand' + s, .125, .115, .14, .04, skin if o.get('gloves') is None else mat(n + '_glove', o['gloves'], .5)); r.attach(h, 'h' + s, T((hn + fi) / 2))
            th, sh, ft, to = P('th' + s), P('sh' + s), P('ft' + s), P('to' + s); self._limb(r, 'th' + s, th, sh, .2, pants); self._limb(r, 'sh' + s, sh, ft, .185, pants)
            c = Vector((ft.x, (ft.y + to.y) / 2 - .02, ft.z - .035)); fo = rbox('foot' + s, .19, .32, .12, .045, shoe); r.attach(fo, 'ft' + s, T(c)); so = rbox('sole' + s, .2, .335, .04, .015, sole); r.attach(so, 'ft' + s, T(c - Vector((0, 0, .06))))
            bt = rbox('boot' + s, .2, .2, .14, .04, shoe); r.attach(bt, 'sh' + s, T((ft.x, ft.y, ft.z + .07)))
    def no_shadow(self):
        for o in self.root.children_recursive: o.visible_shadow = False

# ---------------------------------------------------------------- world
def color_attr_mat(name, rough=.75):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'col'; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough; nt.links.new(a.outputs[0], b.inputs['Base Color']); return m

def box_cloud(name, boxes, mtl):
    """one mesh from many (cx, cy, cz, sx, sy, sz, rotz, colour) boxes: thousands of crowd people in one object"""
    B = np.array([[x, y, z] for z in (-.5, .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]); F = np.array([[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
    V = []; C = []
    for (cx, cy, cz, sx, sy, sz, rz, col) in boxes:
        p = B * (sx, sy, sz); c, s = math.cos(rz), math.sin(rz); V.append(np.stack([p[:, 0] * c - p[:, 1] * s + cx, p[:, 0] * s + p[:, 1] * c + cy, p[:, 2] + cz], 1)); C.append(np.tile([*hexrgb(col), 1], (24, 1)))
    n = len(boxes); fs = (F[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4); me = bpy.data.meshes.new(name); me.from_pydata(np.concatenate(V).tolist(), [], fs.tolist()); me.validate()
    a = me.color_attributes.new('col', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', np.concatenate(C).astype(np.float32).ravel()); me.materials.append(mtl); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o

def ring(name, r0, r1, z0, z1, mtl, seg=96, a0=0., a1=math.tau):
    """a ring block: inner radius r0, outer r1, bottom z0, top z1"""
    vs = []; fs = []
    for i in range(seg + 1):
        a = a0 + (a1 - a0) * i / seg; c, s = math.cos(a), math.sin(a); vs += [(r0 * c, r0 * s, z0), (r0 * c, r0 * s, z1), (r1 * c, r1 * s, z1), (r1 * c, r1 * s, z0)]
        if i: k = i * 4; fs += [(k - 4, k, k + 1, k - 3), (k - 3, k + 1, k + 2, k - 2), (k - 2, k + 2, k + 3, k - 1)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(mtl); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    md = o.modifiers.new('b', 'BEVEL'); md.width = .05; md.segments = 2; md.angle_limit = .9; return o

def floor_mat(name='plaza', a='#d9c7a8', b2='#bfa988', line='#8d7a60'):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .62
    tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = .62; vo.inputs['Randomness'].default_value = .55; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    v2 = nt.nodes.new('ShaderNodeTexVoronoi'); v2.inputs['Scale'].default_value = .62; v2.inputs['Randomness'].default_value = .55; nt.links.new(tc.outputs['Object'], v2.inputs['Vector'])
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 6; nz.inputs['Detail'].default_value = 8; nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    m1 = nt.nodes.new('ShaderNodeMix'); m1.data_type = 'RGBA'; m1.inputs['A'].default_value = (*hexrgb(a), 1); m1.inputs['B'].default_value = (*hexrgb(b2), 1); sp = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(v2.outputs['Color'], sp.inputs[0]); nt.links.new(sp.outputs[0], m1.inputs['Factor'])
    cr = nt.nodes.new('ShaderNodeMapRange'); cr.inputs[1].default_value = .012; cr.inputs[2].default_value = .03; nt.links.new(vo.outputs['Distance'], cr.inputs[0]); m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.inputs['A'].default_value = (*hexrgb(line), 1); nt.links.new(m1.outputs['Result'], m2.inputs['B']); nt.links.new(cr.outputs[0], m2.inputs['Factor']); nt.links.new(m2.outputs['Result'], b.inputs['Base Color'])
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(nz.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = .35; nt.links.new(cr.outputs[0], ad.inputs[2]); bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .5; bm.inputs['Distance'].default_value = .03; nt.links.new(ad.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs[0], b.inputs['Normal']); return m

CROWD = ['#e2483d', '#f0a22e', '#2f7fd6', '#36b37e', '#8d5bd6', '#f4e7c8', '#e86fa6', '#27a6b8', '#f7d23e', '#4d5a78']
SKINS = ['#f0c19a', '#d99a6c', '#a8683f', '#7a4a2c', '#f6d3b4']; HAIRS = ['#2a1c18', '#5a3420', '#c98a3a', '#1a1a22', '#a83a2a', '#e8d8a8']
class Arena:
    R0 = 15.
    def __init__(self):
        fm = floor_mat(); bpy.ops.mesh.primitive_circle_add(vertices=128, radius=self.R0 + .3, fill_type='NGON'); self.floor = bpy.context.object; self.floor.data.materials.append(fm)
        wall = fabric('ar_wall', '#f3e6cf', .75, 8, .1, 0); gold = mat('ar_gold', '#e0a63c', .3, 1.); red = fabric('ar_red', '#c22f3f', .8, 60, .3); teal = fabric('ar_teal', '#1f8f96', .8, 60, .3); st = mat('ar_step', '#dcc6a4', .8)
        ring('wall', self.R0, self.R0 + .6, 0, 2.3, wall); ring('rail', self.R0 - .08, self.R0 + .68, 2.3, 2.48, gold); ring('skirt', self.R0 - .05, self.R0, 0, .35, gold); circ = ring('mark', 5.2, 5.45, .004, .012, gold)
        rnd = random.Random(5); bx = []
        for t in range(9):
            r = self.R0 + .9 + t * 1.25; z = 1.9 + t * .85; ring(f'step{t}', r - .3, r + 1.0, 0, z, st, 72); n = int(math.tau * (r + .3) / .82)
            for i in range(n):
                if rnd.random() < .07: continue
                a = (i + rnd.uniform(-.15, .15)) / n * math.tau; x, y = (r + .35) * math.cos(a), (r + .35) * math.sin(a); s = rnd.uniform(.9, 1.12); c = rnd.choice(CROWD); up = rnd.random() < .34
                bx.append((x, y, z + .42 * s, .34, .52 * s, .84 * s, a, c)); bx.append((x, y, z + 1.08 * s, .4, .44, .42, a, rnd.choice(SKINS))); bx.append((x + .03 * math.cos(a), y + .03 * math.sin(a), z + 1.3 * s, .44, .48, .16, a, rnd.choice(HAIRS)))
                for sd in (-1, 1): bx.append((x - math.sin(a) * .34 * sd, y + math.cos(a) * .34 * sd, z + (1.15 if up else .45) * s, .16, .16, .62, a, c))
        self.crowd = box_cloud('crowd', bx, color_attr_mat('crowdm'))
        for i in range(22):    # hanging banners
            a = (i + .5) / 22 * math.tau; b = rbox('banner', .04, 1.5, 1.7, .012, red if i % 2 else teal); b.location = ((self.R0 - .06) * math.cos(a), (self.R0 - .06) * math.sin(a), 1.28); b.rotation_euler = (0, 0, a)
            e = cyl('emb', .34, .03, gold, 28); e.location = ((self.R0 - .1) * math.cos(a), (self.R0 - .1) * math.sin(a), 1.32); e.rotation_euler = (0, math.pi / 2, a)
        self.bulb = glow('ar_bulb', '#fff0c8', 14.); frame = mat('ar_frame', '#3d3a56', .45, .4); self.towers = []
        for i in range(6):     # floodlight towers
            a = (i + .5) / 6 * math.tau; rr = self.R0 + 12.5; x, y = rr * math.cos(a), rr * math.sin(a); p = rbox('pole', .7, .7, 17, .08, frame); p.location = (x, y, 8.5)
            hd = bpy.data.objects.new('lamphead', None); bpy.context.scene.collection.objects.link(hd); hd.location = (x, y, 17.6); hd.rotation_euler = (0, .42, a + math.pi)
            f = rbox('lframe', .5, 5.2, 3.2, .12, frame); f.parent = hd
            for u in range(4):
                for v in range(2): b = cyl('bulb', .52, .2, self.bulb, 20); b.parent = hd; b.location = (.3, (u - 1.5) * 1.22, (v - .5) * 1.35); b.rotation_euler = (0, math.pi / 2, 0)
            self.towers.append(hd)
def lanterns(n=46, seed=8, r=(16, 60), z=(12, 34), e=5.):
    rnd = random.Random(seed); pm = [glow('lan0', '#ffb14a', e), glow('lan1', '#ff7a4a', e * .8), glow('lan2', '#ffd98a', e)]; cap = mat('lancap', '#6a3020', .6); out = []
    for i in range(n):
        a = rnd.uniform(0, math.tau); rr = rnd.uniform(*r); s = rnd.uniform(.5, 1.1); o = cyl('lantern', .5 * s, 1.1 * s, pm[i % 3], 14, .62 * s); o.location = (rr * math.cos(a), rr * math.sin(a), rnd.uniform(*z)); out.append(o)
        for k in (-1, 1): c = cyl('lc', .4 * s if k > 0 else .5 * s, .08, cap, 14); c.parent = o; c.location = (0, 0, k * .58 * s)
    return out

def sky(sc, bottom, mid, top, clouds='#ffffff', ck=.8, strength=1., cover=.52, stars=0.):
    w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs[1].default_value = strength
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0]); r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .0; e[0].color = (*hexrgb(bottom), 1); e[1].position = .75; e[1].color = (*hexrgb(top), 1); m = e.new(.28); m.color = (*hexrgb(mid), 1); nt.links.new(sp.outputs['Z'], r.inputs[0])
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 2.6); nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.6; nz.inputs['Detail'].default_value = 7; nz.inputs['Roughness'].default_value = .52; nt.links.new(mp.outputs[0], nz.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = cover; mr.inputs[2].default_value = cover + .13; mr.inputs[4].default_value = ck; nt.links.new(nz.outputs['Fac'], mr.inputs[0]); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (*hexrgb(clouds), 1); nt.links.new(r.outputs[0], mx.inputs['A']); nt.links.new(mr.outputs[0], mx.inputs['Factor']); nt.links.new(mx.outputs['Result'], bg.inputs[0])
    return w

# ---------------------------------------------------------------- shadow beasts
def spine_pts(pts, n):
    P = [Vector(p) for p in pts]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for i in range(n):
        u = i / (n - 1) * (len(P) - 3); k = min(int(u), len(P) - 4); t = u - k; a, b, c, d = P[k:k + 4]; out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out
def dragon(rim='#9a4dff', eye='#e9b8ff', path=((0, 0, -.5), (.5, 1.2, 2.4), (-.7, 1.5, 4.6), (.1, .2, 6.6), (.1, -1.9, 7.1)), s=1.):
    """a dragon made of shadow: blocky neck rising out of the ground, horned head, wings; faces -y"""
    m = shadow_mat('dr_body', rim, 1.5); m2 = shadow_mat('dr_plate', rim, 2.4, '#0e0818'); ey = glow('dr_eye', eye, 9.); tooth = mat('dr_tooth', '#d9c8f0', .35, emit=rim, ei=.6); mem = shadow_mat('dr_wing', rim, 1.6, '#160a28')
    root = bpy.data.objects.new('dragon', None); bpy.context.scene.collection.objects.link(root); P = spine_pts(path, 17)
    def put(o, M): o.parent = root; o.matrix_basis = M; return o
    for i in range(16):
        a, b = P[i], P[i + 1]; d = (b - a).normalized(); c = (a + b) / 2; w = lerp(2.3, 1.15, i / 15); q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); put(rbox('seg', w, w * .92, (b - a).length * 1.12, .12 * w, m), T(c) @ q)
        for sx in (-.36, .36): put(rbox('plate', w * .34, w * .16, (b - a).length * .8, .05, m2), T(c) @ q @ T((sx * w, -w * .46, 0)))
        sp = cone('fin', .24 * w, .95 * w, m2, 4); put(sp, T(c) @ q @ T((0, w * .62, .1)) @ Euler((-1.1, 0, 0)).to_matrix().to_4x4())
    H = T(P[-1]) @ Euler((.62, 0, 0)).to_matrix().to_4x4()
    put(rbox('skull', 2.0, 1.8, 1.5, .24, m), H @ T((0, -.5, .22))); put(rbox('snout', 1.25, 1.7, .62, .18, m), H @ T((0, -2., -.16))); put(rbox('nose', 1.05, .5, .3, .1, m2), H @ T((0, -2.7, .14)))
    J = H @ T((0, -.35, -.5)) @ Euler((.36, 0, 0)).to_matrix().to_4x4(); put(rbox('jaw', 1.15, 2.3, .34, .12, m), J @ T((0, -1.2, -.1))); put(rbox('throat', .7, 1.5, .1, .04, glow('dr_throat', '#8a1fd0', .9)), J @ T((0, -1., .1)))
    for sx in (-1, 1):
        for i in range(5): put(cone('tooth', .1, .42, tooth, 5), H @ T((sx * .52, -1.35 - i * .33, -.48)) @ Euler((math.pi, 0, 0)).to_matrix().to_4x4()); put(cone('tooth', .09, .34, tooth, 5), J @ T((sx * .46, -1.0 - i * .3, .2)))
        put(rbox('brow', .62, 1.15, .24, .08, m2), H @ T((sx * .6, -1.2, .8)) @ Euler((.1, sx * -.42, 0)).to_matrix().to_4x4()); put(rbox('eye', .1, .5, .28, .04, ey), H @ T((sx * .98, -1.15, .42)) @ Euler((.28, 0, 0)).to_matrix().to_4x4()); put(rbox('eyef', .66, .12, .3, .03, ey), H @ T((sx * .56, -1.43, .5)) @ Euler((0, sx * -.42, 0)).to_matrix().to_4x4())
        hp = spine_pts(((sx * .65, .2, .6), (sx * 1.1, 1.2, 1.4), (sx * 1.5, 1.9, 2.6), (sx * 1.1, 2.0, 3.9)), 10)
        for i in range(9): a, b = hp[i], hp[i + 1]; w = lerp(.5, .07, i / 8); put(rbox('horn', w, w, (b - a).length * 1.25, .06 * w, m2), H @ T((a + b) / 2) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
        for i in range(3): put(cone('cheek', .2, 1.0 - i * .2, m2, 4), H @ T((sx * 1.0, .1 + i * .1, .1 - i * .32)) @ Euler((-1.25, 0, sx * .5)).to_matrix().to_4x4())
        # wing: finger bones + membrane
        B = Vector((sx * .9, 1.7, 3.6)); E = Vector((sx * 4.6, 2.6, 8.4)); tips = [Vector((sx * 9.2, 2.6, 10.6)), Vector((sx * 9.8, 2.9, 6.8)), Vector((sx * 7.8, 3.1, 3.6)), Vector((sx * 4.4, 2.6, 1.6))]
        for a, b, w in [(B, E, .6)] + [(E, t, .3) for t in tips]: put(rbox('bone', w, w, (b - a).length, .08 * w, m2), T((a + b) / 2) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
        put(cone('claw', .22, 1.1, m2, 5), T(E + Vector((0, 0, .6)))); vs = [E]; fs = []; chain = tips + [B]
        for i in range(len(chain) - 1):
            a, b = chain[i], chain[i + 1]
            for j in range(9): u = j / 8; p = a.lerp(b, u); vs.append(p.lerp(E, .26 * math.sin(u * math.pi)))
        for i in range(1, len(vs) - 1): fs.append((0, i, i + 1))
        me = bpy.data.meshes.new('mem'); me.from_pydata(vs, [], fs); me.materials.append(mem); put(bpy.data.objects.new('mem', me), Matrix()); bpy.context.scene.collection.objects.link(bpy.data.objects['mem'] if sx < 0 else [x for x in bpy.data.objects if x.data is me][0])
    root.scale = (s,) * 3; return root

def motes(center, spread, n, mtls, seed=2, size=(.04, .2), up=True):
    """blocks of shadow breaking off and floating up"""
    rnd = random.Random(seed); c = Vector(center); G = [[] for _ in mtls]
    for i in range(n):
        z = rnd.random() ** 1.6; s = rnd.uniform(*size) * (1.1 - .7 * z); a = rnd.uniform(0, math.tau); r = math.sqrt(rnd.random()); G[i % len(mtls)].append((c.x + math.cos(a) * r * spread[0], c.y + math.sin(a) * r * spread[1], c.z + z * spread[2], s, s, s, rnd.uniform(0, 3), '#ffffff'))
    for g, m in zip(G, mtls): o = box_cloud('motes', g, m)

def shadow_pool(pts, mtl, rim_mtl, z=.02, jag=.16, seed=3):
    """a flat living shadow on the floor: blob along a path [(x, y, half width)]"""
    rnd = random.Random(seed); L, Rr = [], []; n = 60; P = spine_pts([(p[0], p[1], p[2]) for p in pts], n)
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]); d.z = 0; d.normalize(); nx, ny = -d.y, d.x; e = math.sin(math.pi * min(1, max(0, i / (n - 1)))) ** .35
        for sg, arr in ((1, L), (-1, Rr)): w = max(.02, p.z * e * (1 + jag * noise.noise(Vector((i * .35, sg * 7, seed))) * 2.2)); arr.append((p.x + nx * w * sg, p.y + ny * w * sg))
    for nm, k, zz, m in (('pool_rim', .07, z, rim_mtl), ('pool', 0, z + .012, mtl)):
        vs = []
        for (a, b) in zip(L, Rr): v = Vector((a[0] - b[0], a[1] - b[1])); v = v.normalized() * k if v.length else v; vs += [(a[0] + v.x, a[1] + v.y, zz), (b[0] - v.x, b[1] - v.y, zz)]
        fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]; me = bpy.data.meshes.new(nm); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(o)

def compositor(sc, thr=1., strength=.6, size=.5):
    ng = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = ng; ng.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor'); rl = ng.nodes.new('CompositorNodeRLayers'); go = ng.nodes.new('NodeGroupOutput'); g = ng.nodes.new('CompositorNodeGlare')
    g.inputs['Type'].default_value = 'Bloom'; g.inputs['Quality'].default_value = 'High'
    for k, v in (('Threshold', thr), ('Strength', strength), ('Size', size)):
        if k in g.inputs: g.inputs[k].default_value = v
    ng.links.new(rl.outputs['Image'], g.inputs['Image']); ng.links.new(g.outputs['Image'], go.inputs['Image']); return g
