# renders every frame of the recharge film: a rough pass of every shot first (finished frames are skipped by the scene script)
cd /home/user/Claude-Project; mkdir -p build/split32/frames; N=$(python3 -c "import json;print(round(json.load(open('build/split32/ev.json'))['end']*24))")
for k in 0 1 2; do
L=$(python3 -c "
o=[f for r in (0,4,2,6,1,5,3,7) for f in range($N) if f%8==r]; print(','.join(map(str,o[$k::3])))")
LIST=$L python3 tools/blender/recharge32.py build/split32/frames 0 0 1 540 960 6 > build/split32/r$k.log 2>&1 &
done; wait; echo ALLDONE $(ls build/split32/frames/a*.json | wc -l) of $N
