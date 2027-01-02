# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e; N=$(python3 -c "import json;print(round(json.load(open('build/hot01/ev.json'))['end']*24))")
[ $(ls build/hot01/frames/a*.json | wc -l) -eq $N ] || { echo "render not complete"; exit 1; }
[ -f build/hot01/mix.wav ] || { echo "sound mix missing"; exit 1; }
rm -rf build/hot01/final; python3 tools/blender/gulf13_post.py build/hot01/frames build/hot01/final 4 | tail -1
[ $(ls build/hot01/final/f*.jpg | wc -l) -eq $N ] || { echo "titles incomplete"; exit 1; }
ffmpeg -nostdin -v error -y -framerate 24 -i build/hot01/final/f%05d.jpg -i build/hot01/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 10500k -bufsize 21000k -af aresample=192000,alimiter=limit=0.71:attack=2:release=60:level=false:latency=1,aresample=48000 -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/hot01_gulf_flight.mp4
ls -la out/hot01_gulf_flight.mp4
