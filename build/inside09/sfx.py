# sound effects tied to the spoken cues of ev.json -> build/inside09/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside09/ev.json')); T = E['c']; X = []; S = [0, T[2], T[5], T[8], T[11], T[13], T[15], T[18], T[20], T[24]]
json.dump([round(s, 2) for s in S], open('build/inside09/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hum', .8); a(.06, 'hit', .7); [a(T[1] - .1 + k * .31, 'metal', .28) for k in range(7)]; [a(s, 'whoosh', .4) for s in S[1:]]; a(T[2] + .1, 'pop', .6); a(T[3] + .05, 'click', .8); a(T[4], 'hit', .6); [a(T[2] + .3 + k * .45, 'metal', .22) for k in range(5)]
a(T[5] + .3, 'scratch', .5); [a(T[6] - .05 + k * .06, 'pop', .35) for k in range(9)]; a(T[7], 'zip', .7); a(T[7] + .1, 'shimmer', .6)
a(T[8] + .1, 'hum', .8); a(T[9] + .1, 'wave', .9); a(T[9] + 1.0, 'wave', .7); a(T[10], 'riser', .9); [a(T[10] + .2 + k * .12, 'tick', .45) for k in range(9)]
a(T[11] + .1, 'heartbeat', .7); a(T[11] + .87, 'zip', 1.); a(T[11] + 1.05, 'shatter', .35); a(T[12] + .05, 'flame', 1.); a(T[12] + .05, 'boom', .7)
a(T[13] + .1, 'metal', .7); a(T[14] - .4, 'shimmer', .8); a(T[14] + .7, 'thud', .8); a(T[14] + 1.2, 'chime', .6); a(T[15] + .05, 'hit', .8); [a(T[16] - .1 + k * .14, 'metal', .3) for k in range(8)]; a(T[17] + .05, 'boing', .5)
a(T[18] + .1, 'chime', .7); [a(T[19] + .2 + k * .28, 'tick', .8) for k in range(10)]; a(T[20] + .1, 'riser', .6); a(T[21] - .08, 'click', 1.); a(T[21], 'metal', .9); a(T[22] - .05, 'shimmer', .9); a(T[23], 'bell', .7); a(T[24] + .1, 'hum', .7); a(T[25], 'note', .6); [a(T[25] + k * .31, 'metal', .22) for k in range(4)]
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 104, 'chords': ['Am', 'F', 'C', 'G'], 'level': .58}, 'beat': None}, open('build/inside09/sfx.json', 'w')); print(len(X), 'sounds')
