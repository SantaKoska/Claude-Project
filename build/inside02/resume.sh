# render the three-wheels frames that are still missing, rough pass order, three processes
cd /home/user/Claude-Project
for k in 0 1 2; do L=$(python3 -c "
import os
ok=lambda f: os.path.exists('build/inside02/frames/a%05d.json'%f)
o=[f for r in (0,4,2,6,1,5,3,7) for f in range(1573) if f%8==r and not ok(f)]; print(','.join(map(str,o[$k::3])))")
[ -n "$L" ] && LIST=$L python3 tools/blender/wheels02.py build/inside02/frames 0 0 1 540 960 6 > build/inside02/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/inside02/frames/a*.json | wc -l)
