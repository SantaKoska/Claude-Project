import sys, glob
from PIL import Image, ImageDraw
d = sys.argv[1]; fs = sorted(glob.glob(d + '/t*.png')); W, H = 640, 360; cols = 3; rows = (len(fs) + cols - 1) // cols
s = Image.new('RGB', (W * cols, H * rows))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((W, H)); ImageDraw.Draw(im).text((8, 8), f.split('/')[-1], fill=(0, 255, 0)); s.paste(im, ((i % cols) * W, (i // cols) * H))
s.save(d + '/sheet.jpg', quality=85)
