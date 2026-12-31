import sys; from PIL import Image,ImageDraw,ImageFont
im=Image.open(sys.argv[1]).convert('RGB').resize((1080,1920),Image.LANCZOS); d=ImageDraw.Draw(im); F=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',s)
for t,s,y,c in (('THE BOY WITH',86,925,(255,255,255)),('NO SHADOW',150,1005,(255,200,60))):
    f=F(s); w=f.getlength(t); d.text((540-w/2,y+8),t,font=f,fill=(8,6,20),stroke_width=16,stroke_fill=(8,6,20)); d.text((540-w/2,y),t,font=f,fill=c,stroke_width=10,stroke_fill=(16,14,38))
f=F(44); t='PART 1'; w=f.getlength(t); d.rounded_rectangle((540-w/2-34,1585,540+w/2+34,1667),41,fill=(255,200,60)); d.text((540-w/2,1598),t,font=f,fill=(16,14,38)); im.save(sys.argv[2],quality=94)
