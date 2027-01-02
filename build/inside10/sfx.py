# sound effects tied to the spoken cues of ev.json -> build/inside10/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside10/ev.json')); T = E['c']; X = []; S = [0, T[3], T[6], T[7], T[9], T[13], T[16], T[18], T[21]]
json.dump([round(s, 2) for s in S], open('build/inside10/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hum', 1.); a(.05, 'hit', .7); a(.3, 'wind', .6); [a(.5 + k * .62 + d, 'thud', .28) for k in range(9) for d in (0, .14)]; [a(s, 'whoosh', .4) for s in S[1:]]; a(T[2], 'riser', .5)
a(T[3] + .3, 'metal', .8); a(T[4], 'hit', .9); a(T[5] + .05, 'chime', .6); a(T[6] + .9, 'riser', .7); a(T[7] - .5, 'ping', .8); a(T[7] + .15, 'metal', .7); [a(T[7] + .5 + k * .5, 'tick', .5) for k in range(6)]; a(T[8], 'thud', .8)
a(T[9] + .2, 'shimmer', .5); a(T[10] - .05, 'zip', .8); a(T[11] + .1, 'pop', .8); a(T[11] + .95, 'pop', .6); a(T[12] - .1, 'riser', .5); a(T[12] + .3, 'ping', .8)
a(T[13] + .7, 'creak', .6); a(T[14] - .05, 'note', .8); a(T[15] - .05, 'note', .6); a(T[16] + .1, 'hum', .8); [a(T[16] + .3 + k * .36, 'tick', .45) for k in range(11)]; a(T[17], 'chime', .9)
a(T[18] + .1, 'boing', .4); a(T[18] + 1.1, 'pop', .9); a(T[18] + 1.7, 'scratch', .7); a(T[19], 'whoosh', .6); [a(T[19] + .2 + k * .3, 'tick', .35) for k in range(8)]; a(T[20], 'bell', .7); a(T[20] + .1, 'shimmer', .7)
a(T[21] + .05, 'hum', .9); [a(T[21] + .4 + k * .62 + d, 'thud', .25) for k in range(5) for d in (0, .14)]; a(T[21] + 1.5, 'creak', .8); a(T[22], 'note', .6)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 104, 'chords': ['Dm', 'Bb', 'F', 'C'], 'level': .58}, 'beat': None}, open('build/inside10/sfx.json', 'w')); print(len(X), 'sounds')
