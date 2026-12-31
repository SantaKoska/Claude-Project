# render the frames that are still missing, shared evenly between three processes
cd /home/user/Claude-Project
for k in 0 1 2; do
L=$(python3 -c "
import os
o=[f for f in range(1264) if not os.path.exists('build/split31/frames/a%05d.json'%f)]; print(','.join(map(str,o[$k::3])))")
[ -n "$L" ] && LIST=$L python3 tools/blender/auto31.py build/split31/frames 0 0 1 540 960 6 > build/split31/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/split31/frames/a*.json | wc -l)
