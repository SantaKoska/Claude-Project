# sound effects tied to the spoken cues of ev.json -> build/inside07/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside07/ev.json')); T = E['c']; X = []; S = [0, T[2], T[5], T[6], T[8], T[9], T[13], T[15], T[17], T[19], T[22], T[24]]
json.dump([round(s, 2) for s in S], open('build/inside07/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'whoosh', .6); a(.08, 'thud', .8); a(T[1] + .95, 'hit', .9); a(T[1] + 1.1, 'pop', .7); [a(s, 'whoosh', .4) for s in S[1:]]; a(T[3], 'click', .6); a(T[4], 'hit', .5)
[a(T[6] + .2 + k * .34, 'scratch', .35) for k in range(6)]; [a(T[8] - .05 + k * .14, 'thud', .7) for k in range(4)]; a(T[8] + .70, 'coin', .9)
a(T[9] + .2, 'metal', .5); a(T[10], 'ping', .7); a(T[11] + .1, 'hiss', 1.); a(T[11] + .6, 'hiss', .7); a(T[12] + .1, 'riser', .4); a(T[12] + .45, 'metal', .6)
[a(T[13] - .05 + k * .16, 'thud', .45) for k in range(9)]; a(T[14] - .15, 'hiss', 1.); a(T[14] + .3, 'thud', 1.1); a(T[15] + .3, 'pop', .8); a(T[16], 'hit', .6)
a(T[17] + .1, 'riser', .4); a(T[18], 'groan', .6); a(T[18] + .1, 'thud', .8); a(T[19] + .55, 'metal', .5); a(T[20], 'thud', .8); [a(T[21] - .1 + k * .045, 'click', .7) for k in range(16)]; a(T[21] + .75, 'hit', 1.)
a(T[22] + .15, 'thud', 1.); a(T[23], 'coin', .8); a(T[24] + .1, 'note', .5)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 110, 'chords': ['Am', 'F', 'C', 'G'], 'level': .58}, 'beat': None}, open('build/inside07/sfx.json', 'w')); print(len(X), 'sounds')
