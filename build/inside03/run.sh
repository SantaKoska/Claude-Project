# waits for the EP2 render, then renders all 1,679 frames of the Idukki film: a rough pass of every shot first (finished frames are skipped by the scene script)
cd /home/user/Claude-Project; mkdir -p build/inside03/frames
until [ $(ls build/inside02/frames/a*.json | wc -l) -ge 1573 ]; do sleep 20; done
for k in 0 1 2; do
L=$(python3 -c "
o=[f for r in (0,4,2,6,1,5,3,7) for f in range(1679) if f%8==r]; print(','.join(map(str,o[$k::3])))")
LIST=$L python3 tools/blender/idukki03.py build/inside03/frames 0 0 1 540 960 6 > build/inside03/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/inside03/frames/a*.json | wc -l)
