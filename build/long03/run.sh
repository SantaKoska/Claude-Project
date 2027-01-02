# renders every frame of the long film: a rough pass of every shot first (finished frames are skipped by the scene script)
cd /home/user/Claude-Project; mkdir -p build/long03/frames; N=$(python3 -c "import json;print(round(json.load(open('build/long03/ev.json'))['end']*24))")
for k in 0 1 2; do
L=$(python3 -c "
o=[f for r in (0,4,2,6,1,5,3,7) for f in range($N) if f%8==r]; print(','.join(map(str,o[$k::3])))")
LIST=$L python3 tools/blender/long03.py build/long03/frames 0 0 1 960 540 6 > build/long03/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/long03/frames/a*.json | wc -l) of $N
