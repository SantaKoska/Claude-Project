# test frames by time: t.sh 0.5,3.1 [W H SPP] -> build/split32/test/s.jpg
cd /home/user/Claude-Project; L=$(python3 -c "print(','.join(str(round(float(x)*24)) for x in '$1'.split(',')))"); N=3; rm -f build/split32/test/f*.jpg
for k in 0 1 2; do LIST=$(python3 -c "print(','.join('$L'.split(',')[$k::3]))"); [ -z "$LIST" ] && continue
FORCE=1 LIST=$LIST OPENBLAS_NUM_THREADS=1 python3 tools/blender/recharge32.py build/split32/test 0 0 1 ${2:-270} ${3:-480} ${4:-4} > build/split32/test/log$k 2>&1 & done; wait
grep -hE "^frame|Error|error|line " build/split32/test/log? | tail -${5:-25}
python3 - "$L" <<'P'
import sys,os; from PIL import Image,ImageDraw
L=[i for i in sys.argv[1].split(',') if os.path.exists('build/split32/test/f%05d.jpg'%int(i))]; a=[Image.open('build/split32/test/f%05d.jpg'%int(i)).convert('RGB') for i in L]; w,h=a[0].size; c=min(len(a),8 if w<300 else 4); r=-(-len(a)//c); m=Image.new('RGB',(c*(w+4),r*(h+4)))
for i,q in enumerate(a): ImageDraw.Draw(q).text((4,4),'%.1f'%(int(L[i])/24),fill='red'); m.paste(q,(i%c*(w+4),i//c*(h+4)))
m.save('build/split32/test/s.jpg',quality=88)
P
