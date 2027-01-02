# cover of a long video (1280x720): longthumb.py <picture> <out> "white words |yellow words"
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
im = Image.open(sys.argv[1]).convert('RGB').resize((1280, 720), Image.LANCZOS); im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.28)).enhance(1.10); d = ImageDraw.Draw(im); F = lambda z: ImageFont.truetype('assets/fonts_ttf/baloo-chettan-2-800-full.ttf', z, layout_engine=ImageFont.Layout.RAQM)
s, z = sys.argv[3], 190      # one line across the sky, nothing on the subject; "|" starts the yellow part
while d.textlength(s.replace('|', ''), font=F(z)) > 1180: z -= 4
a, _, b = s.partition('|'); x = 640 - d.textlength(a + b, font=F(z)) / 2
for q, c in ((a, (255, 255, 255)), (b, (255, 214, 40))): d.text((x, 128), q, font=F(z), fill=c, anchor='lm', stroke_width=13, stroke_fill=(12, 16, 28)); x += d.textlength(q, font=F(z))
im.save(sys.argv[2], quality=93)
