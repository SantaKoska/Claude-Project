# renders all 1,675 frames of the aravana film: a rough pass of every shot first (finished frames are skipped by the scene script)
cd /home/user/Claude-Project; mkdir -p build/inside04/frames
for k in 0 1 2; do
L=$(python3 -c "
o=[f for r in (0,4,2,6,1,5,3,7) for f in range(1675) if f%8==r]; print(','.join(map(str,o[$k::3])))")
LIST=$L python3 tools/blender/aravana04.py build/inside04/frames 0 0 1 540 960 6 > build/inside04/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/inside04/frames/a*.json | wc -l)
