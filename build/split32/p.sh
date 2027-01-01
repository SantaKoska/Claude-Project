# titled previews: p.sh 0.5,3.1 -> build/split32/test/p.jpg
cd /home/user/Claude-Project; bash build/split32/t.sh $1 ${2:-360} ${3:-640} 4 | grep -i "error\|line"; rm -rf build/split32/pt; L=$(python3 -c "print(','.join(str(round(float(x)*24)) for x in '$1'.split(',')))")
python3 tools/blender/recharge32_post.py build/split32/test build/split32/pt 3 $L | tail -3
python3 - "$L" <<'P'
import sys; from PIL import Image
a=[Image.open('build/split32/pt/f%05d.jpg'%int(i)).resize((270,480)) for i in sys.argv[1].split(',')]; r=-(-len(a)//8); m=Image.new('RGB',(min(8,len(a))*274,r*484))
for i,q in enumerate(a): m.paste(q,(i%8*274,i//8*484))
m.save('build/split32/test/p.jpg',quality=88)
P
