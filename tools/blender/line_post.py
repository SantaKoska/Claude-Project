# line_post: what all three parts of THE QUEUE share in the finishing pass: word colours, voice colours and the yellow queue ticket with Bo's number.
import math
from PIL import Image, ImageDraw, ImageFont
WHO = {'B': (255, 255, 255), 'G': (255, 190, 130), 'W': (255, 110, 100), 'O': (190, 232, 255), 'L': (255, 200, 90), 'T': (255, 150, 200), 'D': (150, 190, 255), 'C': (255, 170, 205)}
KEY = {'queue': 'teal', 'eleven': 'amber', 'next': 'amber', 'next!': 'amber', 'nobody': 'red', 'hills': 'teal', 'river': 'teal', 'school': 'teal', 'twice': 'amber', 'ten': 'amber', 'thousand': 'amber', 'rule': 'red', 'back': 'red', 'pushing': 'red', 'married': 'amber', 'born': 'amber', 'walk': 'amber', 'slowly': 'teal', 'soup': 'amber', 'dragon': 'red', 'toilet': 'red', 'sixty': 'amber', 'years': 'amber', 'worth': 'amber', 'front': 'red', 'shoes': 'teal', 'hair': 'teal', 'door': 'amber', 'same': 'red', 'lady': 'amber', "lady's": 'amber', 'again': 'red', 'another': 'red', 'ours': 'red', 'last': 'red', 'circle': 'amber', 'believes': 'red', 'place': 'red', 'worst': 'red', 'stepped': 'red', 'out': 'red', 'grass': 'teal', 'line': 'red', 'forty': 'amber', 'whistle': 'amber', 'head': 'red', 'sideways': 'amber', 'middle': 'amber', 'rope': 'red', 'flowers': 'teal', 'tree': 'teal', 'old': 'amber', 'shoe': 'amber', 'tying': 'amber', 'tie': 'amber', 'tied': 'amber', 'still': 'amber', 'there': 'amber', 'hundred': 'amber', 'stopped': 'amber', 'behind': 'red', 'say': 'amber', 'something': 'amber', 'waiting': 'amber', 'ice': 'amber', 'cream': 'amber', 'nothing': 'red', 'moved': 'red', 'grandma': 'amber', 'here': 'amber', 'started': 'red', 'over': 'amber', 'everybody': 'amber', 'one': 'amber'}
F1, F2 = [ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', s) for s in (88, 30)]
def ticket(im, s, k=1., red=False):
    w = max(250, int(F1.getlength(s)) + 96); h = 168; q = Image.new('RGBA', (w + 24, h + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(q); d.rounded_rectangle((12, 18, w + 12, h + 18), 22, fill=(10, 8, 26, 110)); d.rounded_rectangle((12, 8, w + 12, h + 8), 22, fill=(255, 216, 74, 255)); col = (190, 30, 24) if red else (60, 32, 20)
    for y in range(26, h, 22): d.ellipse((3, y, 21, y + 13), fill=(0, 0, 0, 0)); d.ellipse((w + 3, y, w + 21, y + 13), fill=(0, 0, 0, 0))
    d.text((w / 2 + 12, 42), 'PLACE IN LINE', font=F2, fill=(150, 90, 20), anchor='mm'); d.text((w / 2 + 12, 112), s, font=F1, fill=col, anchor='mm'); q = q.rotate(2.2, resample=Image.BICUBIC, expand=True); q = q if abs(k - 1) < .01 else q.resize((max(1, int(q.width * k)), max(1, int(q.height * k))), Image.LANCZOS); im = im.convert('RGBA'); im.alpha_composite(q, (500 - q.width // 2, 345 - q.height // 2)); return im.convert('RGB')
def number(spans):
    """spans = [(from, to, first number, last number, red)]: counts fast (by powers) when the two differ"""
    def f(im, t):
        for a, b, p, q, red in spans:
            if a <= t < b: u = min(1, (t - a) / max(.01, min(.9 if p > q or q > 5000 and b - a < 2.2 else b - a, b - a) * .95)); v = round(p * (q / p) ** u) if p != q else p; k = min(1, .7 + (t - a) / .1 * .3); return ticket(im, 'NO. ' + format(v, ','), k, red)
        return im
    return f
