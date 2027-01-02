# sound effects tied to the spoken cues of ev.json -> build/inside13/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside13/ev.json')); T = E['c']; X = []; S = [0, T[3], T[6], T[7], T[8], T[10], T[11], T[12], T[13], T[16], T[17], T[18], T[20], T[24], T[25]]
json.dump([round(s, 2) for s in S], open('build/inside13/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hum', .9); a(.05, 'boom', .8); a(.6, 'crunch', .7); a(1.7, 'scratch', .6); a(T[1] - .3, 'riser', .5); a(T[1] + .9, 'metal', .6); a(T[2], 'hit', .8); [a(s, 'whoosh', .45) for s in S[1:]]
a(T[4], 'pop', .8); a(T[5], 'pop', .9); a(T[5] + .1, 'chime', .5); [a(S[2] + .3 + k * .68, 'creak', .5) for k in range(3)]; a(S[3] + .1, 'hum', .8); a(S[4] + .1, 'hum', .9); a(S[4] + .3, 'crunch', .7); a(T[9], 'thud', .9)
a(S[5] + .2, 'crunch', .7); a(S[5] + 1.2, 'creak', .6); a(S[6] + .1, 'hiss', .8); a(S[6] + .5, 'ping', .6); [a(S[7] + .1 + k * .33, 'boing' if k % 3 == 0 else 'thud', .5) for k in range(max(2, int((S[8] - S[7]) / .36)))]
a(S[8] + .15, 'hiss', .7); a(S[8] + 1.0, 'metal', .9); a(T[14] + .1, 'creak', .5); a(T[14] + .55, 'thud', .9); a(T[15] - .5, 'riser', .6); a(T[15] + .2, 'chime', .8); a(S[9] + .3, 'creak', .6); a(S[9] + .9, 'click', .7)
a(S[10] + .1, 'hum', .7); a(S[10] + .6, 'scratch', .6); a(S[11] - .5, 'crunch', .8); a(S[11] + .2, 'pop', .7); a(T[19], 'ping', .6); [a(T[20] + .25 + k * .13, 'pop', .7) for k in range(3)]; a(T[21], 'hit', .7); [a(T[23] + k * (T[24] - T[23]) / 3 * .95, 'click', .9) for k in range(3)]
a(S[13] + .1, 'shimmer', .6); a(S[13] + .5, 'pop', .7); a(S[13] + .9, 'pop', .7); a(S[14] + .1, 'hum', .8); a(S[14] + .8, 'crunch', .6); a(T[26], 'note', .7)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 108, 'chords': ['C', 'Am', 'F', 'G'], 'level': .60}, 'beat': None}, open('build/inside13/sfx.json', 'w')); print(len(X), 'sounds')
