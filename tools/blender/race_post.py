# race_post: what all three parts of THE HUNDRED-YEAR RACE share in the finishing pass: word colours, voice colours, old brown pictures, the white flash.
import numpy as np
from PIL import Image
WHO = {'K': (255, 255, 255), 'F': (255, 190, 90), 'O': (255, 150, 200), 'J': (120, 196, 255), 'W': (214, 180, 255), 'C': (255, 214, 96)}
KEY = {'never': 'red', 'back': 'red', 'looked': 'red', 'hundred': 'amber', 'years': 'amber', 'race': 'amber', 'finn': 'orange', 'torch': 'amber', 'twelve': 'amber', 'birthday': 'amber', 'run': 'orange', 'ran': 'orange', 'stop': 'red', "don't": 'red', 'white': 'teal', 'paper': 'teal', 'pencil': 'teal', 'draws': 'teal', 'drawing': 'teal', 'light': 'amber', 'sea': 'teal', 'oli': 'orange', 'flame': 'amber', 'candle': 'amber', 'town': 'teal', 'begging': 'red', 'nothing': 'teal', 'everywhere': 'amber', 'rule': 'red', 'family': 'orange', 'you': 'amber', "you're": 'amber', 'next': 'red'}
def sepia(im, k):
    a = np.asarray(im, np.float32); g = a @ np.array([.30, .59, .11], np.float32); g = 255 * np.clip((g / 255 - .5) * 1.06 + .52, 0, 1); s = np.stack([g * 1.06 + 14, g * .90 + 6, g * .66], 2); return Image.fromarray(np.clip(a * (1 - k) + s * k, 0, 255).astype(np.uint8))
def pix(spans):
    """spans = [(start, end, how brown)]"""
    def f(im, t):
        for a, b, k in spans:
            if a <= t < b: return sepia(im, k)
        return im
    return f
