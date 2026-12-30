# അകത്ത് EP1 post: upscale the Cycles frames 540x960 -> 1080x1920, light sharpen, bloom, vignette, fine grain,
# and the on-screen cards and part labels (no narration captions: house rule). Labels follow the 3D anchors a%05d.json.
# python3 tools/blender/inside01_post.py [src_dir] [dst_dir] [workers]
import sys, os, json, math
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
B = os.path.join(ROOT, 'build', 'inside01')
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, 'frames'); dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(B, 'final')
NW = int(sys.argv[3]) if len(sys.argv) > 3 else 3
os.makedirs(dst, exist_ok=True); FPS = 24; W, H = 1080, 1920
FT = os.path.join(ROOT, 'assets', 'fonts_ttf'); INT = '/usr/share/fonts/opentype/inter/'
RQ = ImageFont.Layout.RAQM
ml = lambda n: ImageFont.truetype(os.path.join(FT, 'baloo-chettan-2-800-full.ttf'), n, layout_engine=RQ)
la = lambda n, w='Black': ImageFont.truetype(INT + f'Inter-{w}.otf', n)
GOLD = (255, 200, 60); NAVY = (14, 22, 40); WHITE = (255, 255, 255); STEAM = (150, 205, 255); HOT = (255, 120, 60)
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u)))
def win(t, a, b, f=.3): return min(sm((t - a) / f), 1 - sm((t - b + f) / f))
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
VIG = np.clip(1 - .42 * np.clip(r - .42, 0, 1) ** 1.5, 0, 1)[:, :, None].astype(np.float32)
RNG = np.random.default_rng(3); GRAIN = [RNG.normal(0, 1, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]

def layer(): L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)
def put(im, L, a, dy=0):
    if a <= 0: return
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(L, (0, int(dy)))

def pill(d, x, y, text, font, bg, fg, pad=30, h=None, anchor='l'):
    tw = d.textlength(text, font=font); hh = h or int(font.size * 1.55)
    x0 = x if anchor == 'l' else x - (tw + 2 * pad) / 2
    d.rounded_rectangle([x0 + 5, y + 7, x0 + tw + 2 * pad + 5, y + hh + 7], hh // 2, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y, x0 + tw + 2 * pad, y + hh], hh // 2, fill=bg)
    d.text((x0 + pad, y + hh / 2), text, font=font, fill=fg, anchor='lm'); return x0, x0 + tw + 2 * pad

def label(im, a, anc, text, sub=None, side=1, col=GOLD, lift=150):
    """Leader line from a 3D anchor to a label card. side=1 card to the left of the anchor (keeps the right 140 px clear)."""
    if a <= 0 or anc is None or anc[2] <= 0: return
    L, d = layer(); ax, ay = anc[0] * W, anc[1] * H
    f = ml(46); fs = la(26, 'ExtraBold'); tw = max(d.textlength(text, font=f), d.textlength(sub or '', font=fs)) + 56
    cy = max(250, min(H - 520, ay - lift)); cx = ax - 120 - tw if side == 1 else ax + 120
    cx = max(40, min(W - 160 - tw, cx)); hh = 92 + (34 if sub else 0)
    ex = cx + tw if side == 1 else cx; ey = cy + hh / 2
    d.line([(ax, ay), (ex, ey)], fill=WHITE + (235,), width=4)
    d.ellipse([ax - 11, ay - 11, ax + 11, ay + 11], fill=col, outline=WHITE, width=4)
    d.rounded_rectangle([cx + 5, cy + 7, cx + tw + 5, cy + hh + 7], 22, fill=(0, 0, 0, 100))
    d.rounded_rectangle([cx, cy, cx + tw, cy + hh], 22, fill=NAVY + (232,), outline=col + (255,), width=3)
    d.text((cx + 28, cy + 46), text, font=f, fill=WHITE, anchor='lm')
    if sub: d.text((cx + 28, cy + 100), sub, font=fs, fill=col, anchor='lm')
    put(im, L, a, (1 - a) * 16)

def readout(im, a, val, unit, cap, col, y=262, x=60, scale=1.):
    """Big temperature / pressure number card, top-left."""
    if a <= 0: return
    L, d = layer(); fb = la(int(132 * scale)); fc = ml(40); w_ = d.textlength(val, font=fb) + d.textlength(unit, font=la(int(64 * scale))) + 80
    w_ = max(w_, d.textlength(cap, font=fc) + 70); h_ = int(150 * scale) + 70
    d.rounded_rectangle([x + 6, y + 8, x + w_ + 6, y + h_ + 8], 30, fill=(0, 0, 0, 100)); d.rounded_rectangle([x, y, x + w_, y + h_], 30, fill=NAVY + (230,))
    d.text((x + 36, y + 30), cap, font=fc, fill=(190, 205, 230), anchor='lt')
    vx = x + 34; d.text((vx, y + h_ - 18), val, font=fb, fill=col, anchor='ls'); d.text((vx + d.textlength(val, font=fb) + 8, y + h_ - 30), unit, font=la(int(64 * scale)), fill=col, anchor='ls')
    put(im, L, a, (1 - a) * -24)

def temp(t):  # the water temperature story
    if t < 21.7: return 100
    return 100 + 20 * sm((t - 21.9) / 3.0)

def overlay(im, t, A):
    # 0-3 s hook card (bright, big number) and series tag
    a = 1 - sm((t - 5.4) / .4)
    if a > 0:
        L, d = layer(); pill(d, W / 2, 270, 'അകത്ത് · EP 1', ml(44), GOLD + (255,), NAVY, anchor='c')
        f = la(250); d.text((W / 2 + 6, 640 + 10), '100°C', font=f, fill=(0, 0, 0, 120), anchor='mm'); d.text((W / 2, 640), '100°C', font=f, fill=WHITE, anchor='mm', stroke_width=10, stroke_fill=NAVY)
        d.text((W / 2, 820), 'കടക്കില്ല!', font=ml(110), fill=GOLD, anchor='mm', stroke_width=10, stroke_fill=NAVY)
        put(im, L, a)
    label(im, win(t, .6, 5.4), A.get('whistle'), 'ഈ ചെറിയ ഭാരം', 'VENT WEIGHT', lift=-260)
    a = win(t, 5.7, 8.8)
    if a > 0:
        L, d = layer(); d.text((W / 2, 330), '2× സമയം', font=ml(120), fill=WHITE, anchor='mm', stroke_width=10, stroke_fill=NAVY)
        d.text((W / 2, 432), 'ചോറ് വേവാൻ', font=ml(56), fill=GOLD, anchor='mm', stroke_width=8, stroke_fill=NAVY); put(im, L, a, (1 - a) * 20)
    # open pot at 100 °C, then sealed: the number climbs to 120
    readout(im, win(t, 9.4, 14.3), '100', '°C', 'തുറന്ന പാത്രം · OPEN POT', WHITE)
    label(im, win(t, 12.5, 14.4), A.get('flame'), 'തീ കൂട്ടിയാലും', '+FIRE = SAME 100°C', side=1, col=STEAM, lift=60)
    label(im, win(t, 15.4, 20.6), A.get('gasket'), 'റബ്ബർ ഗാസ്കറ്റ്', 'SEALS EVERY GAP', side=1, col=HOT, lift=260)
    tv = temp(t); hot = sm((tv - 100) / 20); col = tuple(int(WHITE[i] + (HOT[i] - WHITE[i]) * hot) for i in range(3))
    readout(im, win(t, 20.0, 27.0), f'{tv:.0f}', '°C', 'അടച്ച കുക്കർ · SEALED', col)
    a = win(t, 21.7, 27.0)
    if a > 0:
        L, d = layer(); pill(d, 60, 520, f'+{min(1., max(0., (t - 21.9) / 3.0)):.1f} bar  മർദം', ml(40), (255, 255, 255, 235), NAVY); put(im, L, a)
    label(im, win(t, 29.1, 36.6), A.get('whistle'), 'വിസിൽ = വെയ്റ്റ് വാൽവ്', 'LIFTS AT ~1 BAR · KEEPS 120°C', side=1, col=STEAM, lift=-120)
    # 1679
    a = win(t, 43.6, 48.4)
    if a > 0:
        L, d = layer(); d.text((W / 2, 400), '1679', font=la(210), fill=GOLD, anchor='mm', stroke_width=10, stroke_fill=NAVY)
        d.text((W / 2, 530), 'DENIS PAPIN · LONDON', font=la(44, 'ExtraBold'), fill=WHITE, anchor='mm', stroke_width=6, stroke_fill=NAVY); put(im, L, a, (1 - a) * 24)
    label(im, win(t, 48.5, 52.6), A.get('digester'), 'ആവിപ്പാത്രം', "PAPIN'S STEAM DIGESTER", side=1, col=GOLD, lift=420)
    label(im, win(t, 55.6, 61.6), A.get('valve'), 'സേഫ്റ്റി വാൽവ്', 'THE FIRST ONE', side=1, col=HOT, lift=320)
    a = win(t, 59.4, 62.1)
    if a > 0:
        L, d = layer(); d.text((W / 2, 1290), 'ആവി എഞ്ചിൻ', font=ml(96), fill=WHITE, anchor='mm', stroke_width=10, stroke_fill=NAVY)
        pill(d, W / 2, 1370, "PAPIN'S STEAM ENGINE IDEA · 1690", la(34, 'ExtraBold'), STEAM + (255,), NAVY, anchor='c'); put(im, L, a, (1 - a) * 20)
    # callback end card
    a = sm((t - 66.2) / .5)
    if a > 0:
        L, d = layer(); d.text((W / 2, 400), '1679 — നിങ്ങളുടെ അടുക്കള', font=ml(52), fill=WHITE, anchor='mm', stroke_width=8, stroke_fill=NAVY)
        pill(d, W / 2, 470, 'അകത്ത് · INSIDE', ml(44), GOLD + (255,), NAVY, anchor='c'); put(im, L, a)

def anchors(f):
    for g in (f, f - 1, f + 1):
        p = os.path.join(src, 'a%05d.json' % g)
        if os.path.exists(p): return json.load(open(p))
    return {}

def process(f):
    fn = os.path.join(src, 'f%05d.jpg' % f); out = os.path.join(dst, 'f%05d.jpg' % f)
    if not os.path.exists(fn) or (os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(fn) and not os.environ.get('FORCE')): return
    im = Image.open(fn).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    a = np.asarray(im, np.float32) / 255
    # bloom: blur of the bright parts
    br = np.clip(a - .72, 0, 1); bl = np.asarray(Image.fromarray((br * 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR), np.float32) / 255
    a = a + .55 * bl
    g = GRAIN[f % 6]; g = np.asarray(Image.fromarray(g).resize((W, H), Image.BILINEAR), np.float32)[:, :, None]
    a = np.clip(a * VIG + g * .012, 0, 1)
    im = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
    overlay(im, f / FPS, anchors(f)); im.convert('RGB').save(out, quality=94)

if __name__ == '__main__':
    fs = sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    if len(sys.argv) > 4: fs = [int(x) for x in sys.argv[4].split(',')]
    with Pool(NW) as p: p.map(process, fs, chunksize=8)
    print('post done', len(fs))
