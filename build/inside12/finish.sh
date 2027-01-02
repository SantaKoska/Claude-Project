# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e; N=$(python3 -c "import json;print(round(json.load(open('build/inside12/ev.json'))['end']*24))")
[ $(ls build/inside12/frames/a*.json | wc -l) -eq $N ] || { echo "render not complete"; exit 1; }
[ -f build/inside12/mix.wav ] || { echo "sound mix missing"; exit 1; }
rm -rf build/inside12/final; python3 tools/blender/steer12_post.py build/inside12/frames build/inside12/final 4 | tail -1
[ $(ls build/inside12/final/f*.jpg | wc -l) -eq $N ] || { echo "titles incomplete"; exit 1; }
ffmpeg -nostdin -v error -y -framerate 24 -i build/inside12/final/f%05d.jpg -i build/inside12/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 10500k -bufsize 21000k -af aresample=192000,alimiter=limit=0.71:attack=2:release=60:level=false:latency=1,aresample=48000 -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/inside12_steering.mp4
ls -la out/inside12_steering.mp4
