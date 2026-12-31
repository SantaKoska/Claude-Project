# Inside EP2 (why an auto has three wheels): path-traced Cycles film. Reuses the auto and the road of auto31.py.
# python3 tools/blender/wheels02.py <out> <first> <last> [stride] [W H SPP]   or   LIST=12,40 python3 ... for single frames
import os, sys
__file__ = os.path.abspath(__file__)
exec(open(os.path.join(os.path.dirname(__file__), 'auto31.py')).read().split("S = json.load(")[0])
for i_ in INST: i_.instance_type = 'NONE'   # the 49 parking-lot copies would sit exactly on the auto
B2 = os.path.join(ROOT, 'build', 'inside02'); S = json.load(open(os.path.join(B2, 'shots.json'))); END = 65.52
def empty(n, loc=(0, 0, 0), par=None): e = bpy.data.objects.new(n, None); sc.collection.objects.link(e); e.location = loc; e.parent = par; return e
def kids(e): return [q for c_ in e.children for q in [c_] + kids(c_)]
def vis(e, on): [setattr(q, 'hide_render', not on) for q in kids(e)]
M.update(green=mat('green', (.20, .34, .24), .35, .28, .7), wood=mat('wood', (.30, .15, .06), 0, .6, .1, .35, 9, (.42, .24, .11)), wood2=mat('wood2', (.42, .26, .12), 0, .75, 0, .4, 12, (.55, .37, .2)), cream=mat('cream', (.70, .52, .32), 0, .9, 0, .4, 3, (.62, .42, .24)), ochre=mat('ochre', (.66, .33, .11), 0, .9, 0, .4, 3, (.56, .25, .08)),
         rose=mat('rose', (.60, .25, .17), 0, .9, 0, .4, 3, (.5, .19, .12)), stone=mat('stone', (.42, .37, .31), 0, .85, 0, .5, 7, (.32, .28, .24)), shutter=mat('shutter', (.05, .13, .08), 0, .6), dark=mat('dark2', (.015, .013, .012), 0, .4), tile=mat('tile', (.42, .13, .06), 0, .85, 0, .5, 9),
         tomato=mat('tomato', (.62, .05, .02), 0, .3, .5), lemon=mat('lemon', (.82, .50, .03), 0, .4, .2), carwhite=mat('carwhite', (.70, .71, .72), 0, .25, .8), cglass=mat('cglass', (.02, .025, .03), 0, .06, .5), tea=mat('tea', (.38, .15, .04), 0, .1, .4), brass=mat('brass', (.75, .48, .16), 1, .25), paper=mat('paper', (.78, .72, .60), 0, .9), leather=mat('leather', (.13, .05, .02), 0, .45, .3, .2, 40))
# ---------------------------------------------------------------- the auto, taken apart: body, canopy, rear seat, steering fork
BODY, CAN, RSEAT = empty('BODY', par=AUTO), empty('CAN'), empty('RSEAT'); CAN.parent = BODY; RSEAT.parent = BODY
FORK = empty('FORK', (1.02, 0, 0), BODY); hasm = lambda o, n: o.type in ('MESH', 'CURVE') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] == n
for o in [q for q in AUTO.children if q not in WHEELS and q is not BODY]:
    o.parent = BODY
    if o is mg: o.parent = FORK; o.location = (-1.02, 0, 0)
    elif o.type == 'MESH' and hasm(o, 'seat') and o.location.x < -.5: o.parent = RSEAT
    elif (o.name.startswith('loft') and hasm(o, 'yellow')) or (o.name.startswith('box') and abs(o.location.x + 1.27) < .02 and o.location.z > 1.1): o.parent = CAN
    elif o.type == 'CURVE' and min(p.co.z for s_ in o.data.splines for p in s_.points) > 1.365: o.parent = CAN
def crate(sz, loc, par, fill=None, rot=0):
    e = empty('crate', loc, par); e.rotation_euler.z = rot; a, b, h = sz
    for i in range(3):
        z = h * (i + .5) / 3
        for s in (1, -1): box((a, .014, h / 3 - .018), (0, s * b / 2, z), 'wood2', .003, e); box((.014, b, h / 3 - .018), (s * a / 2, 0, z), 'wood2', .003, e)
    for s in (1, -1):
        for q in (1, -1): box((.03, .03, h), (s * (a / 2 - .016), q * (b / 2 - .016), h / 2), 'wood', .003, e)
    box((a, b, .015), (0, 0, .01), 'wood', 0, e); rr = random.Random(int(abs(loc[0] * 1000)) + int(loc[1] * 77))
    if fill:
        for i in range(int(a / .075)):
            for j in range(int(b / .075)): r_ = .042 * rr.uniform(.9, 1.1); ball((-a / 2 + .055 + i * .075, -b / 2 + .055 + j * .075, h - .015 + rr.uniform(-.012, .018)), (r_, r_, r_ * .92), fill, e, 14)
    return e
LOAD = empty('LOAD', par=BODY)
crate((.44, .5, .3), (-.78, .27, .40), LOAD, 'tomato'); crate((.44, .5, .3), (-.78, -.27, .40), LOAD, 'lemon'); crate((.40, .46, .28), (-.86, .03, .74), LOAD, 'tomato', .12)
# the car steering wheel an auto does not have
SWH = empty('SWH'); bpy.ops.mesh.primitive_torus_add(major_radius=.20, minor_radius=.017, major_segments=64, minor_segments=16); t_ = bpy.context.object; t_.data.materials.append(M['leather']); t_.parent = SWH; bpy.ops.object.shade_smooth()
cyl(.058, .035, (0, 0, -.012), 'black', par=SWH); cyl(.03, .04, (0, 0, -.006), 'chrome', par=SWH)
for a_ in (P2 * 3, .25, math.pi - .25): tube([(.04 * math.cos(a_), .04 * math.sin(a_), -.012), (.12 * math.cos(a_), .12 * math.sin(a_), -.008), (.195 * math.cos(a_), .195 * math.sin(a_), 0)], .015, 'steel', SWH)
# ---------------------------------------------------------------- the old small car
CAR = empty('CAR'); cb = [(1.60, .52, .30, .62), (1.55, .64, .22, .70), (1.30, .71, .20, .80), (.75, .735, .20, .88), (0, .74, .20, .90), (-1.0, .74, .20, .92), (-1.50, .70, .22, .90), (-1.66, .62, .28, .82)]
loft(cb, 'carwhite', CAR, p=.45); loft([(.80, .60, .82, .90), (.35, .62, .82, 1.30), (.10, .62, .82, 1.41), (-.9, .62, .82, 1.42), (-1.35, .60, .82, 1.30), (-1.56, .58, .82, .95)], 'cglass', CAR, p=.42)
loft([(.22, .555, 1.30, 1.405), (.05, .60, 1.30, 1.445), (-.9, .60, 1.30, 1.455), (-1.22, .555, 1.28, 1.40)], 'carwhite', CAR, p=.45)
CW = []
for (x, y) in ((1.10, .63), (1.10, -.63), (-1.26, .63), (-1.26, -.63)):
    e = empty('cw', (x, y, .265), CAR); CW.append(e); cyl(.265, .16, (0, 0, 0), 'rubber', (P2, 0, 0), e, 48, .03); cyl(.165, .17, (0, 0, 0), 'steel', (P2, 0, 0), e, 32, .01)
for s in (1, -1):
    ball((1.55, s * .52, .62), (.06, .13, .08), 'lamp', CAR); box((.03, .16, .14), (-1.655, s * .52, .68), 'red', .02, CAR); ball((.62, s * .82, .95), (.05, .09, .06), 'carwhite', CAR)
    tube([(.80, s * .60, .89), (.36, s * .615, 1.31), (.16, s * .60, 1.42)], .022, 'carwhite', CAR); tube([(-.42, s * .632, .88), (-.42, s * .632, 1.2), (-.42, s * .60, 1.42)], .024, 'carwhite', CAR)
# turning circles drawn on the ground behind each wheel
def arc(R, m, n=120, w=.16):
    out = []
    for i in range(n):
        a0, a1 = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n; me = bpy.data.meshes.new('arc'); me.from_pydata([((R + s) * math.cos(a), (R + s) * math.sin(a), 0) for a, s in ((a0, -w / 2), (a0, w / 2), (a1, w / 2), (a1, -w / 2))], [], [(0, 1, 2, 3)]); o = add(me, m, 'arc'); o.location = (LOT, 0, .008); out.append(o)
    return out
M['limeT'] = mat('limeT', (.36, .85, .02), 0, .5, emit=.35); M['redT'] = mat('redT', (.75, .03, .02), 0, .5, emit=.3); ARC1, ARC2 = arc(2.88, 'limeT'), arc(4.6, 'redT')
# ---------------------------------------------------------------- stools on uneven ground
SX, SY = -420., -120.
def bumpy(cx, cy, r, m, amp, n=90, seed=2):
    from mathutils import noise
    me = bpy.data.meshes.new('gr'); V = []; Fc = []; Z = lambda x, y: amp * noise.noise(Vector((x * 1.7 + seed, y * 1.7, 0))) + amp * .35 * noise.noise(Vector((x * 6, y * 6, seed)))
    for i in range(n + 1):
        for j in range(n + 1): x, y = -r + 2 * r * i / n, -r + 2 * r * j / n; V.append((x, y, Z(x, y)))
    for i in range(n):
        for j in range(n): q = i * (n + 1) + j; Fc.append((q, q + n + 1, q + n + 2, q + 1))
    me.from_pydata(V, [], Fc); o = add(me, m, 'gr'); o.location = (cx, cy, 0); return Z
GZ = bumpy(SX, SY, 4.5, 'laterite', .07); plane(26, 26, (SX, SY, -.05), 'earth')
def stool(n):
    e = empty('stool'); cyl(.19, .035, (0, 0, .485), 'wood', par=e, seg=64, w=.008); cyl(.13, .02, (0, 0, .458), 'wood', par=e, seg=48, w=.004)
    for k in range(n): a = 2 * math.pi * k / n + math.pi / 4; tube([(.10 * math.cos(a), .10 * math.sin(a), .47), (.155 * math.cos(a), .155 * math.sin(a), .22), (.20 * math.cos(a), .20 * math.sin(a), 0)], .02, 'wood2', e, .8); b_ = 2 * math.pi * (k + 1) / n + math.pi / 4; tube([(.152 * math.cos(a), .152 * math.sin(a), .20), (.152 * math.cos(b_), .152 * math.sin(b_), .20)], .010, 'wood', e)
    g = empty('tea', (0, 0, .5025), e); cyl(.031, .10, (0, 0, .051), 'glass', par=g, seg=40, w=.002, r2=.038); cyl(.030, .078, (0, 0, .042), 'tea', par=g, seg=40, w=.001, r2=.0355); e['g'] = g.name; return e, g
ST4, TEA4 = stool(4); ST3, TEA3 = stool(3)
for i in range(46): a = i * 6.283 / 46; bush(SX + 13 * math.cos(a) + random.uniform(-1, 1), SY + 13 * math.sin(a), random.uniform(1.3, 3.0)); (i % 5 == 0) and palm(SX + 14 * math.cos(a), SY + 14 * math.sin(a), random.uniform(5, 8))
for k in range(5): box((.10, .08, .05), (SX + .165 + k * .9 - 2, SY + .9 + .2 * (k % 2), GZ(.1, .9)), 'stone', .015, rot=(0, .1, k))
# ---------------------------------------------------------------- Italy 1948: a paved street, warm plaster houses, shutters
IX = -420.
cob = mat('cobble', (.26, .23, .20), 0, .7, .05, .3, 20); nt = cob.node_tree; vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 7.5; tc = nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(tc.outputs['Position'], vo.inputs['Vector']); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value = .09; nt.links.new(vo.outputs['Distance'], mr.inputs['Value'])
bu = [q for q in nt.nodes if q.type == 'BUMP'][0]; nt.links.new(mr.outputs[0], bu.inputs['Height']); bu.inputs['Strength'].default_value = .8; rp = nt.nodes.new('ShaderNodeMix'); rp.data_type = 'RGBA'; rp.inputs[6].default_value = (.07, .06, .05, 1); rp.inputs[7].default_value = (.30, .265, .225, 1); nt.links.new(mr.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[2], nt.nodes['Principled BSDF'].inputs['Base Color'])
plane(26, 9, (IX, 0, 0), cob); box((60, 1.1, .12), (IX, 5.2, .04), 'stone', .02)
def house(x0, x1, h, m, y=5.8, d=6, door=0):
    cx, w_ = (x0 + x1) / 2, x1 - x0; box((w_, d, h), (IX + cx, y + d / 2, h / 2), m, .02); box((w_ + .3, .5, .16), (IX + cx, y - .1, h + .05), 'stone', .03); box((w_ + .5, 1.6, .12), (IX + cx, y + .3, h + .32), 'tile', .02, rot=(.38, 0, 0)); box((w_, .06, .8), (IX + cx, y - .02, .4), 'stone', .01)
    n = max(2, int(w_ / 1.9))
    for i in range(n):
        x = IX + x0 + w_ * (i + .5) / n
        for fl in range(int(h / 2.9)):
            z = 1.75 + fl * 2.9
            if fl == 0 and i == door: box((1.15, .1, 2.35), (x, y, 1.2), 'dark', .01); cyl(.575, .1, (x, y, 2.37), 'dark', (P2, 0, 0)); box((.5, .06, 2.2), (x - .28, y - .06, 1.15), 'wood', .01); box((.5, .06, 2.2), (x + .28, y - .06, 1.15), 'wood', .01); continue
            box((.86, .1, 1.35), (x, y, z), 'dark', .01); box((1.06, .14, .09), (x, y - .05, z - .74), 'stone', .01); box((1.0, .1, .08), (x, y - .03, z + .73), 'stone', .01)
            for s in (1, -1):
                box((.44, .05, 1.35), (x + s * .68, y - .06, z), 'shutter', .008)
                for q in range(9): box((.36, .02, .02), (x + s * .68, y - .09, z - .56 + q * .14), 'shutter', 0)
            if fl and (i + fl) % 2: box((.8, .2, .16), (x, y - .2, z - .62), 'tile', .02); [ball((x - .3 + .15 * k, y - .22, z - .46), (.12, .10, .11), 'leaf', None, 10) for k in range(5)]; [ball((x - .28 + .14 * k, y - .30, z - .40), (.035, .035, .035), 'tomato', None, 8) for k in range(5)]
house(-17, -9.5, 7.2, 'cream', door=1); house(-9.5, -3.2, 9.4, 'rose', door=2); house(-3.2, 4.0, 6.8, 'ochre', door=0); house(4.0, 10.5, 9.0, 'cream', door=1); house(10.5, 18, 7.4, 'rose', door=2)
# the scooter: front section stays, rear section leaves; three-wheeler rear and load bed arrive
SCO = empty('SCO'); FR, RE, AX, BED = empty('FR', par=SCO), empty('RE', par=SCO), empty('AX', par=SCO), empty('BED', par=SCO)
def grid(f, nu, nv, m, par, th):
    me = bpy.data.meshes.new('grid'); V = [f(i / nu, j / nv) for i in range(nu + 1) for j in range(nv + 1)]; me.from_pydata(V, [], [(i * (nv + 1) + j, (i + 1) * (nv + 1) + j, (i + 1) * (nv + 1) + j + 1, i * (nv + 1) + j + 1) for i in range(nu) for j in range(nv)]); o = add(me, m, 'grid', par); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = th; q.offset = 0; q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = 1; return o
def shield(u, v): z = .23 + .69 * u; hw = .235 + .06 * math.sin(math.pi * min(1, u * 1.15)) - .10 * max(0, (u - .72) / .28) ** 2; y = (2 * v - 1) * hw; return (.80 - .055 * u - .16 * (y / .30) ** 2 * (.6 + .4 * u) + .05 * math.exp(-(y / .05) ** 2), y, z)
grid(shield, 22, 26, 'green', FR, .012); tube([shield(k / 14, 0) for k in range(15)] + [shield(1, k / 14) for k in range(8)] + [shield(1, .5 + k / 14) for k in range(8)] + [shield(1 - k / 14, 1) for k in range(15)], .010, 'chrome', FR)
def guard(u, v): a = -.35 + (math.pi + .55) * u; y = (2 * v - 1); r_ = .262 - .055 * y * y; return (1.02 + r_ * math.cos(a) * 1.08, y * .098, .215 + r_ * math.sin(a))
grid(guard, 26, 12, 'green', FR, .010); ball((1.03, 0, .50), (.085, .075, .07), 'green', FR); cyl(.062, .05, (1.10, 0, .515), 'chrome', (0, P2, 0), FR); ball((1.118, 0, .515), (.022, .054, .054), 'lamp', FR)   # headlamp on the mudguard, as on the first scooters
tube([(.86, 0, .44), (.79, 0, .72), (.72, 0, 1.0)], .030, 'green', FR); tube([(.60, -.32, 1.02), (.70, -.18, 1.045), (.73, 0, 1.03), (.70, .18, 1.045), (.60, .32, 1.02)], .015, 'chrome', FR)
for s in (1, -1): cyl(.021, .13, (.615, s * .30, 1.022), 'rubber', (P2, 0, s * -.55), FR); tube([(.70, s * .22, 1.03), (.73, s * .30, 1.03), (.70, s * .37, 1.03)], .006, 'chrome', FR)
box((.52, .46, .035), (.50, 0, .235), 'green', .012, FR); [box((.44, .018, .012), (.50, y_, .258), 'rubber', .003, FR) for y_ in (-.16, -.08, 0, .08, .16)]
loft([(.27, .10, .22, .56), (.20, .145, .22, .66), (.10, .165, .24, .70), (-.02, .15, .28, .69)], 'green', FR, p=.6)                                        # seat post box, stays with the front
SAD = loft([(.24, .045, .735, .775), (.14, .085, .725, .80), (.0, .135, .72, .81), (-.10, .14, .725, .82), (-.16, .10, .74, .81)], 'leather', FR, p=.8); cyl(.02, .1, (.05, 0, .70), 'chrome', par=FR)
loft([(-.03, .15, .28, .68), (-.18, .17, .27, .66), (-.36, .15, .28, .58), (-.52, .09, .32, .46)], 'green', RE, p=.6)
for s in (1, -1): ball((-.17, s * .175, .42), (.25, .085, .155), 'green', RE); ball((-.17, s * .245, .42), (.12, .02, .05), 'dark', RE)
box((.05, .09, .06), (-.51, 0, .46), 'red', .015, RE); box((.26, .22, .02), (-.33, 0, .665), 'chrome', .006, RE)
def wheel(loc, par):
    e = empty('w', loc, par); bpy.ops.mesh.primitive_torus_add(major_radius=.155, minor_radius=.05, major_segments=48, minor_segments=14, rotation=(P2, 0, 0)); t = bpy.context.object; t.data.materials.append(M['rubber']); t.parent = e; bpy.ops.object.shade_smooth()
    cyl(.118, .05, (0, 0, 0), 'green', (P2, 0, 0), e); cyl(.04, .10, (0, 0, 0), 'chrome', (P2, 0, 0), e); [cyl(.011, .06, (.075 * math.cos(k * 1.2566), 0, .075 * math.sin(k * 1.2566)), 'chrome', (P2, 0, 0), e, 12, 0) for k in range(5)]; return e
WF, WR = wheel((1.02, 0, .205), FR), wheel((-.22, 0, .205), RE); WL, WRR = wheel((-.62, .50, .205), AX), wheel((-.62, -.50, .205), AX)
cyl(.022, 1.0, (-.62, 0, .205), 'steel', (P2, 0, 0), AX); box((.24, .2, .2), (-.62, 0, .24), 'steel', .05, AX); [tube([(-.05, s * .12, .30), (-.3, s * .2, .30), (-.62, s * .25, .27)], .02, 'black', AX) for s in (1, -1)]
for k in range(7): box((.98, .128, .025), (-.72, -.405 + k * .135, .475), 'wood', .004, BED)
for s in (1, -1):
    for q in range(2): box((1.0, .018, .095), (-.72, s * .48, .54 + q * .105), 'wood2', .004, BED); box((.018, .95, .095), (-.72 + s * .50, 0, .54 + q * .105), 'wood2', .004, BED)
    [box((.03, .03, .25), (-.72 + q * .47, s * .465, .575), 'black', .004, BED) for q in (-1, 0, 1)]; box((1.0, .05, .05), (-.72, s * .25, .435), 'black', .006, BED); loft([(-.40, .06, .40, .44), (-.5, .065, .42, .47), (-.74, .065, .42, .47), (-.86, .06, .36, .42)], 'green', BED, p=.8, n=16).location.y = s * .50
ILOAD = empty('ILOAD', par=BED); crate((.40, .40, .26), (-.5, .22, .49), ILOAD, 'lemon'); crate((.40, .40, .26), (-.5, -.22, .49), ILOAD, 'tomato'); crate((.42, .8, .26), (-.95, 0, .49), ILOAD, 'lemon')
# ---------------------------------------------------------------- the desk with the picture
DX, DY = -420., 120.
M['desk'] = mat('desk', (.075, .032, .013), 0, .38, .35, .12, 5, (.13, .058, .024)); box((2.4, 1.5, .06), (DX, DY, .72), 'desk', .02); plane(6, 6, (DX, DY, 0), 'wood'); PRINT = empty('PRINT', (DX, DY, .7535)); PRINT.rotation_euler.z = .10
box((.40, .52, .002), (0, 0, 0), 'paper', 0, PRINT); pm = mat('pic', (1, 1, 1), 0, .55, .15); PIC = os.path.join(B2, 'pic.jpg')
if os.path.exists(PIC): it = pm.node_tree.nodes.new('ShaderNodeTexImage'); it.image = bpy.data.images.load(PIC); pm.node_tree.links.new(it.outputs[0], pm.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
me = bpy.data.meshes.new('pic'); me.from_pydata([(-.18, -.10, 0), (.18, -.10, 0), (.18, .22, 0), (-.18, .22, 0)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; o = add(me, pm, 'pic', PRINT); o.location.z = .0025
for k in range(4): box((.30 - .1 * (k == 3), .010, .0006), (-.03 * 0 - .05 * (k == 3), -.135 - k * .028, .0022), 'ink', 0, PRINT)
cyl(.007, .15, (DX + .27, DY - .10, .762), 'black', (P2, 0, .5)); cyl(.0075, .03, (DX + .29, DY - .062, .762), 'brass', (P2, 0, .5))
for s in (1, -1): bpy.ops.mesh.primitive_torus_add(major_radius=.027, minor_radius=.0022, location=(DX - .06 + s * .034, DY - .325, .768), rotation=(.18, 0, 0)); bpy.context.object.data.materials.append(M['brass']); tube([(DX - .06 + s * .061, DY - .325, .770), (DX - .06 + s * .064, DY - .26, .776), (DX - .06 + s * .055, DY - .20, .757)], .0016, 'brass')
tube([(DX - .067, DY - .325, .772), (DX - .06, DY - .323, .777), (DX - .053, DY - .325, .772)], .0018, 'brass'); cyl(.045, .008, (DX - .34, DY + .22, .756), 'white', w=.003); cyl(.034, .07, (DX - .34, DY + .22, .795), 'white', w=.004, r2=.040); cyl(.036, .002, (DX - .34, DY + .22, .828), 'tea', w=0)
box((.22, .30, .035), (DX + .42, DY + .24, .767), 'shutter', .004, rot=(0, 0, -.15)); box((.20, .28, .03), (DX + .42, DY + .24, .80), 'rose', .004, rot=(0, 0, .08))
bpy.ops.object.light_add(type='AREA', location=(DX + .7, DY + .5, 1.7)); LAMP = bpy.context.object; LAMP.data.size = .35; LAMP.data.energy = 9; LAMP.data.color = (1, .80, .55); LAMP.rotation_euler = Vector((-.6, -.5, -.95)).to_track_quat('-Z', 'Y').to_euler()
# ---------------------------------------------------------------- state
def fill(loc, tgt, e, size): FILL.hide_render = False; FILL.location = loc; FILL.data.energy = e; FILL.data.size = size; FILL.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
def turn(root, th, Rr, back, wheels, steer, spinR):   # left turn around the lot centre; th = heading
    p = Vector((LOT + Rr * math.sin(th) + back * math.cos(th), -Rr * math.cos(th) + back * math.sin(th), 0)); root.location = p; root.rotation_euler = (0, 0, th); return p
back = lambda x: 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2
pop_ = lambda t, a, d=.35: 0 if t < a else back(min(1, (t - a) / d))
def state(t):
    n = max(i for i, s in enumerate(S) if t >= s) + 1; a = S[n - 1]; b = S[n] if n < len(S) else END; u = (t - a) / (b - a); e = sm(u); v = t - a; info = dict(n=n)
    AUTO.matrix_basis = Matrix(); BODY.location = CAN.location = RSEAT.location = (0, 0, 0); FORK.rotation_euler.z = 0; FILL.hide_render = True; LAMP.hide_render = n != 15
    for w_ in WHEELS: w_.rotation_euler = (0, 0, 0); w_.location.z = .205; w_.scale = (1, 1, 1)
    vis(SWH, n == 1); vis(LOAD, False); vis(CAR, False); vis(SCO, 11 <= n <= 14); vis(BED, n in (13, 14)); vis(AX, n in (13, 14)); vis(RE, n in (11, 12)); vis(ILOAD, False); [vis(q, n == 8) for q in (ST4, ST3)]; [setattr(q, 'hide_render', True) for q in ARC1 + ARC2]; [show(k, False) for k in COINS]; strip(LIME, 0, 0); strip(REDL, 0, 0)
    vis(RSEAT, True); vis(CAN, True); ws.hide_render = False; D30.hide_render = True; D40.hide_render = True
    who = lambda dr, pa: ([setattr(o, 'hide_render', not dr) for o in DRIVER], [setattr(o, 'hide_render', not pa) for o in PASS]); who(n in (2, 3, 5, 7, 9, 10, 18, 19), (n in (5, 10)) or (n == 2 and t < 6.55) or (n == 18 and t < 60.35))
    if n == 1:     # a car's steering wheel in front of the auto ... it drops away; then the handlebar, roof off
        if t < 1.80:
            x = -24 + .9 * v; drive(x, 1.5); C = Vector((x + 3.7, .15, .98)); T_ = Vector((x + .15, 1.45, .98)); d_ = (T_ - C).normalized(); k = max(0, t - 1.02); SWH.location = C + d_ * 1.15 + Vector((0, 0, -.17 - 3.4 * k * k)) + d_.cross(Vector((0, 0, 1))) * (.5 * k * k)
            q = (-d_).to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(.42 * math.sin(t * 4.2) + 4 * k, 4, 'Z') @ Matrix.Rotation(-1.6 * k, 4, 'X'); SWH.rotation_euler = q.to_euler(); look(C, T_, 33, 5.6, C + d_ * lerp(1.6, 3.2, ramp(t, 1.0, .4))); fill(C + Vector((.2, -.9, .7)), SWH.location, 16, .7)
        else: vis(SWH, False); vis(CAN, False); who(True, False); x = -50 + 3.6 * v; drive(x, 1.5); w_ = sm((t - 1.8) / 1.0); look((x - lerp(.72, .60, w_), 1.5 - lerp(.70, .60, w_), lerp(1.86, 1.76, w_)), (x + .50, 1.5 - .02, 1.02), lerp(30, 34, w_), 3.5, (x + .5, 1.5, 1.03)); ws.hide_render = True; fill((x - .25, .75, 2.15), (x + .55, 1.5, .95), 55, .5)
    elif n == 2:   # alongside; the passenger is gone in one beat
        x = -47 + 4.2 * v; drive(x, 1.5); look((x + lerp(2.3, -.55, e), lerp(-2.6, -1.35, e), lerp(1.15, 1.25, e)), (x + lerp(.1, -.62, e), 1.5, lerp(1.0, .92, e)), lerp(31, 34, e), 3.5, (x - .3, 1.1, .95))
    elif n == 3:   # the empty seat
        x = -4 + 4.2 * v; drive(x, 1.5); look((x - .05 - .1 * e, lerp(-.55, -.25, e), 1.22), (x - .85, 1.5, .74), 30, 3.2, (x - .8, 1.3, .7)); fill((x - .2, .55, 1.3), (x - .85, 1.5, .6), 7, .5)
    elif n == 4:   # the body lifts off: three wheels stay
        drive(-24, 1.5); k = ramp(v, .15, 1.0); BODY.location.z = 1.05 * k; [w_.scale.__setitem__(slice(0, 3), (1 + .22 * k,) * 3) or setattr(w_.location, 'z', .205 * (1 + .22 * k)) for w_ in WHEELS]; an = lerp(-.95, -.55, e); look((-24 + 5.2 * math.cos(an), 1.5 + 5.2 * math.sin(an), 1.25), (-24 + .05, 1.5, .93), 32, 5, (-23.9, 1.3, .5))
    elif n == 5:   # hero, low
        x = -14 + 5.2 * v; drive(x, 1.5); look((x + 3.3 - .3 * v, .1 - .25 * v, .42 + .06 * v), (x + .1, 1.45, .92), 31, 3.2, (x + 1.1, 1.4, .7))
    elif n == 6:   # one wheel in front, turning
        drive(-24, 1.5); st = .62 * math.sin(v * 3.4); FORK.rotation_euler.z = st; WHEELS[0].rotation_euler = (0, 0, st); look((-24 + lerp(2.35, 2.15, e), 1.5 - lerp(.55, .2, e), .36), (-24 + 1.05, 1.5, .37), 38, 3, (-24 + 1.2, 1.45, .25))
    elif n == 7:   # turning circles
        w0 = 1.25; th = -.5 + w0 * v; Rr = 2.18; turn(AUTO, th, Rr, .86, 0, 0, 0); st = math.atan(1.88 / Rr); FORK.rotation_euler.z = st; WHEELS[0].rotation_euler = (0, th * 2.88 / .205, st); WHEELS[1].rotation_euler.y = th * (Rr - .5) / .205; WHEELS[2].rotation_euler.y = th * (Rr + .5) / .205
        fw = th - P2 + math.atan(1.88 / Rr); f0 = -.5 - P2 + math.atan(1.88 / Rr); [setattr(q, 'hide_render', not (((i + .5) * 2 * math.pi / 120 - f0) % (2 * math.pi) < fw - f0)) for i, q in enumerate(ARC1)]
        tc_ = 19.45 - a; ca = max(0, v - tc_)
        if ca > 0:
            vis(CAR, True); tq = th + math.pi; RC = 3.30; turn(CAR, tq, RC, 1.26, 0, 0, 0); g = pop_(t, 19.45, .3); CAR.scale = (max(.01, g),) * 3
            for i, w_ in enumerate(CW): sd = (1 if w_.location.y > 0 else -1); w_.rotation_euler = (0, tq * RC / .265, math.atan(2.36 / (RC - sd * .63)) if i < 2 else 0)
            c1 = tq - P2 + math.atan(2.36 / (RC + .63)); c0 = c1 - w0 * ca; [setattr(q, 'hide_render', not (((i + .5) * 2 * math.pi / 120 - c0) % (2 * math.pi) < c1 - c0)) for i, q in enumerate(ARC2)]
        z = ramp(t, 19.0, 1.5); look((LOT + lerp(1.2, .8, z), lerp(-5.2, -6.0, z), lerp(10.4, 16.8, z)), (LOT + .1, lerp(.8, 1.35, z), 0), 32, 11)
    elif n == 8:   # four legs rock, three legs stand
        z4, z3 = GZ(-.36, 0), GZ(.52, .1); r_ = .085 * math.sin(v * 7.2) * (1 - .15 * ramp(v, 3, 1)); ax = Vector((1, 1, 0)).normalized()
        ST4.matrix_basis = Matrix.Translation((SX - .36, SY, z4 + .012 + .16 * abs(math.sin(r_)))) @ Matrix.Rotation(r_, 4, ax); TEA4.location = (.05 * math.sin(v * 7.2 - .7), -.05 * math.sin(v * 7.2 - .7), .5025); on3 = t > 26.45; vis(ST3, on3); k = pop_(t, 26.45, .3); ST3.matrix_basis = Matrix.Translation((SX + .40, SY + .1, z3 + .005 + (1 - min(1, k)) * .5)) @ Matrix.Rotation(.03, 4, 'X')
        m_ = ramp(t, 26.1, .8); look((SX + lerp(-.05, .12, m_), SY - lerp(1.45, 2.05, m_) + .10 * u, lerp(.70, .84, m_)), (SX + lerp(-.33, .02, m_), SY, lerp(.36, .37, m_)), 34, 3.5, (SX - .1, SY, .3))
    elif n == 9:   # too fast into the bend: one wheel lifts
        w0 = 1.05; th = 1.2 + w0 * v; Rr = 6.2; turn(AUTO, th, Rr, .86, 0, 0, 0); st = math.atan(1.88 / Rr); FORK.rotation_euler.z = st; ro = .30 * ramp(v, .9, .9) * (1 - .55 * ramp(v, 2.5, .8)) + .015 * math.sin(v * 16)
        F_, R_ = Vector((1.02, 0, 0)), Vector((-.86, -.5, 0)); AUTO.matrix_basis = Matrix.Translation(AUTO.location) @ Matrix.Rotation(th, 4, 'Z') @ Matrix.Translation(R_) @ Matrix.Rotation(ro, 4, (F_ - R_).normalized()) @ Matrix.Translation(-R_)
        for i, w_ in enumerate(WHEELS): w_.rotation_euler = (0, th * Rr / .205, st if i == 0 else 0)
        P = Vector((LOT + Rr * math.sin(th), -Rr * math.cos(th), 0)); H_ = Vector((math.cos(th + .55), math.sin(th + .55), 0)); L2 = Vector((-math.sin(th), math.cos(th), 0)); look(P + H_ * 6.0 + L2 * .6 + Vector((0, 0, .62)), P + Vector((.9 * math.cos(th), .9 * math.sin(th), .92)), 32, 4, P + H_ * .8 + Vector((0, 0, .7)))
    elif n == 10:  # it drives out of the story we know
        x = -10 + 5.6 * v; drive(x, 1.5); look((x - 3.4 - .5 * v, .5 - .1 * v, .95 + .16 * v), (x + .3, 1.4, .98), 32, 3.5, (x - 1.2, 1.5, .9))
    elif 11 <= n <= 14:
        SCO.location = (IX, 0, 0); ILO = n == 14; RE.location = AX.location = BED.location = (0, 0, 0)
        if n == 11: look((IX + lerp(3.5, 2.7, e), lerp(-4.2, -3.1, e), lerp(1.5, 1.0, e)), (IX + .3, .2, lerp(1.35, .75, e)), 30, 4, (IX + .4, 0, .6))
        elif n == 12: k = ramp(t, 39.55, 1.3); RE.location = (-2.3 * k, 0, .10 * math.sin(math.pi * min(1, k * 1.2)) if k < .83 else 0); WR.rotation_euler.y = -2.3 * k / .205; look((IX + lerp(1.2, .55, e), lerp(-3.7, -3.35, e), 1.0), (IX + lerp(.36, .28, e), 0, .60), 33, 4, (IX + .4, -.2, .6))
        elif n == 13:
            k = ramp(t, 42.0, .95); AX.location.x = -3.2 * (1 - k); [setattr(w_.rotation_euler, 'y', -3.2 * (1 - k) / .205) for w_ in (WL, WRR)]; q = min(1, max(0, (t - 43.55) / .5)); BED.location.z = 1.9 * (1 - q) ** 2 + .03 * math.exp(-max(0, t - 44.05) * 7) * abs(math.sin((t - 44.05) * 22)) * (t > 44.05); vis(BED, t > 43.5); vis(ILOAD, False)
            look((IX + lerp(-.6, -2.0, e), lerp(-4.5, -4.3, e), lerp(1.2, 1.55, e)), (IX - .03, 0, .58), 32, 4, (IX - .2, -.4, .5))
        else: vis(ILOAD, True); an = lerp(-.55, -.20, sm(v / 1.6)); look((IX + .05 + 3.9 * math.cos(an), 3.9 * math.sin(an), lerp(1.7, 2.0, e)), (IX + .08, 0, .52), 33, 5, (IX + .3, -.1, .5))
        if n == 14 and t > 45.7: info['w'] = 1
    elif n == 15:  # the picture on a desk
        look((DX + .02, DY - lerp(.30, .16, e), .75 + lerp(.98, .70, e)), (DX, DY + lerp(.0, .045, e), .75), 38, 3.2, (DX, DY, .755))
    elif n in (16, 17):   # crates out, seat in, canopy on
        drive(-24, 1.5); who(False, False); k = ramp(t, 53.75, .55); vis(LOAD, k < .99); LOAD.location = (-1.6 * k * k, 0, 2.4 * k ** 1.4); q = ramp(t, 54.25, .5) if n == 16 else 1; RSEAT.location.z = 1.8 * (1 - q) ** 2; vis(RSEAT, q > .02); LOAD.rotation_euler.y = -.5 * k
        cd = ramp(t, 56.0, .75) if n == 17 else 0; CAN.location.z = 1.7 * (1 - cd) ** 1.6; vis(CAN, n == 17)
        if n == 16: look((-24 + lerp(-.55, -.35, e), lerp(-1.9, -1.55, e), lerp(1.75, 1.65, e)), (-24 - .55, 1.5, .78), 31, 4, (-24.6, 1.2, .7))
        else: an = lerp(-1.0, -.62, e); look((-24 + 4.9 * math.cos(an), 1.5 + 4.9 * math.sin(an), lerp(1.35, 1.0, e)), (-24, 1.5, lerp(1.25, 1.02, e)), 33, 4, (-23.6, 1.3, .9))
    elif n == 18:  # you sit where the crates sat
        old = t >= 60.35; x = -36 + 3.6 * v; drive(x, 1.5); vis(LOAD, old); LOAD.location = (0, 0, 0); LOAD.rotation_euler.y = 0; vis(RSEAT, not old); look((x + lerp(.35, -.1, e), lerp(-1.35, -.95, e), 1.24), (x - .66, 1.5, .90), 31, 3.5, (x - .7, 1.2, .9)); fill((x - .1, .5, 1.3), (x - .85, 1.5, .7), 6, .5)
    elif n == 19:  # the handlebar today, the scooter's handlebar, and today's again
        if 63.50 <= t < 64.45:
            vis(SCO, True); vis(RE, True); vis(AX, False); vis(BED, False); w_ = (t - 63.5) / .95; SCO.location = (IX, 0, 0); RE.location = (0, 0, 0); look((IX + .66 - .50 - .72 + .06 * w_, -.62, 1.80), (IX + .66, -.02, 1.0), 33, 3.5, (IX + .66, 0, 1.03)); info['sco'] = 1
        else: vis(CAN, False); x = -14 + 3.6 * v; drive(x, 1.5); w_ = e; look((x - lerp(.72, .52, w_), 1.5 - lerp(.70, .52, w_), lerp(1.86, 1.66, w_)), (x + .50, 1.5 - .02, 1.02), lerp(31, 35, w_), 3.5, (x + .5, 1.5, 1.03)); ws.hide_render = True; fill((x - .25, .75, 2.15), (x + .55, 1.5, .95), 55, .5)
    return info
def anchors(info):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); mw = lambda e: e.matrix_world.translation; P = dict(w1=mw(WHEELS[0]), w2=mw(WHEELS[1]), w3=mw(WHEELS[2]), s1=mw(WF), s2=mw(WL), s3=mw(WRR), auto=AUTO.matrix_world @ Vector((0, 0, 1.8)), car=CAR.matrix_world @ Vector((0, 0, 1.5)), hb=AUTO.matrix_world @ Vector((.55, -.3, 1.03)))
    out = {k: [round(q, 4) for q in ((lambda v: (v.x, 1 - v.y, v.z))(wv(sc, cam, p)))] for k, p in P.items()}; out.update(info); return out
if __name__ == '__main__':
    import time
    L_ = [int(x) for x in os.environ['LIST'].split(',')] if os.environ.get('LIST') else range(F0, F1 + 1, ST)
    for f in L_:
        j = os.path.join(OUT, 'a%05d.json' % f)
        if os.path.exists(j) and not os.environ.get('FORCE'): continue
        t0 = time.time(); inf = state(f / FPS); sc.render.filepath = os.path.join(OUT, 'f%05d.jpg' % f); bpy.ops.render.render(write_still=True); json.dump(anchors(inf), open(j, 'w')); print('frame', f, round(time.time() - t0, 1), flush=True)
