# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e; N=$(python3 -c "import json;print(round(json.load(open('build/inside09/ev.json'))['end']*24))")
[ $(ls build/inside09/frames/a*.json | wc -l) -eq $N ] || { echo "render not complete"; exit 1; }
[ -f build/inside09/mix.wav ] || { echo "sound mix missing"; exit 1; }
rm -rf build/inside09/final; python3 tools/blender/tanker09_post.py build/inside09/frames build/inside09/final 4 | tail -1
[ $(ls build/inside09/final/f*.jpg | wc -l) -eq $N ] || { echo "titles incomplete"; exit 1; }
ffmpeg -nostdin -v error -y -framerate 24 -i build/inside09/final/f%05d.jpg -i build/inside09/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 10500k -bufsize 21000k -af aresample=192000,alimiter=limit=0.71:attack=2:release=60:level=false:latency=1,aresample=48000 -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/inside09_tanker.mp4
ls -la out/inside09_tanker.mp4
