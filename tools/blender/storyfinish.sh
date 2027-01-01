#!/bin/bash
# storyfinish.sh <story> <part> : word captions and colour -> glitch scan -> sound -> out/<story>_0<part>.mp4 -> checks
cd "$(dirname "$0")/../.."; export PYTHONDONTWRITEBYTECODE=1; s=$1; N=$2; B=build/$s$N; SRC=$B/frames; DST=$B/final; O=out/${s}_0$N.mp4
WANT=$(python3 -c "import json,math;print(math.ceil(json.load(open('$B/timing.json'))['dur']*24))"); HAVE=$(ls $SRC | grep -c '^f[0-9]*\.jpg$'); echo "frames $HAVE of $WANT"; [ "$HAVE" = "$WANT" ] || exit 1
SER=$s EP=$N NP=${NP:-4} python3 tools/blender/shpost.py $SRC $DST 2>&1 | tail -3
python3 tools/blender/onoff.py $SRC || echo 'CHECK: look at these raw frames (a shake is fine; something missing in every second frame is not)'
python3 tools/glitchscan.py $DST 2>&1 | tail -5
ffmpeg -v error -y -framerate 24 -start_number 0 -i $DST/f%05d.jpg -i $B/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 5300k -maxrate 7000k -bufsize 10000k -pix_fmt yuv420p -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -aac_pns 0 -b:a 256k -ar 48000 -movflags +faststart -shortest $O
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration,nb_frames -show_entries format=size,duration -of compact $O; ffmpeg -hide_banner -nostats -i $O -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
