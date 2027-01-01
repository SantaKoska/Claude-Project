# Inside EP8 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/power08_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside08'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c'] + [EV['end'] + 9]; SUN = (255, 205, 60); SKY = (120, 200, 255)
S = [0, T[2], T[3], T[4], T[6], T[7], T[8], T[9], T[12], T[14], T[16], T[18], T[20], T[21], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, sa, ca), big(d, y + 165, b, 0, cb, la(z)) if b else None)   # a Malayalam line over a Latin figure
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .55: L, d = layer(); big(d, 1000, 'നിങ്ങളുടെ ഫാൻ', 124, WHITE); big(d, 1155, 'കുടിച്ചത്?', 176, SUN); put(im, L, 1)
    C(T[1] - .05, S[1], rup('ഒരു രാത്രി', '370 L', WHITE, SKY, 120, 220))
    C(S[1] + .05, S[2], two('ഫാനിന്', 'എന്തിന് വെള്ളം?', WHITE, SUN, 130, 124, 1080)); C(S[2] + .05, S[3], two('ഇടുക്കിയിൽ', 'വെള്ളം വീഴ്ത്തിയാണ്', WHITE, SKY, 120, 108))
    C(S[3] + .05, T[5] - .05, one('ഡാമിലല്ല!', 170, REDT)); C(T[5] - .03, S[4], rup('അവിടെ നിന്ന്', '40+ km', WHITE, SUN), .08); C(S[4] + .05, S[5], two('ഒരു മലയ്ക്കുള്ളിൽ', 'മൂലമറ്റം', WHITE, LIME, 112, 150))
    C(S[5] + .05, S[6], two('വെള്ളം', 'മലയ്ക്കുള്ളിലേക്ക്', SKY, WHITE, 140, 104)); C(S[6] + .05, S[7], rup('താഴേക്ക്', '660 m', WHITE, LIME, 130, 210))
    C(S[7] + .05, T[10] - .05, one('പുറത്തേക്ക്!', 150, SKY)); C(T[10] - .03, T[11] - .05, rup('വേഗം, ഏകദേശം', '400 km/h', WHITE, SUN, 110, 168), .08); C(T[11] - .03, S[8], two('ബുള്ളറ്റ് ട്രെയിനിനേക്കാൾ', 'വേഗം!', WHITE, LIME, 90, 176), .08)
    C(S[8] + .05, T[13] - .05, two('പെൽട്ടൺ', 'ചക്രം', WHITE, SUN, 140, 150)); C(T[13] - .03, S[9], rup('ഒരു മിനിറ്റിൽ', '375 കറക്കം' if 0 else '375×', WHITE, SUN), .08)
    C(S[9] + .05, T[15] - .05, two('ജനറേറ്റർ', 'കൂടെ കറങ്ങും', LIME, WHITE, 150, 124)); C(T[15] - .03, S[10], two('കറന്റ്', 'റെഡി!', WHITE, SUN, 150, 180), .08);
    C(S[10] + .05, T[17] - .05, two('ഇങ്ങനെ', '6 യന്ത്രങ്ങൾ', WHITE, SUN, 120, 150)); C(T[17] - .03, S[11], two('ഭൂമിക്കടിയിൽ', 'ഒരൊറ്റ ഹാൾ', WHITE, LIME, 124, 150), .08)
    C(S[11] + .05, T[19] - .05, one('പക്ഷേ, സത്യം?', 134, SUN, 360)); C(T[19] - .03, S[12], two('ഒരു തുള്ളി പോലും', 'കുടിച്ചിട്ടില്ല!', WHITE, LIME, 108, 142), .08); C(S[12] + .05, S[13], two('വെള്ളം മുഴുവൻ', 'തൊടുപുഴയാറ്റിലേക്ക്', WHITE, SKY, 116, 98))
    C(S[13] + .05, T[22] - .05, two('ഒരു രാത്രി', 'എസി ഇട്ടാലോ?', WHITE, SKY, 120, 138, 1080)); C(T[22] - .03, 99, rup('എസിക്ക്', '? L', SKY, SUN, 150, 230, 1070), .08)
    F = {1: 'ഇടുക്കി കറന്റാണെങ്കിൽ · 75 W ഫാൻ · 8 മണിക്കൂർ · APPROX.', 3: 'ഉപഗ്രഹ ചിത്രം: EOX, Copernicus Sentinel-2', 4: 'ഉപഗ്രഹ ചിത്രം: EOX, Copernicus Sentinel-2', 5: 'മുറിച്ചുകാണിച്ച ചിത്രം · NOT TO SCALE', 6: 'മുറിച്ചുകാണിച്ച ചിത്രം · NOT TO SCALE', 7: 'മുറിച്ചുകാണിച്ച ചിത്രം · NOT TO SCALE', 8: 'ഞങ്ങളുടെ കണക്ക് · APPROX.', 9: 'ചിത്രീകരണം · SLOWED DOWN', 10: 'ചിത്രീകരണം · SLOWED DOWN'}.get(n)
    if F and not (n == 1 and t < T[1]): L, d = layer(); d.text((CX, 1490), F, font=ml(32), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
