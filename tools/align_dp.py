"""Re-align phrases to speech islands with dynamic programming (for TTS takes that read clauses in one breath).
usage: python3 tools/align_dp.py build/X/timings.json build/X/voice_cut.wav
Phrase boundaries are put on real silences; cost = speaking-rate deviation + silences swallowed inside a phrase."""
import json, math, re, subprocess, sys
TJ, WAV = sys.argv[1], sys.argv[2]
d = json.load(open(TJ)); P = d['phrases']
log = subprocess.run(['ffmpeg', '-i', WAV, '-af', 'silencedetect=noise=-38dB:d=0.09', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
sil = list(zip(ss, se))
voice0, voice1 = sil[0][1] if sil and sil[0][0] < .05 else 0, sil[-1][0] if len(ss) > len(se) or sil[-1][1] >= d['duration'] - .05 else d['duration']
sil = [s for s in sil if s[0] > voice0 + .01 and s[1] < voice1 - .01]
G0 = [(voice0, voice0)] + sil + [(voice1, voice1)]
G = []; VIRT = set()
for q in range(len(G0)):   # real silences plus virtual split points every 0.3 s inside long islands (a TTS voice may run two phrases together)
    G.append(G0[q])
    if q + 1 < len(G0):
        a, b = G0[q][1], G0[q + 1][0]; k = int((b - a) / .3)
        for z in range(1, k):
            if .6 < z * .3 < (b - a) - .6: VIRT.add(len(G)); G.append((a + z * .3, a + z * .3))
n, m = len(P), len(G)
def spoken(t): t = re.sub(r'\b(19|20)\d\d\b', 'x' * 17, t); t = re.sub(r'\d', 'xxxx', t); return len(re.sub(r'[^\w]', '', t)) + 1
chars = [spoken(p['text']) for p in P]
total_speech = (voice1 - voice0) - sum(b - a for a, b in sil)
r0 = total_speech / sum(chars)   # seconds per char
def commas(t): return len(re.findall(r'[,;:]|\.\.\.', t.rstrip('.,?!')))
INF = float('inf')
# prefix sums of silence length between candidate k and j
pre = [0.0]
for a, b in G: pre.append(pre[-1] + (b - a))
def cost(i, k, j):   # phrase i from end of G[k] to start of G[j]
    st, en = G[k][1], G[j][0]
    if en <= st: return INF
    inner = pre[j] - pre[k + 1]; sp = (en - st) - inner
    if sp <= .05: return INF
    rate = sp / (chars[i] * r0)
    c = 6 * math.log(rate) ** 2 + 40 * max(0, .6 - rate) + 10 * max(0, rate - 1.9)
    allow = .35 * commas(P[i]['text']); c += 10 * max(0, inner - allow) + .4 * inner
    # longest swallowed silence: strongly penalised if > .45 s
    mx = max([G[q][1] - G[q][0] for q in range(k + 1, j)] or [0]); c += 25 * max(0, mx - .45)
    gap = G[j][1] - G[j][0]
    if j in VIRT: c += 2.5
    if P[i]['text'].rstrip().endswith(('.', '?', '!')) and j < m - 1: c -= 1.2 * min(gap, 1.0)
    return c
W = 90
D = [[INF] * m for _ in range(n + 1)]; B = [[-1] * m for _ in range(n + 1)]; D[0][0] = 0
for i in range(n):
    for k in range(m):
        if D[i][k] == INF: continue
        for j in range(k + 1, min(m, k + W)):
            if i == n - 1 and j != m - 1: continue
            c = cost(i, k, j)
            if c == INF: continue
            v = D[i][k] + c
            if v < D[i + 1][j]: D[i + 1][j] = v; B[i + 1][j] = k
# backtrack
j = m - 1; bounds = []
for i in range(n, 0, -1): k = B[i][j]; bounds.append((k, j)); j = k
bounds.reverse()
bad = 0
for p, (k, j) in zip(P, bounds):
    st, en = G[k][1], G[j][0]; p['start'], p['end'] = round(st, 3), round(en, 3)
    # speech segments inside the phrase
    segs = []; cur = st
    for q in range(k + 1, j): segs.append((cur, G[q][0])); cur = G[q][1]
    segs.append((cur, en)); tot = sum(b - a for a, b in segs)
    ws = p['words']; L = [len(w['w']) + 1 for w in ws]; T = sum(L); acc = 0
    for w, l in zip(ws, L):
        x = acc / T * tot; acc += l
        for a, b in segs:
            if x <= b - a + 1e-9: w['t'] = round(a + x, 3); break
            x -= b - a
    r = chars[P.index(p)] / (en - st)
    if r > 24 or r < 9: bad += 1; print('check', round(st, 2), round(en - st, 2), round(r, 1), p['text'])
json.dump(d, open(TJ, 'w'), ensure_ascii=False)
print('aligned', n, 'phrases on', m - 2, 'silences; r0 %.3f s/char; flagged %d' % (r0, bad))
