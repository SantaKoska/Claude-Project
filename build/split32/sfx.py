# sound effects tied to the spoken phrases of ev.json -> build/split32/sfx.json
import json
E = json.load(open('build/split32/ev.json')); T = E['t']; X = []
def a(t, k, g, **q): X.append(dict(t=round(max(.03, t), 2), type=k, gain=g, **q))
a(.03, 'whoosh', .6); [a(T[0] + .1 + i * .075, 'tick', .6) for i in range(12)]; a(T[3] + .14, 'thud', 1.); a(T[3] + .16, 'hit', .6); a(T[4], 'whoosh', .5)
a(T[6], 'whoosh', .4); [a(T[6] + .12 + i * .034, 'tick', .35) for i in range(0, 28, 2)]; a(T[9] + .1, 'pop', .8); a(T[10] + .1, 'pop', .9)
a(T[11], 'whoosh', .4); a(T[12] + .1, 'pop', .6); [a(T[13] + .5 + i * .06, 'click', .35) for i in range(15)]; a(T[15] + .05, 'hit', .6); a(T[16], 'whoosh', .45); a(T[17] + .1, 'zip', .5)
for p, n in ((19, 3), (23, 2), (29, 4), (35, 4)): a(T[p], 'whoosh', .45); [a(T[p] + .15 + i * .09, 'coin', .45) for i in range(n)]
a(T[25], 'wind', .25); a(T[25] + .1, 'ping', .4); a(T[26] - .1, 'hum', .35); a(T[27], 'pop', .4); a(T[28], 'whoosh', .4)
a(T[30], 'hum', .45); a(T[30] + .1, 'dip', .6, dur=.7); [a(T[i] + .05, 'metal', .35) for i in (32, 33, 34)]; a(T[38], 'ping', .6); a(T[39], 'whoosh', .4)
a(T[41], 'heartbeat', .6); a(T[41] + .7, 'dip', .6, dur=.7); a(T[42] + .05, 'scratch', .5); a(T[42] + .1, 'hit', .5); a(T[43], 'whoosh', .35); a(T[46] + .38, 'thud', .7); a(T[47], 'hit', .5)
a(T[48], 'whoosh', .4); a(T[52] + .05, 'whoosh', .6); [a(T[51] + i * .07, 'tick', .5) for i in range(12)]; a(T[53], 'whoosh', .35); [a(T[54] + .15 + i * .17, 'coin', .5) for i in range(6)]; a(T[55], 'thud', .6)
a(T[56], 'whoosh', .35); a(T[57] + .35, 'zip', .4); [a(T[57] + .4 + i * .08, 'tick', .35) for i in range(7)]; a(T[58], 'ping', .8); a(T[59], 'whoosh', .35); a(T[61], 'shimmer', .35)
json.dump({'duration': E['end'], 'sfx': sorted(X, key=lambda e: e['t']), 'music': {'bpm': 104, 'chords': ['Am', 'F', 'C', 'G'], 'level': .6}, 'beat': None}, open('build/split32/sfx.json', 'w')); print(len(X), 'sounds', E['end'])
