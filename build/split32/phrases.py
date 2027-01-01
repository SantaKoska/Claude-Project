# phrase list of the recharge script; estimated start times until the voice is recorded (then ev.json holds the measured ones)
import re, json, sys
s = open('build/split32/voice/script.txt').read(); P = []; t = .05
for par in s.strip().split('\n\n'):
    for m in re.finditer(r'[^,.!?]+[,.!?]', par):
        q = m.group().strip(); P.append([round(t, 2), q]); t += len(q) / 17 + (.16 if q[-1] == ',' else .42)
    t += .25
json.dump({'t': [a for a, _ in P], 'end': round(t + .4, 2), 'q': [b for _, b in P]}, open('build/split32/ev.json', 'w'), ensure_ascii=False)
for i, (a, q) in enumerate(P): print(i, a, q)
print('end', t)
