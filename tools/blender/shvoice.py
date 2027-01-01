# The Boy With No Shadow: `python3 shvoice.py` = EP1, `EP=2 python3 shvoice.py` = EP2 (phrases in shadow02_voice.py, output build/shadow2).
# Cut the Gemini takes (Milo, Dax, Wick) into phrases, put them in story order with tight gaps,
# speed them up a little, and write word times for the captions. -> build/shadow/voice_cut.wav + build/shadow/timing.json
import os, json, subprocess, wave, re
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); B = os.path.join(ROOT, 'build', 'shadow'); V = os.path.join(B, 'v'); SR = 48000
SRC = dict(M='milo_leda.wav', D='dax.wav', W='wick2.wav')
TEMPO = dict(M=1.09, D=1.08, W=1.22); RMS = dict(M=.13, D=.15, W=.15)
# who, text, start and end in the take (seconds, from faster-whisper), gap AFTER the phrase
P = [
 ('D', 'TURN THE LIGHTS BACK ON!', 14.04, 15.70, 1.15),
 ('M', 'In this city,', 0.0, 0.95, .10), ('M', 'your shadow wakes up when you turn twelve.', 1.34, 3.30, .16), ('M', 'And then it fights for you.', 3.62, 5.50, .22),
 ('M', "Nora's is a wolf.", 6.14, 6.98, .10), ('M', 'It can outrun a train.', 7.18, 8.48, .18), ('M', "Otto's is a bear.", 8.98, 10.02, .10), ('M', 'It once held up a falling bridge.', 10.28, 12.04, .20),
 ('M', 'And Dax?', 12.38, 12.96, .16), ('M', 'Dax has a dragon.', 13.24, 14.55, .55),
 ('M', 'Then it was my turn.', 15.04, 16.30, .12), ('M', 'I stepped into the light.', 16.60, 17.65, .30), ('M', 'And... nothing.', 18.16, 19.70, .40),
 ('M', 'No wolf.', 20.36, 21.0, .14), ('M', 'No bear.', 21.52, 22.15, .14), ('M', 'Not even a normal shadow.', 22.72, 24.12, .18),
 ('D', "Ha ha! He's empty!", 0.70, 3.42, .16),
 ('M', 'Everyone laughed.', 24.66, 25.48, .16), ('M', 'Except Wick,', 25.82, 26.62, .08), ('M', 'the old man who lights the street lamps.', 26.92, 28.74, .16), ('M', 'He looked at the ground behind me,', 29.06, 30.70, .08), ('M', 'and dropped his lantern.', 30.92, 31.98, .55),
 ('W', 'Boy. Never stand in the dark.', 0.0, 3.42, .12), ('M', 'Why?', 32.62, 32.95, .20), ('W', "Who do you think I've kept these lamps burning for?", 5.92, 9.80, .50),
 ('M', 'Then came the Shadow Games.', 33.48, 35.08, .14), ('M', 'A shadow wins by grabbing yours.', 35.30, 37.25, .12), ('M', "Once it has it, you can't move.", 37.58, 39.25, .18), ('M', "But I didn't have one.", 39.52, 40.65, .24),
 ('M', 'The wolf jumped.', 40.88, 41.84, .06), ('M', 'It grabbed nothing.', 42.16, 43.0, .06), ('M', 'Out of the ring!', 43.26, 44.02, .12), ('M', 'The bear.', 44.34, 44.90, .06), ('M', 'Nothing.', 45.28, 45.60, .06), ('M', 'Out of the ring!', 45.98, 46.72, .20),
 ('M', 'And in the final, Dax.', 46.96, 48.50, .22), ('D', 'No shadow to grab?', 4.16, 5.98, .08), ('D', "Then I'll make everything a shadow.", 6.42, 9.24, .26),
 ('M', 'His dragon smashed the first light.', 48.90, 50.78, .12), ('M', 'Then the second.', 51.06, 51.76, .12), ('W', 'No! Keep the lights on!', 12.28, 15.65, .15), ('M', 'The last light went out.', 52.08, 53.38, 1.05),
 ('M', "And Dax's dragon hid behind him.", 53.80, 57.32, .30),
 ('D', 'What is that?', 9.92, 11.02, .10), ('D', 'Turn the lights back on.', 11.32, 12.28, .10), ('D', 'TURN THE LIGHTS BACK ON!', 14.04, 15.70, .45),
 ('M', 'My shadow was never missing.', 57.42, 59.72, .28), ('M', 'It was just too big to see.', 59.98, 62.30, 2.6),
]
LEAD = .10
SLOW = {11: 1.0, 20: 1.0, 28: .97, 31: 1.0, 34: 1.0}   # lines that need room
WET = {i: .26 for i in (0, 40, 43, 44, 45)}; PITCH = {}
if os.environ.get('EP', '1') != '1':
    import importlib, sys; sys.path.insert(0, os.path.dirname(__file__)); m = importlib.import_module('shadow%02d_voice' % int(os.environ['EP'])); SRC, P, SLOW, WET, PITCH = m.SRC, m.P, m.SLOW, m.WET, m.PITCH; B = os.path.join(ROOT, 'build', 'shadow' + os.environ['EP']); V = os.path.join(B, 'v'); TEMPO['S'] = .82; RMS['S'] = .10
NAME = {}; GAIN = {}; KEEP = {}; M9 = None
if os.environ.get('MOD'):   # another story: MOD=nine01_voice -> build/<OUT>, with its own cast, filters, tempo and levels
    import importlib, sys; sys.path.insert(0, os.path.dirname(__file__)); M9 = importlib.import_module(os.environ['MOD']); SRC, P, SLOW, WET, PITCH, TEMPO, RMS, NAME, GAIN = M9.SRC, M9.P, M9.SLOW, M9.WET, M9.PITCH, M9.TEMPO, M9.RMS, M9.NAME, M9.GAIN; KEEP = getattr(M9, 'KEEP', {}); B = os.path.join(ROOT, 'build', M9.OUT); V = os.path.join(B, 'v')
def load(f, af='anull'):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-af', af, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, np.float32).copy()
def env(a, w=480): n = len(a) // w; return np.sqrt((a[:n * w].reshape(n, w) ** 2).mean(1))   # 10 ms
EQ = dict(M='highpass=f=110,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2', D='highpass=f=90,equalizer=f=2800:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2', S='highpass=f=45,equalizer=f=140:t=q:w=1:g=4,acompressor=threshold=-24dB:ratio=3:attack=6:release=120:makeup=2', W='highpass=f=60,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=90:makeup=2')
if M9: EQ = M9.EQ
A = {k: load(os.path.join(V, f), (f'rubberband=pitch={PITCH[k]}:formant=preserved,' if k in PITCH and (k in 'MAJ' or k in getattr(M9, 'FORM', ())) else f'rubberband=pitch={PITCH[k]},' if k in PITCH else '') + EQ[k]) for k, f in SRC.items()}
for k in A: e = env(A[k]); A[k] *= RMS[k] / np.sqrt((e[e > .02] ** 2).mean())
def cut(who, t0, t1, keep=.16):
    """snap both ends to a quiet point (up to 0.12 s outside the words), then drop inner pauses longer than 0.22 s to 0.16 s"""
    a = A[who]; e = env(a); i0 = max(0, int(t0 * 100) - 10); i1 = min(len(e), int(t1 * 100) + 12); th = .012
    s = next((i for i in range(i0, i1) if e[i] > th), i0); x = next((i for i in range(i1 - 1, i0, -1) if e[i] > th), i1); s = max(0, s - 3); x = min(len(e), x + 5)
    seg = a[s * 480:x * 480].copy(); f = 240; seg[:f] *= np.linspace(0, 1, f); seg[-960:] *= np.linspace(1, 0, 960); q = env(seg) > th; out = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        y = seg[i * 480:j * 480]
        if not q[i] and (j - i) / 100 > keep + .06: h = int(keep * 24000); y = np.concatenate([y[:h], y[-h:]])
        out.append(y); i = j
    return np.concatenate(out)
def tempo(x, r):
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={r}', '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True, check=True); return np.frombuffer(p.stdout, np.float32).copy()
def verb(x, d=.9, wet=.2):
    n = int(d * SR); ir = np.random.default_rng(3).standard_normal(n) * np.exp(-np.arange(n) / SR * 6 / d); ir /= np.sqrt((ir ** 2).sum()); L = 1 << int(np.ceil(np.log2(len(x) + n))); return np.concatenate([x, np.zeros(n)]) + wet * np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:len(x) + n]
t = LEAD; lines = []; parts = []
for i, (who, txt, a, b, gap) in enumerate(P):
    s = tempo(cut(who, a, b, KEEP.get(i, .16)), SLOW.get(i, TEMPO[who])); parts.append((t, s, who, i)); lines.append(dict(i=i, who=NAME.get(who, who), text=txt, s=round(t, 3), e=round(t + len(s) / SR, 3))); t += len(s) / SR + gap
DUR = round(t, 2); N = int(DUR * SR); mix = np.zeros(N + SR * 2)
for (t0, s, who, i) in parts:
    wet = WET[i] if i in WET else .14 if who == 'D' else .1 if who == 'W' else .03; y = verb(s, 1.3 if wet > .2 else .5, wet); k = int(t0 * SR); mix[k:k + len(y)] += y[:len(mix) - k] * 10 ** (GAIN.get(i, 0) / 20)
mix = mix[:N]; pk = np.abs(mix).max(); mix *= min(1, .97 / pk)
with wave.open(os.path.join(B, 'voice_cut.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
# word times on the finished track
from faster_whisper import WhisperModel
a16 = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(B, 'voice_cut.wav'), '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout; a16 = np.frombuffer(a16, np.float32); model = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4); norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
# align in windows of up to 10 s (whisper costs the same for 2 s as for 30 s), cut at the gaps between phrases; words are matched to phrases by time, else spread by letters
groups = [[]]
for L in lines:
    if groups[-1] and L['e'] - groups[-1][0]['s'] > 10: groups.append([])
    groups[-1].append(L)
def words(g, prompt=None):
    o = max(0, g[0]['s'] - .3); x, _ = model.transcribe(a16[int(o * 16000):int((g[-1]['e'] + .3) * 16000)], word_timestamps=True, initial_prompt=prompt, condition_on_previous_text=False); R = []
    for y in x:
        for w in y.words:
            if R and not w.word.startswith(' '): R[-1] = (R[-1][0] + w.word, R[-1][1], w.end + o)   # " o" + "'clock." is one word
            else: R.append((w.word, w.start + o, w.end + o))
    return R
def match(L, W): h = [w for w in W if L['s'] - .12 < (w[1] + w[2]) / 2 < L['e'] + .12]; return h, [norm(w[0]) for w in h] == [norm(w) for w in L['text'].split()]
for g in groups:
    W = words(g); W2 = None
    if not all(match(L, W)[1] for L in g): W2 = words(g, ' '.join(l['text'] for l in g))
    for L in g:
        ws = L['text'].split(); h, ok = match(L, W)
        if not ok and W2: h, ok = match(L, W2)
        if not ok: h, ok = match(L, words([L], L['text']))      # last try: this sentence alone
        if ok: L['words'] = [[w, round(max(L['s'], x[1]), 3), round(min(L['e'], x[2]), 3)] for w, x in zip(ws, h)]
        else:
            tot = sum(len(w) + 1 for w in ws); c = 0; L['words'] = []
            for w in ws: L['words'].append([w, round(L['s'] + (L['e'] - L['s']) * c / tot, 3), round(L['s'] + (L['e'] - L['s']) * (c + len(w) + 1) / tot, 3)]); c += len(w) + 1
        L['ok'] = ok; print(L['i'], L['who'], L['s'], L['e'], 'ok ' if ok else 'EST', round(len(ws) / (L['e'] - L['s']), 1), 'w/s', L['text'], '' if ok else [w[0] for w in h])
json.dump(dict(dur=DUR, lines=lines), open(os.path.join(B, 'timing.json'), 'w'), indent=1); nw = sum(len(l['text'].split()) for l in lines); print('DUR', DUR, 'words', nw, 'words/s overall', round(nw / DUR, 2), 'peak before', round(float(pk), 2))
