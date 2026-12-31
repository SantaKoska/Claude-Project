# cover text for "The Boy Who Broke the Night": python3 shcover.py <textless image> <out.jpg> [part] [small line] [big line] [x of the part badge] [title lower by this many px]
import sys; from PIL import Image, ImageDraw, ImageFont
a = sys.argv + [None] * 6; bx = int(a[6] or 540); dy = int(a[7] or 0); part = a[3] or 'PART 1'; l1 = a[4] or 'THE BOY WHO'; l2 = a[5] or 'BROKE THE NIGHT'
im = Image.open(a[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', s)
s2 = 150
while F(s2).getlength(l2) > 900: s2 -= 2
for t, s, y, c in ((l1, 86, 925, (255, 255, 255)), (l2, s2, 1012, (255, 200, 60))):
    f = F(s); w = f.getlength(t); y += dy; d.text((540 - w / 2, y + 8), t, font=f, fill=(8, 6, 20), stroke_width=16, stroke_fill=(8, 6, 20)); d.text((540 - w / 2, y), t, font=f, fill=c, stroke_width=10, stroke_fill=(16, 14, 38))
f = F(44); w = f.getlength(part); d.rounded_rectangle((bx - w / 2 - 34, 1585, bx + w / 2 + 34, 1667), 41, fill=(255, 200, 60)); d.text((bx - w / 2, 1598), part, font=f, fill=(16, 14, 38)); im.save(a[2], quality=94)
