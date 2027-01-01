# buttonfx: an old television switching off (and on again) for DON'T PRESS IT. tvoff(image, seconds since the click) -> image
import numpy as np
from PIL import Image, ImageFilter
def _line(W, H, w, h, a, cy=.46):
    yy, xx = np.mgrid[0:H // 4, 0:W // 4]; dx = np.maximum(np.abs(xx - W / 8) - w / 8, 0); dy = np.maximum(np.abs(yy - H / 4 * cy) - h / 8, 0); d = np.sqrt(dx ** 2 + (dy * 1.) ** 2); g = np.clip(np.exp(-d / 2.2) + .45 * np.exp(-d / 16), 0, 1) * a
    c = np.stack([g * 232, g * 246, g * 255], 2); return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
def tvoff(im, d, cy=.46):
    W, H = im.size
    if d < 0: return im
    if d < .13:       # the picture falls into a line
        u = (d / .13) ** .7; h = max(8, int(H * (1 - u) ** 1.6)); out = Image.new('RGB', (W, H)); s = im.resize((W, h), Image.BILINEAR); s = Image.blend(s, Image.new('RGB', s.size, (235, 246, 255)), min(.92, u * 1.0)); out.paste(s, (0, int(H * cy - h * cy))); return Image.fromarray(np.maximum(np.asarray(out), np.asarray(_line(W, H, W, h * .2, u, cy))))
    if d < .30: u = (d - .13) / .17; return _line(W, H, W * (1 - u) ** 1.5 + 10, 7, 1., cy)          # the line into a dot
    a = np.exp(-(d - .30) * 6.); return _line(W, H, 9 * a + 2, 9 * a + 2, a, cy) if a > .02 else Image.new('RGB', (W, H))
def tvon(im, d, cy=.46, n=.26):      # the other way round: dot, line, picture
    W, H = im.size
    if d < 0: return Image.new('RGB', (W, H))
    if d < n * .45: u = d / (n * .45); return _line(W, H, W * u ** 2 + 10, 7, 1., cy)
    if d < n: u = ((d - n * .45) / (n * .55)) ** 1.4; h = max(8, int(H * u)); out = Image.new('RGB', (W, H)); s = im.resize((W, h), Image.BILINEAR); out.paste(Image.blend(s, Image.new('RGB', s.size, (235, 246, 255)), .8 * (1 - u)), (0, int(H * cy - h * cy))); return out
    return im
