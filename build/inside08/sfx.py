# sound effects tied to the spoken cues of ev.json -> build/inside08/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/inside08/ev.json')); T = E['c']; X = []; S = [0, T[2], T[3], T[4], T[6], T[7], T[8], T[9], T[12], T[14], T[16], T[18], T[20], T[21]]
json.dump([round(s, 2) for s in S], open('build/inside08/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'wind', .5); a(.08, 'note', .7); [a(T[1] - .22 + k * .085, 'pop', .5) for k in range(18)]; a(T[1] + .2, 'gulp', .9); a(T[1] + .9, 'gulp', .7); [a(s, 'whoosh', .4) for s in S[1:]]
a(T[2] + .1, 'pop', .6); a(T[3] + .2, 'wind', .6); a(T[4] + .05, 'hit', .8); a(T[5], 'riser', .5); a(T[6] + .1, 'boom', .6); a(T[7] + .2, 'wave', .8); a(T[8], 'riser', .7); a(T[8] + 1.2, 'wave', .9)
a(T[9] + .1, 'hiss', 1.); a(T[9] + .3, 'wave', .9); a(T[10] + .2, 'hit', .8); a(T[11] + .1, 'whoosh', 1.); a(T[12] + .1, 'wave', .7); [a(T[13] + k * .16, 'tick', .7) for k in range(12)]
a(T[14] + .2, 'hum', .9); a(T[15] - .1, 'ping', .9); a(T[15] + .1, 'shimmer', .6); a(T[16] + .1, 'hum', .8); a(T[17], 'boom', .5); a(T[18] + .1, 'heartbeat', .6); a(T[19] + .6, 'drip', 1.); a(T[19] + 1., 'pop', .7); a(T[20] + .1, 'wave', .9); a(T[21] + .1, 'click', .8); a(T[21] + .2, 'hiss', .5); a(T[22], 'note', .6)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 100, 'chords': ['Dm', 'Bb', 'F', 'C'], 'level': .58}, 'beat': None}, open('build/inside08/sfx.json', 'w')); print(len(X), 'sounds')
