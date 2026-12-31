cd /home/user/Claude-Project; mkdir -p build/split31/meter
for k in 0 1 2; do LIST=$(seq -s, $((168+k)) 3 236) python3 tools/blender/auto31.py build/split31/meter 0 0 1 540 960 6 > build/split31/m$k.log 2>&1 & done; wait
echo METER $(ls build/split31/meter/a*.json | wc -l)
