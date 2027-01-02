# onoff.py <video or folder of f00000.jpg> : finds things that switch on and off for a single frame (A B A), e.g. a moon that is missing in every second frame.
# This happens when two render processes share a shot and one of them still hides something from an earlier shot. Prints the frames; exit code 1 if there are any.
import sys, os, subprocess, numpy as np
W, H = 81, 144; src = sys.argv[1]
if os.path.isdir(src): cmd = ['ffmpeg', '-v', 'error', '-framerate', '24', '-start_number', '0', '-i', src + '/f%05d.jpg']
else: cmd = ['ffmpeg', '-v', 'error', '-i', src]
p = subprocess.Popen(cmd + ['-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); rd = lambda: p.stdout.read(W * H * 3)
d = lambda x, y: np.sort(np.abs(x - y).max(2).ravel())[-120:].mean()      # mean change of the 120 most changed cells (1 percent of the picture)
def blink(a, b, c):      # share of the picture that changes for one frame and is back to the same colour in the next: a sky that is white in every second frame, also when other things move
    j, r = np.minimum(np.abs(a - b).max(2), np.abs(b - c).max(2)), np.abs(a - c).max(2); return ((j > 22) & (r < .3 * j)).mean()
a = b = None; i = -1; out = []
while True:
    r = rd()
    if len(r) < W * H * 3: break
    c = np.frombuffer(r, np.uint8).reshape(H, W, 3).astype(float); i += 1
    if a is not None:
        o, m = d(a, c), min(d(a, b), d(b, c))
        q = blink(a, b, c)
        if m > 30 and m > 2.2 * o + 4 or q > .12: out.append((i - 1, round(m), round(o), f'{q * 100:.0f}%'))
    a, b = b, c
print(f'{i + 1} frames;', 'no on/off frames' if not out else f'{len(out)} ON/OFF FRAMES (frame, jump, rest, share of the picture): {out}'); sys.exit(bool(out))
