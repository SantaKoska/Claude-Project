# pizza_post: what all three parts of IF I'M LATE, I'M THE PIZZA share in the finishing pass: word colours, voice colours and the delivery clock.
import math
from PIL import Image, ImageDraw, ImageFont
WHO = {'N': (255, 255, 255), 'G': (255, 140, 120), 'B': (150, 190, 255), 'D': (255, 206, 130), 'P': (140, 235, 255), 'L': (255, 150, 60)}
KEY = {'monster': 'teal', 'monsters': 'teal', "monsters'": 'teal', 'dad': 'amber', 'ate': 'red', 'eat': 'red', 'pizza': 'orange', 'pizzas': 'orange', 'late': 'red', 'never': 'red', 'thirty': 'amber', 'minutes': 'amber', 'minute': 'red', 'once': 'red', 'volcano': 'orange', 'fire': 'orange', 'cold': 'teal', 'sea': 'teal', 'eight': 'amber', 'giant': 'violet', 'bell': 'red', 'ring': 'red', 'run': 'red', 'wet': 'teal', 'onions': 'amber', 'hates': 'red', 'handwriting': 'amber', 'big': 'teal', 'stomach': 'red', 'second': 'amber', 'floor': 'amber', 'plan': 'amber', 'mountain': 'teal', 'mouth': 'red', 'four': 'amber', 'hundred': 'amber', 'cheese': 'amber', 'dark': 'violet', 'light': 'amber', 'street': 'amber', 'bus': 'red', 'everybody': 'amber', 'letter': 'amber', 'tall': 'amber', 'out': 'red', 'noise': 'red', 'me': 'red', 'forty': 'amber', 'two': 'amber', 'bad': 'red', 'back': 'amber', 'worst': 'red', 'socks': 'teal', 'soap': 'teal', 'jump': 'red', 'money': 'amber', 'home': 'amber', 'rule': 'red', 'whose': 'red', 'contract': 'amber', 'his': 'red', 'deliveries': 'orange', 'wait': 'amber'}
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 92)
def chip(im, s, col, k=1.):
    w, h = 430, 138; q = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(q); d.rounded_rectangle((12, 16, w + 12, h + 16), 44, fill=(10, 8, 26, 120)); d.rounded_rectangle((12, 8, w + 12, h + 8), 44, fill=(24, 20, 48, 240), outline=(255, 255, 255, 235), width=6); c = (74, 77); d.ellipse((c[0] - 32, c[1] - 32, c[0] + 32, c[1] + 32), outline=col, width=8); d.line((c[0], c[1], c[0], c[1] - 20), fill=col, width=7); d.line((c[0], c[1], c[0] + 14, c[1] + 8), fill=col, width=7); x = 124
    for ch in s: cw = 34 if ch == ':' else 64; d.text((x + cw / 2, 77), ch, font=F, fill=col, anchor='mm'); x += cw
    q = q if abs(k - 1) < .01 else q.resize((int(q.width * k), int(q.height * k)), Image.LANCZOS); im = im.convert('RGBA'); im.alpha_composite(q, (500 - q.width // 2, 330 - q.height // 2)); return im.convert('RGB')
def clock(spans):
    """spans = [(from, to, seconds left at the start, seconds left at the end)]: 30:00 ... 00:00, red in the last minute"""
    def f(im, t):
        for a, b, p, q in spans:
            if a <= t < b: v = max(0, p + (q - p) * (t - a) / max(.01, b - a)); v = math.ceil(v - .001); k = min(1, .7 + (t - a) / .1 * .3); return chip(im, '%02d:%02d' % (v // 60, v % 60), (255, 84, 76) if v < 60 else (255, 214, 96), k * (1 + .04 * max(0, math.cos(t * 2 * math.pi)) * (v < 60)))
        return im
    return f
