# Inside EP10 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/train10_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside10'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c'] + [EV['end'] + 9]; SUN = (255, 205, 60); SKY = (120, 200, 255); ORG = (255, 150, 50); RD_ = (255, 110, 90)
S = [0, T[3], T[6], T[7], T[9], T[13], T[16], T[18], T[21], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, 0, ca, la(sa)), big(d, y + 155, b, z, cb))   # a Latin figure over a Malayalam line
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.15)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 325, 'സ്റ്റിയറിംഗ്', 158, WHITE); big(d, 500, 'ഇല്ല!', 210, REDT); put(im, L, 1)
    C(T[1] - .03, T[2] - .05, rup('1,000+', 'ടൺ ഭാരം', SUN, WHITE, 200, 140), .08); C(T[2] - .03, S[1], two('പിന്നെ എങ്ങനെ', 'തിരിയുന്നു?', WHITE, SUN, 120, 160), .08)
    C(S[1] + .05, T[4] - .05, two('ഈ വക്ക്', 'തട്ടിയാണോ?', RD_, WHITE, 150, 140)); C(T[4] - .03, T[5] - .02, one('അല്ല!', 230, REDT, 350), .05); C(T[5], S[2], two('അത് അവസാനത്തെ', 'സുരക്ഷ മാത്രം', WHITE, LIME, 108, 134), .08)
    C(S[2] + .05, S[3], two('പുറത്തെ പാളത്തിന്', 'നീളം കൂടുതൽ', WHITE, RD_, 104, 138)); P(S[2] + 1.0, S[3] - .1, 'lo', 'പുറം', (255, 90, 70), WHITE, 150, 46); P(S[2] + 1.2, S[3] - .1, 'li', 'അകം', SKY, INK, -130, 46)
    C(S[3] + .05, T[8] - .05, two('2 ചക്രം', '1 ആക്സിൽ', WHITE, SKY, 140, 170)); C(T[8] - .03, S[4], two('ഒന്നിച്ചേ', 'കറങ്ങൂ!', WHITE, SUN, 140, 170), .08)
    C(S[4] + .05, T[10] - .05, two('രഹസ്യം', 'ആകൃതിയിൽ', WHITE, SUN, 140, 150)); C(T[10] - .03, T[11] - .05, two('പരന്നതല്ല', 'ചരിഞ്ഞതാണ്!', WHITE, ORG, 130, 140), .08); C(T[11] - .03, T[12] - .05, two('അകത്ത് വലുത്', 'പുറത്ത് ചെറുത്', ORG, SKY, 124, 124), .08); C(T[12] - .03, S[5], two('ഒരു', 'കോൺ പോലെ', WHITE, ORG, 110, 160), .08)
    C(S[5] + .05, T[14] - .05, two('വളവിൽ', 'പുറത്തേക്ക് നീങ്ങും', WHITE, SUN, 140, 112)); C(T[14] - .03, T[15] - .05, two('പുറത്തെ ചക്രം', 'വലിയ വട്ടം', WHITE, RD_, 116, 148), .08); C(T[15] - .03, S[6], two('അകത്തെ ചക്രം', 'ചെറിയ വട്ടം', WHITE, SKY, 116, 148), .08)
    C(S[6] + .05, T[17] - .05, two('ഒരേ കറക്കം', 'പുറത്ത് കൂടുതൽ ദൂരം', WHITE, RD_, 130, 104)); C(T[17] - .03, S[7], two('ട്രെയിൻ', 'തനിയെ വളയും!', WHITE, LIME, 150, 134), .08)
    C(S[7] + .05, S[7] + .95, one('വിശ്വാസമില്ലേ?', 140, SUN)); C(S[7] + 1.0, T[19] - .05, two('2 പേപ്പർ കപ്പ്', 'വായ് ചേർത്ത്', SUN, WHITE, 124, 134), .08); C(T[19] - .03, T[20] - .05, two('2 കമ്പിന് മുകളിൽ', 'ഉരുട്ടൂ', WHITE, SUN, 110, 180), .08); C(T[20] - .03, S[8], two('തനിയെ', 'നടുവിലേക്ക്!', LIME, WHITE, 150, 142), .08)
    C(S[8] + .05, T[22] - .05, two('വളവിൽ ട്രെയിൻ', 'കരയുന്നത്...', WHITE, SUN, 112, 146)); C(T[22] - .03, 99, one('എന്തുകൊണ്ട്?', 160, SUN), .08)
    F = {2: 'ചിത്രീകരണം', 5: 'ചരിവ് കൂട്ടിക്കാണിച്ചത് · ശരിക്കും 20-ൽ 1', 6: 'ചരിവ് കൂട്ടിക്കാണിച്ചത്', 7: 'ചരിവും വളവും കൂട്ടിക്കാണിച്ചത്'}.get(n)
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(36), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
