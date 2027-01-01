# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e; N=$(python3 -c "import json;print(round(json.load(open('build/inside07/ev.json'))['end']*24))")
[ $(ls build/inside07/frames/a*.json | wc -l) -eq $N ] || { echo "render not complete"; exit 1; }
[ -f build/inside07/mix.wav ] || { echo "sound mix missing"; exit 1; }
rm -rf build/inside07/final; python3 tools/blender/lorry07_post.py build/inside07/frames build/inside07/final 4 | tail -1
[ $(ls build/inside07/final/f*.jpg | wc -l) -eq $N ] || { echo "titles incomplete"; exit 1; }
ffmpeg -nostdin -v error -y -framerate 24 -i build/inside07/final/f%05d.jpg -i build/inside07/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 10500k -bufsize 21000k -af aresample=192000,alimiter=limit=0.71:attack=2:release=60:level=false:latency=1,aresample=48000 -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/inside07_lorry.mp4
ls -la out/inside07_lorry.mp4
