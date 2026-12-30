# TEN TON BLADE Part 2 world: snow mountain (the White Teeth), cliff ledge with a rope, blizzard, the monastery in the clouds.
# All geometry procedural or CC0 Quaternius; deterministic (seeded).
import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
from bkit import *

R = random.Random(7)

# ---------------------------------------------------------------- materials
def snow_mat():
    m = bpy.data.materials.get('snowground')
    if m: return m
    m = bpy.data.materials.new('snowground'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (.82, .87, .95, 1); b.inputs['Roughness'].default_value = .55
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; nz.inputs['Detail'].default_value = 8
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    nz2 = nt.nodes.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 9; nz2.inputs['Detail'].default_value = 4; nt.links.new(tc.outputs['Object'], nz2.inputs['Vector'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .35; bm.inputs['Distance'].default_value = .2
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(nz2.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = .25; nt.links.new(nz.outputs['Fac'], ad.inputs[2])
    nt.links.new(ad.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    # faint blue in hollows
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (.62, .7, .86, 1); cr.color_ramp.elements[1].color = (.9, .93, .98, 1)
    cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].position = .62; nt.links.new(nz.outputs['Fac'], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    # sparkle: tiny glossy points
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 220; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    lt = nt.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .06; nt.links.new(vo.outputs['Distance'], lt.inputs[0])
    rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs[3].default_value = .55; rr.inputs[4].default_value = .05; nt.links.new(lt.outputs[0], rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs['Roughness'])
    return m

def rock_mat(name='rock', c1='#3a3c44', c2='#5d5a58', snow=True, scale=1.):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .85
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.4 * scale; nz.inputs['Detail'].default_value = 10; nz.inputs['Roughness'].default_value = .65
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 2.2 * scale; vo.feature = 'DISTANCE_TO_EDGE'; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hexrgb(c1), 1); cr.color_ramp.elements[1].color = (*hexrgb(c2), 1); nt.links.new(nz.outputs['Fac'], cr.inputs[0])
    nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .8; bm.inputs['Distance'].default_value = .3
    ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(vo.outputs['Distance'], ad.inputs[0]); ad.inputs[1].default_value = .6; nt.links.new(nz.outputs['Fac'], ad.inputs[2])
    nt.links.new(ad.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    if snow: snowify(m, .45, .7)
    return m

def stone_mat(name='stone', c1='#6d6862', c2='#8f8a82', brick=True, snow=True, sx=1.):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .82
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 8; nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (*hexrgb(c1), 1); cr.color_ramp.elements[1].color = (*hexrgb(c2), 1); nt.links.new(nz.outputs['Fac'], cr.inputs[0])
    if brick:
        br = nt.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0 * sx; br.inputs['Mortar Size'].default_value = .025; br.inputs['Brick Width'].default_value = .9; br.inputs['Row Height'].default_value = .42
        br.offset = .5; br.squash = 1
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (math.pi / 2, 0, 0); nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], br.inputs['Vector'])
        nt.links.new(cr.outputs[0], br.inputs['Color1']); mul = nt.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'; mul.inputs['Factor'].default_value = 1
        nt.links.new(cr.outputs[0], mul.inputs['A']); mul.inputs['B'].default_value = (.78, .76, .74, 1); nt.links.new(mul.outputs['Result'], br.inputs['Color2'])
        br.inputs['Mortar'].default_value = (.28, .27, .26, 1); nt.links.new(br.outputs['Color'], b.inputs['Base Color'])
        bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .6; bm.inputs['Distance'].default_value = .05; bm.invert = True
        ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; nt.links.new(nz.outputs['Fac'], ad.inputs[0]); ad.inputs[1].default_value = .3; nt.links.new(br.outputs['Fac'], ad.inputs[2])
        nt.links.new(ad.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs['Normal'], b.inputs['Normal'])
    else: nt.links.new(cr.outputs[0], b.inputs['Base Color'])
    if snow: snowify(m, .55, .8)
    return m

def wood_mat(name, c='#5a1a14', rough=.5, grain=True):
    m = bpy.data.materials.get(name)
    if m: return m
    m = mat(name, c, rough)
    if grain:
        nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 3; w.inputs['Distortion'].default_value = 6
        nt.links.new(tc.outputs['Object'], w.inputs['Vector']); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (*hexrgb(c), 1)
        cc = hexrgb(c); mx.inputs['B'].default_value = (cc[0] * .6, cc[1] * .6, cc[2] * .6, 1); nt.links.new(w.outputs['Fac'], mx.inputs['Factor']); nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    return m

def emit_mat(name, c, s):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*hexrgb(c), 1); b.inputs['Emission Color'].default_value = (*hexrgb(c), 1); b.inputs['Emission Strength'].default_value = s
    return m

# ---------------------------------------------------------------- terrain
def height_fn(seed=3, amp=6., sc=.012, ridge=None):
    def h(x, y):
        v = noise.fractal(Vector((x * sc + seed, y * sc - seed, seed * .3)), .5, 2.1, 5) * amp
        if ridge: v += ridge(x, y)
        return v
    return h

def terrain(name, size, res, hf, mtl, cx=0, cy=0):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=res, y_subdivisions=res, size=size, location=(cx, cy, 0)); o = bpy.context.object; o.name = name
    me = o.data; co = np.zeros(len(me.vertices) * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    for i in range(len(co)): co[i, 2] = hf(co[i, 0] + cx, co[i, 1] + cy)
    me.vertices.foreach_set('co', co.ravel()); me.update(); bpy.ops.object.shade_smooth(); o.data.materials.append(mtl)
    return o

def peak(name, x, y, h, r, mtl, seed=0, verts=9):
    """a jagged mountain: icosphere squashed into a cone, noise-displaced"""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1, location=(x, y, 0)); o = bpy.context.object; o.name = name
    me = o.data; rs = random.Random(seed)
    for v in me.vertices:
        p = v.co.copy(); zz = max(p.z, -.05)
        k = (1 - zz) ** 1.6   # cone profile
        n = noise.fractal(p * 2.2 + Vector((seed, seed * 2, 0)), .55, 2.2, 6)
        rr = r * k * (1 + .35 * n); ang = math.atan2(p.y, p.x); L = max(1e-4, math.hypot(p.x, p.y))
        v.co = Vector((p.x / L * rr * min(1, L * 3), p.y / L * rr * min(1, L * 3), (zz * h) + n * h * .08))
    bpy.ops.object.shade_smooth(); o.data.materials.append(mtl)
    return o

_ASSET = {}
def asset(name, folder='nature'):
    if name in _ASSET: return _ASSET[name]
    hid = coll('_src')
    ext = '.gltf' if os.path.exists(os.path.join(Q, folder, name + '.gltf')) else '.glb'
    objs, _ = imp(os.path.join(Q, folder, name + ext)); move_to(objs, hid)
    meshes = [o for o in objs if o.type == 'MESH']
    bpy.ops.object.select_all(action='DESELECT')
    for o in meshes: o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    for o in meshes: o.matrix_world = o.matrix_world.copy()
    for o in meshes: o.parent = None
    if len(meshes) > 1: bpy.ops.object.join()
    m = bpy.context.view_layer.objects.active; m.matrix_world = Matrix.Identity(4) @ m.matrix_world
    for o in objs:
        if o.name in bpy.data.objects and o is not m and o.type != 'MESH': bpy.data.objects.remove(o)
    _ASSET[name] = m; return m

def place(name, x, y, z, s, rz, c, folder='nature', snow=True):
    src = asset(name, folder)
    if snow:
        for ms in src.data.materials: snowify(ms, .25, .6)
    o = src.copy(); c.objects.link(o); o.location = (x, y, z); o.scale = (s, s, s); o.rotation_euler = (0, 0, rz); return o

# ---------------------------------------------------------------- snowfall (deterministic, rebuilt per frame)
class Snow:
    def __init__(self, n=9000, box=(30, 30, 18), mtl=None, size=.035, streak=1.):
        self.n = n; self.box = np.array(box, float); rs = np.random.RandomState(11)
        self.p0 = rs.rand(n, 3); self.sp = .6 + rs.rand(n) * .8; self.ph = rs.rand(n) * 6.28; self.size = size
        me = bpy.data.meshes.new('snow'); self.o = bpy.data.objects.new('snowfall', me); bpy.context.scene.collection.objects.link(self.o)
        me.from_pydata(np.zeros((n * 4, 3)).tolist(), [], [(i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 3) for i in range(n)])
        me.materials.append(mtl or emit_mat('flake', '#f4f8ff', .6)); self.o.visible_shadow = False
        self.streak = streak
    def update(self, t, center, cam, wind=(2.5, 0, 0), fall=1.6, streak=None, density=1.):
        st = self.streak if streak is None else streak
        c = np.array(center); B = self.box; w = np.array(wind, float)
        v = np.stack([np.full(self.n, w[0]), np.full(self.n, w[1]), -fall * self.sp], 1)
        sway = np.stack([np.sin(t * 1.3 + self.ph) * .4, np.cos(t * 1.1 + self.ph) * .4, np.zeros(self.n)], 1)
        p = self.p0 * B + v * t + sway; p = (p - (c - B / 2)) % B + (c - B / 2)
        cpos = np.array(cam.location); camr = np.array(cam.matrix_world.to_3x3().col[0]); camu = np.array(cam.matrix_world.to_3x3().col[1])
        vd = v + np.stack([np.cos(t * 1.3 + self.ph) * .5, -np.sin(t * 1.1 + self.ph) * .5, np.zeros(self.n)], 1)
        L = np.linalg.norm(vd, axis=1, keepdims=True) + 1e-6; dirv = vd / L
        s = self.size * (.6 + self.sp * .5)[:, None]; tail = dirv * (s * 2.2 + st * np.clip(L, 0, 20) * .018)
        dc = np.linalg.norm(p - cpos, axis=1); near = dc < 1.6   # flakes right at the lens would be huge blobs
        p[near] += np.array([0, 0, -1000])
        side = np.cross(dirv, (p - cpos)); side /= (np.linalg.norm(side, axis=1, keepdims=True) + 1e-6); side = side * s * .55
        keep = (np.arange(self.n) < self.n * density)[:, None]
        q = np.zeros((self.n, 4, 3)); q[:, 0] = p - side; q[:, 1] = p + side; q[:, 2] = p + side - tail; q[:, 3] = p - side - tail
        q = np.where(keep[:, None, :].repeat(4, 1), q, cpos + np.array([0, 0, -1000]))
        self.o.data.vertices.foreach_set('co', q.ravel()); self.o.data.update()

# ---------------------------------------------------------------- the blade
def make_blade(L=2.4, W=.42, T=.07, name='blade'):
    """black steel greatsword, origin at the guard, blade along +z. returns (root empty, glow material node value)"""
    col = coll('blade')
    root = bpy.data.objects.new(name, None); col.objects.link(root)
    steel = bpy.data.materials.new('steel'); steel.use_nodes = True; nt = steel.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*hexrgb('#9aa2ae'), 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .28
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 40; nz.inputs['Detail'].default_value = 3
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, .04); nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs[3].default_value = .18; rr.inputs[4].default_value = .42; nt.links.new(nz.outputs['Fac'], rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs['Roughness'])
    # blade body: tapered, pointed, with bevelled edges
    bm = bmesh.new(); pts = [(-W / 2, 0), (W / 2, 0), (W / 2 * .94, L * .84), (0, L), (-W / 2 * .94, L * .84)]
    top = [bm.verts.new((x, -T / 2, z)) for x, z in pts]; bot = [bm.verts.new((x, T / 2, z)) for x, z in pts]
    bm.faces.new(top[::-1]); bm.faces.new(bot)
    for i in range(5): j = (i + 1) % 5; bm.faces.new((top[i], top[j], bot[j], bot[i]))
    me = bpy.data.meshes.new(name + '_body'); bm.to_mesh(me); bm.free(); body = bpy.data.objects.new(name + '_body', me); col.objects.link(body); body.parent = root
    md = body.modifiers.new('bev', 'BEVEL'); md.width = .03; md.segments = 3; md.limit_method = 'ANGLE'; me.materials.append(steel)
    # fuller (dark groove) both faces
    dark = mat('steel_dark', '#16181c', .45, metal=1)
    for s in (-1, 1):
        f = rbox('fuller', W * .16, .01, L * .7, .004, dark); f.location = (0, s * (T / 2 + .002), L * .4); f.parent = root; col.objects.link(f); bpy.context.scene.collection.objects.unlink(f)
    # runes: small glowing marks along the fuller (glow controlled by the 'glow' node value)
    rune = bpy.data.materials.new('rune'); rune.use_nodes = True; rn = rune.node_tree; rb = rn.nodes['Principled BSDF']
    rb.inputs['Base Color'].default_value = (.05, .08, .12, 1); rb.inputs['Emission Color'].default_value = (.35, .75, 1, 1)
    gv = rn.nodes.new('ShaderNodeValue'); gv.name = 'glow'; gv.outputs[0].default_value = 0; rn.links.new(gv.outputs[0], rb.inputs['Emission Strength'])
    rs = random.Random(4)
    for s in (-1, 1):
        for k in range(9):
            z = L * (.16 + k * .068)
            for j in range(rs.randint(2, 3)):
                horiz = rs.random() < .5
                g = rbox('rune', .07 if horiz else .016, .006, .016 if horiz else .07, .002, rune); g.location = (rs.uniform(-.03, .03), s * (T / 2 + .009), z + rs.uniform(-.02, .02))
                g.rotation_euler = (0, rs.uniform(-.6, .6), 0); g.parent = root; col.objects.link(g); bpy.context.scene.collection.objects.unlink(g)
    # engraved M.Y. near the guard (raised dark letters with a gold edge)
    bpy.ops.object.text_add(location=(0, -(T / 2 + .006), .14)); tx = bpy.context.object; tx.data.body = 'M.Y.'; tx.data.size = .13; tx.data.extrude = .004; tx.data.align_x = 'CENTER'
    tx.rotation_euler = (math.pi / 2, 0, math.pi / 2 * 0); tx.data.materials.append(mat('engrave', '#b89a5a', .35, metal=1)); tx.parent = root
    for c in list(tx.users_collection): c.objects.unlink(tx)
    col.objects.link(tx)
    # guard, grip, pommel
    brass = mat('brass', '#7a5a2c', .38, metal=.9); grip = mat('grip', '#2a1a10', .85)
    gd = rbox('guard', .7, .13, .09, .025, brass); gd.location = (0, 0, -.03)
    for s in (-1, 1): k = cyl('guard_end', .055, .12, brass); k.rotation_euler = (math.pi / 2, 0, 0); k.location = (s * .36, 0, -.03); k.parent = root; [c.objects.unlink(k) for c in list(k.users_collection)]; col.objects.link(k)
    gp = cyl('grip', .042, .62, grip); gp.location = (0, 0, -.38)
    for i in range(9): wr = cyl('wrap', .047, .025, mat('wrap', '#4a2a16', .8)); wr.location = (0, 0, -.12 - i * .065); wr.parent = root; [c.objects.unlink(wr) for c in list(wr.users_collection)]; col.objects.link(wr)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.075, location=(0, 0, -.72)); pm = bpy.context.object; bpy.ops.object.shade_smooth(); pm.data.materials.append(brass)
    for o in (gd, gp, pm): o.parent = root; [c.objects.unlink(o) for c in list(o.users_collection)]; col.objects.link(o)
    return root, gv

# ---------------------------------------------------------------- monastery
def roof(name, w, d, h, curl, mtl, x, y, z, rz=0., tiles=True):
    """hip roof with upturned corners (east-asian mountain temple style)"""
    nx, ny = 40, 20; bm = bmesh.new(); V = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            u = i / nx * 2 - 1; v = j / ny * 2 - 1
            hz = h * (1 - max(abs(u) ** 1.0 * .0 + abs(v), abs(u) * .0)) * (1 - abs(v)) ** .0
            hz = h * (1 - abs(v)) ** 1.4 * (1 - .25 * abs(u) ** 6) + curl * (abs(u) ** 6) + curl * .35 * abs(v) ** 3
            V[i, j] = bm.verts.new((u * w / 2 * (1 - .06 * (1 - abs(v))), v * d / 2, hz))
    for i in range(nx):
        for j in range(ny): bm.faces.new((V[i, j], V[i + 1, j], V[i + 1, j + 1], V[i, j + 1]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .25; o.location = (x, y, z); o.rotation_euler = (0, 0, rz)
    for p in me.polygons: p.use_smooth = True
    me.materials.append(mtl); return o

def tile_mat():
    m = bpy.data.materials.get('tiles')
    if m: return m
    m = bpy.data.materials.new('tiles'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .5
    b.inputs['Base Color'].default_value = (*hexrgb('#2e3238'), 1)
    tc = nt.nodes.new('ShaderNodeTexCoord'); wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 3.2; wv.wave_profile = 'SIN'; wv.bands_direction = 'X'
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector']); bmp = nt.nodes.new('ShaderNodeBump'); bmp.inputs['Strength'].default_value = .9; nt.links.new(wv.outputs['Fac'], bmp.inputs['Height']); nt.links.new(bmp.outputs['Normal'], b.inputs['Normal'])
    snowify(m, .35, .65)
    return m

def bell_mesh(name, r=1.0, h=1.5, mtl=None):
    prof = [(0, h), (r * .35, h), (r * .48, h * .9), (r * .55, h * .6), (r * .7, h * .25), (r * .95, h * .06), (r, 0), (r * .9, 0)]
    bm = bmesh.new(); seg = 32; rings = []
    for k in range(seg):
        a = k / seg * math.tau; rings.append([bm.verts.new((x * math.cos(a), x * math.sin(a), z - h)) for x, z in prof])
    for k in range(seg):
        A, B = rings[k], rings[(k + 1) % seg]
        for i in range(len(prof) - 1): bm.faces.new((A[i], B[i], B[i + 1], A[i + 1]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    for p in me.polygons: p.use_smooth = True
    sol = o.modifiers.new('sol', 'SOLIDIFY'); sol.thickness = .06
    if mtl: me.materials.append(mtl)
    return o

def monastery(cx, cy, cz):
    """gate faces -y. Returns dict with gate centre, door objects, lights, bell pivot"""
    c = coll('monastery'); objs = []
    def add(o):
        for u in list(o.users_collection): u.objects.unlink(o)
        c.objects.link(o); objs.append(o); return o
    stone = stone_mat('mstone', '#6a655e', '#8e887f', True, True, 1.2); plain = stone_mat('mstone2', '#5e5a55', '#7a756e', False, True)
    lac = wood_mat('lacquer', '#7a1c14', .42); dark = wood_mat('darkwood', '#3a2418', .6); tiles = tile_mat(); gold = mat('gold', '#b8893a', .3, metal=1)
    paper = emit_mat('paper', '#ffb45a', 6.0); warm = emit_mat('warmglow', '#ffb060', 3.0)
    # stairs up to the gate (from -y)
    for i in range(14):
        s = add(rbox('step', 9 - i * .05, 1.1, .38, .06, plain)); s.location = (cx, cy - 6 - (13 - i) * 1.0, cz - (13 - i) * .38 - .19 + .0)
    # platform
    pl = add(rbox('platform', 40, 22, 2.0, .1, plain)); pl.location = (cx, cy + 4, cz - 1.0)
    # front wall either side of the gate
    for s in (-1, 1):
        w = add(rbox('wall', 15, 1.6, 7.5, .08, stone)); w.location = (cx + s * 12.5, cy, cz + 3.75)
        cap = add(roof('wallroof', 16.5, 2.8, .8, .3, tiles, cx + s * 12.5, cy, cz + 7.5))
    # gate house: 4 lacquer pillars, lintels, big roof
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = add(cyl('pillar', .38, 9, lac)); p.location = (cx + sx * 3.2, cy + sy * 1.1, cz + 4.5)
            bs = add(rbox('pbase', 1.1, 1.1, .5, .08, plain)); bs.location = (cx + sx * 3.2, cy + sy * 1.1, cz + .25)
    for sy in (-1, 1):
        l = add(rbox('lintel', 8.4, .6, .7, .05, lac)); l.location = (cx, cy + sy * 1.1, cz + 8.7)
    beam = add(rbox('beam', 9.2, 3.4, .6, .05, dark)); beam.location = (cx, cy, cz + 9.3)
    rf = add(roof('gateroof', 13.5, 7.5, 2.6, .9, tiles, cx, cy, cz + 9.55))
    ridge = add(rbox('ridge', 9.5, .5, .55, .1, tiles)); ridge.location = (cx, cy, cz + 12.2)
    for s in (-1, 1): orn = add(cone('ridge_end', .35, 1.1, tiles, 8)); orn.location = (cx + s * 4.9, cy, cz + 12.7)
    # name board above the gate
    bd = add(rbox('board', 2.6, .15, 1.0, .03, dark)); bd.location = (cx, cy - 1.45, cz + 7.6)
    fr = add(rbox('boardframe', 2.9, .12, 1.25, .04, gold)); fr.location = (cx, cy - 1.4, cz + 7.6)
    # gate doors (open inward, hinged on the outer pillars)
    doors = []
    for s in (-1, 1):
        piv = bpy.data.objects.new('door_pivot', None); c.objects.link(piv); piv.location = (cx + s * 2.85, cy + .2, cz)
        dd = add(rbox('door', 2.8, .22, 7.2, .03, wood_mat('doorwood', '#4a120c', .55))); dd.parent = piv; dd.location = (-s * 1.4, 0, 3.6)
        for k in range(5):
            for m in range(4):
                st = add(cyl('stud', .06, .08, gold, 10)); st.rotation_euler = (math.pi / 2, 0, 0); st.parent = piv; st.location = (-s * (.5 + m * .6), -.13, 1.6 + k * 1.1)
        piv.rotation_euler = (0, 0, -s * 1.25); doors.append(piv)
    # inside: courtyard glow, main hall silhouette far behind
    fl = add(rbox('court', 14, 14, .1, .02, plain)); fl.location = (cx, cy + 8, cz + .02)
    hall = add(rbox('hall', 16, 8, 6, .1, stone)); hall.location = (cx, cy + 15, cz + 3)
    hroof = add(roof('hallroof', 21, 11, 3.2, 1.1, tiles, cx, cy + 15, cz + 6))
    for k in range(5):
        win = add(rbox('hallwin', 1.6, .12, 2.6, .03, warm)); win.location = (cx - 6 + k * 3, cy + 10.95, cz + 2.6)
    # lanterns: two stone lanterns at the top of the stairs + hanging paper lanterns under the gate eaves
    lights = []
    for s in (-1, 1):
        b0 = add(rbox('lpost', .5, .5, 2.2, .06, plain)); b0.location = (cx + s * 5.2, cy - 3.0, cz + 1.1)
        bx = add(rbox('lbox', 1.0, 1.0, .9, .06, plain)); bx.location = (cx + s * 5.2, cy - 3.0, cz + 2.6)
        gl = add(rbox('lglass', .7, 1.02, .5, .02, paper)); gl.location = (cx + s * 5.2, cy - 3.0, cz + 2.6)
        rr = add(roof('lroof', 1.7, 1.7, .5, .15, tiles, cx + s * 5.2, cy - 3.0, cz + 3.05))
        hang = add(cyl('lantern', .42, .9, paper, 16)); hang.location = (cx + s * 2.2, cy - 1.7, cz + 7.2)
        cap1 = add(cyl('lcap', .3, .12, dark, 12)); cap1.location = (cx + s * 2.2, cy - 1.7, cz + 7.7)
        for (lx, ly, lz, e) in ((cx + s * 5.2, cy - 3.6, cz + 2.6, 120), (cx + s * 2.2, cy - 2.4, cz + 7.0, 110)):
            bpy.ops.object.light_add(type='POINT', location=(lx, ly, lz)); L = bpy.context.object; L.data.energy = e; L.data.color = (1, .62, .3); L.data.shadow_soft_size = .4; add(L); lights.append(L)
    # doorway light spilling out (behind the old man)
    bpy.ops.object.light_add(type='AREA', location=(cx, cy + 4, cz + 4)); A = bpy.context.object; A.data.shape = 'RECTANGLE'; A.data.size = 5; A.data.size_y = 7
    A.data.energy = 2600; A.data.color = (1, .66, .36); A.rotation_euler = (math.radians(-90), 0, 0); add(A); lights.append(A)
    # bell tower to the right, behind the wall
    bx, by = cx + 15, cy + 6
    for sx in (-1, 1):
        for sy in (-1, 1): p = add(cyl('bpillar', .32, 9, lac)); p.location = (bx + sx * 2.2, by + sy * 2.2, cz + 4.5)
    add(roof('bellroof', 8.5, 8.5, 2.4, .8, tiles, bx, by, cz + 9.0))
    bb = add(rbox('bellbeam', 5.2, .5, .5, .05, dark)); bb.location = (bx, by, cz + 8.6)
    piv = bpy.data.objects.new('bell_pivot', None); c.objects.link(piv); piv.location = (bx, by, cz + 8.3)
    bronze = mat('bronze', '#6a4a26', .35, metal=1)
    bell = add(bell_mesh('bell', 1.3, 2.4, bronze)); bell.parent = piv; bell.location = (0, 0, 0)
    for k in range(3):
        band = add(cyl('bellband', 1.0 - k * .1 + .02, .1, gold, 32)); band.parent = piv; band.location = (0, 0, -1.9 + k * .7)
    return dict(c=c, gate=Vector((cx, cy, cz)), doors=doors, lights=lights, bell=piv, bell_pos=Vector((bx, by, cz + 7)), objs=objs)

# ---------------------------------------------------------------- cliff + ledge + rope
def cliff(x0, x1, y, z, mtl):
    """a vertical rock wall along x (face toward -y) with a narrow ledge at height z; returns rope points"""
    c = coll('cliff')
    w = x1 - x0; bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=90, size=1); o = bpy.context.object; o.name = 'cliffwall'
    o.scale = (w, 40, 1); bpy.ops.object.transform_apply(scale=True); o.rotation_euler = (math.pi / 2, 0, 0); bpy.ops.object.transform_apply(rotation=True)
    o.location = ((x0 + x1) / 2, y, z + 10)
    for v in o.data.vertices:
        p = v.co; wx = p.x + (x0 + x1) / 2; wz = p.z + z + 10
        n = noise.fractal(Vector((wx * .12, wz * .12, 3)), .6, 2.2, 7); n2 = noise.fractal(Vector((wx * .5, wz * .5, 9)), .5, 2, 3)
        p.y += (n * .5 + .5) * 1.8 + n2 * .3
    bpy.ops.object.shade_smooth(); o.data.materials.append(mtl)
    for u in list(o.users_collection): u.objects.unlink(o)
    c.objects.link(o)
    # ledge (a long narrow rock shelf) and the abyss below
    led = rbox('ledge', w, 1.6, .9, .25, mtl); led.location = ((x0 + x1) / 2, y - 1.2, z - .45)
    md = led.modifiers.new('sub', 'SUBSURF'); md.levels = 2; md.render_levels = 2
    dsp = led.modifiers.new('dsp', 'DISPLACE'); tx = bpy.data.textures.new('ledgen', 'CLOUDS'); tx.noise_scale = .6; dsp.texture = tx; dsp.strength = .35
    for u in list(led.users_collection): u.objects.unlink(led)
    c.objects.link(led)
    # snow on the ledge
    sn = rbox('ledgesnow', w, 1.3, .25, .12, snow_mat()); sn.location = ((x0 + x1) / 2, y - 1.3, z + .05)
    md = sn.modifiers.new('sub', 'SUBSURF'); md.levels = 2; md.render_levels = 2; dsp = sn.modifiers.new('dsp', 'DISPLACE'); dsp.texture = tx; dsp.strength = .25
    for u in list(sn.users_collection): u.objects.unlink(sn)
    c.objects.link(sn)
    # rope: pegs every 3 m with sagging rope between, hip/hand height
    rope_m = mat('rope', '#8a6a42', .9); peg_m = mat('peg', '#3a3a40', .4, metal=.8)
    pts = []
    xs = np.arange(x0 + 1, x1 - 1, 3.2)
    for xp in xs:
        pg = cyl('peg', .05, .5, peg_m, 8); pg.rotation_euler = (math.pi / 2, 0, 0); pg.location = (xp, y - .25, z + 2.05)
        for u in list(pg.users_collection): u.objects.unlink(pg)
        c.objects.link(pg)
    cu = bpy.data.curves.new('rope', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .035; cu.bevel_resolution = 3
    sp = cu.splines.new('POLY'); P = []
    for i in range(len(xs) - 1):
        for k in range(12):
            u = k / 12; xx = xs[i] + (xs[i + 1] - xs[i]) * u; P.append((xx, y - .5, z + 2.05 - math.sin(u * math.pi) * .12))
    P.append((xs[-1], y - .5, z + 2.05)); sp.points.add(len(P) - 1)
    for i, p in enumerate(P): sp.points[i].co = (*p, 1)
    ro = bpy.data.objects.new('rope', cu); c.objects.link(ro); cu.materials.append(rope_m)
    return dict(c=c, rope=P, y=y, z=z)

def hand_lantern(name='hlantern'):
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    dark = wood_mat('darkwood', '#3a2418', .6); paper = emit_mat('lpaper', '#ffb45a', 3.5)
    parts = [rbox('lframe_t', .34, .34, .05, .015, dark), rbox('lframe_b', .34, .34, .05, .015, dark), rbox('lpaper', .28, .28, .36, .03, paper), cyl('lhandle', .012, .5, dark, 8)]
    parts[0].location = (0, 0, .2); parts[1].location = (0, 0, -.2); parts[3].location = (0, 0, .45)
    for o in parts: o.parent = root
    bpy.ops.object.light_add(type='POINT', location=(0, 0, 0)); L = bpy.context.object; L.data.energy = 90; L.data.color = (1, .62, .32); L.data.shadow_soft_size = .15; L.parent = root
    return root, L
