# pictures with titles: prev.sh t1,t2,... t3,t4,... t5,...  (up to three groups in parallel) -> build/long03/p.jpg
cd /home/user/Claude-Project; for i in 1 2 3; do [ -n "${!i}" ] && K=p$i bash build/long03/t1.sh ${!i} 480 270 3 & done; wait; rm -rf build/long03/pf; mkdir -p build/long03/pf
python3 - "$@" <<'P'
import sys,os,subprocess; from PIL import Image; I=[]
for i,a in enumerate(sys.argv[1:4],1):
    fs=[str(round(float(x)*24)) for x in a.split(',')]; subprocess.run(['python3','tools/blender/long03_post.py',f'build/long03/testp{i}','build/long03/pf','3',','.join(fs)],env={**os.environ,'FORCE':'1'},check=True,stdout=subprocess.DEVNULL); I+=[f'build/long03/pf/f{int(f):05d}.jpg' for f in fs]
I=[q for q in I if os.path.exists(q)]; c=4; m=Image.new('RGB',(c*484,-(-len(I)//c)*274))
for k,q in enumerate(I): m.paste(Image.open(q).resize((480,270)),(k%c*484,k//c*274))
m.save('build/long03/p.jpg',quality=90)
P
