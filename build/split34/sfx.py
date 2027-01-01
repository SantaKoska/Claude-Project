# sound effects tied to the spoken cues of ev.json -> build/split34/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/split34/ev.json')); T = E['c']; X = []; S = [0, T[4], T[6], T[8], T[10], T[11], T[13], T[14], T[15], T[19], T[20], T[22], T[24]]
json.dump([round(s, 2) for s in S], open('build/split34/shots.json', 'w'))
def a(t, k, g, **q): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g, **q))
a(.03, 'whoosh', .55); a(.08, 'thud', .7); a(T[1] + .38, 'thud', .9); a(T[1] + .45, 'coin', .8); a(T[3] - .03, 'pop', .9); a(T[3] + .1, 'ping', .8)
[a(s, 'whoosh', .4) for s in S[1:]]; a(T[5], 'hit', .6)
a(T[7], 'tick', .7); a(T[8] + .05, 'thud', .9); a(T[9] + .0, 'pop', .8); a(T[9] + .15, 'ping', .7)
a(T[10] + .3, 'thud', .9); a(T[10] + .34, 'coin', .9); dd = T[10] + (T[11] - T[10]) * .62; [a(dd + k * .11 + .28, 'coin', .75) for k in range(6)]
a(T[12] + 1.2, 'riser', .5); a(T[12] + 1.9, 'hit', .7); [a(T[13] + .3 + k * .22, 'tick', .8) for k in range(5)]; t = T[14] + .1
while t < T[15] - .1: a(t, 'tick', .7); t += .09
a(T[14] + .1, 'shimmer', .4); a(T[15] + .2, 'heartbeat', .7); a(T[16] - .05, 'hit', .9); a(T[16], 'shimmer', .5); a(T[17], 'scratch', .5); a(T[17] + .3, 'pop', .7); a(T[18], 'thud', .9)
for p, q in ((T[20], T[22] - .55), (T[22], min(T[24] - .2, T[23] + .55))): [a(p + (q - p) * (k + .75) / 6.3, 'coin', .7) for k in range(6)]
a(T[21] + 1.6, 'ping', .8); a(T[23], 'hit', .8); a(T[24] + .1, 'note', .5)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 114, 'chords': ['Am', 'F', 'C', 'G'], 'level': .6}, 'beat': None}, open('build/split34/sfx.json', 'w')); print(len(X), 'sounds', S)
