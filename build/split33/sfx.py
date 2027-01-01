# sound effects tied to the spoken phrases of ev.json -> build/split33/sfx.json
import json
E = json.load(open('build/split33/ev.json')); T = E['t']; X = []
def a(t, k, g, **q): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g, **q))
a(.03, 'whoosh', .6); a(.1, 'pop', .9); a(T[1] + .1, 'thud', .6); a(T[2] - .43, 'zip', .6); a(T[2] + .02, 'thud', .8); a(T[2] + .04, 'hit', .5)
a(T[3], 'whoosh', .45); a(T[4] - .3, 'dip', .6, dur=.6); a(T[4] + .02, 'hit', .7); [a(T[4] + .1 + i * .06, 'tick', .5) for i in range(12)]; a(T[6], 'ping', .8)
a(T[7], 'whoosh', .4); a(T[8] + .1, 'zip', .6); a(T[9], 'pop', .8); a(T[10], 'whoosh', .4); a(T[10] + .1, 'dip', .6, dur=.8); a(T[12], 'heartbeat', .6)
a(T[13] + .31, 'thud', .9); a(T[14] + .06, 'thud', 1.); a(T[14] + .07, 'hit', .7)
a(T[15], 'whoosh', .4); [a(T[16] - .1 + i * .03, 'tick', .35) for i in range(0, 30, 2)]; [a(T[17] + i * .03, 'pop', .25) for i in range(0, 11, 3)]; a(T[18], 'ping', .7)
a(T[19], 'whoosh', .4); a(T[20] + .15, 'scratch', .5); a(T[20] + .45, 'whoosh', .6); a(T[20] + 1.2, 'pop', .6)
a(T[21], 'whoosh', .35); a(T[22] + .03, 'thud', 1.); a(T[23], 'whoosh', .35); a(T[23] + .1, 'hum', .4); a(T[25], 'coin', .5); a(T[26], 'whoosh', .35); [a(T[26] + .05 + i * .19, 'click', .5) for i in range(13)]; a(T[27], 'coin', .5)
a(T[28], 'whoosh', .35); a(T[28] + .55, 'whoosh', .5); a(T[28] + 1.25, 'thud', .7); a(T[30], 'coin', .5); a(T[31], 'whoosh', .35); [a(T[31] + .12 + i * .135, 'coin', .45) for i in range(13)]; a(T[33], 'pop', .7); a(T[34], 'ping', .6)
a(T[35], 'whoosh', .35); a(T[37] + .05, 'scratch', .5); a(T[37] + .9, 'thud', .4); a(T[38], 'hit', .5); a(T[39], 'whoosh', .35); a(T[39] + .7, 'metal', .7); a(T[41] + .55, 'metal', .8); a(T[41] + .56, 'thud', .8)
a(T[43], 'whoosh', .35); a(T[43] + .1, 'dip', .5, dur=.7); a(T[45] + .02, 'hit', .6); a(T[46], 'whoosh', .35); a(T[47] + .55, 'whoosh', .5); a(T[48] + .05, 'pop', .9); a(T[48] + .1, 'ping', .5); a(T[49], 'whoosh', .35); a(T[50], 'shimmer', .35)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 108, 'chords': ['Dm', 'Bb', 'F', 'C'], 'level': .6}, 'beat': None}, open('build/split33/sfx.json', 'w')); print(len(X), 'sounds', E['end'])
