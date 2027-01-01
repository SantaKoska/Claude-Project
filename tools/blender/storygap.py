# storygap.py <story> <part> <time> <seconds> [clip.flac at gain] : opens a pause in a finished voice track (everything after <time> moves later) and can put an extra voice into it.
# Used for Grandad's sleepy "...hold it." in DON'T PRESS IT, Part 3:  python3 tools/blender/storygap.py button 3 61.95 .85 audio/takes/button_grandad_holdit.flac .02 1.0
import sys, json, wave, os, subprocess, shutil; import numpy as np
st, n, t0, d = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'build', st + n); J = B + '/timing.json'; V = B + '/voice_cut.wav'
T = json.load(open(J))
if T.get('gaps'): sys.exit('this track already has the pause: %s' % T['gaps'])
shutil.copy(J, B + '/timing_nogap.json'); shutil.copy(V, B + '/voice_nogap.wav'); w = wave.open(V); sr, ch = w.getframerate(), w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(float); i = int(t0 * sr); f = int(.02 * sr); print('level at the cut', round(float(np.abs(x[i - f:i + f]).max() / 32768), 4))
y = np.concatenate([x[:i], np.zeros((int(d * sr), ch)), x[i:]])
if len(sys.argv) > 5: c = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[5], '-ar', str(sr), '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float); a = i + int(float(sys.argv[6]) * sr); r = np.sqrt(np.mean(c[np.abs(c) > 300] ** 2)) / 32768; c *= float(sys.argv[7]) * .13 / r; y[a:a + len(c)] += np.clip(c, -30000, 30000)[:, None]; print('clip', round(len(c) / sr, 2), 's, rms', round(float(r), 3))
def sh(v): return v + d if isinstance(v, float) and v >= t0 else v
for l in T['lines']: l['s'] = sh(l['s']); l['e'] = sh(l['e']); l['words'] = [[q[0], *[sh(v) for v in q[1:]]] for q in l['words']]
T['dur'] += d; T['gaps'] = [[t0, d]]; json.dump(T, open(J, 'w')); o = wave.open(V, 'wb'); o.setparams(w.getparams()); o.writeframes(np.clip(y, -32767, 32767).astype(np.int16).tobytes()); print('new length', T['dur'])
