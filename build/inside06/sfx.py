# sound effects tied to the spoken cues of ev.json -> build/inside06/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside06/ev.json')); T = E['c']; X = []; S = [0, T[2], T[4], T[6], T[7], T[10], T[13], T[16], T[17], T[20], T[21], T[23], T[25]]
json.dump([round(s, 2) for s in S], open('build/inside06/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'whoosh', .5); a(.08, 'thud', .7); [a(.2 + k * .28, 'gulp', .5) for k in range(5)]; a(T[1] + .3, 'hit', .7); a(T[1] + .4, 'shimmer', .6); [a(s, 'whoosh', .4) for s in S[1:]]
a(T[3] + .35, 'drip', .9); a(T[3] + .8, 'drip', 1.); a(T[4] + .1, 'click', .6); [a(T[5] + .25 + k * .26, 'gulp', .6) for k in range(5)]; [a(T[6] + .15 + k * .15, 'tick', .8) for k in range(8)]
a(T[7] + .1, 'shimmer', .5); a(T[7] + .3, 'pop', .6); a(T[7] + 1., 'pop', .6); [a(T[8] + .2 + k * .2, 'drip', .5) for k in range(7)]; a(T[9] - .5, 'riser', .5); a(T[9] + .1, 'hit', .9); a(T[9] + .15, 'ping', .8)
a(T[11] - .1, 'pop', .9); a(T[11] + .1, 'ping', .7); [a(T[14] - .1 + k * .12, 'thud', .5) for k in range(3)]; a(T[15], 'scratch', .5); w = S[7] + (S[8] - S[7]) * .42; a(w, 'whoosh', .6); a(w + .7, 'thud', .9)
[a(T[17] + .15 + k * .10, 'click', .45) for k in range(17)]; a(T[19], 'hit', .7); a(T[19] + .1, 'ping', .8); a(T[20] + .05, 'flame', .8); a(T[22] + .2, 'scratch', .6); a(T[22] + .25, 'hit', .6); a(T[23] + .1, 'coin', .8); a(T[24], 'thud', .9); a(T[24] + .1, 'coin', .7); a(T[25] + .1, 'note', .5)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 104, 'chords': ['Dm', 'Bb', 'F', 'C'], 'level': .55}, 'beat': None}, open('build/inside06/sfx.json', 'w')); print(len(X), 'sounds')
