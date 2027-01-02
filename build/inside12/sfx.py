# sound effects tied to the spoken cues of ev.json -> build/inside12/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside12/ev.json')); T = E['c']; X = []; S = [0, T[2], T[3], T[6], T[8], T[10], T[11], T[14], T[18], T[20], T[22], T[24]]
json.dump([round(s, 2) for s in S], open('build/inside12/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hum', .8); a(.05, 'hit', .8); a(.5, 'creak', .4); a(T[1], 'pop', .8); a(T[1] + .15, 'chime', .7); [a(s, 'whoosh', .45) for s in S[1:]]; a(S[1] + .1, 'hum', .7); a(S[1] + .05, 'boom', .6)
[a(T[4] - .05 + k * .14, 'pop', .6) for k in range(6)]; a(T[5] - .05, 'thud', .8); a(T[5] + .05, 'coin', .9); a(S[3] + .1, 'hum', .6); a(T[7] - .8, 'riser', .6); a(T[7], 'hit', .7)
a(S[4] + .2, 'metal', .6); [a(T[9] + .1 + k * 1.43, 'creak', .6) for k in range(2)]; [a(T[9] + .5 + k * .36, 'tick', .5) for k in range(5)]; a(S[5] + .1, 'hum', .8); a(S[5] + .5, 'scratch', .6); a(S[6] + .3, 'creak', .8); a(S[6] + 1.6, 'creak', .7); a(T[12], 'type', .5); a(T[13] - .05, 'hit', .9); [a(T[13] + k * .35, 'heartbeat', .7) for k in range(2)]
a(S[7] + .1, 'shimmer', .7); a(T[15], 'riser', .5); a(T[15] + .7, 'ping', .7); a(T[15] + .9, 'ping', .6); [a(T[16] + k * .11, 'click', .5) for k in range(max(1, int((T[17] + .5 - T[16]) / .11)))]; a(T[17], 'chime', .8); a(S[8] + .2, 'metal', .5); a(T[19], 'pop', .7); a(T[19] + .15, 'pop', .7); a(S[9] + .1, 'pop', .7); a(T[21], 'thud', .7); a(T[21] + .05, 'ping', .6)
a(S[10] + .2, 'note', .6); a(T[23] + .1, 'pop', .7); a(T[23] + .3, 'pop', .7); a(S[11] + .1, 'hum', .7); a(T[25], 'note', .7)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 110, 'chords': ['C', 'Am', 'F', 'G'], 'level': .60}, 'beat': None}, open('build/inside12/sfx.json', 'w')); print(len(X), 'sounds')
