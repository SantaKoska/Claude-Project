"""Long video 01: make the config from the script, sync the joined voice (stub page), then fill long01.html from long01_src.html.
usage: python3 tools/long01_build.py sync | page"""
import json, re, subprocess, sys
S = open('growth/long_01_parashurama_script.md').read()
blocks = re.findall(r'\n### Part [ABC].*?```\n(.*?)```', S, re.S)[:3]
paras = [p.strip() for b in blocks for p in b.strip().split('\n\n')]
# chapter for each paragraph (A: 7 paras, B: 6, C: 7)
CH = ['hook', 'bowlhook', 'swap', 'swap', 'swap', 'axe', 'mother',
      'king', 'king', 'father', 'father', 'twentyone', 'earth',
      'mithila', 'mithila', 'recognition', 'guru', 'guru', 'kerala', 'callback']
assert len(paras) == len(CH), len(paras)
def split(p):
    out = []
    for s in re.split(r'(?<=[.?!])\s+(?=[A-Z])', p):
        parts = re.split(r'(?<=\.\.\.)\s+', s)
        for q in parts:
            if len(q) <= 50: out.append(q); continue
            bits = re.split(r'(?<=,)\s+', q); cur = ''
            for b in bits:
                if cur and len(cur) + len(b) + 1 > 50: out.append(cur); cur = b
                else: cur = (cur + ' ' + b).strip()
            if cur: out.append(cur)
    return out
sent = []
for p, c in zip(paras, CH):
    if sent and sent[-1]['scene'] == c: sent[-1]['phrases'] += split(p)
    else: sent.append({'scene': c, 'phrases': split(p)})
cfg = {"title": "Parashurama: the full story", "voice": "audio/long01/full.wav", "voiceTempo": 1.0,
       "timing": {"phraseGap": 10, "sentenceGap": 10, "head": 0.5, "tail": 2.5},
       "music": {"style": "dark", "key": "D", "level": 0.55}, "sentences": sent}
CJ = json.dumps(cfg, ensure_ascii=False, indent=1)
if sys.argv[1] == 'sync':
    open('build/long01/stub.html', 'w').write('<script id="config" type="application/json">\n' + CJ + '\n</script>\n<script id="timings" type="application/json">{}</script>\n')
    subprocess.run(['python3', 'tools/sync.py', 'build/long01/stub.html'], check=True)
    st = open('build/long01/stub.html').read()
    tj = re.search(r'id="timings"[^>]*>(.*?)</script>', st, re.S).group(1)
    open('build/long01/timings.json', 'w').write(tj)
    print(sum(len(s['phrases']) for s in sent), 'phrases')
elif sys.argv[1] == 'page':
    src = open('long01_src.html').read()
    tj = open('build/long01/timings.json').read()
    open('long01.html', 'w').write(src.replace('%%CONFIG%%', CJ).replace('%%TIMINGS%%', tj))
    print('long01.html written')

# hand fixes from the speech islands (Gemini reads some lines in one breath; tiny breath blips were taken as phrases)
FIX = {"So Satyavati's son": (76.19, 78.73), "And on the other side": (79.24, 80.68), "her mother gave birth": (81.07, 83.08),
       "One day, Jamadagni": (109.51, 111.9), "gave his sons": (111.95, 113.56), "Renuka woke up": (129.07, 131.15),
       "In those days": (132.64, 133.75), "the kingdom of the Haihayas": (133.85, 137.75),
       "But the story did not": (166.46, 167.95), "In revenge": (168.05, 168.55), "the king's sons": (168.6, 171.33),
       "And they killed": (172.32, 173.71), "Standing before": (174.72, 176.56), "Parashurama made a vow": (177.57, 179.4),
       "Twenty-one times, the": (180.54, 182.9), "he swept the warrior": (183.0, 185.6), "At a place called": (186.24, 188.32),
       "five lakes": (188.57, 190.93), "Centuries later": (191.94, 192.9), "that same place": (193.0, 195.3), "Kurukshetra.": (196.21, 197.0)}
def fix():
    d = json.load(open('build/long01/timings.json')); n = 0
    for ph in d['phrases']:
        for k, (a, b) in FIX.items():
            if ph['text'].startswith(k):
                ws = [w['w'] for w in ph['words']]; L = [len(w) + 1 for w in ws]; tot = sum(L); c = 0; ph['start'], ph['end'] = a, b
                for w, l in zip(ph['words'], L): w['t'] = round(a + (b - a) * c / tot, 3); c += l
                n += 1
    json.dump(d, open('build/long01/timings.json', 'w'), ensure_ascii=False); print('fixed', n)
if sys.argv[1] in ('sync', 'fix'): fix()
