# Split EP35 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/bus35_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'split35'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c']; SUN = (255, 205, 60); SKY = (120, 200, 255); MINT = (90, 235, 140)
S = [0, T[3], T[4], T[6], T[8], T[10], T[24], T[13], T[15], T[17], T[19], T[22], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, sa, ca), big(d, y + 165, b, 0, cb, la(z)) if b else None)   # a Malayalam line over a Latin figure
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.15)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 330, 'ബസിന്റെ മൈലേജ്', 112, WHITE); big(d, 500, '4 km/L', 0, REDT, la(200)); put(im, L, 1)
    C(T[1] - .03, T[2] - .05, rup('സ്കൂട്ടറിന്', '50 km/L', WHITE, SKY, 120, 180), .08); C(T[2] - .03, S[1], two('പക്ഷേ, ജയിക്കുന്നത്', 'ബസ്!', WHITE, SUN, 92, 210), .08)
    C(S[1] + .05, S[2], two('അതെങ്ങനെ?', '1 ലിറ്റർ വെച്ച് നോക്കാം', SUN, WHITE, 140, 92)); P(S[1] + .3, S[2] - .05, 'pet', 'സ്കൂട്ടർ', SKY, INK, -150, 50); P(S[1] + .5, S[2] - .05, 'die', 'ബസ്', MINT, INK, -150, 50)
    C(S[2] + .05, T[5] - .05, two('1 ലിറ്റർ പെട്രോൾ', 'സ്കൂട്ടർ, 1 ആൾ', WHITE, SKY, 108, 124)); C(T[5] - .03, S[3], rup('സ്കൂട്ടർ', '50 km', WHITE, SKY, 130, 200), .08)
    C(S[3] + .05, T[7] - .05, two('1 ലിറ്റർ ഡീസൽ', 'ബസ്', WHITE, MINT, 112, 170)); C(T[7] - .03, S[4], rup('ബസ്', '4 km', WHITE, REDT, 140, 200), .08)
    C(S[4] + .05, T[9] - .05, two('അകത്തേക്ക്', 'നോക്കൂ', WHITE, SUN, 130, 160)); C(T[9] - .03, S[5], two('50', 'പേരുണ്ട്!', SUN, WHITE, 230, 140, 300), .08)
    C(S[5] + .05, T[11] - .05, lambda d: big(d, 360, '4 × 50', 0, WHITE, la(200))); C(T[11] - .03, T[12] + .5, lambda d: (big(d, 300, '4 × 50 =', 0, WHITE, la(110)), big(d, 460, '200', 0, SUN, la(260))), .08); C(T[12] + .55, S[6], two('ഒരാളുടെ മൈലേജ്', '4 ഇരട്ടി!', WHITE, SUN, 104, 176), .08)
    C(S[6] + .05, T[25] - .05, two('സ്കൂട്ടറിൽ', '2 പേരായാലോ?', WHITE, SKY, 130, 140)); C(T[25] - .03, T[26] - .05, lambda d: big(d, 380, '50 × 2 = 100', 0, WHITE, la(140)), .08); C(T[26] - .03, S[7], two('നിറഞ്ഞ ബസ്', 'ഇപ്പോഴും ഇരട്ടി!', WHITE, SUN, 124, 126), .08)
    C(S[7] + .05, T[14] - .05, two('ബസ്', 'കാലിയാണെങ്കിലോ?', WHITE, REDT, 130, 108)); C(T[14] - .03, S[8], two('5 പേർ', 'മാത്രം', SUN, WHITE, 180, 140), .08)
    C(S[8] + .05, T[16] - .05, lambda d: big(d, 380, '4 × 5 = 20', 0, WHITE, la(150))); C(T[16] - .03, S[9], two('സ്കൂട്ടർ, 1 ആൾ', 'ജയിച്ചു!', SKY, WHITE, 120, 160), .08)
    C(S[9] + .05, T[18] - .05, two('ബസിന് ജയിക്കാൻ', 'എത്ര പേർ?', WHITE, SUN, 108, 160)); C(T[18] - .03, T[27] - .05, two('13', 'പേർ മതി!', SUN, WHITE, 250, 140, 300), .08); C(T[27] - .03, S[10], two('സ്കൂട്ടറിൽ 2 പേരെങ്കിൽ', '26 പേർ', WHITE, SUN, 88, 180), .08)
    C(S[10] + .05, T[20] - .05, two('ബസിന്റെ മൈലേജ്', 'കൂട്ടുന്നത്...', WHITE, SUN, 110, 130)); C(T[20] - .03, T[21] - .05, one('നിങ്ങളാണ്!', 176, LIME), .08); C(T[21] - .03, S[11], rup('ഓരോ ആളും', '+4 km', WHITE, SUN, 130, 200), .08)
    C(S[11] + .05, T[23] - .05, two('നാളെ', 'ജോലിക്ക്?', WHITE, SUN, 130, 160)); C(T[23] - .03, 99, two('സ്കൂട്ടറോ?', 'ബസോ?', SKY, SUN, 160, 190), .08)
    F = 'EXAMPLE · APPROX. · ഇന്ധനം മാത്രം' if n in (3, 4, 6, 7, 9, 10) else None
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(34), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
