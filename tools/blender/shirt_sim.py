# a T-shirt sewn from two panels and hung by gravity (Blender cloth) -> build/split33/shirt.npz (v, f, neck loop). python3 tools/blender/shirt_sim.py [frames]
import bpy, bmesh, math, sys, os, numpy as np, random
from mathutils import Vector as V, geometry as G
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); NF = int(sys.argv[1]) if len(sys.argv) > 1 else 45
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; D = .15
def line(a, b): n = max(1, round(math.dist(a, b) / D)); return [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
def outline(dip):   # right half mirrored; tags: s = sewn, o = open
    half = [((0, 0), (3.05, 0), 'o'), ((3.05, 0), (2.95, 5.3), 's'), ((2.95, 5.3), (4.35, 4.55), 's'), ((4.35, 4.55), (5.05, 5.95), 'o'), ((5.05, 5.95), (3.05, 7.45), 's'), ((3.05, 7.45), (1.12, 7.95), 's')]
    P, K = [], []
    for a, b, k in half:
        q = line(a, b); P += q; K += [k] * len(q)
    n = 12; arc = [(1.12 * math.cos(t), 7.95 - dip * math.sin(t)) for t in [math.pi / 2 * i / n for i in range(n)]]; P += arc; K += ['n'] * n; P.append((0, 7.95 - dip)); K.append('n')
    L = [(-x, z) for x, z in P[1:-1]][::-1]; return P + L, K + K[1:-1][::-1]
def panel(dip):
    O, K = outline(dip); pts = [V(p) for p in O]; n = len(O); I = []; r = random.Random(1); inside = lambda x, z: sum(((O[i][1] > z) != (O[i - 1][1] > z)) and x < (O[i - 1][0] - O[i][0]) * (z - O[i][1]) / (O[i - 1][1] - O[i][1]) + O[i][0] for i in range(n)) % 2
    for j in range(int(8.2 / (D * .866)) + 1):
        for i in range(-40, 41):
            x, z = (i + .5 * (j % 2)) * D + r.uniform(-.012, .012), j * D * .866 + r.uniform(-.012, .012)
            if inside(x, z) and min(math.hypot(x - a, z - b) for a, b in O) > D * .62: I.append(V((x, z)))
    v, _, f, *_ = G.delaunay_2d_cdt(pts + I, [(i, (i + 1) % n) for i in range(n)], [], 1, 1e-5); return [tuple(p) for p in v], f, n, K, O
def dist(p, O): return min(math.hypot(p[0] - a, p[1] - b) for a, b in O)
bm = bmesh.new(); NK = []
for side, dip in ((-1, .95), (1, .30)):
    v, f, n, K, O = panel(dip); B = []
    for i, (x, z) in enumerate(v): d = dist((x, z), O); B.append(bm.verts.new((x, side * (.02 if i < n and K[i] == 's' else .10 + .55 * (1 - math.exp(-d * 1.1))), z)))
    for t in f: bm.faces.new([B[i] for i in (t if side < 0 else t[::-1])])
bmesh.ops.remove_doubles(bm, verts=[q for q in bm.verts if abs(q.co.y) < .03], dist=.045); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('shirt'); bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new('shirt', me); sc.collection.objects.link(ob)
g = ob.vertex_groups.new(name='pin'); g.add([v.index for v in me.vertices if v.co.z > 7.45 + .0 and 1.05 < abs(v.co.x) < 1.9 and abs(v.co.y) < .08], 1, 'REPLACE')
# the hanger the cloth rests on
cu = bpy.data.curves.new('h', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .17; sp = cu.splines.new('POLY'); hp = [(-3.0, 0, 6.95), (-2.2, 0, 7.28), (-1.1, 0, 7.66), (0, 0, 7.85), (1.1, 0, 7.66), (2.2, 0, 7.28), (3.0, 0, 6.95)]; sp.points.add(len(hp) - 1)
for q, p in zip(sp.points, hp): q.co = (*p, 1)
h = bpy.data.objects.new('hang', cu); sc.collection.objects.link(h); bpy.context.view_layer.objects.active = h; h.select_set(True); bpy.ops.object.convert(target='MESH'); h = bpy.context.object; h.modifiers.new('c', 'COLLISION'); h.collision.thickness_outer = .03
m = ob.modifiers.new('cloth', 'CLOTH'); s = m.settings; s.quality = 7; s.mass = .25; s.tension_stiffness = s.compression_stiffness = 18; s.shear_stiffness = 8; s.bending_stiffness = .35; s.air_damping = 2.5; s.vertex_group_mass = 'pin'; s.use_pressure = True; s.uniform_pressure_force = .10; m.collision_settings.use_self_collision = True; m.collision_settings.self_distance_min = .03; m.collision_settings.distance_min = .03; m.point_cache.frame_end = NF
for f in range(1, NF + 1): sc.frame_set(f)
ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.array([tuple(q.co) for q in ev.vertices]); F = np.array([tuple(p.vertices) for p in ev.polygons])
ec = {}
for a, b, c_ in F:
    for e in ((a, b), (b, c_), (c_, a)): k = tuple(sorted(e)); ec[k] = ec.get(k, 0) + 1
bd = [k for k, n in ec.items() if n == 1]; adj = {}
for a, b in bd: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
loops = []; seen = set()
for s0 in adj:
    if s0 in seen: continue
    L = [s0]; seen.add(s0)
    while True:
        nx = [q for q in adj[L[-1]] if q not in seen]
        if not nx: break
        L.append(nx[0]); seen.add(nx[0])
    loops.append(L)
loops.sort(key=lambda L: -v[L][:, 2].mean()); print('verts', len(v), 'faces', len(F), 'loops', [(len(L), v[L].mean(0).round(1).tolist()) for L in loops], 'bounds', v.min(0).round(2), v.max(0).round(2))
np.savez(os.path.join(R, 'build/split33/shirt.npz'), v=v, f=F, **{'l%d' % i: np.array(L) for i, L in enumerate(loops[:4])})
