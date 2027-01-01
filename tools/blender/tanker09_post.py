# Inside EP9 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/tanker09_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside09'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c'] + [EV['end'] + 9]; SUN = (255, 205, 60); SKY = (120, 200, 255); ORG = (255, 150, 50)
S = [0, T[2], T[5], T[8], T[11], T[13], T[15], T[18], T[20], T[24], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, 0, ca, la(sa)), big(d, y + 155, b, z, cb))   # a Latin figure over a Malayalam line
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.15)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 335, '20,000 L', 0, SUN, la(190)); big(d, 500, 'പെട്രോൾ!', 150, WHITE); put(im, L, 1)
    C(T[1] - .03, S[1], two('റോഡിൽ', 'ഒരു ചങ്ങല!', WHITE, SUN, 130, 160), .08)
    C(S[1] + .05, T[3] - .05, one('മറന്നതാണോ?', 150, REDT)); C(T[3] - .03, T[4] - .05, two('മനഃപൂർവ്വം', 'ഇട്ടതാണ്', SUN, WHITE, 136, 140), .08); C(T[4] - .03, S[2], one('എന്തിന്?', 190, SUN), .08)
    C(S[2] + .05, T[7] - .05, two('ചീപ്പും', 'കടലാസും', WHITE, SKY, 140, 150)); C(T[7] - .03, S[3], two('സ്റ്റാറ്റിക്', 'കറന്റ്!', WHITE, SUN, 140, 180), .08)
    C(S[3] + .05, T[9] - .05, two('ടാങ്കറിലും', 'അതുതന്നെ', WHITE, SUN, 130, 146)); C(T[9] - .03, T[10] - .05, two('ഉള്ളിൽ', 'പെട്രോൾ ഇളകും', WHITE, ORG, 130, 128), .08); C(T[10] - .03, S[4], two('ചാർജ്', 'കൂടുന്നു', SUN, WHITE, 160, 150), .08)
    C(S[4] + .05, T[12] - .05, two('ഒരൊറ്റ', 'സ്പാർക്ക്!', WHITE, SKY, 140, 170)); C(T[12] - .03, S[5], one('തീ!', 230, ORG, 330), .08)
    C(S[5] + .05, T[14] - .05, two('അതിനാണ്', 'ചങ്ങല', WHITE, SUN, 130, 180)); C(T[14] - .03, S[6], two('ചാർജ്', 'ഭൂമിയിലേക്ക്!', SUN, WHITE, 150, 142), .08)
    C(S[6] + .05, T[16] - .05, two('ചങ്ങലയെ മാത്രം', 'വിശ്വസിക്കരുത്!', WHITE, REDT, 104, 124)); C(T[16] - .03, T[17] - .05, one('അത് തേയും', 156, WHITE), .08); C(T[17] - .03, S[7], two('പിന്നെ', 'റോഡിൽ തൊടില്ല!', WHITE, REDT, 120, 124), .08)
    C(S[7] + .05, T[19] - .2, two('ശരിക്കുള്ള രക്ഷകൻ', 'പമ്പിൽ', WHITE, LIME, 98, 180)); C(T[19] - .15, S[8], two('10 മിനിറ്റ്', 'അനങ്ങരുത്', SUN, WHITE, 150, 140), .08)
    C(S[8] + .05, T[21] - .05, two('പൈപ്പിനും', 'മുൻപേ...', WHITE, SUN, 130, 150)); C(T[21] - .03, T[22] - .05, two('ഈ ചെറിയ', 'കമ്പി!', WHITE, LIME, 130, 190), .08); C(T[22] - .03, T[23] - .05, two('ചാർജ് മുഴുവൻ', 'ഭൂമിയിലേക്ക്', SUN, WHITE, 120, 142), .08); C(T[23] - .03, S[9], two('അത്', 'നിയമമാണ്!', WHITE, LIME, 130, 170), .08)
    C(S[9] + .05, T[25] - .05, two('നിങ്ങളുടെ നാട്ടിലെ', 'ടാങ്കറിൽ', WHITE, SUN, 104, 160)); C(T[25] - .03, 99, two('ചങ്ങല', 'ഇപ്പോഴും ഉണ്ടോ?', SUN, WHITE, 160, 120), .08)
    F = {4: 'മുറിച്ചുകാണിച്ച ചിത്രം', 5: 'ചിത്രീകരണം', 6: 'മുറിച്ചുകാണിച്ച ചിത്രം', 7: 'ചിത്രീകരണം', 8: 'IOCL Marketing Discipline Guidelines 2024' if t > T[19] else None, 9: 'Petroleum Rules, 2002' if t > T[23] - .05 else None}.get(n)
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(34) if ord(F[0]) > 3000 else la(34), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
