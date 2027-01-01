# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e; N=$(python3 -c "import json;print(round(json.load(open('build/split33/ev.json'))['end']*24))")
[ $(ls build/split33/frames/a*.json | wc -l) -eq $N ] || { echo "render not complete"; exit 1; }
[ -f build/split33/mix.wav ] || { echo "sound mix missing"; exit 1; }
rm -rf build/split33/final; python3 tools/blender/shop33_post.py build/split33/frames build/split33/final 4 | tail -1
[ $(ls build/split33/final/f*.jpg | wc -l) -eq $N ] || { echo "titles incomplete"; exit 1; }
ffmpeg -nostdin -v error -y -framerate 24 -i build/split33/final/f%05d.jpg -i build/split33/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 10500k -bufsize 21000k -af aresample=192000,alimiter=limit=0.71:attack=2:release=60:level=false:latency=1,aresample=48000 -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/split33_offer.mp4
ls -la out/split33_offer.mp4
