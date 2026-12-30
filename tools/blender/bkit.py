# bkit: Blender (bpy) kit for the TEN TON BLADE film pipeline (from Part 2, Dec 2026).
# Blocky characters (rounded boxes parented to bones) driven by CC0 Quaternius motion capture (UAL1 rigify names + UAL2 UE names),
# painted faces as textures with moods, blinks, eye direction and mouth shapes (lip flap from the voice envelope),
# deterministic posing (fcurves evaluated at any clip time, cross-fades), Cycles film settings.
# Run scripts with plain python3 (bpy is installed as a module): python3 tools/blender/<episode>.py
import bpy, math, os, random
from mathutils import Vector, Matrix, Quaternion, Euler
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
Q = os.path.join(ROOT, 'assets3d', 'quaternius')
FPS = 24

# ---------------------------------------------------------------- scene + render
def new_scene(fps=FPS):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.fps = fps; sc.render.fps_base = 1
    return sc

def film(sc, w=720, h=1280, samples=16, mblur=False):
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .05
    c.use_denoising = True
    try: c.denoiser = 'OPENIMAGEDENOISE'
    except Exception: pass
    c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 1; c.transmission_bounces = 1; c.transparent_max_bounces = 4
    c.blur_glossy = 1.0; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6
    sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 100
    sc.render.use_motion_blur = mblur; sc.render.motion_blur_shutter = .5
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94
    sc.view_layers[0].use_pass_mist = True

def imp(path):
    before = set(bpy.data.objects); acts = set(bpy.data.actions)
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.data.objects if o not in before], [a for a in bpy.data.actions if a not in acts]

def coll(name, parent=None):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in (parent or bpy.context.scene.collection).children: (parent or bpy.context.scene.collection).children.link(c)
    return c

def move_to(objs, c):
    for o in objs:
        for u in list(o.users_collection): u.objects.unlink(o)
        c.objects.link(o)

# ---------------------------------------------------------------- materials
def mat(name, color, rough=.55, metal=0., emit=None, ei=0., sss=0., alpha=None):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*hexrgb(color), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*hexrgb(emit), 1); b.inputs['Emission Strength'].default_value = ei
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    return m

def hexrgb(h):
    if not isinstance(h, str): return h[:3]
    h = h.lstrip('#'); s = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in s)   # sRGB -> linear

def image_mat(name, img_path, rough=.6):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(img_path, check_existing=True); tx.interpolation = 'Linear'
    nt.links.new(tx.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    return m, tx

def snowify(m, lo=.3, hi=.62, col=(.9, .94, 1.0)):
    """mix white snow onto up-facing surfaces of an imported material (world-space normal z)"""
    if not m or not m.use_nodes: return
    nt = m.node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b or b.get('snowed'): return
    b['snowed'] = 1
    src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
    geo = nt.nodes.new('ShaderNodeNewGeometry'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange')
    nt.links.new(geo.outputs['Normal'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], mr.inputs[0]); mr.inputs[1].default_value = lo; mr.inputs[2].default_value = hi
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.0
    mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; nt.links.new(mr.outputs[0], mm.inputs[0]); nt.links.new(nz.outputs['Fac'], mm.inputs[1])
    mm2 = nt.nodes.new('ShaderNodeMath'); mm2.operation = 'MULTIPLY_ADD'; mm2.use_clamp = True; nt.links.new(mm.outputs[0], mm2.inputs[0]); mm2.inputs[1].default_value = 2.2; mm2.inputs[2].default_value = -.25
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; nt.links.new(mm2.outputs[0], mix.inputs['Factor'])
    if src: nt.links.new(src, mix.inputs['A'])
    else: mix.inputs['A'].default_value = b.inputs['Base Color'].default_value
    mix.inputs['B'].default_value = (*col, 1); nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])

# ---------------------------------------------------------------- meshes
def rbox(name, sx, sy, sz, bev=.04, mtl=None, seg=3):
    """rounded box centred on the origin (sx width x, sy depth y, sz height z)"""
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = name; o.scale = (sx, sy, sz)
    bpy.ops.object.transform_apply(scale=True)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = seg; md.limit_method = 'NONE'
    o.data.shade_smooth() if hasattr(o.data, 'shade_smooth') else None
    try: bpy.ops.object.shade_auto_smooth(angle=math.radians(40))
    except Exception: pass
    if mtl: o.data.materials.append(mtl)
    return o

def cyl(name, r, h, mtl=None, verts=24, r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r if r2 is None else r2, depth=h); o = bpy.context.object; o.name = name
    bpy.ops.object.shade_smooth()
    if mtl: o.data.materials.append(mtl)
    return o

def cone(name, r, h, mtl=None, verts=4):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=0, depth=h); o = bpy.context.object; o.name = name
    if mtl: o.data.materials.append(mtl)
    return o

# ---------------------------------------------------------------- faces (painted textures)
FACE_DIR = os.path.join(ROOT, 'build', 'faces'); os.makedirs(FACE_DIR, exist_ok=True)
def face_png(skin='#e8b98f', eye='#2a1a10', mood='calm', blink=0., look=(0, 0), mouth='closed', brow='#2a1a10', beard=None, key=''):
    """draw a 512x512 face: mood in calm/angry/sad/shock/determined/stern/smile; blink 0..1; look = pupil offset (-1..1);
    mouth in closed/open/wide/o/smile/frown/line"""
    fn = os.path.join(FACE_DIR, f'{key}_{mood}_{blink:.1f}_{look[0]:+.1f}{look[1]:+.1f}_{mouth}.png')
    if os.path.exists(fn): return fn
    S = 1024; im = Image.new('RGB', (S, S), skin); d = ImageDraw.Draw(im)
    sc = lambda v: int(v * S / 512)
    ey = 222; ex = [170, 342]; ew, eh = 50, 62
    # cheeks
    blush = Image.new('RGBA', (S, S), (0, 0, 0, 0)); bd = ImageDraw.Draw(blush)
    for x in ex: bd.ellipse([sc(x - 52), sc(ey + 62), sc(x + 40), sc(ey + 102)], fill=(230, 110, 100, 70))
    im.paste(blush.filter(ImageFilter.GaussianBlur(sc(10))), (0, 0), blush.filter(ImageFilter.GaussianBlur(sc(10))))
    d = ImageDraw.Draw(im)
    for i, x in enumerate(ex):
        side = -1 if i == 0 else 1
        if blink > .7:
            d.arc([sc(x - ew), sc(ey - 20), sc(x + ew), sc(ey + 30)], 20, 160, fill='#3a2418', width=sc(9))
        else:
            o = 1 - blink / .7; hh = eh * (.25 + .75 * o) * (1.18 if mood == 'shock' else .92 if mood in ('angry', 'stern', 'determined') else 1)
            d.ellipse([sc(x - ew), sc(ey - hh), sc(x + ew), sc(ey + hh)], fill='#ffffff', outline='#2a1810', width=sc(5))
            px, py = x + look[0] * 20, ey + look[1] * 16; pr = 26 if mood != 'shock' else 21
            d.ellipse([sc(px - pr), sc(py - pr * 1.1), sc(px + pr), sc(py + pr * 1.1)], fill=eye)
            d.ellipse([sc(px - pr * .55), sc(py - pr * .6), sc(px + pr * .55), sc(py + pr * .6)], fill='#0b0705')
            d.ellipse([sc(px + 4), sc(py - 18), sc(px + 16), sc(py - 6)], fill='#ffffff')
            if mood in ('angry', 'determined', 'stern'):   # upper lid cut
                d.polygon([(sc(x - ew - 6), sc(ey - hh - 8)), (sc(x + ew + 6), sc(ey - hh - 8)), (sc(x + ew + 6), sc(ey - hh * (.2 if side > 0 else .9))), (sc(x - ew - 6), sc(ey - hh * (.9 if side > 0 else .2)))], fill=skin)
            if mood == 'sad': d.polygon([(sc(x - ew - 6), sc(ey - hh - 8)), (sc(x + ew + 6), sc(ey - hh - 8)), (sc(x + ew + 6), sc(ey - hh * (.85 if side > 0 else .3))), (sc(x - ew - 6), sc(ey - hh * (.3 if side > 0 else .85)))], fill=skin)
        # brows
        by = ey - eh - 26; tilt = {'angry': 22, 'determined': 14, 'stern': 10, 'sad': -16, 'shock': -4}.get(mood, 0) * side * -1
        lift = -14 if mood == 'shock' else 0
        d.line([(sc(x - 44), sc(by + lift - tilt * .5)), (sc(x + 44), sc(by + lift + tilt * .5))], fill=brow, width=sc(15 if beard else 13), joint='curve')
    # mouth
    my, mx = 392, 256
    if mouth == 'closed': d.arc([sc(mx - 40), sc(my - 30), sc(mx + 40), sc(my + 8)], 20, 160, fill='#5a2a20', width=sc(8)) if mood in ('calm', 'smile') else d.line([(sc(mx - 34), sc(my)), (sc(mx + 34), sc(my + (6 if mood in ('sad', 'stern') else 0)))], fill='#5a2a20', width=sc(8))
    elif mouth == 'line': d.line([(sc(mx - 36), sc(my)), (sc(mx + 36), sc(my))], fill='#5a2a20', width=sc(8))
    elif mouth == 'frown': d.arc([sc(mx - 40), sc(my), sc(mx + 40), sc(my + 36)], 200, 340, fill='#5a2a20', width=sc(8))
    elif mouth == 'smile': d.chord([sc(mx - 46), sc(my - 34), sc(mx + 46), sc(my + 26)], 0, 180, fill='#7a2a26', outline='#5a2a20', width=sc(5))
    else:
        w, h = {'open': (30, 22), 'wide': (40, 34), 'o': (20, 26), 'small': (22, 10)}[mouth]
        d.ellipse([sc(mx - w), sc(my - h), sc(mx + w), sc(my + h)], fill='#6a1e1e', outline='#4a1a16', width=sc(6))
        d.ellipse([sc(mx - w * .6), sc(my + h * .15), sc(mx + w * .6), sc(my + h * .85)], fill='#c8505a')
    if beard:   # beard and moustache painted on the lower face (the 3D beard block hangs below)
        bc = beard
        d.polygon([(sc(90), sc(330)), (sc(422), sc(330)), (sc(470), sc(512)), (sc(42), sc(512))], fill=bc)
        d.ellipse([sc(mx - 120), sc(my - 52), sc(mx - 4), sc(my - 6)], fill=bc); d.ellipse([sc(mx + 4), sc(my - 52), sc(mx + 120), sc(my - 6)], fill=bc)
        if mouth not in ('closed', 'line'):
            w, h = {'open': (30, 22), 'wide': (40, 34), 'o': (20, 26), 'small': (22, 10)}.get(mouth, (30, 18))
            d.ellipse([sc(mx - w), sc(my - h + 8), sc(mx + w), sc(my + h + 8)], fill='#3a1414')
    im = im.resize((512, 512), Image.LANCZOS); im.save(fn); return fn

# ---------------------------------------------------------------- rigs and characters
MAPS = {
    'ual1': dict(hips='DEF-hips', spine='DEF-spine.001', mid='DEF-spine.002', chest='DEF-spine.003', neck='DEF-neck', head='DEF-head',
                 uaL='DEF-upper_arm.L', faL='DEF-forearm.L', hL='DEF-hand.L', fiL='DEF-f_middle.01.L', uaR='DEF-upper_arm.R', faR='DEF-forearm.R', hR='DEF-hand.R', fiR='DEF-f_middle.01.R',
                 thL='DEF-thigh.L', shL='DEF-shin.L', ftL='DEF-foot.L', toL='DEF-toe.L', thR='DEF-thigh.R', shR='DEF-shin.R', ftR='DEF-foot.R', toR='DEF-toe.R'),
    'ue': dict(hips='pelvis', spine='spine_01', mid='spine_02', chest='spine_03', neck='neck_01', head='Head',
               uaL='upperarm_l', faL='lowerarm_l', hL='hand_l', fiL='middle_01_l', uaR='upperarm_r', faR='lowerarm_r', hR='hand_r', fiR='middle_01_r',
               thL='thigh_l', shL='calf_l', ftL='foot_l', toL='ball_l', thR='thigh_r', shR='calf_r', ftR='foot_r', toR='ball_r'),
}
SRC = {}       # kind -> (armature object, {clip name: action})
CLIPS = {}     # clip -> kind

def load_rigs():
    if SRC: return
    hid = coll('_src'); hid.hide_render = True; hid.hide_viewport = True
    for kind, f in (('ual1', 'UAL1.glb'), ('ue', 'UAL2.glb')):
        objs, acts = imp(os.path.join(Q, f)); move_to(objs, hid)
        arm = [o for o in objs if o.type == 'ARMATURE'][0]
        for o in objs:
            if o.type == 'MESH' and o.parent is None: bpy.data.objects.remove(o)
        d = {}
        for a in acts:
            nm = a.name.split('.')[0] if a.name.endswith(('.001', '.002')) else a.name
            if nm.startswith('A_TPose'): continue
            d[nm] = a; CLIPS.setdefault(nm, kind)
        if arm.animation_data: arm.animation_data.action = None
        SRC[kind] = (arm, d)

class ActionEval:
    """fcurves of one action grouped per pose bone; evaluate(frame) -> {bone: (loc, quat, scale)}"""
    cache = {}
    def __init__(self, act):
        try:
            cb = act.layers[0].strips[0].channelbag(act.slots[0]); fcs = cb.fcurves
        except Exception:
            fcs = act.fcurves
        self.b = {}
        for fc in fcs:
            dp = fc.data_path
            if not dp.startswith('pose.bones["'): continue
            bn = dp.split('"')[1]; prop = dp.split('.')[-1]
            self.b.setdefault(bn, {}).setdefault(prop, {})[fc.array_index] = fc
        r = act.frame_range; self.f0, self.f1 = r[0], r[1]
    @classmethod
    def of(cls, act):
        if act.name not in cls.cache: cls.cache[act.name] = cls(act)
        return cls.cache[act.name]
    def dur(self): return (self.f1 - self.f0) / FPS
    def at(self, frame):
        out = {}
        for bn, props in self.b.items():
            L = props.get('location'); R = props.get('rotation_quaternion'); S = props.get('scale')
            loc = Vector([L[i].evaluate(frame) if L and i in L else 0 for i in range(3)])
            q = Quaternion([R[i].evaluate(frame) if R and i in R else (1 if i == 0 else 0) for i in range(4)]); q.normalize()
            s = Vector([S[i].evaluate(frame) if S and i in S else 1 for i in range(3)])
            out[bn] = (loc, q, s)
        return out

class Rig:
    def __init__(self, kind, name, parent):
        src, self.clips = SRC[kind]; self.kind = kind; self.M = MAPS[kind]
        self.arm = src.copy(); self.arm.data = src.data.copy(); self.arm.name = name; self.arm.animation_data_clear()
        parent.objects.link(self.arm); self.arm.hide_render = False; self.arm.hide_viewport = False
        for pb in self.arm.pose.bones: pb.rotation_mode = 'QUATERNION'
        self.parts = []
    def bone(self, k): return self.arm.pose.bones[self.M.get(k, k)]
    def bind_world(self, k, where='head'):
        b = self.arm.data.bones[self.M.get(k, k)]; return self.arm.matrix_world @ (b.head_local if where == 'head' else b.tail_local)
    def attach(self, obj, k, world_matrix):
        """parent obj to bone k so that in the rest pose it sits at world_matrix"""
        bn = self.M.get(k, k); obj.parent = self.arm; obj.parent_type = 'BONE'; obj.parent_bone = bn
        b = self.arm.data.bones[bn]; bone_mw = self.arm.matrix_world @ b.matrix_local @ Matrix.Translation((0, b.length, 0))
        obj.matrix_parent_inverse = Matrix.Identity(4); obj.matrix_basis = bone_mw.inverted() @ world_matrix
        self.parts.append(obj); return obj
    def pose(self, clip, t, clip2=None, t2=0., w2=0., loop=True):
        A = ActionEval.of(self.clips[clip]); fr = self._fr(A, t, loop); P = A.at(fr)
        if clip2 and w2 > 0:
            B = ActionEval.of(self.clips[clip2]); P2 = B.at(self._fr(B, t2, loop))
            for bn, (l2, q2, s2) in P2.items():
                if bn in P: l1, q1, s1 = P[bn]; P[bn] = (l1.lerp(l2, w2), q1.slerp(q2, w2), s1.lerp(s2, w2))
                else: P[bn] = (l2, q2, s2)
        for bn, (l, q, s) in P.items():
            pb = self.arm.pose.bones.get(bn)
            if pb: pb.location = l; pb.rotation_quaternion = q; pb.scale = s
    def _fr(self, A, t, loop):
        d = A.dur()
        if d <= 0: return A.f0
        tt = (t % d) if loop else min(max(t, 0), d)
        return A.f0 + tt * FPS

class Character:
    """o: name, scale, skin, shirt, pants, shoes, hair, hair_style (spiky|neat|bald|long), beard, robe, belt, scarf, cloak, eye"""
    def __init__(self, o):
        load_rigs(); self.o = o; self.name = o['name']
        self.col = coll('CH_' + self.name)
        self.root = bpy.data.objects.new(self.name + '_root', None); self.col.objects.link(self.root)
        self.rigs = {}; self.face_key = self.name
        self.face_state = dict(mood=o.get('mood', 'calm'), blink=0., look=(0, 0), mouth='closed')
        self.face_mat, self.face_tex = image_mat(self.name + '_face', self._face_png(), rough=.55)
        for kind in ('ual1', 'ue'):
            r = Rig(kind, f'{self.name}_{kind}', self.col); r.arm.parent = self.root; self.rigs[kind] = r; self._build(r)
        self.root.scale = (o.get('scale', 2),) * 3; self.cur = self.rigs['ual1']; self.props = {}; self.prop_on = {}
    def _face_png(self):
        s = self.face_state; o = self.o
        return face_png(o.get('skin', '#e8b98f'), o.get('eye', '#2a1a10'), s['mood'], s['blink'], s['look'], s['mouth'], o.get('brow', o.get('hair', '#2a1a10')), o.get('beard'), key=self.name)
    def face(self, **kw):
        ch = False
        for k, v in kw.items():
            if v is not None and self.face_state.get(k) != v: self.face_state[k] = v; ch = True
        if ch: self.face_tex.image = bpy.data.images.load(self._face_png(), check_existing=True)
    def _build(self, r):
        o = self.o; P = lambda k, w='head': r.bind_world(k, w)
        skin = mat(self.name + '_skin', o.get('skin', '#e8b98f'), .5); shirt = mat(self.name + '_shirt', o['shirt'], .8); pants = mat(self.name + '_pants', o['pants'], .8)
        shoes = mat(self.name + '_shoes', o.get('shoes', '#2a2420'), .6); hairm = mat(self.name + '_hair', o.get('hair', '#1a1210'), .7)
        T = Matrix.Translation
        hips, mid, neck, head = P('hips'), P('mid'), P('neck'), P('head'); sw, sd = .5, .27
        robe = o.get('robe')
        # torso: chest (on chest bone) + abdomen (on hips)
        ch = rbox('chest', sw, sd, neck.z - mid.z + .02, .06, mat(self.name + '_robe', robe, .85) if robe else shirt); r.attach(ch, 'chest', T((0, mid.y, (mid.z + neck.z) / 2)))
        ab = rbox('abdomen', sw * .94, sd * .95, mid.z - hips.z + .08, .05, mat(self.name + '_belt', o['belt'], .7) if o.get('belt') and not robe else (mat(self.name + '_robe', robe, .85) if robe else pants)); r.attach(ab, 'hips', T((0, hips.y, (mid.z + hips.z) / 2 - .02)))
        if robe:   # flared robe skirt from the hips
            sk = cyl('skirt', .36, hips.z - .02, mat(self.name + '_robe', robe, .85), verts=10, r2=.27); sk.scale = (1, .78, 1); r.attach(sk, 'hips', T((0, hips.y, hips.z / 2 + .02)))
            sash = rbox('sash', sw * .98, sd * .98, .07, .02, mat(self.name + '_sash', o.get('sash', '#7a2a1e'), .7)); r.attach(sash, 'hips', T((0, hips.y, hips.z + .07)))
        # neck + head (head is a rounded cube with the painted face on the front, -y)
        nk = cyl('neck', .07, .12, skin); r.attach(nk, 'neck', T((0, neck.y, neck.z + .04)))
        hs = .36; hd = rbox('head', hs, hs, hs, .05, skin, seg=4); hd.data.materials.append(self.face_mat)
        self._face_on_front(hd, hs); hc = Vector((0, head.y - .01, head.z + hs / 2 + .02)); r.attach(hd, 'head', T(hc)); r.head_obj = hd; r.head_c = hc
        self._hair(r, hc, hs, hairm)
        if o.get('beard') and o.get('beard_block', True):
            bb = rbox('beard', hs * .8, hs * .42, .3, .07, mat(self.name + '_beardm', o['beard'], .95)); r.attach(bb, 'head', T((0, hc.y - hs * .2, hc.z - hs / 2 - .13)))
            bt = cone('beard_tip', .1, .16, mat(self.name + '_beardm', o['beard'], .95), verts=6); r.attach(bt, 'head', T((0, hc.y - hs * .22, hc.z - hs / 2 - .34)) @ Euler((math.pi, 0, 0)).to_matrix().to_4x4())
        # arms and legs: upper / lower / hand, thigh / shin / foot
        for s in 'LR':
            ua, fa, hn, fi = P('ua' + s), P('fa' + s), P('h' + s), P('fi' + s)
            self._limb(r, 'ua' + s, ua, fa, .14, mat(self.name + '_robe', robe, .85) if robe else shirt)
            self._limb(r, 'fa' + s, fa, hn, .125, mat(self.name + '_robe', robe, .85) if robe and o.get('long_sleeves', True) else (shirt if o.get('long_sleeves') else skin))
            h = rbox('hand' + s, .12, .1, .13, .035, skin); r.attach(h, 'h' + s, T((hn + fi) / 2))
            th, sh, ft, to = P('th' + s), P('sh' + s), P('ft' + s), P('to' + s)
            if not robe: self._limb(r, 'th' + s, th, sh, .19, pants); self._limb(r, 'sh' + s, sh, ft, .17, pants)
            fo = rbox('foot' + s, .17, .3, .11, .03, shoes); r.attach(fo, 'ft' + s, T((ft.x, (ft.y + to.y) / 2 - .02, ft.z - .05)))
        if o.get('scarf'): self._scarf(r, neck, mat(self.name + '_scarf', o['scarf'], .75))
        if o.get('cloak'):
            ck = rbox('cloak', sw * 1.06, .05, .95, .02, mat(self.name + '_cloak', o['cloak'], .85)); r.attach(ck, 'chest', T((0, mid.y + sd / 2 + .05, neck.z - .45))); r.cloak = ck
    def _face_on_front(self, hd, hs):
        """second material on the front (-y) faces, UV mapped 0..1 across the front"""
        me = hd.data; uv = me.uv_layers.new(name='face') if not me.uv_layers else me.uv_layers[0]
        for p in me.polygons:
            if p.normal.y < -.9:
                p.material_index = 1
                for li in p.loop_indices:
                    v = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = (v.x / hs + .5, v.z / hs + .5)
            else: p.material_index = 0
    def _limb(self, r, k, a, b, w, m):
        d = b - a; L = d.length; o = rbox(k, w, w, L + .03, .035, m)
        q = Vector((0, 0, 1)).rotation_difference(d.normalized()); r.attach(o, k, Matrix.Translation((a + b) / 2) @ q.to_matrix().to_4x4())
    def _hair(self, r, hc, hs, hm):
        st = self.o.get('hair_style', 'spiky'); T = Matrix.Translation
        if st == 'bald':
            if self.o.get('topknot'): k = cyl('knot', .05, .1, hm); r.attach(k, 'head', T((0, hc.y + .04, hc.z + hs / 2 + .05)))
            return
        cap = rbox('hair_cap', hs + .03, hs + .03, .1, .03, hm); r.attach(cap, 'head', T((0, hc.y + .005, hc.z + hs / 2 - .02)))
        back = rbox('hair_back', hs + .03, .08, hs * .8, .03, hm); r.attach(back, 'head', T((0, hc.y + hs / 2 - .02, hc.z + .02)))
        for s in (-1, 1): side = rbox('hair_side', .05, hs * .8, hs * .5, .02, hm); r.attach(side, 'head', T((s * (hs / 2 + .005), hc.y + .04, hc.z + .08)))
        if st == 'spiky':
            rnd = random.Random(len(self.name))
            for i in range(9):
                c = cone('spike', .065, .15 + rnd.random() * .06, hm); a = (i - 4) * .085
                M = T((a * .95, hc.y + .03 + rnd.uniform(-.04, .08), hc.z + hs / 2 + .03)) @ Euler((.55 + rnd.uniform(-.15, .25), a * .9, rnd.uniform(-.2, .2))).to_matrix().to_4x4(); r.attach(c, 'head', M)
            for i in range(5):
                c = cone('fringe', .06, .16, hm); M = T(((i - 2) * .075, hc.y - hs / 2 + .01, hc.z + hs / 2 - .03)) @ Euler((math.pi + .45, 0, rnd.uniform(-.2, .2))).to_matrix().to_4x4(); r.attach(c, 'head', M)
        else:
            fr = rbox('fringe', hs + .03, .06, .08, .02, hm); r.attach(fr, 'head', T((0, hc.y - hs / 2 + .0, hc.z + hs / 2 - .07)))
    def _scarf(self, r, neck, m):
        ring = cyl('scarf_ring', .16, .1, m, 16); ring.scale = (1.15, 1, 1); r.attach(ring, 'chest', Matrix.Translation((0, neck.y, neck.z - .02)))
        r.tail = []; piv = bpy.data.objects.new('scarf_pivot', None); self.col.objects.link(piv); r.attach(piv, 'chest', Matrix.Translation((.1, neck.y + .15, neck.z - .02))); prev = piv
        for i in range(6):
            jt = bpy.data.objects.new('scarf_joint', None); self.col.objects.link(jt); jt.parent = prev; jt.location = (0, 0, 0 if i == 0 else -.15); r.parts.append(jt)
            seg = rbox('scarf_tail', .13, .03, .16, .015, m); seg.parent = jt; seg.location = (0, 0, -.075); r.parts.append(seg)
            r.tail.append(jt); prev = jt
    # ------------------------------------------------ runtime
    def rig_for(self, clip): return self.rigs[CLIPS[clip]]
    def pose(self, clip, t, clip2=None, t2=0., w2=0., loop=True):
        r = self.rig_for(clip)
        if clip2 and w2 > 0 and self.rig_for(clip2) is not r:
            if w2 > .5: r, clip, t = self.rig_for(clip2), clip2, t2
            clip2 = None; w2 = 0
        for k, x in self.rigs.items():
            vis = x is r; x.arm.hide_render = not vis
            for p in x.parts:
                p.hide_render = not vis
                for ch in p.children_recursive: ch.hide_render = not vis
        for key, objs in self.props.items():
            if not self.prop_on.get(key, True):
                for o in objs:
                    o.hide_render = True
                    for ch in o.children_recursive: ch.hide_render = True
        self.cur = r; r.pose(clip, t, clip2, t2, w2, loop)
    def adopt(self):
        """move every object hanging under this character (parts, props, their children) into its collection"""
        for o in self.root.children_recursive:
            for u in list(o.users_collection): u.objects.unlink(o)
            self.col.objects.link(o)
    def add_rot(self, key, x=0., y=0., z=0.):
        """additive local rotation on top of the mocap pose (acting layer): key in hips/spine/mid/chest/neck/head/ua*/fa*/..."""
        pb = self.cur.bone(key); pb.rotation_quaternion = pb.rotation_quaternion @ Euler((x, y, z)).to_quaternion()
    def place(self, x, y, z, rz=0.):
        self.root.location = (x, y, z); self.root.rotation_euler = (0, 0, rz)
    def wind(self, t, k=1.):
        k = min(k, 1.3)
        for r in self.rigs.values():
            for i, s in enumerate(getattr(r, 'tail', [])):
                s.rotation_euler = ((1.25 if i == 0 else .12) * k + math.sin(t * 7 + i * .8) * .25 * k, math.sin(t * 5.3 + i) * .2 * k, math.sin(t * 3.1 + i * .5) * .12)
            ck = getattr(r, 'cloak', None)
            if ck: ck['wind'] = k
    def prop(self, key, bone, obj, world_matrix):
        """attach a prop to a bone on both rigs (obj is duplicated for the second rig)"""
        out = []
        for i, r in enumerate(self.rigs.values()):
            o = obj if i == 0 else obj.copy()
            if i: self.col.objects.link(o)
            for ch in (obj.children if i else []):
                c = ch.copy(); self.col.objects.link(c); c.parent = o
            r.attach(o, bone, world_matrix); out.append(o)
        self.props[key] = out; return out
    def show_prop(self, key, v):
        self.prop_on[key] = v
        for o in self.props.get(key, []):
            o.hide_render = not v
            for c in o.children_recursive: c.hide_render = not v
    def head_world(self):
        bpy.context.view_layer.update(); return self.cur.head_obj.matrix_world.translation.copy()

# ---------------------------------------------------------------- camera helpers
def cam_at(cam, pos, look, lens=35, roll=0., focus=None, fstop=None):
    cam.location = pos; d = Vector(look) - Vector(pos)
    q = d.to_track_quat('-Z', 'Y')
    if roll: q = q @ Quaternion((0, 0, 1), roll)
    cam.rotation_euler = q.to_euler(); cam.data.lens = lens
    if fstop: cam.data.dof.use_dof = True; cam.data.dof.focus_distance = focus or d.length; cam.data.dof.aperture_fstop = fstop
    else: cam.data.dof.use_dof = False

def ease(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def eio(u): u = max(0., min(1., u)); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def lerp(a, b, u): return a + (b - a) * u
def vlerp(a, b, u): return Vector(a).lerp(Vector(b), u)
