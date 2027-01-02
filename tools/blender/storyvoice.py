#!/usr/bin/env python3
"""Voices of a story from one source, tools/blender/stories/<story>.py.
  storyvoice.py <story> lines <who> [part,part]   -> build/<story>/v/<who>.txt (one request for all its lines; directions are performed, not spoken)
  storyvoice.py <story> tts <who> [out.wav] [model]-> records it (Gemini, 10 a day per model)
  storyvoice.py <story> cut <part>                -> finds every sentence in the takes and runs shvoice.py -> build/<story><part>/timing.json + voice_cut.wav
A take is VOICES[who]['files'] or [<who>.wav]; a later take may hold only some lines (re-recordings win): put its line texts in <take>.txt."""
import sys, os, re, json, subprocess, importlib, difflib
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..')); sys.path[:0] = [H, os.path.join(H, 'stories')]
def sents(s): return re.split(r'(?<=[.!?])\s+', s)
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
NUM = {'14000': 'fourteenthousand', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '11': 'eleven', '19': 'nineteen', '4000': 'fourthousand', '400': 'fourhundred', '406': 'fourhundredandsix', '407': 'fourhundredandseven'}
def words(f):
    """words with times, cached beside the take"""
    c = f[:-4] + '.words.json'
    if os.path.exists(c) and os.path.getmtime(c) > os.path.getmtime(f): return json.load(open(c))
    from faster_whisper import WhisperModel; import numpy as np
    a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    x, _ = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4).transcribe(a, word_timestamps=True, condition_on_previous_text=False, vad_filter=False); R = []
    for y in x:
        for w in y.words:
            if R and not w.word.startswith(' '): R[-1][0] += w.word; R[-1][2] = w.end
            else: R.append([w.word.strip(), w.start, w.end])
    json.dump(R, open(c, 'w')); return R
def quiet(f):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ar', '48000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; a = np.frombuffer(raw, np.float32); n = len(a) // 480; e = np.sqrt((a[:n * 480].reshape(n, 480) ** 2).mean(1)); return e
def align(f, texts):
    """[(t0, t1, how well it matched)] for every sentence, in the order it was recorded"""
    W = words(f); e = quiet(f); th = max(.004, .05 * sorted(e)[int(len(e) * .9)]); ref = ''; own = []
    for k, s in enumerate(texts):
        q = norm(s); ref += q; own += [k] * len(q)
    hyp = ''; hw = []
    for j, (w, a, b) in enumerate(W): q = norm(w); q = NUM.get(q, q); hyp += q; hw += [(j, i, len(q)) for i in range(len(q))]
    M = difflib.SequenceMatcher(None, ref, hyp, autojunk=False); hit = {}
    for a, b, n in M.get_matching_blocks():
        for i in range(n): j, c, l = hw[b + i]; w = W[j]; hit.setdefault(own[a + i], []).append((w[1], w[2]))
    out = []
    for k, s in enumerate(texts):
        h = hit.get(k, []); out.append([min(x[0] for x in h), max(x[1] for x in h), len(h) / max(1, len(norm(s)))] if h else None)
    # the cut goes into the longest pause near the border of two sentences
    runs = []; i = 0
    while i < len(e):
        if e[i] < th:
            j = i
            while j < len(e) and e[j] < th: j += 1
            if j - i >= 5: runs.append((i / 100, j / 100))
            i = j
        else: i += 1
    for k in range(len(out)):
        if out[k] is None: print('NOT FOUND', k, texts[k]); out[k] = [0, 0, 0]; continue
    H2 = [sorted(hit.get(k, [(out[k][0], out[k][1])])) for k in range(len(out))]     # first and last word of each sentence: whisper often counts the pause as part of a word
    for k in range(len(out) + 1):
        a = H2[k - 1][-1][0] + .35 * (H2[k - 1][-1][1] - H2[k - 1][-1][0]) if k else 0.; b = H2[k][0][1] - .06 if k < len(out) else len(e) / 100
        if k: a = max(a, out[k - 1][0] + .12)
        c = [r for r in runs if r[1] > a and r[0] < b and min(r[1], b) - max(r[0], a) > .03]
        if c:
            r = max(c, key=lambda r: min(r[1], b) - max(r[0], a))
            if k: out[k - 1][1] = r[0]
            if k < len(out): out[k][0] = r[1]
    return out
def build(story, part):
    """the phrase table shvoice.py wants"""
    m = importlib.import_module(story); V = os.path.join(ROOT, 'build', story, 'v'); take = {}
    for w, v in m.VOICES.items():
        for f in v.get('files', [w + '.wav']):
            p = os.path.join(V, f)
            if not os.path.exists(p): continue
            L = [l.split('|', 1)[1].strip() for l in open(p[:-4] + '.txt') if '|' in l]; S = [(l, j, s) for l in L for j, s in enumerate(sents(l))]
            for (l, j, s), r in zip(S, align(p, [x[2] for x in S])):
                if r[2] > .3: take[w, l, j] = (f, *r)
    P = []; X = {}; src = {}; TE = {}
    for who, line, gap, d, o in m.PARTS[part]:
        SS = sents(line)
        for j, s in enumerate(SS):
            if (who, line, j) not in take: print('NO TAKE', who, s); sys.exit(1)
            f, a, b, q = take[who, line, j]; key = who + ('' if f == who + '.wav' else f[len(who):-4]); src[key] = os.path.join(V, f); i = len(P); P.append((key, s, a, b, gap if j == len(SS) - 1 else o.get('in_', .13))); X[i] = o
            if q < .8: print('weak match', i, who, round(q, 2), s)
    vo = lambda k: m.VOICES[k[0]]
    return dict(OUT=story + str(part), P=P, SRC=src, NAME={k: k[0] for k in src}, TEMPO={k: vo(k)['tempo'] for k in src}, RMS={k: vo(k)['rms'] for k in src}, PITCH={k: vo(k)['pitch'] for k in src if vo(k).get('pitch', 1.) != 1.}, EQ={k: vo(k)['eq'] for k in src}, SLOW={i: o['slow'] for i, o in X.items() if 'slow' in o}, WET={i: o['wet'] for i, o in X.items() if 'wet' in o}, KEEP={i: o['keep'] for i, o in X.items() if 'keep' in o}, GAIN={i: o['gain'] for i, o in X.items() if 'gain' in o}, FORM=[k for k in src if not vo(k).get('whole')], SHOUT=[i for i, o in X.items() if o.get('shout')])
if __name__ == '__main__':
    story, cmd = sys.argv[1:3]; m = importlib.import_module(story); V = os.path.join(ROOT, 'build', story, 'v'); os.makedirs(V, exist_ok=True)
    if cmd == 'lines':
        w = sys.argv[3]; ps = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else sorted(m.PARTS); seen = []
        own = {k for k, v in m.VOICES.items() if k == w or v.get('files') == [w + '.wav']}      # small parts are recorded with a big one
        for p in ps: seen += [(d, l) for who, l, g, d, o in m.PARTS[p] if who in own]
        seen = list(dict((l, (d, l)) for d, l in seen).values()); open(os.path.join(V, w + '.txt'), 'w').write('\n'.join(f'{d} | {l}' for d, l in seen) + '\n'); print(w, len(seen), 'lines', sum(len(l.split()) for d, l in seen), 'words')
    if cmd == 'tts':
        w = sys.argv[3]; out = os.path.join(V, sys.argv[4] if len(sys.argv) > 4 else w + '.wav'); subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'gemini_tts_acted.py'), out, out[:-4] + '.txt', '--voice', m.VOICES[w]['voice'], *(['--model', sys.argv[5]] if len(sys.argv) > 5 else [])])
    if cmd == 'cut':
        d = build(story, int(sys.argv[3])); B = os.path.join(ROOT, 'build', d['OUT']); os.makedirs(os.path.join(B, 'v'), exist_ok=True); json.dump({k: ({str(a): b for a, b in v.items()} if isinstance(v, dict) else v) for k, v in d.items()}, open(os.path.join(B, 'phrases.json'), 'w'), indent=1)
        subprocess.run([sys.executable, os.path.join(H, 'shvoice.py')], env=dict(os.environ, MOD='storymod', PHRASES=os.path.join(B, 'phrases.json')))
