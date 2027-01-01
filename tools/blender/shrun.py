# shrun: the command line of a story film (shots | still | sheet | render | cover), shared from Part 3 on. Frames already on disk are skipped; .lock files let several processes share one folder.
import sys, os, time, traceback, bpy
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
    if c == 'render':
        new = True; st = int(sys.argv[3]) if len(sys.argv) > 3 else 1; fd = os.environ.get('FDIR', os.path.join(OUT, 'frames')); os.makedirs(fd, exist_ok=True)
        for i in G['parse'](sys.argv[2]):
            for f in range(round(SH[i][0] * FPS), min(round(end(i) * FPS), FR) if i + 1 < len(SH) else FR, st):
                fn = os.path.join(fd, 'f%05d.jpg' % f)
                if os.path.exists(fn): continue
                try: os.close(os.open(fn + '.lock', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
                b = time.time(); new and frame(f); new = False; frame(f); sc.render.filepath = fn + '.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(fn + '.tmp.jpg', fn); os.remove(fn + '.lock'); print('FRAME', f, 'shot', i, round(time.time() - b, 1), 's', flush=True)
