# titled previews: p1.sh 0.5,3.1 -> build/inside05/test/p.jpg
cd /home/user/Claude-Project; bash build/inside05/t1.sh $1 ${2:-360} ${3:-640} 3 | grep -i "error\|line"; rm -rf build/inside05/pt; L=$(python3 -c "print(','.join(str(round(float(x)*24)) for x in '$1'.split(',')))")
python3 tools/blender/meter05_post.py build/inside05/test build/inside05/pt 3 $L | tail -3
python3 - "$L" <<'P'
import sys; from PIL import Image
a=[Image.open('build/inside05/pt/f%05d.jpg'%int(i)).resize((270,480)) for i in sys.argv[1].split(',')]; r=-(-len(a)//8); m=Image.new('RGB',(min(8,len(a))*274,r*484))
for i,q in enumerate(a): m.paste(q,(i%8*274,i//8*484))
m.save('build/inside05/test/p.jpg',quality=88)
P
