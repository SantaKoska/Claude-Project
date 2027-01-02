# Inside EP11 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/brake11_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG5 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside11'); src = ARG5[0] if ARG5 else os.path.join(B, 'frames'); dst = ARG5[1] if len(ARG5) > 1 else os.path.join(B, 'final'); NW = int(ARG5[2]) if len(ARG5) > 2 else 3
os.makedirs(dst, exist_ok=True); EV = json.load(open(os.path.join(B, 'ev.json'))); T = EV['c']; SUN = (255, 205, 60); SKY = (120, 200, 255); MINT = (90, 235, 140)
S = [0, T[2], T[4], T[5], T[7], T[9], T[12], T[13], T[16], T[19], T[20], T[21], T[23], 99]
one = lambda s, z, c, y=380: (lambda d: big(d, y, s, z, c)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=96, sb=130, y=320: (lambda d: (big(d, y, a, sa, ca), b and big(d, y + 155, b, sb, cb)))
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05))
    C = lambda a, b, f, w=.1: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < T[1] - .05: L, d = layer(); big(d, 330, 'ബ്രേക്ക് പോയ', 130, WHITE); big(d, 510, 'ബസ്!', 230, REDT); put(im, L, 1)
    C(T[1] - .03, S[1], lambda d: (big(d, 320, '60-ഓളം പേർ', 150, SUN), big(d, 485, 'ഉള്ളിൽ', 130, WHITE)), .08)
    C(S[1] + .05, T[3] - .05, two('കണ്ടക്ടർ', 'പുറത്തേക്ക് ചാടി', WHITE, SUN, 130, 112)); C(T[3] - .03, S[2], one('രക്ഷപ്പെടാനല്ല!', 132, LIME), .08)
    C(S[2] + .05, S[3], two('2026 ഡിസംബർ 10', 'പാതാമ്പുഴ, കോട്ടയം', WHITE, SUN, 104, 100)); C(S[3] + .05, T[6] - .05, two('ഹാൻഡ് ബ്രേക്ക്', 'വേഗം കുറഞ്ഞു', WHITE, MINT, 118, 118)); C(T[6] - .03, S[4], two('പക്ഷേ', 'നിന്നില്ല', WHITE, REDT, 120, 190), .08)
    C(S[4] + .05, T[8] - .05, two('എം. പി. പിങ്കി', 'KSRTC കണ്ടക്ടർ', SUN, WHITE, 130, 96)); C(T[8] - .03, S[5], two('1 കല്ല്', 'പോരാ!' if t >= T[9] - .25 else 'ചക്രത്തിന് മുന്നിൽ', WHITE, REDT if t >= T[9] - .25 else SUN, 170, 190 if t >= T[9] - .25 else 96), .08)
    C(S[5] + .05, T[10] - .02, one('പോരാ!', 220, REDT), .05); C(T[10], T[11] - .05, two('ഓടയിൽ നിന്ന്', 'വലിയ കല്ല്', WHITE, SUN, 120, 150)); C(T[11] - .03, S[6], one('ബസ് നിന്നു!', 180, LIME), .08)
    C(S[6] + .05, S[7], two('ഇത്ര വലിയ ബ്രേക്ക്', 'എങ്ങനെ പോകും?', WHITE, SUN, 110, 122))
    C(S[7] + .05, T[14] - .05, two('ബ്രേക്ക് പിടിപ്പിക്കുന്നത്', 'കാറ്റ്!' if t >= T[13] + 1.2 else '', WHITE, SKY, 88, 210)); C(T[14] - .03, T[15] - .05, two('കാറ്റ്', 'തീർന്നാലോ?', SKY, WHITE, 180, 140), .08); C(T[15] - .03, S[8], two('സ്പ്രിങ്', 'തനിയെ പിടിക്കും', SUN, WHITE, 180, 116), .08)
    P(T[13] + 1.2, T[14] - .1, 'air', 'കാറ്റ്', SKY, INK, 190, 50); P(T[15] + .3, S[8] - .05, 'spg', 'സ്പ്രിങ്', SUN, INK, 190, 50)
    C(S[8] + .05, T[17] - .05, two('ഇറക്കത്തിലെ ശത്രു', 'ചൂട്', WHITE, REDT, 110, 230)); C(T[17] - .03, T[18] - .05, two('ചവിട്ടിപ്പിടിച്ചാൽ', 'ചുട്ടുപഴുക്കും', WHITE, REDT, 110, 130), .08); C(T[18] - .03, S[9], two('പിടിത്തം', 'കുറയും', WHITE, REDT, 160, 180), .08)
    C(S[9] + .05, S[10], two('ഇറക്കത്തിൽ', 'ചെറിയ ഗിയർ', WHITE, LIME, 130, 140)); C(S[10] + .05, S[11], two('എഞ്ചിൻ', 'പിടിച്ചുനിർത്തും', LIME, WHITE, 180, 112))
    C(S[11] + .05, T[22] - .05, two('ഈ ബസിന്റെ കാരണം', 'റിപ്പോർട്ടുകളിൽ ഇല്ല', WHITE, SUN, 100, 104)); C(T[22] - .03, S[12], two('2 കല്ലും', 'പിങ്കിയുടെ ധൈര്യവും', SUN, WHITE, 170, 98), .08)
    C(S[12] + .05, T[24] - .05, two('നിങ്ങൾ ആ ബസിൽ', 'ഉണ്ടായിരുന്നെങ്കിൽ?', WHITE, SUN, 120, 104)); C(T[24] - .03, 99, two('എന്ത്', 'ചെയ്യുമായിരുന്നു?', SUN, WHITE, 200, 116), .08)
    F = 'പുനരാവിഷ്കാരം · റിപ്പോർട്ടുകൾ പ്രകാരം' if n in (2, 4, 5, 6) else 'എയർ ബ്രേക്ക് · ലളിതമായ മാതൃക' if n in (8, 9) else None
    if F: L, d = layer(); d.text((CX, 1490), F, font=ml(34), fill=(255, 255, 255, 235), anchor='mm', stroke_width=5, stroke_fill=(0, 0, 0, 170)); put(im, L, 1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG5[3].split(',')] if len(ARG5) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
