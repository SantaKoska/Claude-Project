# sound effects tied to the spoken cues of ev.json -> build/inside11/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside11/ev.json')); T = E['c']; X = []; S = [0, T[2], T[4], T[5], T[7], T[9], T[12], T[13], T[16], T[19], T[20], T[21], T[23]]
json.dump([round(s, 2) for s in S], open('build/inside11/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hum', 1.); a(.05, 'hit', .8); a(.1, 'wind', 1.); a(T[1], 'heartbeat', .7); [a(s, 'whoosh', .4) for s in S[1:]]
a(S[1] + .3, 'riser', .6); a(S[1] + 1.0, 'thud', .9); [a(S[1] + 1.15 + k * .3, 'scratch', .35) for k in range(4)]; a(T[3], 'boom', .7); a(S[2] + .2, 'wind', .9); a(S[3] + .2, 'creak', .8); a(T[6], 'hit', .7); a(T[6] + .1, 'heartbeat', .7)
[a(S[4] + .1 + k * .28, 'tick', .4) for k in range(int((T[8] - S[4] - .2) / .28))]; a(T[8] + .5, 'thud', 1.); a(T[8] + .9, 'crunch', .8); a(T[9], 'hit', .9); a(T[9] + .05, 'scratch', .7); [a(T[10] + .1 + k * .25, 'tick', .45) for k in range(int((T[11] - T[10] - .4) / .25))]; a(T[11] - .1, 'thud', 1.); a(T[11], 'boom', .9); a(T[11] + .2, 'crunch', .8); a(T[11] + .5, 'shimmer', .6)
a(S[6] + .1, 'drip', .4); a(T[13] + .9, 'hiss', 1.); a(T[13] + 1.3, 'thud', .7); a(T[14] - .4, 'hiss', .8); a(T[14], 'heartbeat', .5); a(T[15] - .2, 'boing', .5); a(T[15] + .1, 'metal', .8); a(S[8] + .1, 'scratch', .7); a(T[17], 'fire', 1.); a(T[17] + 1., 'riser', .6); a(T[18], 'hit', .6); a(S[9] + .6, 'click', 1.); a(S[9] + .7, 'metal', .5); a(S[10] + .1, 'hum', .9)
a(T[22], 'chime', .6); a(T[22] + .6, 'pop', .6); a(T[23] + .1, 'wind', .7); a(T[24], 'note', .6)
k = 'Dm Bb C Am'.split(); json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 104, 'chords': ['Am', 'F', 'C', 'G'], 'level': .58}, 'beat': None}, open('build/inside11/sfx.json', 'w')); print(len(X), 'sounds')
