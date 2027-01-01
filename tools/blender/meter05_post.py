# Inside EP5 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/meter05_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
from auto31_post import yellow
B = os.path.join(ROOT, 'build', 'inside05'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['t'] + [EV['end'] + 9]; SUN = (255, 205, 60)
S = [0, T[4], T[8], T[12], T[14], T[17], T[19], T[21], T[24], T[27], T[31], T[34], T[39], T[42], T[43], T[45], 99]
one = lambda s, z, c, y=370: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=330: (lambda d: (big(d, y, a, sa, ca), big(d, y + 150, b, sb, cb)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.20)).enhance(1.05))
    if n != 14: im.paste(yellow(im.convert('RGB')))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[2] - .05: L, d = layer(); big(d, 300, 'മീറ്റർ ഇട്ടില്ലെങ്കിൽ', 104, WHITE); big(d, 455, 'ഓട്ടോ ഫ്രീ!', 168, SUN); put(im, L, 1)
    if T[2] - .05 <= t < S[1]:   # ten days, counted
        day = min(10, 1 + int(max(0, t - T[2] - .1) / (T[3] + .1 - T[2]) * 9.2)); L, d = layer(); big(d, 330, '%d' % day, 0, WHITE if day < 10 else REDT, la(250)); big(d, 530, 'ദിവസം' if day < 10 else 'ദിവസം മാത്രം!', 110, WHITE if day < 10 else SUN); put(im, L, 1)
    C(S[1] + .04, T[5], one('എന്തുകൊണ്ട്?', 150, SUN, 400), .08); C(T[5] + .04, S[2], lambda d: (big(d, 330, 'മീറ്റർ ഇട്ടാൽ', 120, WHITE), big(d, 490, 'എത്ര കൊടുക്കണം?' if t >= T[7] - .1 else '', 112, SUN)))
    C(T[10] - .1, S[3], two('ഓരോ ഓട്ടോയിലും', 'ഈ സ്റ്റിക്കർ', WHITE, SUN, 108, 140)); C(S[3] + .05, S[4], two('സ്റ്റിക്കർ ഇല്ലെങ്കിൽ', 'ഫിറ്റ്നസ് ഇല്ല!', WHITE, REDT, 100, 128))
    C(T[15], S[5], two('മിക്ക ഓട്ടോയിലും', 'സ്റ്റിക്കർ ഇല്ല!' if t >= T[16] else '', WHITE, REDT, 110, 128)); C(S[5] + .1, S[6], two('യൂണിയനുകൾ', 'പണിമുടക്ക്!' if t >= T[18] - .1 else '', WHITE, REDT, 110, 158))
    C(S[6] + .05, T[20] - .1, two('മീറ്റർ കാശ്', 'മാത്രം?', WHITE, SUN, 124, 140)); C(T[20], S[7], two('ഡ്രൈവർമാർ:', 'ജീവിക്കാൻ പറ്റില്ല', SUN, WHITE, 116, 116))
    C(T[22] - .1, T[23], two('മീറ്റർ എണ്ണുന്നത്', '', WHITE, WHITE, 112, 60, 380)); C(T[23] + .02, S[8], two('ചക്രത്തിന്റെ', 'കറക്കം മാത്രം', WHITE, LIME, 112, 132)); P(T[23] + .1, S[8] - .1, 'sensor', 'സെൻസർ', ORA, INK, 190, 52); P(T[23] + .5, S[8] - .1, 'meter', 'മീറ്റർ', LIME, INK, -115, 52)
    C(S[8] + .05, T[25], two('തിരിച്ച്...', '', WHITE, WHITE, 140, 60, 390)); C(T[25], S[9], lambda d: (big(d, 310, 'കാലി വണ്ടി', 120, WHITE), big(d, 445, 'മീറ്ററിൽ വരില്ല', 112, REDT) if t >= T[26] - .05 else None)); C(T[25] + .1, S[9], lambda d: (tagline(d, 1345, 'ഒരു വശം മാത്രമെങ്കിൽ: +50%*', SUN, INK, 62), d.text((CX, 1445), '*നഗരത്തിന് പുറത്ത് · മിനിമം കഴിഞ്ഞുള്ള തുകയുടെ · GO 14/2022', font=ml(29), fill=(255, 255, 255, 240), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)))); P(T[25] + .15, S[9] - .1, 'seat', 'ആളില്ല', WHITE, INK, -250, 50)
    C(T[28] - .05, T[29] - .1, one('ചർച്ച', 170, SUN, 380)); C(T[30] + .05, S[10], two('ഉത്തരവ്', 'പിൻവലിക്കും', WHITE, REDT, 120, 142), .08)
    C(T[32] - .05, S[11], two('സർക്കാർ നിരക്ക്', 'ഇപ്പോഴുമുണ്ട്!' if t >= T[33] - .05 else '', WHITE, LIME, 112, 130))
    C(S[11] + .05, T[36], two('ആദ്യത്തെ 1.5 km', '₹30' if t >= T[35] - .05 else '', WHITE, LIME, 112, 170)); C(T[36] + .05, S[12], two('പിന്നെ ഓരോ km-നും', '+₹15' if t >= T[38] - .05 else '', WHITE, SUN, 104, 170))
    C(S[12] + .05, T[41] - .05, one('5 km ഓടിയാൽ...', 130, WHITE, 400)); C(T[41] - .03, S[13], lambda d: (big(d, 345, '₹82.50', 0, LIME, la(205)), tagline(d, 500, '30 + (3.5 × 15) · നഗരത്തിൽ, പകൽ', INK, WHITE, 46)), .06)
    C(S[13] + .02, S[14], lambda d: (big(d, 330, 'രാത്രിയിൽ', 130, WHITE), big(d, 480, 'കൂടും', 150, SUN)), .08); C(S[14] + .02, S[15], lambda d: (big(d, 320, 'നഗരത്തിന് പുറത്ത്', 104, WHITE), big(d, 480, '≈ ₹109', 0, SUN, la(170)), tagline(d, 605, '5 km · ഒരു വശത്തേക്ക് മാത്രം', INK, WHITE, 44)), .08)
    C(S[15] + .05, 99, two('നിങ്ങളുടെ നാട്ടിൽ', '5 km = ₹?' if t >= T[46] - .05 else '', WHITE, SUN, 110, 180))
    if 12 <= n <= 15: L, d = layer(); d.text((CX, 1500), '₹30 · ₹15/km: നിലവിലെ നിരക്ക് · 1 JAN 2027', font=ml(30), fill=(255, 255, 255, 225), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 140)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
