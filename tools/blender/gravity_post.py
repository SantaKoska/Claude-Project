# gravity_post: what all three parts of THE GRAVITY BILL share in the finishing pass: word colours, voice colours and the meter plate (GRAVITY 100 % / HEIGHT 0 m).
from PIL import Image, ImageDraw, ImageFont
WHO = {'T': (255, 255, 255), 'L': (255, 200, 90), 'M': (150, 235, 200), 'G': (200, 185, 255), 'O': (255, 120, 110), 'C': (170, 190, 220)}
KEY = {'gravity': 'amber', "couldn't": 'red', 'water': 'teal', 'light': 'amber', 'monday': 'red', 'feet': 'amber', 'ground': 'teal', "don't": 'red', 'pay': 'red', 'pay...': 'red', 'up': 'amber', 'nobody': 'red', 'grandma': 'amber', 'seaside': 'teal', 'factory': 'teal', 'closed': 'red', 'car': 'teal', 'piano': 'teal', 'sold': 'red', 'red': 'red', 'envelope': 'red', 'midnight': 'red', 'heads': 'amber', 'stones': 'teal', 'ropes': 'teal', 'nailed': 'amber', 'shoes': 'amber', 'soup': 'amber', 'cat': 'amber', 'cat!': 'amber', 'us': 'red', 'tied': 'amber', 'house': 'amber', 'school': 'teal', 'birds': 'teal', 'clouds': 'teal', 'lights': 'amber', 'city': 'amber', 'balcony': 'teal', 'time': 'amber', 'dad': 'amber', 'not': 'red', 'above': 'teal', 'tired': 'teal', 'falls': 'amber', 'four': 'amber', 'hours': 'amber', 'home': 'red', 'one': 'red', 'way': 'red', 'hold': 'amber', 'love': 'amber', 'baby': 'amber', 'ribbon': 'amber', 'float': 'red', 'heavy': 'amber', 'sky': 'teal', 'night': 'teal', 'bill': 'red', 'sell': 'red', 'free': 'amber', 'switch': 'red', 'off': 'red', 'snowball': 'teal', 'fell': 'amber', 'snow': 'teal', 'bigger': 'amber', 'absolutely': 'red', 'tower': 'red', 'machine': 'red', 'gets': 'red', 'any': 'red', 'town': 'amber', 'let': 'red', 'go': 'red', 'only': 'amber', 'i': None, 'church': 'teal', 'cows': 'amber', 'hundred': 'amber', 'speed': 'amber', 'thank': 'amber', 'once': 'red', 'floor': 'teal', 'ceiling': 'red', 'standing': 'amber', 'yours': 'amber', 'mine': 'red', 'forty': 'amber', 'years': 'amber', 'never': 'red', 'himself': 'amber', 'stayed': 'amber', "didn't": 'red', 'shoelaces': 'amber', 'hand': 'amber', 'second': 'amber', 'everybody': 'amber', 'look': 'red', 'first!': 'red', 'ten': 'amber', 'thousand': 'amber', 'fall': 'red', 'turned': 'amber', 'slowly': 'teal', 'houses': 'amber', 'snowed': 'teal', 'wrong': 'red', 'street': 'red', 'fountain': 'teal', 'grounded': 'amber', 'best': 'amber', 'word': 'amber', 'paid': 'amber'}
KEY = {k: v for k, v in KEY.items() if v}
F0 = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; F1, F2 = ImageFont.truetype(F0, 84), ImageFont.truetype(F0, 30)
def plate(im, label, s, k=1., col=(255, 255, 255), bar=None):
    w = max(330, int(F1.getlength(s)) + 90); h = 172; q = Image.new('RGBA', (w + 24, h + 28), (0, 0, 0, 0)); d = ImageDraw.Draw(q); d.rounded_rectangle((12, 20, w + 12, h + 20), 30, fill=(10, 8, 26, 110)); d.rounded_rectangle((12, 8, w + 12, h + 8), 30, fill=(28, 34, 66, 255), outline=(232, 190, 92), width=6)
    d.text((w / 2 + 12, 42), label, font=F2, fill=(232, 190, 92), anchor='mm'); d.text((w / 2 + 12, 104), s, font=F1, fill=col, anchor='mm')
    if bar is not None: d.rounded_rectangle((44, 152, w - 20, 164), 6, fill=(12, 16, 36)); bar > .01 and d.rounded_rectangle((44, 152, 44 + (w - 64) * bar, 164), 6, fill=col)
    q = q if abs(k - 1) < .01 else q.resize((max(1, int(q.width * k)), max(1, int(q.height * k))), Image.LANCZOS); im = im.convert('RGBA'); im.alpha_composite(q, (500 - q.width // 2, 345 - q.height // 2)); return im.convert('RGB')
GREEN, RED = (110, 240, 150), (255, 96, 84)
def meter(spans):
    """spans = [(from, to, 'g' or 'h', first value, last value, how long the change takes)]: g = GRAVITY in %, h = HEIGHT in metres"""
    def f(im, t):
        for a, b, kind, p, q, dur in spans:
            if a <= t < b:
                u = min(1, max(0, (t - a) / max(.01, dur))); u = u * u * (3 - 2 * u) if kind == 'g' else u; v = p + (q - p) * u; k = min(1, .7 + (t - a) / .1 * .3)
                return plate(im, 'GRAVITY', '%d %%' % round(v), k, GREEN if v > 50 else RED, v / 100) if kind == 'g' else plate(im, 'HEIGHT', format(int(round(v / 10) * 10), ',') + ' m', k)
        return im
    return f
