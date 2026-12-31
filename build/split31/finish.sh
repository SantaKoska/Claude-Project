# titles on every frame, then encode with the finished sound mix
cd /home/user/Claude-Project; set -e
[ $(ls build/split31/frames/a*.json | wc -l) -ge 1264 ] || { echo "render not complete"; exit 1; }
rm -rf build/split31/final; python3 tools/blender/auto31_post.py build/split31/frames build/split31/final 4 | tail -1
[ $(ls build/split31/final/f*.jpg | wc -l) -eq 1264 ] || { echo "titles incomplete"; exit 1; }
ffmpeg -v error -y -framerate 24 -i build/split31/final/f%05d.jpg -i build/split31/mix.wav -c:v libx264 -preset medium -crf 18 -maxrate 12500k -bufsize 25000k -af alimiter=limit=0.89:level=false -ar 48000 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest out/split31_auto_fare.mp4
ls -la out/split31_auto_fare.mp4; ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of csv=p=0 out/split31_auto_fare.mp4
