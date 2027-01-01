# sound effects tied to the spoken phrases of ev.json -> build/inside05/sfx.json
import json, math
E = json.load(open('build/inside05/ev.json')); T = E['t']; X = []
def a(t, k, g, **q): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g, **q))
a(.03, 'whoosh', .55); a(.08, 'thud', .8); a(T[1] + .55, 'ping', .8); [a(T[2] - .1 + i * (T[3] + .1 - T[2]) / 9.2, 'tick', .8) for i in range(10)]; a(T[3] + .05, 'hit', .6); a(T[3] + .32, 'scratch', .8); a(T[3] + .9, 'whoosh', .5)
a(T[4], 'whoosh', .4); a(T[5], 'click', .7); a(T[6], 'heartbeat', .6); a(T[7], 'heartbeat', .6)
a(T[8], 'whoosh', .45); a(T[8] + .1, 'thud', .8); a(T[10] - .1, 'whoosh', .4); [a(T[10] + .3 + k * .17, 'pop', .55) for k in range(8)]
a(T[12], 'whoosh', .4); a(T[13] + .6, 'thud', 1.); a(T[13] + .6, 'hit', .5); a(T[14], 'whoosh', .4); a(T[16], 'pop', .7); a(T[17], 'whoosh', .4); a(T[18] - .1, 'hit', .7); a(T[18] - .08, 'thud', .7)
[a(T[19] + .42 + .22 * k, 'coin', .8) for k in range(3)]; a(T[20] - .2, 'whoosh', .35); a(T[21], 'whoosh', .4); a(T[21] + .05, 'shimmer', .5)
x0 = -20; t = T[21]   # one pulse per turn of the wheel
while t < T[24] - .15:
    if math.floor((x0 + 2.3 * (t - T[21])) / .205 / (2 * math.pi)) != math.floor((x0 + 2.3 * (t + .01 - T[21])) / .205 / (2 * math.pi)): a(t, 'tick', .9); a(t + .01, 'note', .25)
    t += .01
a(T[24], 'whoosh', .4); a(T[26] - .02, 'thud', .6); a(T[27], 'whoosh', .4); a(T[27] + .1, 'thud', .6); a(T[30] + .12, 'thud', 1.); a(T[30] + .12, 'hit', .5); a(T[30] + 1.45, 'thud', .8)
a(T[31], 'whoosh', .4); a(T[32] - .2, 'click', .9); a(T[32] + .05, 'ping', .9); a(T[32] + .07, 'hum', .5)
a(T[34], 'whoosh', .4); [a(q, 'pop', .7) for q in (T[34] + .27, T[37] + .12, T[37] + .64, T[38] + .17, T[38] + .64)]; [a(q + .03, 'coin', .4) for q in (T[35], T[37] + .12, T[37] + .64, T[38] + .17, T[38] + .64)]
a(T[39], 'whoosh', .4); d = T[41] - .1 - T[39]; [a(T[39] + .15 + d * i / 26, 'tick', .6) for i in range(26)]; a(T[41] - .6, 'riser', .5); a(T[41], 'ping', 1.); a(T[41] + .02, 'hit', .5); a(T[41] + .1, 'coin', .6)
a(T[42], 'whoosh', .45); a(T[43], 'whoosh', .45); a(T[45], 'whoosh', .4); a(T[46], 'pop', .8)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 112, 'chords': ['Am', 'F', 'C', 'G'], 'level': .6}, 'beat': None}, open('build/inside05/sfx.json', 'w')); print(len(X), 'sounds', E['end'])
