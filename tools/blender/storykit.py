# storykit: what every new Film by Rocky story starts from (people, lights, cameras, text, materials), without the museum of Nine People.
import os; os.environ.setdefault('NOPAINT', '1')
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nineworld as nw; from nineworld import *
globals().update({k: v for k, v in vars(nw).items() if not k.startswith('__')})
def load_story(story, n):
    """timing, words and loudness of one part (build/<story><n>); returns the names a part file needs"""
    out = os.path.join(ROOT, 'build', story + str(n)); tm = json.load(open(os.path.join(out, 'timing.json'))); w = wave.open(os.path.join(out, 'voice_cut.wav')); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    s1.TM, s1.LN, s1.DUR = tm, tm['lines'], tm['dur']; s1.FR = int(math.ceil(tm['dur'] * FPS)); s1.ENV = np.sqrt(np.convolve(a ** 2, np.ones(2400) / 2400, 'same'))[::480]; L = tm['lines']
    return dict(OUT=out, TM=tm, LN=L, DUR=tm['dur'], FR=s1.FR, S_=lambda i: L[i]['s'], E_=lambda i: L[i]['e'], W0=lambda i: max(0, L[i]['s'] - .05), WD=lambda i, k: L[i]['words'][k][1])
def parse(s):
    r = []
    for q in s.split(','): a, _, b = q.partition('-'); r += list(range(int(a), int(b or a) + 1))
    return r
def timeline(SH, DUR, clear):
    """SH = [(start, shot function)] -> the frame functions shrun.py needs"""
    SH = [(round(s * FPS) / FPS, f) for s, f in SH]
    for (a, f), (b, g) in zip(SH, SH[1:]): assert b > a, ('shots out of order', f.__name__, a, g.__name__, b)
    def shot_at(t): k = max(i for i in range(len(SH)) if SH[i][0] <= t + 1e-6); return k, SH[k][0], SH[k + 1][0] if k + 1 < len(SH) else DUR
    def frame(f): t = f / FPS; k, t0, t1 = shot_at(t); clear(); SH[k][1](t - t0, t1 - t0, t); bpy.context.view_layer.update(); return k
    return SH, shot_at, frame
PI = math.pi; X90 = PI / 2
def emit(name, v):      # glow strength of a material; nothing to do while it has not been made yet
    m = bpy.data.materials.get(name)
    if m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = v
def box(r, size, c, m, bev=.04, rot=(0, 0, 0), seg=2): return P(rbox('b', *size, bev, m, seg), r, c, rot)
def grp(name='grp'): return joint(name, None, (0, 0, 0))
def heart_pts(s=1., n=40): return [(s * .0625 * 16 * math.sin(a) ** 3, s * .0625 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, math.tau, n, endpoint=False) + PI / n]
def slab(pts, depth, bev, m, name='slab'):   # a flat shape with soft, round edges, standing upright (x, z), facing -y
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = depth; c.bevel_depth = bev; c.bevel_resolution = 3; s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for q, p in zip(s.points, pts): q.co = (p[0], p[1], 0, 1)
    s.use_cyclic_u = True; c.materials.append(m); o = bpy.data.objects.new(name, c); sc.collection.objects.link(o); o.rotation_euler = (X90, 0, 0); return o
def star_pts(R=1., r=.45, n=5): return [((R if i % 2 == 0 else r) * math.sin(i * PI / n), (R if i % 2 == 0 else r) * math.cos(i * PI / n)) for i in range(2 * n)]
def lie(k, x, y, z, rz=0., clip='Idle_Loop', t=0., pitch=-X90, **f):   # flat on the back: the head points to +y (rz turns it)
    k.place(x, y, z, 0); k.pose(clip, t); k.face(**({'look': (0, 0), 'mouth': 'closed', 'mood': 'calm', 'blink': 0} | f)); k.root.rotation_euler = Euler((pitch, 0, rz)); return k
# ---------------------------------------------------------------- hands that reach for things
def wv(k, d): z = k.root.rotation_euler.z; return rgt(z) * -d[0] + fwd(z) * d[1] + UP * d[2]      # kid's own directions (x to its left, y forward, z up) -> world
def reach(k, s, tgt, pole=(0, -.3, -1), w=1.):
    """bend one arm so that the hand (R or L) touches a point in the world; pole = where the elbow goes, in the kid's own directions"""
    bpy.context.view_layer.update(); M = k.cur.arm.matrix_world; c = k.cur; A = M @ c.bone('ua' + s).head; B = M @ c.bone('fa' + s).head; C = M @ c.bone('h' + s).tail; a = (B - A).length; b = (C - B).length; D = Vector(tgt) - A; d = max(.05, min(D.length, (a + b) * .999)); n = D.normalized(); p = wv(k, pole); p = (p - n * p.dot(n)).normalized(); x = max(-1, min(1, (a * a + d * d - b * b) / (2 * a * d))); E = A + n * (a * x) + p * (a * math.sqrt(1 - x * x)); I = k.cur.arm.matrix_world.to_3x3().inverted(); aim(k, 'ua' + s, I @ (E - A), w); aim(k, 'fa' + s, I @ (A + n * d - E), w); bpy.context.view_layer.update(); return hand(k, s)
def finger(k, s='R', d=(0, 1, 0), L=.22, world=None):
    """an index finger on the block hand, pointing along d (kid's own directions) or along a world direction"""
    o = need('finger_%s_%s' % (k.name, s), lambda: rbox('finger', .085 * k.root.scale.x / 1.9, .085 * k.root.scale.x / 1.9, 1., .03, k.skin if hasattr(k, 'skin') else mat('fs_' + k.name, CAST[k.name]['skin'], .5), 3)); v = Vector(world) if world is not None else wv(k, d); v.normalize(); p = hand(k, s); L = L * 1.9 * k.root.scale.x / 1.9; o.scale = (1, 1, L); o.location = p + v * (L * .5 - .06); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); return p + v * (L - .06)
def day(h, a=420, b=380, c=300): trio(h, a, b, c, '#fff0dc', '#a8c8ff', '#ffd8a0')
def night(h, a=150, b=300, c=160): trio(h, a, b, c, '#a8c0ff', '#6a90ff', '#ffc070')
def pan(a, b, u): return Vector(a).lerp(Vector(b), u)
