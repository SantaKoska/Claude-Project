# usage: python3 -I build/split19_faces.py <mohanlal_img> <prithviraj_img> [cx,cy,size for each as fractions, e.g. .5,.35,.6]
# square crop around the face, 600x600 jpg, then writes credits_short.json (photos supplied by the owner)
import sys, json, subprocess
def crop(src, dst, spec):
    cx, cy, sz = map(float, spec.split(','))
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')[:2])
    s = int(min(w, h) * sz); x = max(0, min(w - s, int(w * cx - s / 2))); y = max(0, min(h - s, int(h * cy - s / 2)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'crop={s}:{s}:{x}:{y},scale=600:600', '-q:v', '2', dst], check=True)
a = sys.argv[1:]
crop(a[0], 'assets/split19/mohanlal.jpg', a[2] if len(a) > 2 else '.5,.35,.7')
crop(a[1], 'assets/split19/prithviraj.jpg', a[3] if len(a) > 3 else '.5,.35,.7')
json.dump({'mohanlal': 'PHOTO: SUPPLIED', 'prithviraj': 'PHOTO: SUPPLIED'}, open('assets/split19/credits_short.json', 'w'))
print('faces written')
