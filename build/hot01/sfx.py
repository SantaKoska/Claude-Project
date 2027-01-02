# sound effects tied to the spoken cues of ev.json -> build/hot01/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/hot01/ev.json')); T = E['c']; X = []; S = [0, T[1], T[4], T[8], T[9], T[11], T[13], T[16], T[19], T[22], T[23]]
json.dump([round(s, 2) for s in S], open('build/hot01/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hit', .8); a(.05, 'hum', .7); [a(.27 + k * .30, 'tick', .6) for k in range(5)]; [a(s, 'whoosh', .4) for s in S[1:]]; a(T[2] - .2, 'click', 1.); a(T[2] - .15, 'hit', .8); [a(T[2] + .15 + k * .22, 'zip', .3) for k in range(5)]; a(T[3], 'boom', .6)
a(S[2] + .1, 'wind', .9); a(S[2] + .5, 'ping', .5); a(T[5] + .9, 'thud', 1.); a(T[5] + .95, 'metal', .7); a(T[5] + 1.0, 'alarm', .35); a(T[6], 'whoosh', .6); a(T[7], 'drip', .5); a(S[3] + .5, 'pop', .6); a(S[3] + .7, 'pop', .6)
a(S[4] + 1.0, 'click', 1.); a(S[4] + 1.05, 'thud', .6); a(S[4] + 1.9, 'shimmer', .5); a(T[10] - .15, 'zip', .8); a(T[10], 'hit', .8); a(S[5] + .2, 'hum', .5); [a(T[12] + .5 + k * .22, 'tick', .6) for k in range(5)]
a(T[14] - .05, 'pop', .8); a(T[14], 'wind', .6); a(T[15] - .05, 'coin', .9); a(T[15] + .2, 'chime', .6); [a(S[7] + .25 + k * .10, 'tick', .45) for k in range(7)]; [a(T[17] + .15 + k * .06, 'tick', .35) for k in range(14)]; a(T[18] + 1.45, 'hit', .8); a(S[8] + .2, 'riser', .5); a(T[20], 'boom', .7); a(T[20] + .55, 'hit', .8); a(S[9] + .1, 'wind', .9); a(T[23] + .1, 'note', .6)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 104, 'chords': ['Am', 'F', 'C', 'G'], 'level': .58}, 'beat': None}, open('build/hot01/sfx.json', 'w')); print(len(X), 'sounds')
