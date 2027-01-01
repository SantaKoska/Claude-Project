# one test process (light on memory beside a long render): t1.sh 0.5,3.1 [W H SPP] -> $D/s.jpg
cd /home/user/Claude-Project; D=build/inside06/test${K:-}; export D; mkdir -p $D; L=$(python3 -c "print(','.join(str(round(float(x)*24)) for x in '$1'.split(',')))"); rm -f $D/f*.jpg
FORCE=1 LIST=$L OPENBLAS_NUM_THREADS=1 python3 tools/blender/petrol06.py $D 0 0 1 ${2:-180} ${3:-320} ${4:-2} > $D/log0 2>&1; grep -hE "Error|line " $D/log0 | tail -5
python3 - "$L" <<'P'
import sys,os; from PIL import Image,ImageDraw
L=[i for i in sys.argv[1].split(',') if os.path.exists(os.environ['D']+'/f%05d.jpg'%int(i))]; a=[Image.open(os.environ['D']+'/f%05d.jpg'%int(i)).convert('RGB') for i in L]; w,h=a[0].size; c=min(len(a),8 if w<300 else 4); r=-(-len(a)//c); m=Image.new('RGB',(c*(w+4),r*(h+4)))
for i,q in enumerate(a): ImageDraw.Draw(q).text((4,4),'%.1f'%(int(L[i])/24),fill='red'); m.paste(q,(i%c*(w+4),i//c*(h+4)))
m.save(os.environ['D']+'/s.jpg',quality=88)
P
