# The Boy With No Shadow EP1, finishing pass: upscale to 1080x1920, impact flashes and zoom blur, word captions (one to three words, key word coloured), cards.
# python3 tools/blender/shpost.py [src] [dst] [stride]   (EP=2 for Part 2; SER=nine EP=1 for Nine People)
import sys, os, json, math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); EP = os.environ.get('EP', '1'); SER = os.environ.get('SER', 'shadow'); B = os.path.join(ROOT, 'build', SER + ('' if EP == '1' and SER == 'shadow' else EP)); OLD1 = EP == '1' and SER == 'shadow'
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, 'frames'); dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(B, 'final'); st = int(sys.argv[3]) if len(sys.argv) > 3 else 1
TM = json.load(open(os.path.join(B, 'timing.json'))); L = TM['lines']; DUR = TM['dur']; FPS = 24; W, H = 1080, 1920; S_ = lambda i: L[i]['s']; E_ = lambda i: L[i]['e']
F = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', s); NAVY = (16, 14, 38); WHITE = (255, 255, 255); CX = 500
C = dict(teal=(74, 240, 220), orange=(255, 160, 50), violet=(200, 150, 255), amber=(255, 200, 60), red=(255, 96, 88), warm=(255, 214, 140))
KEY = {'wolf': 'teal', 'train': 'teal', "nora's": 'teal', 'bear': 'orange', 'bridge': 'orange', "otto's": 'orange', 'dragon': 'violet', 'dax': 'violet', "dax's": 'violet', 'shadow': 'amber', 'twelve': 'amber', 'fights': 'amber', 'nothing': 'red', 'light': 'amber', 'lights': 'amber', 'laughed': 'red', 'wick': 'warm', 'lamps': 'warm', 'lantern': 'warm', 'grabbing': 'orange', "can't": 'red', 'move': 'red', "didn't": 'amber', 'out': 'amber', 'ring': 'amber', 'final': 'violet', 'empty': 'red', 'hid': 'violet', 'missing': 'amber', 'big': 'amber', 'dark': 'violet', 'first': 'amber', 'second': 'amber', 'never': 'red', 'ground': 'amber'}
# what changes per episode (EP=2 -> shadow02_post.py overrides these)
SKIP = {25}; SHOUT = (0, 45); LINECOL = {}; BLACK = [(E_(0) + .1, 2.079)] if OLD1 else []; ZOOM = [(S_(5) - .05, S_(6) - .05, .018)] if OLD1 else []; ENDAT = DUR - 1.35; ENDCARD = 'END OF PART 1'; TITLE = 'THE BOY WHO BROKE THE NIGHT'; CARDS = IMP = None; WHO = {'M': WHITE, 'D': (226, 200, 255), 'W': (255, 226, 170), 'S': (255, 170, 60)}
if not OLD1: import importlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); _m = importlib.import_module('%s%02d_post' % (SER, int(EP))); _c = _m.config(S_, E_, DUR, C, WHITE); KEY.update(_c.pop('KEY', {})); globals().update(_c)
PIX = globals().get('PIX')      # optional: a picture effect of this part, PIX(image, t) -> image (an old television switching off)
# caption groups: up to 3 words / 15 letters, new group after punctuation
G = []
for l in L:
    if l['i'] in SKIP: continue            # EP1: "Then came the Shadow Games" is a card
    g = []
    def flush():
        if g: G.append(dict(who=l['who'], w=[x[0] for x in g], s=g[0][1], e=g[-1][2], end=l['e'], ln=l['i'])); g.clear()
    for w in l['words']:
        if g and (len(g) >= 3 or sum(len(x[0]) + 1 for x in g) + len(w[0]) > 15): flush()
        g.append(w)
        if re.search(r'[.,!?]$', w[0]): flush()
    flush()
for a, b in zip(G, G[1:] + [None]): a['e'] = min(b['s'] if b else 1e9, max(a['e'], a['end'] if (not b or b['ln'] != a['ln']) else a['e']) + .22) if not (b and b['ln'] == a['ln']) else b['s']
def textimg(words, cols, size, stroke):
    f = F(size); sp = f.getlength(' ') * .9; ws = [f.getlength(w) for w in words]; rows = [[]]; x = 0; mw = 830
    for w, k, c in zip(words, ws, cols):
        if rows[-1] and x + k > mw: rows.append([]); x = 0
        rows[-1].append((w, k, c)); x += k + sp
    lh = int(size * 1.08); w = int(max(sum(k for _, k, _ in r) + sp * (len(r) - 1) for r in rows)) + 60; im = Image.new('RGBA', (w, lh * len(rows) + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for q in range(2):
        for j, r in enumerate(rows):
            x = (w - sum(k for _, k, _ in r) - sp * (len(r) - 1)) / 2
            for (t, k, c) in r: d.text((x, 30 + j * lh + (7 if q == 0 else 0)), t, font=f, fill=NAVY if q == 0 else c, stroke_width=stroke, stroke_fill=NAVY); x += k + sp
    return im
CACHE = {}
def paste(im, key, make, cx, cy, sc=1., a=1.):
    if a <= .01: return
    if key not in CACHE: CACHE[key] = make()
    t = CACHE[key]
    if abs(sc - 1) > .004: t = t.resize((max(1, int(t.width * sc)), max(1, int(t.height * sc))), Image.LANCZOS)
    if a < 1: t = t.copy(); t.putalpha(t.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(t, (max(0, int(cx - t.width / 2)), max(0, int(cy - t.height / 2))))
pop = lambda u: 1 if u >= 1 else .72 + .28 * (1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2)
def caption(im, t):
    if any(a < t < b for a, b in BLACK): return          # nothing on a black cut
    for k, g in enumerate(G):
        if g['s'] - .02 <= t < g['e']:
            shout = g['ln'] in SHOUT; base = C[LINECOL[g['ln']]] if g['ln'] in LINECOL else WHO[g['who']]; ws = [w.upper() if shout else w for w in g['w']]; cols = [C['red'] if shout else C.get(KEY.get(re.sub(r"[^a-z']", '', w.lower()), ''), base) for w in g['w']]
            jx = 5 * math.sin(t * 90) if shout else 0; paste(im, ('g', k), lambda: textimg(ws, cols, 122 if shout else 106, 14), CX + jx, 1345, pop((t - g['s'] + .02) / .12)); return
if CARDS is None: CARDS = [('ONE WEEK EARLIER', 2.14, 3.62, 620, 122, WHITE), ('THE SHADOW GAMES', S_(25) - .02, S_(26) - .12, 560, 124, C['amber']), ('FIGHT 1', S_(29) - .04, S_(31) + .9, 345, 92, C['teal']), ('FIGHT 2', S_(32) - .04, S_(34) + .9, 345, 92, C['orange']), ('THE FINAL', S_(35) - .04, S_(36) - .08, 345, 100, C['violet'])]
def cards(im, t):
    for i, (tx, a, b, y, sz, col) in enumerate(CARDS):
        if a <= t < b: paste(im, ('c', i), lambda: textimg(tx.split(), [col] * 9, sz, 15), CX, y, pop((t - a) / .16) * (1 + .02 * (t - a)), min(1, (b - t) / .12))
    a = ENDAT
    if t > a: paste(im, 'e1', lambda: textimg(ENDCARD.split(), [WHITE] * 9, 104, 15), CX, 1290, pop((t - a) / .16)); paste(im, 'e2', lambda: textimg(TITLE.split(), [C['amber']] * 9, 50, 9), CX, 1400, 1, min(1, (t - a - .15) / .2))
# impacts: (time, flash strength, zoom blur strength)
if IMP is None: IMP = [(1.21, .35, .02), (2.08, .9, .02), (S_(2) + 1.45, .0, .03), (S_(3) - .05 + .62, .85, .07), (S_(4) - .05, .45, .03), (S_(6) - .05, .45, .03), (S_(7) - .05 + .34, .25, .04), (S_(8) - .05, .3, .02), (S_(9) + .75, .2, .04), (S_(21) - .05 + .62, .2, .02), (S_(25) - .05, .5, .03), (S_(26) - .05 + .72, .25, .04), (S_(29) - .05, .35, .03), (S_(30) + .15, .15, .04), (S_(31) - .05 + .34, .6, .06), (S_(32) - .05, .35, .02), (S_(32) + .45, .3, .05), (S_(34) - .05 + .34, .6, .06), (S_(35) - .05, .6, .03), (S_(38) - .05 + .62, .75, .06), (S_(39) - .05 + .36, .7, .05), (S_(45) - .1, .3, .03), (S_(47) - .1 + .8, .45, .06)]
yy, xx = np.mgrid[0:H, 0:W]; rr = np.sqrt(((xx - W / 2) / (W * .64)) ** 2 + ((yy - H / 2) / (H * .64)) ** 2); VIG = np.clip(1 - .26 * np.clip(rr - .5, 0, 1) ** 1.6, 0, 1).astype(np.float32)[:, :, None]
def zoomblur(im, k):
    small = im.resize((W // 2, H // 2), Image.BILINEAR); acc = np.zeros((H // 2, W // 2, 3), np.float32); n = 9
    for i in range(n): z = 1 + k * i / (n - 1) * 1.6; w, h = W / 2 / z, H / 2 / z; acc += np.asarray(small.transform((W // 2, H // 2), Image.EXTENT, ((W / 2 - w) / 2, (H / 2 - h) * .42, (W / 2 + w) / 2, (H / 2 - h) * .42 + h), Image.BILINEAR), np.float32)
    return Image.fromarray((acc / n).astype(np.uint8)).resize((W, H), Image.BILINEAR)
def process(f):
    fn = os.path.join(src, 'f%05d.jpg' % f); out = os.path.join(dst, 'f%05d.jpg' % f)
    if not os.path.exists(fn) or (os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(fn)): return 0    # a frame that was rendered again is finished again
    t = f / FPS; im = Image.open(fn).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.8, 60, 2)); fl = zb = 0.
    for (t0, a, z) in IMP:
        d = t - t0
        if -.001 <= d < .5: fl = max(fl, a * math.exp(-d * 16)); zb = max(zb, z * math.exp(-d * 9))
    for (z0, z1, zk) in ZOOM:
        if z0 <= t < z1: zb = max(zb, zk)     # speed (EP1: the train shot)
    if PIX: im = PIX(im, t)
    if zb > .004: im = Image.blend(im, zoomblur(im, zb), min(.85, zb * 26))
    a = np.asarray(im, np.float32) * VIG; g = np.random.default_rng(f).standard_normal((H // 2, W // 2)).astype(np.float32); a += np.kron(g, np.ones((2, 2), np.float32))[:, :, None] * 1.9
    if fl > .01: a = a + (255 - a) * min(1, fl)
    if any(q0 < t < q1 for q0, q1 in BLACK): a *= 0
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA'); caption(im, t); cards(im, t); im.convert('RGB').save(out, quality=94); return 1
if __name__ == '__main__':
    from multiprocessing import Pool
    os.makedirs(dst, exist_ok=True); N = int(math.ceil(DUR * FPS))
    with Pool(int(os.environ.get('NP', 4))) as p: print('post', sum(p.map(process, range(0, N, st), chunksize=6)), 'new frames ->', dst)
