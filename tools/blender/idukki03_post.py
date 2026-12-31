# Inside EP3 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/idukki03_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARGV = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto31_post as P31
from auto31_post import *
B = os.path.join(ROOT, 'build', 'inside03'); src = ARGV[0] if ARGV else os.path.join(B, 'frames'); dst = ARGV[1] if len(ARGV) > 1 else os.path.join(B, 'final'); NW = int(ARGV[2]) if len(ARGV) > 2 else 3
os.makedirs(dst, exist_ok=True); S = json.load(open(os.path.join(B, 'shots.json'))) + [70]; GOLDY = (255, 214, 64); REDT = (255, 92, 80); BLU = (120, 200, 255); ORA = (255, 160, 70)
def big(d, y, s, size, col, f=None, sw=10):
    while not f and size > 40 and d.textlength(s, font=ml(size)) > 830: size -= 4
    P31.big(d, y, s, size, col, f, sw)
def pin(im, a, anc, s, col=WHITE, fg=INK, dy=-150, size=46, dot=True):   # a name above a real place, with a line down to it
    if a <= 0 or not anc or anc[2] <= 0: return
    L, d = layer(); x, y = anc[0] * W, anc[1] * H; w = d.textlength(s, font=ml(size)) / 2 + 36; tx = max(60 + w, min(930 - w, x)); ty = max(300, min(1480, y + dy * (.7 + .3 * a)))
    if dot: d.line([x, y, tx, ty + 30], fill=WHITE + (255,), width=5); d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=col + (255,), outline=WHITE + (255,), width=5)
    d.rounded_rectangle([tx - w + 4, ty - 42 + 6, tx + w + 4, ty + 42 + 6], 26, fill=(0, 0, 0, 90)); d.rounded_rectangle([tx - w, ty - 42, tx + w, ty + 42], 26, fill=col + (255,)); d.text((tx, ty), s, font=ml(size), fill=fg, anchor='mm'); put(im, L, a)
def tv(im, t):        # the 2018 television picture
    L, d = layer(); d.rectangle([0, 0, W, H], fill=(14, 14, 18, 255)); d.rounded_rectangle([34, 60, W - 34, H - 60], 90, fill=(0, 0, 0, 0)); d.rounded_rectangle([34, 60, W - 34, H - 60], 90, outline=(70, 72, 82, 255), width=8)
    for y in range(64, H - 64, 6): d.line([42, y, W - 42, y], fill=(0, 0, 0, 26), width=2)
    d.ellipse([88, 236, 116, 264], fill=(235, 40, 40, 255 if (t * 1.6) % 1 < .6 else 90)); d.text((134, 250), '2018', font=la(52), fill=WHITE + (255,), anchor='lm', stroke_width=5, stroke_fill=INK); put(im, L, 1)
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=92, sb=120, y=340: (lambda d: (big(d, y, a, sa, ca), big(d, y + 145, b, sb, cb)))
    if n in (1, 3): tv(im, t)
    if t < 4.0: L, d = layer(); big(d, 370, 'ഇത് ഇടുക്കി ഡാം', 118, WHITE); big(d, 525, 'അല്ല!', 160, REDT); put(im, L, 1)
    card(im, t, 4.88, 6.05, lambda d: big(d, 360, 'ഇല്ല!', 190, REDT), .08)
    card(im, t, 6.15, S[2], lambda d: (big(d, 400, '0', 0, LIME, la(300)), big(d, 610, 'ഷട്ടർ', 120, WHITE)), .1)
    card(im, t, S[2] + .15, S[3], lambda d: big(d, 390, 'പിന്നെ ഇത് എന്താണ്?', 110, GOLDY), .1)
    card(im, t, 10.4, S[4], two('വെള്ളം', 'എങ്ങോട്ട് പോകും?', BLU, WHITE, 120, 104), .12)
    card(im, t, 15.45, S[5], lambda d: (tagline(d, 290, 'ഉയരം', INK, WHITE, 50), big(d, 440, '169 m', 0, LIME, la(200))), .12)
    card(im, t, 18.9, S[6], lambda d: (tagline(d, 290, 'ഏറ്റവും താഴെ കനം', INK, WHITE, 50), big(d, 440, '20 m', 0, LIME, la(200)), tagline(d, 575, 'ഏകദേശം', LIME, INK, 38)), .12)
    card(im, t, 22.1, S[7], two('ഇത്ര മെലിഞ്ഞ മതിൽ', 'എങ്ങനെ?', WHITE, GOLDY, 96, 140), .12)
    card(im, t, 25.5, S[8], two('രഹസ്യം', 'ഈ വളവ്!', WHITE, LIME, 100, 150), .1)
    card(im, t, 27.7, 29.75, lambda d: big(d, 350, 'വെള്ളം തള്ളുന്നു', 112, BLU), .12); card(im, t, 29.8, S[9], two('ഭാരം', 'മലകളിലേക്ക്', WHITE, ORA, 100, 124), .1)
    pin(im, win(t, 32.75, S[10], .15), A.get('hl'), 'കുറവൻ മല', ORA, INK, -170, 50); pin(im, win(t, 33.5, S[10], .15), A.get('hr'), 'കുറത്തി മല', ORA, INK, -170, 50)
    card(im, t, 35.2, S[11], two('ഡാമിനെ താങ്ങുന്നത്', 'മലകൾ!', WHITE, ORA, 92, 160), .12)
    card(im, t, 38.0, 39.75, lambda d: big(d, 350, 'ടിവിയിൽ കണ്ട ഷട്ടർ?', 104, WHITE), .12); card(im, t, 40.7, S[12], two('ചെറുതോണി', 'ഡാം', LIME, WHITE, 150, 120), .1)
    card(im, t, S[12] + .15, S[13], lambda d: (big(d, 380, '5', 0, LIME, la(230)), big(d, 560, 'ഷട്ടറും ഇവിടെ', 100, WHITE)), .1)
    card(im, t, 44.5, S[14], lambda d: (big(d, 340, 'തടാകം 1', 130, BLU), big(d, 490, 'ഡാം 3', 150, LIME) if t >= 45.8 else None), .12)
    pin(im, win(t, 45.85, S[14], .15), A.get('idukki'), 'ഇടുക്കി', LIME, INK, 130); pin(im, win(t, 46.2, S[14], .15), A.get('cheru'), 'ചെറുതോണി', LIME, INK, -130); pin(im, win(t, 46.55, S[14], .15), A.get('kula'), 'കുളമാവ്', LIME, INK, -130)
    card(im, t, 47.85, S[15], two('മൂന്നാമത്തെ ഡാം', 'കുളമാവ്', WHITE, LIME, 92, 150), .12)
    card(im, t, 50.0, S[16], lambda d: big(d, 350, 'മലയ്ക്കുള്ളിലേക്ക്...', 104, BLU), .12)
    card(im, t, 53.25, S[17], lambda d: (tagline(d, 290, 'തുരങ്കം', INK, WHITE, 52), big(d, 440, '2 km', 0, LIME, la(200))), .12)
    card(im, t, S[17] + .3, S[18], lambda d: big(d, 350, 'കുത്തനെ താഴേക്ക്!', 116, GOLDY), .1)
    if 16 <= n <= 18: L, d = layer(); tagline(d, 1430, 'മുറിച്ചുകാണിച്ച ചിത്രം · NOT TO SCALE', INK, WHITE, 32); put(im, L, .85)
    card(im, t, 57.1, S[19], two('മൂലമറ്റം', 'ഭൂമിക്കടിയിൽ', LIME, WHITE, 140, 100), .12)
    card(im, t, 61.4, S[20], two('വെള്ളം തുറക്കുന്നത്', 'ചെറുതോണി', WHITE, LIME, 84, 144), .12); card(im, t, 63.6, S[21], two('കറന്റ് ഉണ്ടാക്കുന്നത്', 'മൂലമറ്റം', WHITE, LIME, 84, 144), .12)
    card(im, t, 65.75, 68.1, two('ഇടുക്കി ഡാമിന്റെ', 'ഒറ്റ ജോലി', WHITE, GOLDY, 92, 140), .12); card(im, t, 68.15, 80, two('അനങ്ങാതെ', 'പിടിച്ചുനിൽക്കുക', WHITE, LIME, 120, 110), .12)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARGV[3].split(',')] if len(ARGV) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
