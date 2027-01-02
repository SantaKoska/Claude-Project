# HOT 1 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/gulf13_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'hot01'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c']; SUN = (255, 205, 60); SKY = (120, 200, 255); MINT = (90, 235, 140)
S = [0, T[1], T[4], T[8], T[9], T[11], T[13], T[16], T[19], T[22], T[23], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < S[1] - .05: L, d = layer(); big(d, 330, 'ഗൾഫ് വിമാനം', 128, WHITE); big(d, 500, 'റദ്ദായോ?', 200, REDT); put(im, L, 1)
    C(S[1] - .03, T[2] - .05, two('നിങ്ങൾ തന്നെ', 'കാൻസൽ ചെയ്യല്ലേ!', WHITE, REDT, 130, 118), .08); C(T[2] - .03, T[3] - .05, two('ആ ഒരു ബട്ടൺ', 'പണം കളഞ്ഞേക്കാം', WHITE, SUN, 120, 112)); C(T[3] - .03, S[2], one('എന്തുകൊണ്ട്?', 150, SUN))
    C(S[2] + .05, T[5] - .05, two('ആകാശത്തിലും', 'വഴികളുണ്ട്', WHITE, SUN, 120, 150)); C(T[5] + .2, T[6] - .05, two('ആകാശം', 'അടച്ചാൽ?', WHITE, REDT, 130, 170)); C(T[6] - .03, T[7] - .05, two('ചിലത്', 'വളഞ്ഞ് പോകും', WHITE, MINT, 120, 130)); C(T[7] - .03, S[3], two('ബാക്കി', 'റദ്ദാകും', WHITE, REDT, 120, 180))
    P(S[2] + .4, S[3] - .05, 'koc', 'കൊച്ചി', LIME, INK, -110, 50); P(S[2] + .9, T[5] + .7, 'dxb', 'ദുബായ്', SUN, INK, -110, 50)
    C(S[3] + .05, S[4], two('ഒരേ വിമാനം', 'ഒരേ ടിക്കറ്റ്', WHITE, SUN, 130, 150)); P(S[3] + .5, S[4] - .05, 'ha', '1', SUN, INK, -90, 64); P(S[3] + .7, S[4] - .05, 'hb', '2', SKY, INK, -90, 64)
    C(S[4] + .05, T[10] - .25, two('യാത്രക്കാരൻ 1', 'നേരത്തേ കാൻസൽ', WHITE, REDT, 118, 118)); C(T[10] - .2, S[5], two('കാൻസലേഷൻ ചാർജ്', 'പോയേക്കാം!', REDT, WHITE, 108, 130))
    C(S[5] + .05, T[12] - .05, two('യാത്രക്കാരൻ 2', 'കാത്തു', WHITE, SKY, 110, 150, 300)); C(T[12] - .03, S[6], two('എയർലൈൻ തന്നെ', 'റദ്ദാക്കി', WHITE, MINT, 110, 150, 300))
    C(S[6] + .05, T[14] - .05, two('തീരുമാനം', 'യാത്രക്കാരന്റേത്', WHITE, SUN, 130, 128)); C(T[14] - .03, T[15] - .05, one('വേറെ വിമാനം', 150, SKY)); C(T[15] - .03, S[7], two('അല്ലെങ്കിൽ', 'മുഴുവൻ പണം!', WHITE, LIME, 110, 150)); P(T[14], S[7] - .05, 'cp', 'വിമാനം', SKY, INK, -130, 46); P(T[15], S[7] - .05, 'cw', '₹12,000', LIME, INK, -130, 46)
    C(S[7] + .05, T[17] - .05, two('കാർഡിൽ അടച്ചാൽ', '7 ദിവസം', WHITE, LIME, 110, 180)); C(T[17] - .03, T[18] - .05, two('ഏജന്റ് വഴി', '14 പ്രവൃത്തി ദിവസം', WHITE, SUN, 110, 108)); C(T[18] - .03, S[8], two('പണത്തിന് പകരം ക്രെഡിറ്റ്', 'നിർബന്ധിക്കാൻ പറ്റില്ല', WHITE, SUN, 76, 92))
    C(S[8] + .05, T[20] - .05, two('ഒരു കാര്യം', 'കിട്ടില്ല', WHITE, REDT, 120, 180)); C(T[20] - .03, T[21] - .05, one('നഷ്ടപരിഹാരം', 140, REDT)); C(T[21] - .03, S[9], two('അടച്ച ആകാശം', 'എയർലൈന്റെ കുറ്റമല്ല', WHITE, SUN, 120, 96))
    C(S[9] + .05, S[10], two('വിദേശ എയർലൈൻ?', 'അവരുടെ നാട്ടിലെ നിയമം', WHITE, SUN, 112, 88)); C(S[10] + .05, 99, two('ഗൾഫ് യാത്ര', 'കാത്തിരിക്കുന്നുണ്ടോ?', WHITE, SUN, 120, 96, 300))
    F = 'മാപ്പിലെ അടച്ച ഭാഗം ചിത്രീകരണം മാത്രം' if n == 3 else 'ഉദാഹരണം · EXAMPLE' if n in (2, 5) else 'DGCA നിയമം · ഇന്ത്യൻ എയർലൈനുകൾക്ക്' if n in (7, 8, 9) else None
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(36), fill=(255, 255, 255, 240), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 180)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
