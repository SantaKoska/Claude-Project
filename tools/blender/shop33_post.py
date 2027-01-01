# Split EP33 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/shop33_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'split33'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['t'] + [EV['end'] + 9]; VIO = (196, 120, 255); BLUE = (70, 150, 255); SUN = (255, 205, 60)
S = [0, T[3], T[7], T[10], T[13], T[15], T[19], T[21], T[23], T[26], T[28], T[31], T[35], T[39], T[43], T[46], T[49], 99]
one = lambda s, z, c, y=370: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=330: (lambda d: (big(d, y, a, sa, ca), big(d, y + 150, b, sb, cb)))
def num(top, v, c, y=480, tc=WHITE, z=190): return lambda d: (big(d, 320, top, 104, tc), big(d, y, v, 0, c, la(z)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.20)).enhance(1.06)); C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[2] - .1: L, d = layer(); big(d, 300, 'ഓൺലൈൻ ഓഫർ', 110, WHITE); big(d, 460, '80% OFF!', 0, REDT, la(164)); put(im, L, 1)
    C(T[2] - .1, S[1], lambda d: (big(d, 320, '₹2,499', 0, WHITE, la(130)), big(d, 480, '₹499!', 0, GOLDY, la(200))), .08)
    C(S[1] + .05, T[4], two('₹2,000', 'ലാഭിച്ചോ?', WHITE, GOLDY, 150, 140)); C(T[4] + .02, T[5], one('ഇല്ല!', 230, REDT, 400), .07); C(T[5] + .05, S[2], lambda d: (big(d, 320, 'ശരിക്കും ലാഭം', 110, WHITE), big(d, 490, 'വെറും ₹100!', 150, LIME) if t >= T[6] - .05 else None), .08)
    C(T[7] + .05, S[3], lambda d: (big(d, 320, 'കഴിഞ്ഞ മാസം വിറ്റത്', 104, WHITE), big(d, 480, '₹599', 0, LIME, la(200)) if t >= T[9] - .1 else None), .08)
    C(T[10] + .05, S[4], lambda d: (big(d, 320, 'ആ വെട്ടിയ വില', 116, WHITE), big(d, 470, 'എവിടുന്ന് വന്നു?', 120, GOLDY) if t >= T[12] - .05 else None), .08)
    C(T[13] + .05, T[14], two('ജനുവരി 1', 'മുതൽ', WHITE, WHITE, 150, 120)); C(T[14] + .03, S[5], one('പുതിയ നിയമം!', 160, REDT, 390), .07)
    C(T[15] + .05, T[16], two('ഓഫർ', 'കാണിച്ചാൽ...', WHITE, GOLDY, 130, 130)); C(T[16] + .05, T[18], two('30 ദിവസത്തെ', 'കുറഞ്ഞ വില', WHITE, LIME, 120, 140)); C(T[18], S[6], two('കൂടെ', 'കാണിക്കണം!', WHITE, LIME, 120, 150), .08); P(T[17] + .25, T[18] + .1, 'lo', '₹599', LIME, INK, -130, 54)
    C(T[19] + .05, S[7], lambda d: (big(d, 330, '₹499', 0, WHITE, la(190)), big(d, 495, 'തുറക്കാം', 130, GOLDY)), .08)
    C(T[21], S[8], num('GST', '₹24' if t >= T[22] else '5%', ORA)); C(T[23] + .03, S[9], lambda d: (big(d, 320, 'ആപ്പ് + ഡെലിവറി', 108, WHITE), big(d, 480, '₹117', 0, SUN, la(190)) if t >= T[25] - .05 else None), .08)
    C(T[26] + .03, S[10], lambda d: (big(d, 320, 'ഷർട്ട് ഉണ്ടാക്കാൻ', 108, WHITE), big(d, 480, '₹170', 0, BLUE, la(190)) if t >= T[27] - .05 else None), .08)
    C(T[28] + .03, S[11], lambda d: (big(d, 320, 'റിട്ടേൺ + പാക്കിങ്', 108, WHITE), (big(d, 480, '₹58', 0, VIO, la(190)) if t >= T[30] - .05 else tagline(d, 470, '4-ൽ 1 തിരിച്ചുവരും (ഏകദേശം)', INK, WHITE, 46))), .08)
    C(T[31] + .03, S[12], lambda d: (big(d, 320, 'കച്ചവടക്കാരന് ബാക്കി', 104, WHITE), (big(d, 480, '₹130', 0, LIME, la(190)), tagline(d, 620, 'പരസ്യം, ശമ്പളം: ഇതിൽ നിന്ന്', INK, WHITE, 40)) if t >= T[34] - .05 else None), .08)
    C(T[35] + .05, T[38], lambda d: (big(d, 320, '₹499', 0, GOLDY, la(160)), big(d, 470, 'ഓഫർ വിലയല്ല', 124, WHITE) if t >= T[37] - .05 else None), .08); C(T[38] + .02, S[13], two('സാധാരണ', 'വില തന്നെ!', LIME, LIME, 150, 150), .07)
    C(T[39] + .05, T[41], lambda d: (big(d, 320, 'വെട്ടിയ വില', 116, WHITE), big(d, 480, '= MRP', 0, REDT, la(170)) if t >= T[40] - .05 else None), .08); C(T[41] + .03, S[14], two('ഇതിന് മുകളിൽ', 'വിൽക്കരുത്', WHITE, REDT, 116, 140))
    C(T[43] + .05, T[45], two('ആ വിലയ്ക്ക്', 'ആരെങ്കിലും വാങ്ങി...', WHITE, GOLDY, 120, 104)); C(T[45] + .02, S[15], one('എന്നല്ല!', 200, REDT, 390), .07)
    C(T[46] + .05, T[48], two('എത്ര ശതമാനം', 'എന്ന് നോക്കണ്ട', WHITE, REDT, 116, 124)); C(T[48] + .02, S[16], two('നോക്കേണ്ടത്', '30 ദിവസത്തെ വില', WHITE, LIME, 110, 118), .08)
    C(T[49] + .05, 99, two('നിങ്ങളുടെ ഓഫർ', 'ശരിക്കും ഓഫറായിരുന്നോ?', WHITE, GOLDY, 110, 92))
    if n != 5:
        L, d = layer(); w_ = ' · OUR CALCULATION' if 7 <= n <= 12 else ''; f_ = la(24, 'ExtraBold'); hw_ = d.textlength('EXAMPLE · APPROX.' + w_, font=f_) / 2 + 20; d.rounded_rectangle([CX - hw_, 1480, CX + hw_, 1520], 20, fill=(10, 14, 20, 170)); d.text((CX, 1500), 'EXAMPLE · APPROX.' + w_, font=f_, fill=(255, 255, 255, 235), anchor='mm'); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
