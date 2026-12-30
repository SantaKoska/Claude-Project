# Assemble the Part 2 voice from Gemini chunks: trim, cap long pauses, join, then align every script line with word timestamps.
# python3 tools/blender/b2voice.py chunk0.wav chunk1.wav ... -> audio/blade_02.wav + build/blade02/timing.json
import sys, os, json, re, wave, difflib, subprocess
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SR = 24000
def load(f):
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; return a
def speech_mask(a, thr=.012, win=480):
    n = len(a) // win; r = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1)); return r > thr, win
def cap_pauses(a, cap=.72, keep_edges=.12):
    m, win = speech_mask(a); idx = np.where(m)[0]
    if not len(idx): return a
    a = a[max(0, idx[0] * win - int(keep_edges * SR)): min(len(a), (idx[-1] + 1) * win + int(keep_edges * SR))]
    m, win = speech_mask(a); out = []; i = 0; n = len(m)
    while i < n:
        j = i
        while j < n and m[j] == m[i]: j += 1
        seg = a[i * win: j * win]
        if not m[i] and (j - i) * win > cap * SR:   # long silence -> cap (keep a short fade at each side)
            h = int(cap * SR / 2); seg = np.concatenate([seg[:h], seg[-h:]])
        out.append(seg); i = j
    return np.concatenate(out + [a[n * win:]])

lines = open(os.path.join(ROOT, 'build', 'blade02', 'lines.txt')).read().strip().split('\n')
chunks = sys.argv[1:]; GAP = {2: 1.0, 3: .8, 4: .9}   # pause before chunk k (seconds): storm -> bell beat etc.
parts = [np.zeros(int(.35 * SR), np.float32)]
for k, f in enumerate(chunks):
    a = cap_pauses(load(f), 1.25 if k == len(chunks) - 1 else .6)
    if k: parts.append(np.zeros(int(GAP.get(k, .8) * SR), np.float32))
    parts.append(a)
parts.append(np.zeros(int(1.6 * SR), np.float32)); v = np.concatenate(parts)
out = os.path.join(ROOT, 'build', 'blade02', 'voice_cut.wav')
with wave.open(out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes())
print('voice', out, round(len(v) / SR, 2), 's')

# align lines with word timestamps
from faster_whisper import WhisperModel
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', out, '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout
a16 = np.frombuffer(raw, np.float32)
m = WhisperModel('small.en' if os.environ.get('BIG') else 'base.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(a16, word_timestamps=True)
words = [(w.word, w.start, w.end) for s in segs for w in s.words]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
hw = [norm(w[0]) for w in words]
sw = []; owner = []
for i, l in enumerate(lines):
    for x in l.replace('-', ' ').split():
        if norm(x): sw.append(norm(x)); owner.append(i)
sm = difflib.SequenceMatcher(None, sw, hw, autojunk=False); mp = {}
for b in sm.get_matching_blocks():
    for k in range(b.size): mp[b.a + k] = b.b + k
T = []
for i, l in enumerate(lines):
    ids = [mp[j] for j in range(len(sw)) if owner[j] == i and j in mp]
    T.append([round(words[min(ids)][1], 2), round(words[max(ids)][2], 2)] if ids else None)
for i in range(len(T)):   # fill gaps by interpolation
    if T[i] is None:
        p = T[i - 1][1] if i else 0; n = next((T[j][0] for j in range(i + 1, len(T)) if T[j]), len(v) / SR); T[i] = [round(p + .2, 2), round(n - .2, 2)]
json.dump(dict(dur=round(len(v) / SR, 2), lines=T, text=lines), open(os.path.join(ROOT, 'build', 'blade02', 'timing.json'), 'w'), indent=1)
for i, (l, t) in enumerate(zip(lines, T)): print(i, t, round((t[1] - t[0]), 2), 's', len(l), 'ch', round(len(l) / max(.1, t[1] - t[0]), 1), 'ch/s |', l)
print('matched', len(mp), 'of', len(sw), 'words')
