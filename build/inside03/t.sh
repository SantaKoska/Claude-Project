# test frames: t.sh 40,150 [W H SPP]  -> build/inside03/test, joined in s.jpg
cd /home/user/Claude-Project; LIST=$1 FORCE=1 nice -n 19 python3 tools/blender/idukki03.py build/inside03/test 0 0 1 ${2:-216} ${3:-384} ${4:-3} 2>&1 | grep -vE "Saved|Time:|Deprec|^$|use_nodes" | tail -${5:-30}
python3 - "$1" <<'P'
import sys; from PIL import Image
L=sys.argv[1].split(','); a=[Image.open('build/inside03/test/f%05d.jpg'%int(i)).convert('RGB') for i in L]; w,h=a[0].size; c=min(len(a),8 if w<300 else 4); r=-(-len(a)//c); m=Image.new('RGB',(c*(w+4),r*(h+4)))
for i,q in enumerate(a): m.paste(q,(i%c*(w+4),i//c*(h+4)))
m.save('build/inside03/test/s.jpg')
P
