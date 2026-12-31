# Inside EP2 post: upscale, bloom, grain, then titles and pins (no narration captions: house rule).
# python3 tools/blender/wheels02_post.py [src] [dst] [workers] [frames csv]
import sys, os, json
ARGV = sys.argv[1:]; sys.argv = sys.argv[:1] + ['/tmp', '/tmp']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto31_post as P31
from auto31_post import *
B = os.path.join(ROOT, 'build', 'inside02'); src = ARGV[0] if ARGV else os.path.join(B, 'frames'); dst = ARGV[1] if len(ARGV) > 1 else os.path.join(B, 'final'); NW = int(ARGV[2]) if len(ARGV) > 2 else 3
os.makedirs(dst, exist_ok=True); S = json.load(open(os.path.join(B, 'shots.json'))) + [65.6]; GOLDY = (255, 214, 64); REDT = (255, 92, 80)
def big(d, y, s, size, col, f=None, sw=10):   # like auto31_post.big, but never wider than the safe area
    while not f and size > 40 and d.textlength(s, font=ml(size)) > 830: size -= 4
    P31.big(d, y, s, size, col, f, sw)
def num(im, a, anc, s, col=LIME, fg=INK, r=58, dy=0):
    if a <= 0 or not anc or anc[2] <= 0: return
    L, d = layer(); x, y = anc[0] * W, anc[1] * H + dy; r = r * (.8 + .2 * a); x = max(60 + r, min(930 - r, x)); d.ellipse([x - r + 4, y - r + 7, x + r + 4, y + r + 7], fill=(0, 0, 0, 100)); d.ellipse([x - r, y - r, x + r, y + r], fill=col + (255,), outline=WHITE + (255,), width=6); d.text((x, y), s, font=la(int(r * 1.15)), fill=fg, anchor='mm'); put(im, L, a)
def overlay(im, t, A):
    n = max(i for i, s in enumerate(S[:-1]) if t >= s) + 1; g = ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.18)).enhance(1.04)
    im.paste(g if n in (8, 11, 12, 13, 14, 15) or A.get('sco') else yellow(g)); two = lambda a, b, ca=WHITE, cb=GOLDY, sa=92, sb=120, y=330: (lambda d: (big(d, y, a, sa, ca), big(d, y + 145, b, sb, cb)))
    # hook
    if t < 1.80: L, d = layer(); big(d, 330, 'സ്റ്റിയറിങ് വീൽ', 122, WHITE); (big(d, 485, 'ഇല്ല!', 150, REDT) if t >= 1.02 else None); put(im, L, 1)
    card(im, t, 1.80, S[1], lambda d: big(d, 330, 'എന്തുകൊണ്ട്?', 130, GOLDY), .12)
    card(im, t, 4.0, 6.5, lambda d: big(d, 330, 'ആദ്യം ഉണ്ടാക്കിയത്...', 100, WHITE)); card(im, t, 6.55, S[2], two('നിങ്ങളെ കയറ്റാൻ', 'അല്ല!', WHITE, REDT, 100, 150), .1)
    card(im, t, S[2] + .1, S[3], lambda d: big(d, 330, 'പിന്നെ എന്തിന്?', 122, GOLDY), .12)
    card(im, t, 9.35, S[4], two('എന്തുകൊണ്ട്', '3 ചക്രം മാത്രം?', WHITE, GOLDY, 92, 112), .12)
    for i, k in enumerate(('w1', 'w3', 'w2')): num(im, win(t, 10.15 + .28 * i, S[4], .16), A.get(k), str(i + 1), dy=-118)
    card(im, t, 12.35, S[5], lambda d: big(d, 330, 'അതിന്റെ മിടുക്ക്', 116, LIME)); card(im, t, 14.95, S[6], lambda d: big(d, 330, 'മുന്നിൽ ഒറ്റ ചക്രം', 104, WHITE), .12)
    # turning circles
    card(im, t, 16.6, 19.4, lambda d: (tagline(d, 262, 'തിരിയാൻ വേണ്ട റേഡിയസ്', INK, WHITE, 46), big(d, 455, '2.9 m', 0, LIME, la(190))))
    card(im, t, 19.45, S[7], lambda d: (tagline(d, 262, 'തിരിയാൻ വേണ്ട റേഡിയസ്', INK, WHITE, 46), d.text((270, 430), '2.9 m', font=la(110), fill=LIME, anchor='mm', stroke_width=10, stroke_fill=INK), d.text((700, 430), '4.6 m', font=la(150), fill=REDT, anchor='mm', stroke_width=10, stroke_fill=INK), pill(d, 270, 510, 'ഓട്ടോ', ml(42), LIME + (255,), INK, anchor='c'), pill(d, 700, 530, 'പഴയ ആൾട്ടോ', ml(42), RED + (255,), WHITE, anchor='c')))
    # stools, then the price of it
    card(im, t, 23.6, 26.35, two('4 കാൽ', 'ആടും', WHITE, REDT, 110, 130)); card(im, t, 26.45, S[8], two('3 കാൽ', 'ആടില്ല', WHITE, LIME, 110, 130), .12)
    card(im, t, 28.75, 30.45, lambda d: big(d, 330, 'വേഗത്തിൽ വളച്ചാൽ...', 98, WHITE)); card(im, t, 30.5, S[9], lambda d: big(d, 330, 'മറിയാം!', 150, REDT), .1)
    card(im, t, 32.4, S[10], lambda d: big(d, 330, 'കഥ തുടങ്ങുന്നത്...', 108, WHITE))
    # Italy 1948
    card(im, t, S[10] + .05, S[11], lambda d: (big(d, 370, '1948', 0, GOLDY, la(210)), tagline(d, 500, 'ഇറ്റലി', GOLDY, INK, 54) if t > 37.1 else None), .12)
    card(im, t, 38.3, 39.5, lambda d: big(d, 330, 'വെസ്പ സ്കൂട്ടർ', 122, WHITE)); card(im, t, 39.6, S[12], lambda d: big(d, 330, 'മുൻഭാഗം മാത്രം', 116, GOLDY), .12)
    card(im, t, 42.0, 43.5, lambda d: big(d, 330, '+ 2 ചക്രം', 130, LIME), .12); card(im, t, 43.6, S[13], two('+ 2 ചക്രം', '+ സാധനം വെക്കാൻ തട്ട്', LIME, GOLDY, 100, 84), .12)
    num(im, win(t, 46.15, S[14], .15), A.get('s1'), '1', GOLDY, dy=70); num(im, win(t, 47.1, S[14], .15), A.get('s3'), '2', dy=-50); num(im, win(t, 47.3, S[14], .15), A.get('s2'), '3', dy=-50)
    card(im, t, 46.15, S[14], lambda d: big(d, 340, '1' + (' + 2' if t >= 47.08 else '') + (' = 3' if t >= 48.95 else ''), 0, WHITE if t < 48.95 else LIME, la(170)), .12)
    # India
    card(im, t, 50.1, S[15], lambda d: (tagline(d, 262, 'ഇന്ത്യ', LIME, INK, 50), big(d, 420, 'എൻ. കെ. ഫിറോദിയ', 104, WHITE)))
    card(im, t, 53.45, 54.35, lambda d: big(d, 330, 'സാധനത്തിന് പകരം...', 100, WHITE), .12); card(im, t, 54.4, S[16], lambda d: big(d, 330, 'സീറ്റ്!', 150, GOLDY), .12)
    card(im, t, 55.75, 57.05, lambda d: big(d, 330, 'പേര്...', 120, WHITE)); card(im, t, 57.08, S[17], lambda d: big(d, 340, 'ഓട്ടോറിക്ഷ', 160, GOLDY), .1)
    card(im, t, S[17] + .1, 60.33, two('ഇന്ന്', 'നിങ്ങളുടെ സീറ്റ്', LIME, WHITE, 96, 104)); card(im, t, 60.36, S[18], two('പണ്ട്', 'സാധനത്തിന്റെ സ്ഥലം', GOLDY, WHITE, 96, 96), .1)
    card(im, t, S[18] + .1, 63.45, lambda d: big(d, 330, 'ഡ്രൈവർ പിടിക്കുന്നത്...', 92, WHITE)); card(im, t, 63.5, 70, two('സ്കൂട്ടർ പോലൊരു', 'ഹാൻഡിൽ!', WHITE, GOLDY, 96, 150), .1)
K.src, K.dst, K.overlay = src, dst, overlay
if __name__ == '__main__':
    fs = [int(x) for x in ARGV[3].split(',')] if len(ARGV) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(K.process, fs, chunksize=8)
    print('post done', len(fs))
