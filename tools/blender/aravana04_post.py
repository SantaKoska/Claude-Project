# Inside EP4 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/aravana04_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARG4 = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from idukki03_post import *
B = os.path.join(ROOT, 'build', 'inside04'); src = ARG4[0] if ARG4 else os.path.join(B, 'frames'); dst = ARG4[1] if len(ARG4) > 1 else os.path.join(B, 'final'); NW = int(ARG4[2]) if len(ARG4) > 2 else 3
os.makedirs(dst, exist_ok=True); S = json.load(open(os.path.join(B, 'shots.json'))) + [80]; two = lambda a, b, ca=WHITE, cb=GOLDY, sa=92, sb=130, y=340: (lambda d: (big(d, y, a, sa, ca), big(d, y + 145, b, sb, cb)))
one = lambda s, z, c, y=370: (lambda d: big(d, y, s, z, c)); GHEE = (255, 190, 60); MINT = (180, 235, 170)
def note(im, s, y=1430): L, d = layer(); tagline(d, y, s, INK, WHITE, 32); put(im, L, .85)
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.14)).enhance(1.05)); C = lambda a, b, f, w=.12: card(im, t, a, b, f, w); P = lambda a, b, k, s, c=LIME, fg=INK, dy=-150, z=50: pin(im, win(t, a, b, .15), A.get(k), s, c, fg, dy, z)
    if t < S[1]: L, d = layer(); tagline(d, 262, 'ശബരിമല അരവണ', LIME, INK, 50); big(d, 450, '4+', 0, WHITE, la(250)); big(d, 625, 'ടിൻ ഓരോ സെക്കൻഡിലും', 84, GOLDY); tagline(d, 690, 'ശരാശരി', INK, WHITE, 36); put(im, L, 1)
    C(4.5, 5.86, one('ഒരാൾക്ക് കിട്ടുന്നത്', 104, WHITE)); C(5.9, 7.12, lambda d: (big(d, 400, '10', 0, REDT, la(270)), big(d, 600, 'ടിൻ മാത്രം!', 124, WHITE)), .08); C(7.16, S[2], one('എന്തുകൊണ്ട്?', 140, GOLDY), .1)
    C(8.25, 10.05, two('കുറച്ച് പാത്രം കൂടി', 'വെച്ചാൽ പോരേ?', WHITE, GOLDY, 92, 124)); C(10.3, 11.45, one('പോരാ!', 200, REDT, 390), .08); C(12.0, S[4], two('ഈ ടിന്നിന്', 'പിന്നാലെ...', WHITE, LIME, 104, 130))
    C(13.95, S[5], one('ശർക്കരപ്പാനി', 124, ORA, 350)); P(15.2, S[5], 'rice', 'അരി', WHITE, INK, -60, 56); C(16.4, S[6], one('പിന്നെ, നെയ്യ്', 128, GHEE, 350), .1)
    C(17.43, S[7], lambda d: (big(d, 340, 'താഴെ...', 104, WHITE), big(d, 500, 'തീയില്ല!', 170, REDT) if t >= 17.78 else None), .1)
    C(18.65, 19.5, one('ചൂടാക്കുന്നത്...', 112, WHITE, 350), .1); C(19.56, S[8], one('ആവി!', 210, ORA, 390), .08); P(19.7, S[8], 'jac', 'ആവി', ORA, INK, -190, 52)
    if n == 9: h = 3 * sm((t - 20.6) / 1.9); C(20.6, S[9], lambda d: (tagline(d, 270, 'ഏകദേശം', LIME, INK, 44), big(d, 440, '%d:%02d' % (int(h), int(h * 60) % 60), 0, WHITE, la(210)), big(d, 610, 'മണിക്കൂർ', 110, GOLDY)))
    C(23.4, 24.95, two('ഇനി ടിന്നിൽ', 'നിറയ്ക്കാം?', WHITE, GOLDY, 100, 140)); C(25.0, 25.9, one('ഇല്ല!', 220, REDT, 400), .08)
    C(25.98, 27.3, two('ചൂടോടെ', 'അടച്ചാൽ?', ORA, WHITE, 130, 130)); C(27.4, S[11], one('ആവി വെള്ളമാകും', 116, BLU, 350)); P(27.9, S[11], 'lid', 'വെള്ളത്തുള്ളി', BLU, INK, -190, 50)
    C(29.25, 30.2, one('അത് താഴെ വീണാൽ...', 104, WHITE, 350)); C(30.28, S[12], one('പൂപ്പൽ!', 200, MINT, 390), .08); P(30.45, S[12], 'surf', 'പൂപ്പൽ', MINT, INK, 230, 48)
    C(31.9, S[13], two('ആദ്യം', 'തണുപ്പിക്കണം', WHITE, BLU, 120, 134)); C(33.55, S[14], two('തണുപ്പിക്കാൻ മാത്രം', 'പ്രത്യേക അറകൾ', WHITE, BLU, 88, 124))
    C(35.9, 37.0, one('ഒരു രഹസ്യം', 140, GOLDY)); P(37.1, 38.5, 'bowl', 'പാൽപ്പായസം', WHITE, INK, -190, 52); C(38.62, S[15], two('പിറ്റേന്ന്', 'കേടാകും', WHITE, REDT, 110, 160), .1)
    C(39.95, 40.75, one('അരവണയോ?', 150, WHITE), .1); C(40.8, S[16], two('ദിവസങ്ങളോളം', 'ഇരിക്കും!', LIME, WHITE, 120, 150), .1); C(42.5, 43.1, one('കാരണം...', 120, WHITE), .1); C(43.15, S[17], one('പാലില്ല!', 190, GOLDY, 390), .1)
    C(44.6, 45.6, one('ഉള്ള വെള്ളമോ?', 120, BLU)); C(45.65, S[18], two('ശർക്കര', 'പിടിച്ചുവെക്കും', ORA, WHITE, 150, 116), .1); P(45.75, S[18], 'jag', 'ശർക്കര', ORA, INK, 330, 50)
    P(47.35, S[19], 'germ', 'അണു', LIME, INK, -200, 52); C(48.2, S[19], two('കുടിക്കാൻ', 'കിട്ടില്ല!', WHITE, REDT, 120, 160), .1)
    C(49.7, S[20], two('എന്തുകൊണ്ട്', '10 മാത്രം?', WHITE, GOLDY, 112, 150)); C(52.15, S[21], lambda d: (tagline(d, 262, 'ഒരു നിര = 1 ലക്ഷം ടിൻ · ഏകദേശം', INK, WHITE, 34), big(d, 370, 'ദിവസം ഉണ്ടാക്കുന്നത്', 84, WHITE), big(d, 505, '4 ലക്ഷം', 150, LIME)))
    C(54.6, 56.1, one('തിരക്കുള്ള ദിവസം വിറ്റത്', 88, WHITE, 340)); C(56.15, S[22], one('5 ലക്ഷത്തിലധികം!', 116, REDT, 350), .08); P(55.3, S[22], 'p0', '4 ലക്ഷം', LIME, INK, -70, 48); P(56.2, S[22], 'p1', '5 ലക്ഷം+', REDT, WHITE, -70, 48)
    C(57.9, S[23], two('പാത്രം മാത്രം', 'പോരാ', WHITE, REDT, 112, 160)); C(60.0, S[24], two('തണുപ്പിക്കാനുള്ള അറയും', 'കൂട്ടണം', BLU, WHITE, 84, 150)); C(62.1, S[25], one('തീ കൂട്ടാം', 150, ORA)); C(63.1, S[26], two('തണുക്കാൻ', 'സമയം വേണം', BLU, WHITE, 130, 130))
    C(65.3, 67.2, two('തീരുമാനം', 'നിങ്ങളുടേതെങ്കിൽ?', WHITE, GOLDY, 110, 110))
    if t >= 67.24: k = '10' if t < 67.75 else '20' if t < 68.25 else '50' if t < 68.75 else '?'; L, d = layer(); big(d, 300, 'ഒരാൾക്ക് എത്ര ടിൻ?', 100, WHITE); big(d, 490, k, 0, GOLDY if k == '?' else LIME, la(260)); put(im, L, min(1, (t - 67.24) / .12))
    if 5 <= n <= 8 or 10 <= n <= 12: note(im, 'മുറിച്ചുകാണിച്ച ചിത്രം · CUTAWAY', 1430)
    elif n in (18, 19): note(im, 'ലളിതമാക്കിയ ചിത്രം · SIMPLIFIED')
    elif n == 22: note(im, 'ഒരു നിര = 1 ലക്ഷം ടിൻ · ഏകദേശം')
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARG4[3].split(',')] if len(ARG4) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
