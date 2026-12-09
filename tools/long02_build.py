"""Long video 02 (India-Pakistan): config from the script, sync the joined voice (stub page), fill long02.html from long02_src.html.
usage: python3 tools/long02_build.py sync | fix | page"""
import json, re, subprocess, sys
S = open('growth/long_02_india_pakistan_script.md').read()
blocks = re.findall(r'\n### Part [ABCD].*?```\n(.*?)```', S, re.S)[:4]
paras = [p.strip() for b in blocks for p in b.strip().split('\n\n')]
def split(p):
    out = []
    for s in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9])', p):
        parts = re.split(r'(?<=\.\.\.)\s+', s)
        for q in parts:
            if len(q) <= 50: out.append(q); continue
            bits = re.split(r'(?<=,)\s+', q); cur = ''
            for b in bits:
                if cur and len(cur) + len(b) + 1 > 50: out.append(cur); cur = b
                else: cur = (cur + ' ' + b).strip()
            if cur: out.append(cur)
    return out
sent = [{'scene': 'p%02d' % i, 'phrases': split(p)} for i, p in enumerate(paras)]
cfg = {"title": "India and Pakistan: from Partition to the last war", "voice": "audio/long02/full.wav", "voiceTempo": 1.0,
       "timing": {"phraseGap": 10, "sentenceGap": 10, "head": 0.5, "tail": 3.0},
       "music": {"style": "dark", "key": "D", "level": 0.5}, "sentences": sent}
CJ = json.dumps(cfg, ensure_ascii=False, indent=1)
FIX = {}
# per-photo crop [x0, y0, x1, y1] (usable area) and depth amount
ART = {'gj': {'crop': [0, 0, .93, 1]}, 'refug1': {'crop': [0, 0, .9, .54]}, 'crowd': {'crop': [.15, .07, .9, .8]}, 'siachen': {'crop': [0, 0, 1, .6]}}
def fix():
    d = json.load(open('build/long02/timings.json')); n = 0
    for ph in d['phrases']:
        for k, (a, b) in FIX.items():
            if ph['text'].startswith(k):
                ws = [w['w'] for w in ph['words']]; L = [len(w) + 1 for w in ws]; tot = sum(L); c = 0; ph['start'], ph['end'] = a, b
                for w, l in zip(ph['words'], L): w['t'] = round(a + (b - a) * c / tot, 3); c += l
                n += 1
    json.dump(d, open('build/long02/timings.json', 'w'), ensure_ascii=False); print('fixed', n)
if sys.argv[1] == 'sync':
    import os; os.makedirs('build/long02', exist_ok=True)
    open('build/long02/stub.html', 'w').write('<script id="config" type="application/json">\n' + CJ + '\n</script>\n<script id="timings" type="application/json">{}</script>\n')
    subprocess.run(['python3', 'tools/sync.py', 'build/long02/stub.html'], check=True)
    st = open('build/long02/stub.html').read()
    open('build/long02/timings.json', 'w').write(re.search(r'id="timings"[^>]*>(.*?)</script>', st, re.S).group(1))
    print(len(paras), 'paragraphs', sum(len(s['phrases']) for s in sent), 'phrases')
if sys.argv[1] in ('sync', 'fix'): fix()
if sys.argv[1] == 'page':
    import os
    src = open('long02_src.html').read(); tj = open('build/long02/timings.json').read()
    cred = json.load(open('build/long02/art/credits.json')) if os.path.exists('build/long02/art/credits.json') else {}
    art = {k: dict(ART.get(k, {})) for k in cred if os.path.exists('build/long02/depth/%s.png' % k)}
    out = (src.replace('%%CONFIG%%', CJ).replace('%%TIMINGS%%', tj).replace('%%GEO%%', open('build/long02/geo.json').read())
              .replace('%%MAPB%%', json.dumps({k: v for k, v in json.load(open('build/long02/maps/bounds.json')).items()}))
              .replace('%%ART%%', json.dumps(art)).replace('%%SHOTS%%', open('long02_shots.js').read()))
    open('long02.html', 'w').write(out); print('long02.html written,', len(art), 'photos')
