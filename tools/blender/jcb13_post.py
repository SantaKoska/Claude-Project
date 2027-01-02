# Inside EP13 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/jcb13_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside13'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c']; SUN = (255, 205, 60); SKY = (120, 200, 255); MINT = (90, 235, 140)
S = [0, T[2], T[3], T[6], T[8], T[10], T[11], T[14], T[18], T[20], T[22], T[24], 99]
S = [0, T[3], T[6], T[7], T[8], T[10], T[11], T[12], T[13], T[16], T[17], T[18], T[20], T[24], T[25], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 330, '7 ടൺ JCB', 190, SUN); big(d, 510, 'കുഴിക്കുമ്പോൾ...', 120, WHITE); put(im, L, 1)
    C(T[1] - .03, T[2] - .05, two('പിന്നിലെ ചക്രം', 'വായുവിൽ!', WHITE, SUN, 124, 190), .08); C(T[2] - .03, S[1], one('എന്തിന്?', 210, SUN), .08)
    P(T[1] + 1.2, S[1] - .05, 'gap', 'വിടവ്', SUN, INK, 190, 50)
    C(S[1] + .05, T[4] - .05, one('ചക്രം നോക്കൂ', 150, WHITE)); C(T[4] - .03, S[2], two('ചെറുതും', 'വലുതും', SKY, LIME, 150, 190), .08); P(T[4] + .05, S[2] - .05, 'mf', '3 അടി', SKY, INK, -130, 58); P(T[5] + .05, S[2] - .05, 'mr', '4½ അടി', LIME, INK, -130, 58)
    C(S[2] + .05, S[3], two('ചെറിയ ചക്രം', 'തിരിയാൻ', WHITE, SKY, 130, 190)); C(S[3] + .05, S[4], two('ഇടുങ്ങിയ വഴിയിലും', 'വളയ്ക്കാം', WHITE, LIME, 104, 170))
    C(S[4] + .05, T[9] - .05, two('വലിയ ചക്രം', 'തള്ളാൻ', WHITE, SUN, 130, 200)); C(T[9] - .03, S[5], two('ഭാരം ഏകദേശം', '55% പിന്നിൽ', WHITE, SUN, 120, 150), .08)
    C(S[5] + .05, S[6], two('കുഴിക്കുമ്പോൾ', 'ടയർ പ്രശ്നം!', WHITE, REDT, 120, 150)); C(S[6] + .05, S[7], two('ഉള്ളിൽ', 'കാറ്റ്!', WHITE, SKY, 140, 220), .08); P(S[6] + .5, S[7] - .05, 'air', 'കാറ്റ്', SKY, INK, 250, 52)
    C(S[7] + .05, S[8], two('ഓരോ കുത്തിനും', 'പന്ത് പോലെ!', WHITE, REDT, 124, 160), .08)
    C(S[8] + .05, T[14] - .05, two('2 ഇരുമ്പ്', 'കാലുകൾ', SUN, WHITE, 150, 190)); P(S[8] + .5, T[14] - .5, 'leg', 'സ്റ്റെബിലൈസർ', SUN, INK, 210, 44); C(T[14] - .03, T[15] - .05, two('മുന്നിലെ ബക്കറ്റും', 'നിലത്ത്', WHITE, SUN, 112, 180), .08); C(T[15] - .03, S[9], two('ചക്രം', 'വായുവിൽ!', WHITE, LIME, 150, 200), .08)
    C(S[9] + .05, S[10], two('സീറ്റ്', 'പിന്നോട്ട്!', WHITE, SUN, 150, 180)); C(S[10] + .05, S[11], two('15 അടി', 'താഴേക്ക്!', SUN, WHITE, 220, 130, 300), .08); [P(S[10] + .3, S[11] - .05, k, s, WHITE, INK, 0, 40) for k, s in (('r5', '5'), ('r10', '10'), ('r15', '15'))]
    C(S[11] + .05, T[19] - .05, two('4 ചക്രവും', 'ഒരേ വലുപ്പം', SUN, WHITE, 150, 130)); C(T[19] - .03, S[12], two('പിടിത്തം', 'കൂടും', WHITE, LIME, 150, 190), .08)
    C(S[12] + .05, T[21] - .05, two('JCB', 'യന്ത്രത്തിന്റെ പേരല്ല!', SUN, WHITE, 230, 92, 300)); C(T[21] - .03, T[22] - .05, two('അത്', 'കമ്പനിയുടെ പേര്', WHITE, SUN, 120, 118), .08); C(T[22] - .03, S[13], two('തുടങ്ങിയ ആളുടെ', 'ആദ്യാക്ഷരങ്ങൾ', WHITE, SUN, 110, 122), .08)
    C(S[13] + .05, S[14], two('യന്ത്രത്തിന്റെ പേര്', 'ബാക്ക്ഹോ ലോഡർ', WHITE, LIME, 108, 120), .08); P(S[13] + .5, S[14] - .05, 'bm', 'ബാക്ക്ഹോ', SUN, INK, -170, 50); P(S[13] + .9, S[14] - .05, 'ld', 'ലോഡർ', SKY, INK, -190, 50)
    C(S[14] + .05, T[26] - .05, two('അടുത്ത തവണ', 'നോക്കൂ...', WHITE, SUN, 130, 170)); C(T[26] - .03, 99, two('ചക്രം', 'നിലത്തുണ്ടോ?', WHITE, SUN, 150, 142), .08)
    F = 'ഏകദേശ അളവ് · സാധാരണ ഇന്ത്യൻ മോഡൽ' if n in (2, 5, 11) else 'JCB ഹാൻഡ്ബുക്ക് പറയുന്ന രീതി' if n == 9 else 'ചിത്രീകരണം' if n in (7, 8) else None
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(34), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
