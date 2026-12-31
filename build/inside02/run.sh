# waits for the EP31 render, then renders all 1,573 frames of the three-wheels film: a rough pass of every shot first
cd /home/user/Claude-Project; mkdir -p build/inside02/frames
until [ $(ls build/split31/frames/a*.json | wc -l) -ge 1264 ]; do sleep 20; done
for k in 0 1 2; do
L=$(python3 -c "
o=[f for r in (0,4,2,6,1,5,3,7) for f in range(1573) if f%8==r]; print(','.join(map(str,o[$k::3])))")
LIST=$L python3 tools/blender/wheels02.py build/inside02/frames 0 0 1 540 960 6 > build/inside02/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/inside02/frames/a*.json | wc -l)
