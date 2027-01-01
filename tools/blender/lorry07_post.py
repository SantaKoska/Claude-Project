# Inside EP7 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/lorry07_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside07'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c'] + [EV['end'] + 9]; SUN = (255, 205, 60); MINT = (90, 235, 140); SKY = (120, 200, 255)
S = [0, T[2], T[5], T[6], T[8], T[9], T[13], T[15], T[17], T[19], T[22], T[24], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, sa, ca), big(d, y + 165, b, 0, cb, la(z)) if b else None)   # a Malayalam line over a Latin figure
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.15)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 325, '14', 0, SUN, la(250)); big(d, 510, 'ചക്രം. പക്ഷേ...', 120, WHITE); put(im, L, 1)
    C(T[1] - .05, S[1], two('4 എണ്ണം', 'റോഡിൽ തൊടുന്നില്ല!' if t >= T[1] + 1.0 else '', SUN, WHITE, 170, 112, 310)); P(T[1] + 1.1, S[1] - .1, 'lw', 'വായുവിൽ!', LIME, INK, 190, 56)
    C(S[1] + .05, T[3] - .05, one('കേടായതാണോ?', 142, REDT)); C(T[3] - .03, T[4] - .05, two('ഡ്രൈവർ', 'പൊക്കി വെച്ചതാണ്', WHITE, SUN, 140, 116), .08); C(T[4] - .03, S[2], one('എന്തിന്?', 190, SUN), .08)
    C(S[2] + .05, S[3], two('വണ്ടി', 'കാലിയാണ്', WHITE, SUN, 120, 160)); C(S[3] + .05, T[7] - .05, two('14 ചക്രവും ഉരുണ്ടാൽ', 'ടയർ തേയും', WHITE, REDT, 100, 154)); C(T[7] - .03, S[4], two('ഡീസലും', 'കൂടുതൽ വേണം', WHITE, REDT, 130, 130), .08)
    C(S[4] + .05, S[5], rup('ഈ 4 ടയറിന്', '≈ ₹1 ലക്ഷം' if 0 else '₹1,00,000', WHITE, SUN, 124, 150))
    C(S[5] + .05, T[10] - .05, two('അടിയിലേക്ക്', 'നോക്കൂ', WHITE, SUN, 130, 160)); C(T[10] - .03, T[11] - .05, one('എയർ ബാഗ്', 180, SKY), .08); C(T[11] - .03, T[12] - .05, two('കാറ്റ്', 'നിറയുന്നു', SKY, WHITE, 160, 140), .08); C(T[12] - .03, S[6], two('ചക്രം', 'മുകളിലേക്ക്!', WHITE, LIME, 140, 150), .08)
    P(T[10] + .25, T[12] - .1, 'bag', 'എയർ ബാഗ്', SKY, INK, 200, 50)
    C(S[6] + .05, T[14] - .05, two('ലോഡ് കയറിയാൽ', 'കാറ്റ് വിടും', WHITE, SKY, 120, 144)); C(T[14] - .03, S[7], two('ചക്രം', 'താഴേക്ക്!', WHITE, LIME, 140, 160), .08)
    C(S[7] + .05, T[16] - .05, two('കൂടുതൽ എടുക്കാം', '12.5 ടൺ', WHITE, LIME, 116, 170)); C(T[16] - .03, S[8], two('250 ചാക്ക്', 'സിമന്റ്!', SUN, WHITE, 150, 150), .08)
    C(S[8] + .05, T[18] - .05, two('ലോഡുമായി', 'ചക്രം പൊക്കിയാൽ?', WHITE, REDT, 136, 116)); C(T[18] - .03, S[9], two('ഭാരം മുഴുവൻ', 'ബാക്കി ചക്രങ്ങളിൽ', WHITE, SUN, 126, 108), .08); P(S[8] + .5, S[9] - .1, 'lw2', 'തൊടുന്നില്ല', LIME, INK, 210, 42)
    C(S[9] + .05, T[20] - .05, two('ആക്സിലിലെ ഭാരം', 'ഇരട്ടി', WHITE, SUN, 110, 180)); C(T[20] - .03, T[21] - .05, two('റോഡിന്റെ നാശം', 'ഇരട്ടിയല്ല...', WHITE, REDT, 118, 140), .08); C(T[21] - .03, S[10], rup('നാശം, ഏകദേശം', '16×', WHITE, REDT, 110, 230), .08)
    C(S[10] + .05, S[11], two('അമിതഭാരത്തിന്', 'പിഴ', WHITE, REDT, 120, 190)); C(S[11] + .05, 99, two('നിങ്ങൾ', 'കണ്ടിട്ടുണ്ടോ?', WHITE, SUN, 140, 140))
    F = {5: '295/90 R20 ടയർ · APPROX.', 8: '14 ചക്ര ലോറി (8x2) · 50 kg ചാക്ക്', 10: 'FOURTH POWER LAW · APPROX.', 11: 'MOTOR VEHICLES ACT · SECTION 194'}.get(n)
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(34), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
