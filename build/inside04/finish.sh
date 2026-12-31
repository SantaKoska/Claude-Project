# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e
[ $(ls build/inside04/frames/a*.json | wc -l) -ge 1675 ] || { echo "render not complete"; exit 1; }
[ -f build/inside04/mix.wav ] || { echo "sound mix missing"; exit 1; }
rm -rf build/inside04/final; python3 tools/blender/aravana04_post.py build/inside04/frames build/inside04/final 4 | tail -1
[ $(ls build/inside04/final/f*.jpg | wc -l) -eq 1675 ] || { echo "titles incomplete"; exit 1; }
ffmpeg -v error -y -framerate 24 -i build/inside04/final/f%05d.jpg -i build/inside04/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 10500k -bufsize 21000k -af aresample=192000,alimiter=limit=0.71:attack=2:release=60:level=false:latency=1,aresample=48000 -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/inside04_aravana.mp4
ls -la out/inside04_aravana.mp4; ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of csv=p=0 out/inside04_aravana.mp4
