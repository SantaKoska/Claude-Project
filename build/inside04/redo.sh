# re-renders the four shots with the tin belts (1, 2, 20, 27), then builds the film again
cd /home/user/Claude-Project; rm -f build/inside04/redo_ok
A=$(python3 -c "
import json; S=json.load(open('build/inside04/shots.json'))+[80]
print(','.join(str(f) for f in range(1675) if max(i for i,s in enumerate(S[:-1]) if f/24>=s)+1 in (1,2,20,27)))")
for k in 0 1 2; do
FORCE=1 LIST=$(python3 -c "print(','.join('$A'.split(',')[$k::3]))") python3 tools/blender/aravana04.py build/inside04/frames 0 0 1 540 960 6 > build/inside04/rd$k.log 2>&1 &
done; wait
echo redone $(cat build/inside04/rd?.log | grep -c '^frame ') of $(echo $A | tr ',' '\n' | wc -l)
bash build/inside04/finish.sh
