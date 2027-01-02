# singfix.py <in.wav> <out.wav> : a spoken or loosely sung "la la, la la" gets the exact notes and rhythm of a tune (WORLD vocoder, pip install pyworld).
# SYL = (start, end) of each syllable in the take; NOTES = (midi, start, length) in the result
import sys, json, subprocess, numpy as np, pyworld as pw
SR = 48000
def load(f): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
def sing(x, SYL, NOTES, dur, glide=.07, vib=(5.2, 22)):
    f0, t = pw.harvest(x, SR, f0_floor=65, f0_ceil=300, frame_period=5.); sp = pw.cheaptrick(x, f0, t, SR); ap = pw.d4c(x, f0, t, SR); n = int(dur / .005); F = np.zeros(n); A = np.ones((n, ap.shape[1])); Q = np.full((n, sp.shape[1]), 1e-12)
    for k, ((a, b), (m, s, L)) in enumerate(zip(SYL, NOTES)):
        for i in range(int(s / .005), min(n, int((s + L) / .005))):
            u = (i * .005 - s); at, rl = .12, .10; w = b - a      # the first and last tenth of a second keep their speed, the vowel in between is stretched
            p = a + (u if u < at else b - a - (L - u) if u > L - rl else at + (u - at) * (w - at - rl) / max(.01, L - at - rl)); j = min(len(f0) - 1, max(0, int(p / .005))); Q[i] = sp[j]; A[i] = ap[j]
            prev = NOTES[k - 1][0] if k and NOTES[k - 1][1] + NOTES[k - 1][2] > s - .03 else m - .6; g = min(1, u / glide); g = g * g * (3 - 2 * g); c = prev + (m - prev) * g + vib[1] / 100 * np.sin(2 * np.pi * vib[0] * u) * min(1, max(0, u - .22) / .25); v = f0[max(0, j - 2):j + 3]; F[i] = 440 * 2 ** ((c - 69) / 12) if (v > 0).any() else 0
    y = pw.synthesize(F, Q.copy(order='C'), A.copy(order='C'), SR, 5.); return y
if __name__ == '__main__':
    c = json.load(open(sys.argv[3])); x = load(sys.argv[1]); y = sing(x, c['syl'], c['notes'], c['dur']); y *= .5 / np.abs(y).max()
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'afade=t=in:d=0.01', '-c:a', 'pcm_s16le', '-ar', '24000', sys.argv[2]], input=y.astype(np.float32).tobytes(), check=True)
