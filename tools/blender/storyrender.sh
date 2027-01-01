#!/bin/bash
# storyrender.sh <story> <part> <orderA> <orderB> : render (or resume) one story part with 2 processes x 2 threads; finished frames are skipped. Prints DONE or MISSING.
cd "$(dirname "$0")/../.."; s=$1; n=$2; export PYTHONDONTWRITEBYTECODE=1 RW=648 RH=1152 SPP=6 NT=2; B=build/$s$n; export FDIR=$PWD/$B/frames; mkdir -p $FDIR
python3 -c "import json,sys;sys.exit(1 if json.load(open('$B/timing.json')).get('est') else 0)" || { echo "the timing of $s $n is only guessed: record the voices first"; exit 3; }
W=$(python3 -c "import json,math;print(math.ceil(json.load(open('$B/timing.json'))['dur']*24))")
pgrep -f "$s$(printf %02d $n).py render" >/dev/null && { echo "already running"; exit 2; }
for l in $FDIR/f*.jpg.lock; do [ -f "$l" ] && [ ! -s "$l" ] && rm "$l"; done
i=0; P=""; for o in "$3" "$4"; do nice -n 5 python3 tools/blender/$s$(printf %02d $n).py render $o 1 > $B/render_$i.log 2>&1 & P="$P $!"; i=$((i+1)); done; wait $P
h=$(ls $FDIR | grep -c '^f[0-9]*\.jpg$'); [ $h -ge $W ] && echo "DONE $s $n: $h of $W" || echo "MISSING $s $n: $h of $W"
