# Inside EP6 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/petrol06_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
from auto31_post import yellow
B = os.path.join(ROOT, 'build', 'inside06'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c'] + [EV['end'] + 9]; SUN = (255, 205, 60); MINT = (90, 235, 140); SKY = (120, 200, 255)
S = [0, T[2], T[4], T[6], T[7], T[10], T[13], T[16], T[17], T[20], T[21], T[23], T[25], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def rup(a, b, ca, cb, sa=112, z=190, y=320): return lambda d: (big(d, y, a, sa, ca), big(d, y + 165, b, 0, cb, la(z)) if b else None)   # a Malayalam line over a Latin figure
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.20)).enhance(1.05)); im.paste(yellow(im.convert('RGB'))) if n in (11, 13) else None
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 300, 'നിങ്ങൾ അടിക്കുന്ന', 112, WHITE); big(d, 458, 'പെട്രോളിൽ?', 166, SUN); put(im, L, 1)
    C(T[1] - .05, S[1], rup('പെട്രോളല്ല!' if t >= T[1] + 1.0 else 'ഇത്...', '20%', MINT, SUN, 120, 200))
    C(S[1] + .05, T[3] - .05, one('എന്താണത്?', 160, SUN)); C(T[3] - .03, S[2], two('കണ്ടുപിടിക്കാൻ', 'കുറച്ച് വെള്ളം', WHITE, SKY, 110, 134), .08)
    C(S[2] + .05, T[5] - .05, rup('പെട്രോൾ', '100 ml', SUN, WHITE)); C(T[5] - .03, S[3], rup('വെള്ളം', '30 ml', SKY, WHITE), .08)
    C(S[3] + .05, S[4], two('കുലുക്കി', 'അനക്കാതെ വെക്കുന്നു', WHITE, SUN, 130, 104))
    P(S[4] + .25, T[8] + .1, 'pet', 'പെട്രോൾ', SUN); P(S[4] + .95, T[8] + .1, 'wat', 'വെള്ളം', SKY, INK, 62)
    C(T[8] - .03, T[9] - .05, rup('വെള്ളം', '30 ml', SKY, WHITE)); C(T[9] - .03, S[5], rup('ഏകദേശം', '50 ml', WHITE, MINT, 112, 200), .08)
    C(S[5] + .05, T[11] - .05, rup('എവിടുന്ന് വന്നു?', '+20 ml', WHITE, MINT)); C(T[11] - .03, T[12] - .05, one('എഥനോൾ', 190, MINT), .08); C(T[12] - .03, S[6], two('എഥനോൾ', 'ഒരു ആൽക്കഹോൾ', MINT, WHITE, 150, 112), .08)
    C(S[6] + .05, S[7], two('ഉണ്ടാക്കുന്നത്', 'അരി' if t >= T[15] - .05 else 'ചോളം' if t >= T[14] - .05 else '', WHITE, SUN, 110, 170))
    C(S[7] + .05, S[8], two('വാങ്ങുന്ന എണ്ണ', 'കുറയ്ക്കാൻ', WHITE, MINT, 116, 150))
    C(S[8] + .05, T[18] - .05, rup('പമ്പുകളിൽ പരിശോധന', '17', WHITE, SUN)); C(T[18] - .03, S[9], rup('എഥനോൾ', '17–20%', MINT, WHITE), .08)
    C(S[9] + .05, S[10], two('എഥനോളിന്', 'ശക്തി കുറവ്', WHITE, REDT, 124, 150)); P(S[9] + .7, S[10] - .05, 'fp', 'പെട്രോൾ', SUN, INK, -90, 46); P(S[9] + 1.0, S[10] - .05, 'fe', 'എഥനോൾ', MINT, INK, -90, 46)
    C(S[10] + .05, T[22] - .05, two('മൈലേജ്', 'കുറഞ്ഞത്?', WHITE, SUN, 130, 150)); C(T[22] - .03, S[11], rup('മൈലേജ് കുറവ്', '2–6%', WHITE, REDT), .08)
    C(S[11] + .05, T[24] - .05, rup('പെട്രോളിന്', '₹100', WHITE, SUN)); C(T[24] - .03, S[12], rup('നഷ്ടം, പരമാവധി', '₹6', WHITE, REDT, 104, 200), .08)
    C(S[12] + .05, 99, two('നിങ്ങളുടെ വണ്ടിക്ക്', 'മൈലേജ് കുറഞ്ഞോ?', WHITE, SUN, 100, 118))
    F = {3: 'ലാബിൽ മാത്രം ചെയ്യുന്ന പരിശോധന', 4: 'ലാബിൽ മാത്രം ചെയ്യുന്ന പരിശോധന', 5: 'ലാബിൽ മാത്രം ചെയ്യുന്ന പരിശോധന', 9: 'കേരള സർക്കാർ ലാബ് റിപ്പോർട്ട് · ചിത്രീകരണം', 11: 'E10 പെട്രോളുമായി താരതമ്യം · ഔദ്യോഗിക പരിശോധന', 12: 'E10 പെട്രോളുമായി താരതമ്യം · ഔദ്യോഗിക പരിശോധന · APPROX.'}.get(n)
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(32), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
