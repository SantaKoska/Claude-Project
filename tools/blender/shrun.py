# shrun: the command line of a story film (shots | still | sheet | sticky | render | cover), shared from Part 3 on. Frames already on disk are skipped; .lock files let several processes share one folder.
import sys, os, time, traceback, bpy
def _state(sc):
    """everything in the picture that a shot can set, as {name: value}: visible things, lights, poses, materials, sky, camera"""
    def val(v):
        try: return tuple(round(float(x), 3) for x in v)
        except TypeError: pass
        try: return round(float(v), 3)
        except (TypeError, ValueError): return str(v) if isinstance(v, (str, bool)) else None
    def tree(k, nt, S, seen):
        if not nt or nt.name in seen: return
        seen.add(nt.name)
        for n in nt.nodes:
            for w, io in (('in', n.inputs), ('out', n.outputs)):
                for j, x in enumerate(io):
                    if hasattr(x, 'default_value') and not (w == 'in' and x.is_linked): S[f'{k} {nt.name}/{n.name}.{w}{j}'] = val(x.default_value)
            if getattr(n, 'node_tree', None): tree('group', n.node_tree, S, seen)
    S, seen, hid = {}, set(), set()
    def walk(c):
        for o in c.objects: o.name in hid or vis.append(o)
        for q in c.children: q.hide_render or walk(q)
    vis = []; walk(sc.collection)
    for o in vis:
        if o.hide_render: continue
        m = o.matrix_world
        if min(abs(x) for x in m.to_scale()) < .002: continue      # scaled away: not in the picture
        S['place ' + o.name] = tuple(round(x, 2) for r in m for x in r); S['colour ' + o.name] = val(o.color)
        if o.type == 'LIGHT': S['lamp ' + o.name] = (val(o.data.energy), val(o.data.color), val(getattr(o.data, 'size', 0)))
        if o.type == 'ARMATURE': S['pose ' + o.name] = tuple(round(x, 2) for b in o.pose.bones for r in b.matrix for x in r)
        if o.type == 'MESH' and o.data.shape_keys: S['keys ' + o.name] = tuple(round(k.value, 2) for k in o.data.shape_keys.key_blocks)
        for s in o.material_slots: s.material and s.material.use_nodes and tree('material', s.material.node_tree, S, seen)
    sc.world and tree('sky', sc.world.node_tree, S, seen); S['sky'] = sc.world and sc.world.name; c = sc.camera.data; S['camera'] = (round(c.lens, 2), c.dof.use_dof and (round(c.dof.focus_distance, 2), round(c.dof.aperture_fstop, 2))); S['exposure'] = round(sc.view_settings.exposure, 3)
    return S
def run(G):
    SH, DUR, FR, FPS, sc, OUT = (G[k] for k in ('SH', 'DUR', 'FR', 'FPS', 'sc', 'OUT')); frame, clear = G['frame'], G['clear']; c = sys.argv[1]; end = lambda i: SH[i + 1][0] if i + 1 < len(SH) else DUR
    def shoot(p): sc.render.filepath = os.path.abspath(p); bpy.ops.render.render(write_still=True)
    if c == 'shots':
        for i, (s, f) in enumerate(SH): print(i, round(s, 2), round(end(i) - s, 2), f.__name__)
        d = sorted(end(i) - s for i, (s, f) in enumerate(SH)); print('shots', len(SH), 'median', round(d[len(d) // 2], 2), 'longest', round(d[-1], 2), 'shortest', round(d[0], 2), 'frames', FR, 'dur', DUR)
    if c == 'cover': clear(); G[sys.argv[3] if len(sys.argv) > 3 else 'cover_shot'](); shoot(sys.argv[2])
    if c == 'still': [frame(round(float(sys.argv[2]) * FPS)) for _ in (0, 1)]; shoot(sys.argv[3])   # twice: lights made on the first pass are only treated right (glass reflections) on the second
    if c == 'sheet':
        os.makedirs(sys.argv[3], exist_ok=True)
        for i in G['parse'](sys.argv[2]):
            for u in [float(x) for x in sys.argv[4].split(',')]:
                a = time.time()
                try: frame(min(FR - 1, round((SH[i][0] + (end(i) - SH[i][0] - .05) * u) * FPS)))
                except Exception: print('ERR', i, SH[i][1].__name__, traceback.format_exc()[-600:].replace('\n', ' | '), flush=True); break
                b = time.time(); shoot(os.path.join(sys.argv[3], 's%02d_%02d.jpg' % (i, u * 100))); print('SHEET', i, SH[i][1].__name__, u, 'set', round(b - a, 1), 'render', round(time.time() - b, 1), flush=True)
    if c == 'sticky':      # does a shot look the same whatever was drawn before it? (two processes draw a film in different orders) sticky [u,u] : lists everything that keeps a value from another shot
        import random
        us = [float(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '.06,.5,.94').split(',')]; J = [(i, u) for i in range(len(SH)) for u in us]; first = {}; bad = {}; R = random.Random(4); a = J[:]; b = J[::-1]; r = J[:]; R.shuffle(r)
        for nm, order in (('in order', a), ('backwards', b), ('shuffled', r)):
            for i, u in order:
                f = min(FR - 1, round((SH[i][0] + (end(i) - SH[i][0] - .05) * u) * FPS)); frame(f); frame(f); S = _state(sc); O = first.setdefault((i, u), S)
                for k in S.keys() | O.keys():
                    if k.split()[0] in ('material', 'group', 'sky') and (k not in S or k not in O): O.setdefault(k, S.get(k)); continue      # a node that is only made when it is first needed
                    if S.get(k) != O.get(k): bad.setdefault(k, {}).setdefault(SH[i][1].__name__, (u, O.get(k), S.get(k)))
            print(nm, 'done', flush=True)
        for k in sorted(bad): print('STICKY', k, '|', ', '.join(f'{n} {u}' for n, (u, x, y) in list(bad[k].items())[:9]), '|', str(list(bad[k].values())[0][1:])[:150])
        print(len(SH), 'shots;', f'{len(bad)} THINGS KEEP A VALUE FROM ANOTHER SHOT' if bad else 'every shot is the same in any order')
    if c == 'render':
        new = True; st = int(sys.argv[3]) if len(sys.argv) > 3 else 1; fd = os.environ.get('FDIR', os.path.join(OUT, 'frames')); os.makedirs(fd, exist_ok=True)
        for i in G['parse'](sys.argv[2]):
            for f in range(round(SH[i][0] * FPS), min(round(end(i) * FPS), FR) if i + 1 < len(SH) else FR, st):
                fn = os.path.join(fd, 'f%05d.jpg' % f)
                if os.path.exists(fn): continue
                try: os.close(os.open(fn + '.lock', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
                b = time.time(); new and frame(f); new = False; frame(f); sc.render.filepath = fn + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fn + '.tmp.jpg', fn); os.remove(fn + '.lock'); print('FRAME', f, 'shot', i, round(time.time() - b, 1), 's', flush=True)
