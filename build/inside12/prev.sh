# prev.sh <build folder> <post script> <times...> (one group each) -> build/<folder>/p.jpg
cd /home/user/Claude-Project; B=build/$1; P=tools/blender/$2; shift 2; rm -rf $B/pt[0-9]; k=0
for v in "$@"; do k=$((k+1)); (K=$k timeout 100 bash $B/t1.sh $v 270 480 3; python3 $P $B/test$k $B/pt$k 1 $(python3 -c "print(','.join(str(round(float(x)*24)) for x in '$v'.split(',')))") 2>&1 | grep -iE "error|line ") & done; wait
python3 - $B <<'P'
import glob,sys; from PIL import Image
a=sorted(glob.glob(sys.argv[1]+'/pt[0-9]/f*.jpg'),key=lambda p:int(p[-9:-4])); m=Image.new('RGB',(9*254,-(-len(a)//9)*446))
for i,p in enumerate(a): m.paste(Image.open(p).resize((250,444)),(i%9*254,i//9*446))
m.save(sys.argv[1]+'/p.jpg',quality=90); print(len(a),'previews')
P
