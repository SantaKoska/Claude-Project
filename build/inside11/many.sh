# many.sh WxH t,t,.. t,t,.. t,t,..  -> all.jpg (three light processes side by side)
cd /home/user/Claude-Project; W=${1%x*}; H=${1#*x}; shift; k=0; for g in "$@"; do k=$((k+1)); K=$k timeout 110 bash build/inside11/t1.sh $g $W $H 3 & done; wait
python3 - $# <<'P'
import sys; from PIL import Image
a=[Image.open(f'build/inside11/test{k+1}/s.jpg') for k in range(int(sys.argv[1]))]; w=max(i.width for i in a); m=Image.new('RGB',(w,sum(i.height for i in a))); y=0
for i in a: m.paste(i,(0,y)); y+=i.height
m.save('build/inside11/all.jpg',quality=88)
P
