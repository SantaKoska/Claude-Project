# titled test frames: p.sh list  (renders small, adds titles, joins in p0.jpg, p1.jpg ...)
cd /home/user/Claude-Project; timeout 560 bash build/inside04/t.sh $1 270 480 3 3; nice -n 10 env OPENBLAS_NUM_THREADS=1 python3 tools/blender/aravana04_post.py build/inside04/test build/inside04/chkp 1 $1
python3 - "$1" <<'P'
import sys; from PIL import Image
L=sys.argv[1].split(',')
for k in range(0,len(L),10):
    m=Image.new('RGB',(5*384,2*680))
    for i,f in enumerate(L[k:k+10]): m.paste(Image.open('build/inside04/chkp/f%05d.jpg'%int(f)).convert('RGB').resize((380,676)),(i%5*384,i//5*680))
    m.save('build/inside04/p%d.jpg'%(k//10))
P
