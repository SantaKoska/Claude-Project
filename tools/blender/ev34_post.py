# Split EP34 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/ev34_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
from auto31_post import yellow
B = os.path.join(ROOT, 'build', 'split34'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c'] + [EV['end'] + 9]; SUN = (255, 205, 60); MINT = (90, 235, 140)
S = [0, T[4], T[6], T[8], T[10], T[11], T[13], T[14], T[15], T[19], T[20], T[22], T[24], 99]
one = lambda s, z, c, y=370: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=330: (lambda d: (big(d, y, a, sa, ca), big(d, y + 150, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, sa, ca), big(d, y + 165, b, 0, cb, la(z)) if b else None)   # a Malayalam line over a rupee figure
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.20)).enhance(1.05))
    if n != 8: im.paste(yellow(im.convert('RGB')))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] + .30: L, d = layer(); big(d, 310, '₹30 ഓട്ടത്തിന്', 124, WHITE); big(d, 462, 'ഡീസലോ കറന്റോ?', 128, SUN); put(im, L, 1)
    C(T[1] + .30, T[2] - .05, rup('ഡീസൽ ഓട്ടോ', '₹11', WHITE, SUN)); C(T[2] - .05, S[1], rup('ഇലക്ട്രിക് ഓട്ടോ', '₹2.50' if t >= T[3] - .05 else '', WHITE, MINT), .08)
    C(S[1] + .05, T[5] - .05, two('എന്നിട്ടും', 'ഡീസൽ തന്നെ!', WHITE, SUN, 120, 134)); C(T[5] - .03, S[2], one('എന്തുകൊണ്ട്?', 150, SUN, 400), .08)
    C(S[2] + .05, T[7] - .05, one('ആദ്യം ലാഭം', 150, LIME, 390)); C(T[7] - .03, S[3], rup('ദിവസം', '100 km', WHITE, SUN), .08)
    C(S[3] + .05, T[9] - .05, rup('100 km ഡീസൽ', '₹370', WHITE, SUN)); C(T[9] - .03, S[4], rup('100 km കറന്റ്', '₹80', WHITE, MINT), .08)
    dd = T[10] + (T[11] - T[10]) * .62; C(S[4] + .03, dd, rup('ബാക്കി', '₹290', WHITE, LIME)); C(dd, S[5], one('ദിവസവും!', 150, LIME, 330), .08)
    C(S[5] + .05, T[12] - .05, one('ഇനി മറുവശം', 145, SUN, 390)); C(T[12] - .03, S[6], two('ഇലക്ട്രിക് ഓട്ടോ', '₹1 ലക്ഷം+ കൂടുതൽ' if t >= T[12] + 1.1 else '', WHITE, REDT, 116, 116), .08)
    C(S[6] + .05, S[7], rup('ഡീസൽ അടിക്കാൻ', '5', WHITE, LIME, 116, 200)) if False else C(S[6] + .05, S[7], two('ഡീസൽ അടിക്കാൻ', '5 മിനിറ്റ്', WHITE, LIME, 112, 150)); C(S[7] + .05, S[8], two('ചാർജ് ചെയ്യാൻ', 'മണിക്കൂറുകൾ', WHITE, REDT, 112, 136))
    C(S[8] + .05, T[16] - .05, one('ഏറ്റവും വലിയ പേടി?', 112, WHITE, 390)); C(T[16] - .03, T[18] - .05, two('ബാറ്ററി', 'വാറന്റി കഴിഞ്ഞാൽ?' if t >= T[17] - .05 else '', SUN, WHITE, 170, 104), .08); C(T[18] - .03, S[9], two('മാറ്റേണ്ടി വന്നാൽ', 'വലിയ ചെലവ്', WHITE, REDT, 112, 136), .08)
    P(T[17] + 1.0, S[9] - .1, 'cell', 'ബാറ്ററി സെല്ലുകൾ', SUN, INK, 210, 46);
    C(S[9] + .05, S[10], two('ലാഭം', 'ആർക്ക്?', WHITE, SUN, 140, 160))
    C(S[10] + .05, T[21] - .05, rup('ദിവസം', '100 km', WHITE, SUN)); C(T[21] - .03, S[11], two('തിരിച്ചുകിട്ടാൻ ഏകദേശം', 'ഒന്നര വർഷം' if t >= T[21] + 1.6 else '', WHITE, LIME, 96, 150), .08)
    C(S[11] + .05, T[23] - .05, rup('ദിവസം', '50 km', WHITE, SUN)); C(T[23] - .03, S[12], two('50 km മാത്രമെങ്കിൽ', 'ഏകദേശം 3 വർഷം', WHITE, REDT, 100, 124), .08)
    C(S[12] + .05, 99, two('നിങ്ങൾ', 'ഏത് എടുക്കും?', WHITE, SUN, 130, 134))
    L, d = layer(); s_ = 'EXAMPLE · APPROX. · സർവീസ്, പലിശ, ബാറ്ററി ചേർത്തിട്ടില്ല' if n in (4, 5, 6, 11, 12) else 'EXAMPLE · APPROX.'; d.text((CX, 1500), s_, font=ml(30), fill=(255, 255, 255, 225), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0, 140)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
