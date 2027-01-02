# sound effects tied to the spoken cues of ev.json -> build/split35/sfx.json, and the shot starts -> shots.json
import json
E = json.load(open('build/split35/ev.json')); T = E['c']; X = []; S = [0, T[3], T[4], T[6], T[8], T[10], T[24], T[13], T[15], T[17], T[19], T[22]]
json.dump([round(s, 2) for s in S], open('build/split35/shots.json', 'w'))
def a(t, k, g): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g))
a(.03, 'hum', .9); a(.06, 'hit', .7); a(T[1] - .2, 'whoosh', .9); a(T[1] + .1, 'hum', .5); a(T[2], 'boom', .6); [a(s, 'whoosh', .4) for s in S[1:]]
a(T[3] + .1, 'thud', .6); a(T[3] + .5, 'pop', .6); a(T[3] + .7, 'pop', .6); a(T[5] - .5, 'riser', .8); a(T[5] - .4, 'gulp', .7); a(T[5] + .4, 'ping', .8); a(T[7] - .4, 'gulp', .8); a(T[7] + .05, 'thud', .9); a(T[7] + .2, 'boing', .5)
a(T[8] + .25, 'hiss', .8); a(T[8] + .3, 'shutter', .7); a(T[9], 'hit', .7); a(T[10] + .1, 'tick', .8); a(T[11] - .9, 'riser', 1.); a(T[11] + .1, 'boom', .7); a(T[11] + .15, 'chime', .8); a(T[12] + .55, 'shimmer', .6)
a(T[24] + .1, 'pop', .8); a(T[25] - .3, 'zip', .8); a(T[25] + .3, 'ping', .8); a(T[26], 'hit', .7); a(T[27], 'pop', .7); a(T[27] + .6, 'zip', .8); a(T[13] + .1, 'wind', .9); [a(T[14] - .1 + k * .12, 'pop', .6) for k in range(5)]; a(T[15] + .15, 'zip', .8); a(T[15] + .9, 'thud', .8); a(T[16], 'ping', .9); a(T[16] + .1, 'chime', .6)
[a(T[17] + .35 + k * (T[18] - T[17] - .3) / 13, 'pop', .5) for k in range(13)]; a(T[18], 'bell', .9); a(T[18] + .1, 'shimmer', .6); a(T[19] + .1, 'heartbeat', .6); a(T[20], 'hit', .8); [a(T[20] + k * .17, 'pop', .4) for k in range(18)]; a(T[22] + .1, 'hum', .8); a(T[23], 'note', .7)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 112, 'chords': ['C', 'G', 'Am', 'F'], 'level': .60}, 'beat': None}, open('build/split35/sfx.json', 'w')); print(len(X), 'sounds')
