# Split EP31 post: upscale, bloom, grain, then titles, counters and labels (no narration captions: house rule).
# python3 tools/blender/auto31_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageEnhance
ARG = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']   # import the shared helpers without their arguments
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inside01_post as K
from inside01_post import *
B = os.path.join(ROOT, 'build', 'split31'); src = ARG[0] if ARG else os.path.join(B, 'frames'); dst = ARG[1] if len(ARG) > 1 else os.path.join(B, 'final'); NW = int(ARG[2]) if len(ARG) > 2 else 3
os.makedirs(dst, exist_ok=True)
LIME = (190, 242, 60); RED = (235, 52, 44); INK = (16, 22, 34); CX = 500   # text is centred left of the right-hand buttons
S = json.load(open(os.path.join(B, 'shots.json'))) + [52.67]
def big(d, y, s, size, col, f=None, sw=10): d.text((CX, y + 7), s, font=f or ml(size), fill=(0, 0, 0, 110), anchor='mm', stroke_width=sw, stroke_fill=(0, 0, 0, 70)); d.text((CX, y), s, font=f or ml(size), fill=col, anchor='mm', stroke_width=sw, stroke_fill=INK)
def pop(t, a): u = min(1, max(0, (t - a) / .16)); return .8 + .2 * u + .06 * max(0, 1 - abs((t - a) / .16 - .9) * 2)
def card(im, t, a, b, draw, f=.18, dy=16):
    v = win(t, a, b, f)
    if v > 0: L, d = layer(); draw(d); put(im, L, v, (1 - v) * dy)
def tagline(d, y, s, bg, fg, size=44): pill(d, CX, y, s, ml(size), bg + (255,), fg, anchor='c')
def pin(im, a, anc, s, col, fg, dy=-120, size=46):
    if a <= 0 or not anc or anc[2] <= 0: return
    L, d = layer(); x, y = anc[0] * W, anc[1] * H; f = ml(size); tw = d.textlength(s, font=f) + 60; cx = max(50 + tw / 2, min(930 - tw / 2, x)); d.line([(x, y), (cx, y + dy + 70)], fill=WHITE + (240,), width=4); pill(d, cx, y + dy, s, f, col + (255,), fg, anchor='c'); put(im, L, a, (1 - a) * 14)
def yellow(im):
    # the warm sun turns the canopy orange: turn only strong oranges towards Kerala-auto yellow (skin, shirt, soil and red stay)
    h, s, v = im.convert('HSV').split(); H, S_, V = (np.asarray(c).astype(np.float32) for c in (h, s, v))
    k = np.clip((H - 14) / 5, 0, 1) * np.clip((34 - H) / 5, 0, 1) * np.clip((S_ - 95) / 50, 0, 1) * np.clip((V - 70) / 60, 0, 1)
    return Image.merge('HSV', (Image.fromarray((H + 7 * k).clip(0, 255).astype(np.uint8)), s, Image.fromarray((V * (1 + .07 * k)).clip(0, 255).astype(np.uint8)))).convert('RGB')
def overlay(im, t, A):
    im.paste(yellow(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.22)).enhance(1.04)))
    num = lambda n: la(n)
    # hook: one big number from the very first frame
    if t < S[2]:
        L, d = layer(); tagline(d, 262, 'ഒരു ഓട്ടോ ഓട്ടം', LIME, INK, 50); big(d, 470, '₹30', 0, WHITE, num(250)); put(im, L, 1)
    def half(d): big(d, 330, 'പകുതി ദൂരത്തിന്', 92, WHITE); big(d, 480, '₹0', 0, (255, 92, 80), num(190))
    card(im, t, S[2], S[3], half, .12)
    pin(im, win(t, S[2] + .15, S[3], .2), [.20, .60, 1], '₹30', LIME, INK, -40, 60); pin(im, win(t, S[2] + .55, S[3], .2), [.78, .30, 1], '₹0', RED, WHITE, -40, 60)
    card(im, t, S[3], S[4], lambda d: (big(d, 330, '₹30' if t < S[3] + 1.35 else '₹40?', 0, WHITE if t < S[3] + 1.35 else (255, 214, 64), num(210))), .12)
    card(im, t, S[4] + .1, S[5], lambda d: (big(d, 320, 'ആ ₹10', 120, (255, 214, 64)), big(d, 450, 'മാറ്റുന്നത് ആരുടെ ദിവസം?', 66, WHITE)))
    # the two halves of the ride
    km = A.get('km', 0)
    if S[5] <= t < S[7]:
        paid = t < S[6]; L, d = layer(); big(d, 330, f'{km:.1f} km', 0, LIME if paid else (255, 104, 92), num(170)); tagline(d, 440, '₹30 കിട്ടും' if paid else 'തിരിച്ച് · കാലി വണ്ടി · ₹0', LIME if paid else RED, INK if paid else WHITE, 50); put(im, L, 1)
    pin(im, win(t, 18.85, 21.2), A.get('seat'), 'ആളില്ല', WHITE, INK, -330, 50)
    # coins: diesel leaves, twenty stays, and four things wait for it
    card(im, t, S[7] + .1, 25.3, lambda d: (big(d, 320, 'ഡീസലിന് ₹10', 116, (255, 104, 92)), tagline(d, 410, '3 km ÷ 30 km/L × ₹104', INK, WHITE, 40)))
    card(im, t, 25.35, S[8], lambda d: big(d, 330, 'ബാക്കി ₹20', 136, LIME))
    for i, (s, ta) in enumerate((('ലോൺ', 28.35), ('ഇൻഷുറൻസ്', 29.15), ('റിപ്പയർ', 30.0), ('വീട്ടുചെലവ്', 30.85))):
        v = win(t, ta, S[8], .18)
        if v > 0: L, d = layer(); pill(d, (270, 700)[i % 2], 1275 + 92 * (i // 2), s, ml(54), WHITE + (255,), INK, anchor='c'); put(im, L, v, (1 - v) * 24)
    # fifty rides, then thirty-four
    if S[8] <= t < S[9]: L, d = layer(); big(d, 330, str(A.get('count', 0)), 0, WHITE, num(230)); tagline(d, 460, 'ഓട്ടം = ഡീസൽ കഴിഞ്ഞ് ₹1,000', LIME, INK, 46); put(im, L, 1)
    card(im, t, S[9] + .05, S[10], lambda d: (tagline(d, 262, 'സമിതിയുടെ ശുപാർശ', (255, 214, 64), INK, 50), big(d, 460, '₹30 → ₹40', 0, WHITE, num(140)), tagline(d, 560, 'അന്തിമ തീരുമാനം ആയിട്ടില്ല', INK, WHITE, 40)))
    card(im, t, S[10] + .05, S[11], lambda d: (big(d, 330, 'നമുക്ക് +₹10', 130, (255, 214, 64))))
    if S[11] <= t < S[12]: L, d = layer(); n = A.get('count', 50); big(d, 330, str(n), 0, LIME if n < 50 else WHITE, num(230)); tagline(d, 460, 'ഡ്രൈവറുടെ ഓട്ടം · ദിവസം', LIME, INK, 46); put(im, L, 1)
    card(im, t, S[12] + .1, 60, lambda d: (big(d, 320, 'ഈ 1.5 km', 120, WHITE), big(d, 465, 'ഇപ്പോഴും ₹0' if t > 51.2 else '', 110, (255, 104, 92))))
    if S[2] <= t < S[12]: L, d = layer(); f = la(24, 'ExtraBold'); d.text((CX, 1560 - 60), 'EXAMPLE · APPROX. · OUR CALCULATION', font=f, fill=(255, 255, 255, 215), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 130)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG[3].split(',')] if len(ARG) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
