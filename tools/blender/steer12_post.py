# Inside EP12 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/steer12_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside12'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c']; SUN = (255, 205, 60); SKY = (120, 200, 255); MINT = (90, 235, 140)
S = [0, T[2], T[3], T[6], T[8], T[10], T[11], T[14], T[18], T[20], T[22], T[24], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 330, 'സ്റ്റിയറിങ് ഉള്ള', 120, WHITE); big(d, 510, 'ഓട്ടോ!', 220, SUN); put(im, L, 1)
    C(T[1] - .03, S[1], two('നിങ്ങളുടെ കമന്റ്', '100% ശരി!', WHITE, LIME, 110, 160), .08); C(S[1] + .05, S[2], one('ഇതാ, ആ ഓട്ടോ!', 150, SUN), .08)
    C(S[2] + .05, T[4] - .05, two('ഇന്ത്യയിലെ', 'ഇലക്ട്രിക് ഓട്ടോ', WHITE, MINT, 120, 118)); C(T[4] - .03, T[5] - .05, two('6', 'പേർക്ക് ഇരിക്കാം', SUN, WHITE, 220, 112, 300), .08); C(T[5] - .03, S[3], two('ഏകദേശം', '₹6.5 ലക്ഷം', WHITE, SUN, 110, 170), .08)
    C(S[3] + .05, T[7] - .05, two('നമ്മുടെ ഓട്ടോയ്ക്ക്', 'ഇന്നും ഹാൻഡിൽ', WHITE, SUN, 106, 126)); C(T[7] - .03, S[4], one('എന്തുകൊണ്ട്?', 150, SUN), .08)
    C(S[4] + .05, T[9] - .05, two('ഹാൻഡിൽ', 'നേരിട്ട് ചക്രത്തിലേക്ക്', SUN, WHITE, 160, 90)); C(T[9] - .03, S[5], two('കൈ എത്ര തിരിച്ചോ', 'ചക്രവും അത്ര', WHITE, LIME, 108, 130), .08)
    C(S[5] + .05, S[6], two('ഇടവഴിയിൽ', 'പെട്ടെന്ന് വളയ്ക്കാം', WHITE, LIME, 130, 104)); C(S[6] + .05, T[12] - .05, two('മുഴുവൻ ബലവും', 'ഡ്രൈവറുടെ കൈ', WHITE, REDT, 118, 124)); C(T[12] - .03, T[13] - .05, one('ഡ്രൈവർമാർ പറഞ്ഞത്...', 104, WHITE), .08); C(T[13] - .03, S[7], one('തോൾ വേദന!', 180, REDT), .08)
    C(S[7] + .05, T[15] - .05, two('ഇനി', 'സ്റ്റിയറിങ്', WHITE, SUN, 120, 170)); C(T[15] - .03, T[16] - .05, two('ചെറിയ ഗിയർ', 'വലിയ ഗിയറിനെ തിരിക്കും', SUN, SKY, 140, 84), .08); C(T[16] - .03, T[17] - .05, two('കൈ', 'കൂടുതൽ കറക്കണം', WHITE, SUN, 150, 112), .08); C(T[17] - .03, S[8], two('പക്ഷേ, ബലം', 'കുറച്ച് മതി!', WHITE, LIME, 120, 150), .08)
    P(T[15] + .7, T[16] - .3, 'gs', 'ചെറുത്', SUN, INK, 170, 46); P(T[15] + .9, T[16] - .3, 'gb', 'വലുത്', SKY, INK, 200, 46)
    C(S[8] + .05, T[19] - .05, two('കാറിന് എന്തിന്', 'സ്റ്റിയറിങ്?', WHITE, SUN, 116, 160)); C(T[19] - .03, S[9], two('മുന്നിൽ', '2 ചക്രം', WHITE, SUN, 120, 190), .08)
    C(S[9] + .05, T[21] - .05, two('ഓട്ടോയ്ക്ക് മുന്നിൽ', '1 ചക്രം', WHITE, SUN, 104, 190)); C(T[21] - .03, S[10], two('ഒരു ഹാൻഡിൽ', 'മതി', WHITE, LIME, 130, 190), .08)
    C(S[10] + .05, T[23] - .05, two('ഇറ്റലിയിലെ ആപ്പെ', '2 തരത്തിലും!', WHITE, SUN, 114, 142)); C(T[23] - .03, S[11], two('വാങ്ങുന്നയാൾക്ക്', 'തീരുമാനിക്കാം', WHITE, LIME, 112, 126), .08); P(T[23] + .1, S[11] - .05, 'am', 'ഹാൻഡിൽ', SUN, INK, -120, 46); P(T[23] + .3, S[11] - .05, 'bm', 'സ്റ്റിയറിങ്', SKY, INK, -120, 46)
    C(S[11] + .05, T[25] - .05, two('നിങ്ങളാണ്', 'ഡ്രൈവറെങ്കിൽ', WHITE, SUN, 130, 130)); C(T[25] - .03, 99, two('ഹാൻഡിലോ?', 'സ്റ്റിയറിങ്ങോ?', SUN, SKY, 150, 140), .08)
    F = 'വണ്ടിയുടെ രൂപം ലളിതമാക്കിയത്' if n in (1, 2, 3, 12) else 'ലളിതമായ മാതൃക' if n in (5, 8, 9, 10, 11) else None
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(34), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
