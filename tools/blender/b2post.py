# Part 2 post: upscale the Cycles frames to 1080x1920, light sharpen, vignette, fine grain, and the on-screen cards
# (title card 0-3 s, the blade-weight counter, the NIGHT 4 chip, the end card). No subtitles (house rule).
# python3 tools/blender/b2post.py [src_dir] [dst_dir] [stride]
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
B = os.path.join(ROOT, 'build', 'blade02')
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, 'frames'); dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(B, 'final'); st = int(sys.argv[3]) if len(sys.argv) > 3 else 1
os.makedirs(dst, exist_ok=True)
TM = json.load(open(os.path.join(B, 'timing.json'))); LN = TM['lines']; DUR = TM['dur']; FPS = 24
ls = lambda i: LN[i][0]; le = lambda i: LN[i][1]
W, H = 1080, 1920
F = '/usr/share/fonts/opentype/inter/'
f_title = ImageFont.truetype(F + 'Inter-Black.otf', 100); f_sub = ImageFont.truetype(F + 'Inter-Black.otf', 36)
f_lab = ImageFont.truetype(F + 'Inter-ExtraBold.otf', 30); f_big = ImageFont.truetype(F + 'Inter-Black.otf', 92); f_tag = ImageFont.truetype(F + 'Inter-Black.otf', 34)
NAVY = (20, 33, 61); GOLD = (255, 216, 74)
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2); VIG = np.clip(1 - .38 * np.clip(r - .45, 0, 1) ** 1.6, 0, 1)[:, :, None]
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
def win(t, a, b, f=.3): return min(sm((t - a) / f), 1 - sm((t - b + f) / f))

def card_title(im, a, sub, y=420):
    if a <= 0: return
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((W / 2 - 40, y), 'TEN TON BLADE', font=f_title, fill=GOLD, anchor='mm', stroke_width=12, stroke_fill=NAVY)
    d.text((W / 2 - 40, y + 86), sub, font=f_sub, fill=(255, 255, 255), anchor='mm', stroke_width=8, stroke_fill=NAVY)
    L.putalpha(L.getchannel('A').point(lambda v: int(v * a))); im.alpha_composite(L)

def chip_weight(im, a, val, tag, col):
    if a <= 0: return
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, y = 70, 262; w, h = 470, 200
    d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 28, fill=(0, 0, 0, 90)); d.rounded_rectangle([x, y, x + w, y + h], 28, fill=NAVY + (236,))
    d.text((x + 30, y + 26), 'BLADE WEIGHT', font=f_lab, fill=(200, 210, 230)); d.text((x + 28, y + 62), f'{val:.1f} TONS', font=f_big, fill=col)
    tw = d.textlength(tag, font=f_tag) + 36; d.rounded_rectangle([x + w - tw - 18, y - 22, x + w - 18, y + 30], 18, fill=GOLD); d.text((x + w - 18 - tw / 2, y + 4), tag, font=f_tag, fill=NAVY, anchor='mm')
    L.putalpha(L.getchannel('A').point(lambda v: int(v * a))); off = int((1 - a) * -30); im.alpha_composite(L, (0, off) if off else (0, 0))

def chip(im, a, text):
    if a <= 0: return
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); tw = d.textlength(text, font=f_tag) + 60; x, y = 70, 270
    d.rounded_rectangle([x, y, x + tw, y + 70], 22, fill=GOLD); d.text((x + tw / 2, y + 35), text, font=f_tag, fill=NAVY, anchor='mm')
    L.putalpha(L.getchannel('A').point(lambda v: int(v * a))); im.alpha_composite(L)

# weight story: day 1 = 10.0, day 2 = 9.6; thinking of quitting -> 9.9 (red); one more step -> 7.2 (green)
S09 = ls(5) - .25; S10 = le(5) - .1
def weight(t):
    if t < ls(1) + .3: return 10.0, 'DAY 1', (255, 255, 255)
    if t < ls(1) + 1.5: return 10.0 - .4 * sm((t - ls(1) - .3) / 1.0), 'DAY 2', (255, 255, 255)
    if t < S09 + 1.2: return 9.6, 'DAY 3', (255, 255, 255)
    if t < S10 + 1.2: return 9.6 + .35 * sm((t - S09 - 1.2) / 2.2), 'DAY 3', (255, 92, 80)
    return 9.95 - 2.75 * sm((t - S10 - 1.4) / 3.0), 'DAY 3', (120, 230, 140)

def overlay(im, t):
    card_title(im, 1 - sm((t - 2.75) / .35), 'PART 2 · THE MONASTERY IN THE CLOUDS')
    v, tag, col = weight(t)
    chip_weight(im, win(t, 2.6, ls(2) + 1.0) + win(t, S09 + .9, S10 + 5.2), v, tag, col)
    chip(im, win(t, ls(7) + .2, ls(7) + 3.6), 'NIGHT 4 · THE STORM')
    card_title(im, sm((t - le(18) - .55) / .5), 'PART 3 · THE FIRST LESSON', 420)

def process(f):
    fn = os.path.join(src, 'f%05d.jpg' % f); out = os.path.join(dst, 'f%05d.jpg' % f)
    if not os.path.exists(fn) or os.path.exists(out): return
    t = f / FPS; im = Image.open(fn).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    a = np.asarray(im).astype(np.float32) * VIG
    g = np.random.default_rng(f).standard_normal((H // 2, W // 2)).astype(np.float32); g = np.kron(g, np.ones((2, 2), np.float32))[:, :, None] * 3.2
    a = np.clip(a + g, 0, 255).astype(np.uint8)
    end = sm((t - (DUR - .9)) / .8); a = (a * (1 - .0 * end)).astype(np.uint8)
    im = Image.fromarray(a).convert('RGBA')
    if t > le(18) + .3: im = Image.blend(im, Image.new('RGBA', (W, H), (0, 0, 0, 255)), .45 * sm((t - le(18) - .3) / .8))
    overlay(im, t); im.convert('RGB').save(out, quality=93)

if __name__ == '__main__':
    from multiprocessing import Pool
    N = int(math.ceil(DUR * FPS)); fr = list(range(0, N, st))
    with Pool(int(os.environ.get('NP', 2))) as p: p.map(process, fr, chunksize=8)
    print('post', len(fr), 'frames ->', dst)
