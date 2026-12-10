#!/usr/bin/env python3
"""Fetch many Wikimedia Commons files with ONE metadata request (up to 50 titles), then download the thumbnails one by one,
honouring Retry-After. Kinder to the rate limit than one API call per file.
ORIG=1 fetches the original files (not rate-limited like thumbnail rendering) and shrinks them locally.
Usage: python3 tools/commons_batch.py out_dir 'key=File title' ...  -> out_dir/<key>.<ext>, out_dir/credits.json"""
import json, os, re, sys, time, html, urllib.parse, urllib.request, urllib.error
UA = {'User-Agent': 'reel-map-builder/1.0 (educational short videos)'}
def get(url):
    n = 0
    while True:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
            ra = e.headers.get('retry-after'); w = int(ra) + 5 if ra and ra.isdigit() else 60
            w = min(w * 2 ** min(n, int(os.environ.get("BACKOFF", 9))), 3600); n += 1   # BACKOFF=0: wait exactly what Retry-After asks
            body = re.sub(r'\s+', ' ', re.sub(r'(?s)<style.*?</style>|<[^>]+>', ' ', e.read().decode('utf8', 'replace')))[:400]
            print('  wait', w, e.code, body, flush=True); time.sleep(w)
        except Exception as e: print('  err', e, flush=True); time.sleep(30)
def shrink(p):   # ORIG=1 downloads originals; keep them at most 1600 px wide
    from PIL import Image
    im = Image.open(p)
    if im.width > 1600: im.convert('RGB').resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS).save(p, quality=92)
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()
out = sys.argv[1]; os.makedirs(out, exist_ok=True); cp = os.path.join(out, 'credits.json')
cred = json.load(open(cp)) if os.path.exists(cp) else {}
want = dict(a.split('=', 1) for a in sys.argv[2:]); want = {k: v for k, v in want.items() if not (k in cred and os.path.exists(os.path.join(out, cred[k]['file'])))}
q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'titles': '|'.join('File:' + v for v in want.values()), 'prop': 'imageinfo',
                            'iiprop': 'url|extmetadata', 'iiurlwidth': int(os.environ.get('CW', 1280)), 'iiextmetadatafilter': 'LicenseShortName|Artist'})
d = json.loads(get('https://commons.wikimedia.org/w/api.php?' + q))
norm = {n['to']: n['from'] for n in d['query'].get('normalized', [])}
info = {}
for pg in d['query']['pages'].values():
    t = norm.get(pg['title'], pg['title'])
    if 'imageinfo' in pg: info[t] = pg['imageinfo'][0]
    else: print('MISSING', t, flush=True)
print('metadata for', len(info), 'of', len(want), flush=True)
for key, title in want.items():
    ii = info.get('File:' + title)
    if not ii: continue
    th = ii['url'] if os.environ.get('ORIG') else (ii.get('thumburl') or ii['url']); ext = os.path.splitext(th.split('?')[0])[1].lower() or '.jpg'
    local = os.environ.get('LOCAL') and os.path.exists(os.path.join(out, key + '.jpg'))   # LOCAL=1: file was supplied by hand, record credits only
    if local: ext = '.jpg'
    else: data = get(th); open(os.path.join(out, key + ext), 'wb').write(data)
    md = ii.get('extmetadata', {})
    cred[key] = {'file': key + ext, 'title': title, 'license': strip(md.get('LicenseShortName', {}).get('value')), 'author': strip(md.get('Artist', {}).get('value'))[:100], 'page': ii.get('descriptionurl')}
    local or shrink(os.path.join(out, key + ext)); json.dump(cred, open(cp, 'w'), indent=1, ensure_ascii=False); print(key, cred[key]['license'], '|', cred[key]['author'][:50], flush=True); local or time.sleep(8)
