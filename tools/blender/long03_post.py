# Long video 03 post (1920x1080): upscale, light sharpen, bloom, vignette, grain, then chapter tag, titles, pins and numbers (no narration captions: house rule).
# python3 tools/blender/long03_post.py [src] [dst] [workers] [frames csv]
import sys, os, json, math
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); B = os.path.join(ROOT, 'build', 'long03'); A_ = sys.argv[1:]
src = A_[0] if A_ else os.path.join(B, 'frames'); dst = A_[1] if len(A_) > 1 else os.path.join(B, 'final'); NW = int(A_[2]) if len(A_) > 2 else 3; os.makedirs(dst, exist_ok=True)
FPS, W, H = 24, 1920, 1080; RQ = ImageFont.Layout.RAQM; _c = {}
def ml(n): return _c.setdefault(('m', n), ImageFont.truetype(os.path.join(ROOT, 'assets/fonts_ttf/baloo-chettan-2-800-full.ttf'), n, layout_engine=RQ))
def la(n): return _c.setdefault(('l', n), ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', n))
WHITE, INK, LIME, SUN, RED, SKY, ORA = (255, 255, 255), (16, 22, 34), (190, 242, 60), (255, 205, 60), (255, 92, 80), (120, 200, 255), (255, 160, 70)
K = json.load(open(os.path.join(B, 'ev.json'))); END = K['end']; K = K['k']; K['cups'] = K['jet'] + 4.4; K['end'] = END + 2
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u))); win = lambda t, a, b, f=.22: min(sm((t - a) / f), 1 - sm((t - b + f) / f))
yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2); VIG = np.clip(1 - .36 * np.clip(r - .46, 0, 1) ** 1.5, 0, 1)[:, :, None].astype(np.float32); _r = np.random.default_rng(3); GRAIN = [_r.normal(0, 1, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
SH_ = Image.fromarray((np.clip((yy / H - .55) / .45, 0, 1) ** 1.3 * np.clip(1.25 - xx / W, 0, 1) * 165).astype(np.uint8))   # soft shade under the titles, bottom left
def layer(): L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)
def put(im, L, a, dx=0, dy=0):
    if a <= 0: return
    if a < 1: L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(L, (0, 0)) if not (dx or dy) else im.paste(Image.alpha_composite(im, L.transform(L.size, Image.AFFINE, (1, 0, dx, 0, 1, dy))))
def tx(d, x, y, s, f, c, an='ls', sw=9): d.text((x, y + 6), s, font=f, fill=(0, 0, 0, 105), anchor=an, stroke_width=sw, stroke_fill=(0, 0, 0, 62)); d.text((x, y), s, font=f, fill=c, anchor=an, stroke_width=sw, stroke_fill=INK)
isl = lambda s: all(ord(c) < 0x300 or c in '₹·×³' for c in s)
def title(im, t, a, b, small, big, c=SUN, z=None, cs=WHITE):
    v = win(t, a + .06, b - .04)
    if v <= 0: return
    im.paste(INK, (0, 0), SH_.point(lambda q: int(q * v))); L, d = layer(); z = z or (172 if isl(big) else 128); f = la(z) if isl(big) else ml(z)
    while d.textlength(big, font=f) > 1500: z -= 6; f = la(z) if isl(big) else ml(z)
    tx(d, 96, 968, big, f, c); small and tx(d, 100, 968 - z - 8, small, la(52) if isl(small) else ml(62), cs, sw=7); put(im, L, v, 0, (v - 1) * 22)
def pin(im, a, anc, s, col=LIME, dy=-150, z=50):
    if a <= 0 or not anc or anc[2] <= 0 or not (-.05 < anc[0] < 1.05): return
    L, d = layer(); x, y = anc[0] * W, anc[1] * H; f = la(z - 6) if isl(s) else ml(z); w = d.textlength(s, font=f) / 2 + 34; cx = max(60 + w, min(W - 60 - w, x)); cy = max(188, min(H - 90, y + dy)); d.line([x, y, cx, cy], fill=WHITE + (255,), width=5); d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=col + (255,), outline=WHITE + (255,), width=4)
    d.rounded_rectangle([cx - w + 4, cy - 38, cx + w + 4, cy + 46], 24, fill=(0, 0, 0, 90)); d.rounded_rectangle([cx - w, cy - 42, cx + w, cy + 42], 24, fill=col + (255,)); d.text((cx, cy), s, font=f, fill=INK, anchor='mm'); put(im, L, a, 0, (a - 1) * 14)
def note(im, t, a, b, s):
    v = win(t, a, b)
    if v > 0: L, d = layer(); d.text((W - 60, H - 40), s, font=ml(32), fill=WHITE + (235,), anchor='rs', stroke_width=4, stroke_fill=(0, 0, 0, 180)); put(im, L, v)
CH = [('y22', '1', '1922, കൊടുംകാട്'), ('grav', '2', 'വളവിന്റെ രഹസ്യം'), ('can', '3', 'ഐസും മനുഷ്യരും'), ('fill', '4', 'മുങ്ങിയ നാട്'), ('y18', '5', 'പ്രളയം, 2018'), ('how', '6', 'വെള്ളം, കറന്റ്'), ('ret', '7', 'കൊലുമ്പൻ')]
def chapter(im, t):
    for i, (c, n, s) in enumerate(CH):
        b = K[CH[i + 1][0]] if i + 1 < len(CH) else K['name']; v = win(t, K[c] + .05, b - .05, .35)
        if v > 0: L, d = layer(); f = ml(40); w = d.textlength(s, font=f); d.rounded_rectangle([60, 48, 60 + 74 + w + 40, 116], 34, fill=INK + (205,)); d.ellipse([66, 54, 122, 110], fill=LIME + (255,)); d.text((94, 82), n, font=la(36), fill=INK, anchor='mm'); d.text((140, 84), s, font=f, fill=WHITE, anchor='lm'); put(im, L, v)
# (from cue, to cue, small line, big line, colour). Cues are names, "name+1.5" is allowed
TT = [('0', 'lake', 'കേരളത്തിലെ ഓരോ ആൾക്കും', '57,000 ലിറ്റർ', SUN), ('lake', 'wall', 'അത്രയും വെള്ളം', 'ഒരൊറ്റ തടാകത്തിൽ', SKY), ('wall', 'w20', 'പിടിച്ചുനിർത്തുന്നത്', 'ഈ മതിൽ', WHITE), ('w20', 'who', 'ഏറ്റവും താഴെ, കനം', '20 m', LIME), ('who+.2', 'never', 'സ്ഥലം കാണിച്ചുകൊടുത്തത്', 'കാടിനെ അറിയുന്ന ഒരാൾ', WHITE), ('never', 'rew', 'പക്ഷേ, ഈ ഡാം', 'അദ്ദേഹം കണ്ടില്ല', RED), ('rew', 'y22', '100 വർഷം', 'പിന്നോട്ട്', SUN),
      ('y22+.1', 'john', 'ഇടുക്കി', '1922', SUN), ('john+.3', 'kol', 'മലങ്കര എസ്റ്റേറ്റ് സൂപ്രണ്ട്', 'W. J. John', WHITE), ('kol+1.2', 'guide', 'ആദിവാസി മൂപ്പൻ', 'കൊലുമ്പൻ', LIME), ('guide', 'two', 'വഴി കാട്ടിയത്', 'കൊലുമ്പൻ', LIME), ('river', 'idea', 'നടുവിലൂടെ', 'പെരിയാർ', SKY), ('close', 'sea', 'ഈ വിടവ്', 'അടച്ചാലോ?', SUN), ('sea', 'rep', 'പിന്നിൽ', 'ഒരു കടൽ!', SKY), ('rep', 'y40', 'ആശയം', 'സർക്കാരിന് മുന്നിൽ', WHITE), ('y40', 'grav', 'പണി തുടങ്ങാൻ പിന്നെയും', '40+ വർഷം', SUN),
      ('grav', 'more', 'സാധാരണ ഡാം', 'സ്വന്തം ഭാരം', ORA), ('more', 'gift', 'ഉയരം കൂടിയാൽ', 'കോൺക്രീറ്റും കൂടും', WHITE), ('gift', 'curve', 'രണ്ട് വശത്തും', 'ഉറച്ച പാറ', LIME), ('curve', 'paper', 'മതിൽ', 'വളച്ചാലോ?', SUN), ('paper', 'bend', 'നേരെ നിർത്തിയ കടലാസ്', 'വീഴും', RED), ('bend', 'holds', 'വളച്ച്, പുസ്തകങ്ങൾക്കിടയിൽ', 'ഇനി തള്ളൂ', WHITE), ('holds', 'books', 'ഭാരം പോകുന്നത്', 'രണ്ട് വശത്തേക്ക്', LIME), ('books+2.4', 'carry', 'വെള്ളം തള്ളുമ്പോൾ', 'മലകളിലേക്ക് അമരും', ORA), ('carry', 'proof', 'ഡാമിനെ താങ്ങുന്നത്', 'രണ്ട് മലകൾ', LIME),
      ('proof+1', 'proof+4.6', 'തൊട്ടടുത്ത്, നേരെയുള്ള ഡാം', 'ചെറുതോണി', WHITE), ('proof+4.7', 'cube', 'ഉയരം, ഇടുക്കിയേക്കാൾ', '30 m കുറവ്', SUN), ('x3', 'can', 'ചെറുതോണിക്ക് കോൺക്രീറ്റ്', '3.5 ഇരട്ടിയിലധികം', SUN),
      ('can', 'y69', 'കാനഡയുടെ സഹായം', '1967', SUN), ('y69', 'men', 'ഡാമിന്റെ പണി തുടങ്ങി', '1969', SUN), ('men', 'odd', 'തൊഴിലാളികൾ, ഏകദേശം', '15,000', LIME), ('odd', 'hot', 'വിചിത്രമായ പ്രശ്നം', 'ചൂട്!', RED), ('hot', 'crack', 'ഉറയ്ക്കുമ്പോൾ', 'സ്വയം ചൂടാകും', ORA), ('crack', 'blk', 'തണുക്കുമ്പോൾ', 'വിണ്ടുകീറും', RED), ('blk', 'ask', 'പണിതത്', 'കട്ടകളായി', WHITE), ('ask', 'ice', 'ചൂട് കുറയ്ക്കാൻ', 'ചേർത്തത്?', SUN), ('ice', 'vol', 'കോൺക്രീറ്റിൽ', 'ഐസ്!', SKY), ('vol', 'price', 'കോൺക്രീറ്റ്, ഘനമീറ്റർ', '4.6 ലക്ഷം', SUN), ('dead', 'addr', 'പണിക്കിടെ മരിച്ചവർ', '80+', WHITE), ('addr+7', 'fill', 'ചിലർ വീട്ടിൽ എത്തിയില്ല', 'വിലാസം തെറ്റായിരുന്നു', WHITE),
      ('fill', 'only', 'വെള്ളം നിറച്ചുതുടങ്ങി', '1973', SUN), ('only', 'che', 'ഈ ഡാം മാത്രം', 'പോരാ!', RED), ('che', 'kul', 'രണ്ടാമത്തേത്', 'ചെറുതോണി', LIME), ('kul', 'three', 'മൂന്നാമത്തേത്', 'കുളമാവ്', LIME), ('three', 'rise', 'തടാകം 1', 'ഡാം 3', LIME), ('rise+2.5', 'vai', 'ഇവിടെ', 'ഒരു നാടുണ്ടായിരുന്നു', WHITE), ('vai', 'y74', 'ഇപ്പോൾ തടാകത്തിനടിയിൽ', 'വൈരമണി', SUN), ('y74', 'back', 'വെള്ളത്തിനടിയിലായത്', '1974', SKY), ('back+1', 'ruin', 'വെള്ളം ഒരുപാട് താഴുമ്പോൾ', 'വീണ്ടും പുറത്ത്', WHITE), ('dark', 'gate', 'കേരളത്തിന്റെ വെളിച്ചത്തിന്', 'ഇരുട്ടിലായ നാട്', SUN), ('gate', 'nog', 'ഷട്ടറുള്ളത്', 'ചെറുതോണിക്ക് മാത്രം', LIME), ('nog', 'y18', 'ഇടുക്കി ഡാമിൽ ഷട്ടർ', '0', LIME),
      ('y18', 'a9', 'എന്താണ് സംഭവിച്ചത്?', '2018', RED), ('a9', 'one', '26 വർഷത്തിന് ശേഷം', 'ഓഗസ്റ്റ് 9', SUN), ('one', 'five', 'തുറന്നത്', 'ഒന്നാം ഷട്ടർ', WHITE), ('five', 'five+2.3', 'ഓഗസ്റ്റ് 10', '5 ഷട്ടറും!', RED), ('five+2.3', 'pool', 'ഓരോ സെക്കൻഡിലും', '7.5 ലക്ഷം L', SKY), ('pool', 'brg', 'ഒളിമ്പിക് നീന്തൽക്കുളം', '4 സെക്കൻഡ്', SUN), ('brg', 'down', 'ചെറുതോണി ടൗൺ', 'പാലം വെള്ളത്തിൽ', WHITE), ('down', 'a16', 'ജലനിരപ്പ്', 'അല്പം താഴ്ന്നു', LIME), ('a16', 'in25', 'മഴ നിന്നില്ല', 'ഓഗസ്റ്റ് 16', RED), ('hold', 'ft', 'ബാക്കി', 'തടാകം പിടിച്ചുവെച്ചു', WHITE), ('ft', 'left', 'അന്ന് രാത്രി', '2,402 അടി കടന്നു', SUN), ('left', 'cwc', 'പൂർണ്ണമായി നിറയാൻ ബാക്കി', 'ഒരടി പോലുമില്ല', RED), ('cwc', 'hc', 'കേന്ദ്ര ജല കമ്മീഷൻ', 'പ്രധാന കാരണം: മഴ', SKY), ('hc', 'open', 'കോടതി നിയമിച്ച അഭിഭാഷകൻ', 'കൈകാര്യത്തിൽ പിഴവ്', RED), ('open', 'how', 'തർക്കം', 'ഇന്നും തീർന്നിട്ടില്ല', WHITE),
      ('how', 'nom', 'വെള്ളം', 'എങ്ങനെ കറന്റാകും?', SUN), ('nom', 'ph', 'ഡാമിനടിയിൽ യന്ത്രം', 'ഒന്നുമില്ല', RED), ('ph', 'tun', 'അകലെ, മലയ്ക്കുള്ളിൽ', '40+ km', SUN), ('tun', 'drop', 'തുരങ്കം', '2 km', LIME), ('drop', 'four', 'കുത്തനെ താഴേക്ക്', '660 m', LIME), ('four', 'jet', 'ഉയരം, ഏകദേശം', '4 ഇടുക്കി ഡാം', SUN), ('jet+1.4', 'cups', 'വേഗം, ഏകദേശം', '400 km/h', SUN), ('cups', 'gen', 'വെള്ളം ഇടിക്കുന്നത്', 'ഈ കപ്പുകളിൽ', WHITE), ('gen+1', 'six', 'കറന്റ്', 'റെഡി!', SUN), ('six', 'aft', 'ഒരേ ഹാളിൽ', '6 യന്ത്രങ്ങൾ', LIME), ('aft', 'tod', 'പെരിയാറിലേക്ക്', 'മടങ്ങുന്നില്ല!', RED), ('tod', 'oth', 'ഒഴുകുന്നത്', 'തൊടുപുഴയാറ്റിലേക്ക്', SKY), ('oth', 'unit', 'മല തുരന്ന്', 'മറ്റൊരു പുഴയിലേക്ക്', SUN),
      ('unit', 'l620', 'ഒരു യൂണിറ്റിന്', 'എത്ര വെള്ളം?', SUN), ('l620', 'home', 'ഒരു യൂണിറ്റ്, ഏകദേശം', '620 L', SKY), ('home', 't3', 'ഒരു വീട്, ഒരു ദിവസം', '5 യൂണിറ്റ്', WHITE), ('t3', 'q', 'ഒരു ദിവസം', '3 വാട്ടർ ടാങ്ക്!', SUN), ('q+1.2', 'yr', 'തടാകം നിറഞ്ഞാൽ', 'എത്ര ദിവസത്തെ കറന്റ്?', SUN), ('yr', 'bat', 'ഒരു വർഷം?', '6 മാസം?', WHITE), ('shock+.9', 'qtr', 'കാരണം', 'നമ്മുടെ ഉപയോഗം കൂടി', WHITE), ('qtr', 'buy', 'ഇവിടെ ഉണ്ടാക്കിയത്', '1/4', LIME), ('buy', 'wrth', 'ബാക്കി', 'പുറത്ത് നിന്ന് വാങ്ങി', RED), ('wrth+1.6', 'eve', 'ഇടുക്കി', 'ഒരു വലിയ ബാറ്ററി', LIME), ('eve', 'ph2', 'വൈകുന്നേരം', 'വെള്ളം തുറന്നാൽ മതി', SUN), ('ph2', 'ret', 'ആലോചനയിൽ', 'രണ്ടാം പവർ ഹൗസ്', WHITE),
      ('y76', 'gone', '1976, ഫെബ്രുവരി 12', 'നാടിന് സമർപ്പിച്ചു', SUN), ('gone', 'y70', 'ആ ദിവസം കാണാൻ', 'കൊലുമ്പൻ ഇല്ല', WHITE), ('y70', 'tomb', 'പണി നടക്കുമ്പോൾ, ജൂണിൽ', '1970', WHITE), ('tomb', 'saw', 'അന്ത്യവിശ്രമം', 'ഡാമുകൾക്ക് അഭിമുഖം', WHITE), ('name', 'whose', 'ഈ ഡാമിന്', 'പുതിയ പേര്?', SUN), ('whose', 'end', 'നിങ്ങളാണെങ്കിൽ', 'ആരുടെ പേര്?', LIME)]
def cue(c): n, _, o = c.partition('+'); return (K[n] if n != '0' else -1) + float(o or 0)
TT = [(cue(a), cue(b), s, g, c) for a, b, s, g, c in TT]
def overlay(im, t, A):
    im.paste(ImageEnhance.Contrast(ImageEnhance.Color(im.convert('RGB')).enhance(1.12)).enhance(1.05)); chapter(im, t); P = lambda a, b, k, s, c=LIME, dy=-150, z=50: pin(im, win(t, a, b, .2), A.get(k), s, c, dy, z)
    for a, b, s, g, c in TT:
        if a <= t <= b: title(im, t, a, b, s, g, c)
    P(K['hills'] + .1, K['river'], 'kut', 'കുറവൻ മല', ORA, -130, 56); P(K['hills'] + .75, K['river'], 'kur', 'കുറത്തി മല', ORA, -130, 56); P(K['books'] + .5, K['books'] + 3.6, 'hl', 'കുറവൻ', ORA, -130); P(K['books'] + .9, K['books'] + 3.6, 'hr', 'കുറത്തി', ORA, -130)
    P(K['cube'] + .3, K['can'], 'c1', 'ഇടുക്കി · 169 m', WHITE, -110, 46); P(K['cube'] + 1.6, K['can'], 'c2', 'ചെറുതോണി · 138 m', SUN, -110, 46); P(K['three'] + .2, K['rise'], 'idukki', 'ഇടുക്കി', LIME, 120); P(K['three'] + .5, K['rise'], 'cheru', 'ചെറുതോണി', LIME, -130); P(K['three'] + .8, K['rise'], 'kula', 'കുളമാവ്', LIME, -130)
    P(K['in25'] + .2, K['ft'], 'pin', '25 ലക്ഷം L · സെക്കൻഡിൽ', RED, -95, 46); P(K['out15'] + .2, K['ft'], 'pou', '15 ലക്ഷം L · സെക്കൻഡിൽ', SKY, 200, 46); P(K['ft'] + 2.6, K['cwc'], 'red', 'നിറഞ്ഞാൽ · 2,403 അടി', RED, -120, 46); P(K['ph'] + 1.2, K['tun'], 'ph', 'മൂലമറ്റം', LIME, -170); P(K['oth'] + .5, K['unit'], 'ph', 'മൂലമറ്റം', LIME, -150)
    a, b = K['bat'], K['shock']
    if a + .05 < t < b: dn_ = 25 * sm((t - a - 1.0) / max(.5, K['d25'] + .7 - a - 1.0)); title(im, t, a, b, 'കേരളം മുഴുവൻ, ഇടുക്കി മാത്രം' if t < K['d25'] else 'ഏകദേശം', '%d ദിവസം' % max(1, round(dn_)) if t > a + 1.1 else 'എത്ര നാൾ?', SUN if t < K['d25'] else RED)
    SIM = 'ചിത്രീകരണം · NOT TO SCALE'; SAT = 'ഉപഗ്രഹ ചിത്രം: EOX, Copernicus Sentinel-2'
    for a, b, s in (('who', 'never', 'കഥയുടെ ചിത്രീകരണം'), ('y22', 'rep', 'കഥയുടെ ചിത്രീകരണം'), ('can', 'odd', SIM), ('blk', 'ice', SIM), ('fill', 'only', SIM), ('rise', 'gate', 'വൈരമണി · ചിത്രീകരണം'), ('ret', 'y76', 'കഥയുടെ ചിത്രീകരണം'), ('three', 'rise', SAT), ('lake', 'w20', SAT), ('w20', 'who', SIM), ('cube', 'can', '1 കട്ട = 1 ലക്ഷം m³'), ('pool', 'brg', SIM), ('down', 'a16', SIM), ('in25', 'cwc', SIM + ' · ഉറവിടം: CWC'), ('ph', 'jet', SIM), ('jet', 'six', 'ചിത്രീകരണം · SLOWED DOWN'), ('oth', 'unit', SIM), ('l620', 'q', 'ഞങ്ങളുടെ കണക്ക് · APPROX.'), ('bat', 'shock', 'ഞങ്ങളുടെ കണക്ക് · APPROX.')): note(im, t, K[a], K[b], s)
    note(im, t, 0, K['lake'], '2 ലക്ഷം കോടി L ÷ 3.5 കോടി ആളുകൾ · APPROX.')
def process(f):
    fn = os.path.join(src, 'f%05d.jpg' % f); out = os.path.join(dst, 'f%05d.jpg' % f)
    if not os.path.exists(fn) or (os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(fn) and not os.environ.get('FORCE')): return
    im = Image.open(fn).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2)); a = np.asarray(im, np.float32) / 255; br = np.clip(a - .74, 0, 1); bl = np.asarray(Image.fromarray((br * 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR), np.float32) / 255
    g = np.asarray(Image.fromarray(GRAIN[f % 6]).resize((W, H), Image.BILINEAR), np.float32)[:, :, None]; a = np.clip((a + .45 * bl) * VIG + g * .010, 0, 1); im = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
    j = os.path.join(src, 'a%05d.json' % f); overlay(im, f / FPS, json.load(open(j)) if os.path.exists(j) else {}); im.convert('RGB').save(out, quality=94)
if __name__ == '__main__':
    fs = [int(x) for x in A_[3].split(',')] if len(A_) > 3 else sorted(int(n[1:6]) for n in os.listdir(src) if n.startswith('f') and n.endswith('.jpg'))
    with Pool(NW) as p: p.map(process, fs, chunksize=8)
    print('post done', len(fs))
