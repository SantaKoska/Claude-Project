# Split EP32 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/recharge32_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'split32'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['t'] + [EV['end'] + 9]; VIO = (196, 120, 255); BLUE = (70, 150, 255); SUN = (255, 205, 60)
S = [0, T[4], T[6], T[11], T[16], T[25], T[28], T[30], T[35], T[39], T[45], T[48], T[53], T[56], T[59], 99]
one = lambda s, z, c, y=370: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=330: (lambda d: (big(d, y, a, sa, ca), big(d, y + 150, b, sb, cb)))
def num(top, v, c, y=480, tc=WHITE, z=190): return lambda d: (big(d, 320, top, 104, tc), big(d, y, v, 0, c, la(z)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.20)).enhance(1.06)); C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < S[1]: L, d = layer(); big(d, 300, 'വർഷം 12 മാസം', 104, WHITE); big(d, 455, 'റീചാർജ് 13!', 158, REDT); put(im, L, 1)
    C(S[1] + .05, S[2], two('ആ ഒരെണ്ണം', 'എവിടുന്ന് വന്നു?', WHITE, GOLDY, 116, 112))
    C(T[6] + .05, T[8], two('പ്ലാൻ', '28 ദിവസം', WHITE, LIME, 120, 160)); C(T[8] + .02, S[3], num('മാസമോ?', '30' if t < T[10] else '30 · 31', REDT, 480, WHITE, 180))
    C(T[11] + .05, T[13], two('മിക്ക മാസവും', '2–3 ദിവസം കുറവ്', WHITE, REDT, 110, 108)); C(T[13] + .1, T[15], lambda d: (big(d, 320, 'കൂട്ടിവെച്ചാൽ', 108, WHITE), big(d, 470, '29 ദിവസം', 140, REDT), tagline(d, 585, '365 − (12 × 28)', INK, WHITE, 40))); C(T[15] + .02, S[4], two('വർഷത്തിൽ', '1 റീചാർജ് കൂടി!', WHITE, GOLDY, 104, 120), .08)
    C(T[16] + .05, T[18], lambda d: (big(d, 340, '₹349', 0, WHITE, la(200)), big(d, 510, 'എങ്ങോട്ട് പോകും?', 104, GOLDY)))
    C(T[19] - .05, T[21], num('GST', '₹53', ORA)); C(T[22], S[5], lambda d: (big(d, 320, 'സർക്കാരിന് ലൈസൻസ് ഫീസ്', 104, WHITE), big(d, 480, '₹24', 0, SUN, la(190)) if t >= T[24] else None))
    if n == 6:
        for i, (s, k) in enumerate((('ടവർ', 25), ('കറന്റ്', 26), ('ജീവനക്കാർ', 27))): v = win(t, T[k], S[6] + .2, .12); L, d = layer(); big(d, 1010 + 145 * i, s, 120, (WHITE, SUN, LIME)[i]); put(im, L, v, (1 - v) * 20)
    C(T[28] + .05, S[7], num('ടവർ, കറന്റ്, ജീവനക്കാർ', '₹112', BLUE)); C(T[30] + .05, T[32], two('നമ്മൾ കാണാത്ത', 'ചെലവ്', WHITE, GOLDY, 110, 160))
    P(T[32] + .1, S[8], 'u0', 'മെഷീൻ തേയ്മാനം', ORA, INK, -170, 52); P(T[33] + .1, S[8], 'u1', 'കടത്തിന്റെ പലിശ', SUN, INK, -40, 52); P(T[34] + .1, S[8], 'u2', 'കമ്പനിയുടെ നികുതി', VIO, INK, -100, 52)
    C(T[35] + .02, T[36], num('ഇത് മൂന്നും കൂടി', '₹99', VIO)); C(T[36] + .02, S[9], lambda d: (big(d, 330, 'കമ്പനിക്ക് ബാക്കി', 116, WHITE), (big(d, 500, '₹61', 0, LIME, la(210)), tagline(d, 655, 'ഏകദേശം', INK, WHITE, 42)) if t >= T[38] - .05 else None))
    C(T[39] + .05, T[41], two('28 ദിവസം...', '', WHITE, WHITE, 140, 60, 400)); C(T[41] + .02, T[42], one('തട്ടിപ്പാണോ?', 150, REDT, 400)); C(T[42] + .02, T[43], one('അല്ല!', 220, LIME, 400), .07); C(T[43] + .05, S[10], two('പ്ലാനിൽ', 'എഴുതിയിട്ടുണ്ട്', WHITE, LIME, 120, 120))
    C(T[45] + .05, T[47], two('മാസം എന്ന്', 'വിളിച്ചത്...', GOLDY, WHITE, 130, 110)); C(T[47] + .02, S[11], one('നമ്മളാണ്!', 180, REDT, 400), .07)
    C(T[48] + .05, T[51], two('എല്ലാ മാസവും', 'ഒരേ തീയതി', WHITE, LIME, 110, 140)); C(T[51] + .05, S[12], lambda d: (big(d, 360, '12', 0, LIME, la(260)), big(d, 550, 'തവണ മതി', 124, WHITE)))
    C(T[53] + .05, T[55], two('വില', 'കൂടുതലാണെങ്കിൽ?', WHITE, GOLDY, 130, 112)); C(T[55] + .02, S[13], one('ലാഭമില്ല!', 180, REDT, 400), .07)
    C(T[56] + .05, T[58], two('നോക്കേണ്ടത്', 'മാസത്തെ വിലയല്ല', WHITE, REDT, 108, 112)); C(T[58] + .02, S[14], lambda d: (big(d, 340, 'ദിവസത്തെ വില!', 132, LIME), tagline(d, 470, '₹349 ÷ 28 ദിവസം', INK, WHITE, 46)), .08)
    C(T[59] + .05, 99, two('നിങ്ങളുടെ ഫോണിന്', 'ഒരു ദിവസം, എത്ര രൂപ?', WHITE, GOLDY, 104, 100))
    if 5 <= n <= 9 or n in (13, 14): L, d = layer(); d.text((CX, 1500), 'EXAMPLE · APPROX. · OUR CALCULATION', font=la(24, 'ExtraBold'), fill=(255, 255, 255, 215), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 130)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
