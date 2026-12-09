"""Long 02 geodata: Radcliffe Line (Punjab + Bengal), LoC, Pakistan/Bangladesh outlines, Indus rivers, India official boundary.
Sources: Natural Earth via world-atlas 2.0.2 (public domain), Natural Earth 10m rivers v5.1.2 (public domain), datameet India official boundary (CC0).
Writes build/long02/geo.json ([lon, lat] arrays)."""
import json, math
G = 'build/long02/geo/'
T = json.load(open(G + 'package/countries-10m.json'))
sc, tr = T['transform']['scale'], T['transform']['translate']
arcs = []
for a in T['arcs']:
    x = y = 0; pts = []
    for dx, dy in a: x += dx; y += dy; pts.append([round(x * sc[0] + tr[0], 4), round(y * sc[1] + tr[1], 4)])
    arcs.append(pts)
geoms = {g['properties']['name']: g for g in T['objects']['countries']['geometries']}
def arcset(g):
    s = []
    polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    for p in polys:
        for ring in p:
            for i in ring: s.append(i if i >= 0 else ~i)
    return s
def rings(g):
    out = []
    polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    for p in polys:
        r = []
        for i in p[0]:
            seg = arcs[i] if i >= 0 else arcs[~i][::-1]
            r += seg if not r else seg[1:]
        out.append(r)
    return out
def rdp(pts, eps):
    if len(pts) < 3: return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1e-9
    d = [abs(dy * (x - x0) - dx * (y - y0)) / L for x, y in pts[1:-1]]; i = max(range(len(d)), key=d.__getitem__)
    if d[i] > eps: return rdp(pts[:i + 2], eps)[:-1] + rdp(pts[i + 1:], eps)
    return [pts[0], pts[-1]]
def rdpr(r, eps):
    h = len(r) // 2
    return rdp(r[:h + 1], eps)[:-1] + rdp(r[h:], eps)
def chain(ids):  # join shared arcs into polylines
    segs = [arcs[i][:] for i in ids]; out = []
    while segs:
        cur = segs.pop(0); grown = True
        while grown:
            grown = False
            for k, s in enumerate(segs):
                if s[0] == cur[-1]: cur += s[1:]
                elif s[-1] == cur[-1]: cur += s[::-1][1:]
                elif s[-1] == cur[0]: cur = s + cur[1:]
                elif s[0] == cur[0]: cur = s[::-1] + cur[1:]
                else: continue
                segs.pop(k); grown = True; break
        out.append(cur)
    return out
print([n for n in geoms if n in ('India', 'Pakistan', 'Bangladesh', 'China', 'Siachen Glacier', 'Kashmir')] , [n for n in geoms if 'ashmir' in n or 'iachen' in n])
IN, PK, BD = set(arcset(geoms['India'])), set(arcset(geoms['Pakistan'])), set(arcset(geoms['Bangladesh']))
ipk = chain(sorted(IN & PK)); ibd = chain(sorted(IN & BD))
for c in ipk: print('IN-PK', len(c), c[0], c[-1])
for c in ibd: print('IN-BD', len(c), c[0], c[-1])
out = {}
# split India-Pakistan shared line by latitude: north of 32.9 (Chhamb) = LoC; 29.5-32.9 = Punjab (Radcliffe); south = Rajasthan/Gujarat border
line = max(ipk, key=len)
if line[0][1] < line[-1][1]: line = line[::-1]   # north -> south
out['loc'] = rdp([p for p in line if p[1] >= 32.82], .01)
out['punjab'] = rdp([p for p in line if 29.9 <= p[1] <= 32.9], .01)
out['ipk_south'] = rdp([p for p in line if p[1] <= 30.0], .02)
out['ipk_all'] = rdp(line, .015)
out['bengal'] = [rdp(c, .01) for c in ibd]
out['pakistan'] = [rdpr(r, .02) for r in rings(geoms['Pakistan']) if len(r) > 50]
out['bangladesh'] = [rdpr(r, .015) for r in rings(geoms['Bangladesh']) if len(r) > 80]
D = json.load(open('tools/mapdata/india_official.geojson'))
def georings(g):
    cs = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    return [p[0] for p in cs]
ind = []
for f in D['features']:
    for r in georings(f['geometry']):
        if len(r) > 200: ind.append(rdpr([[round(x, 4), round(y, 4)] for x, y in r], .02))
out['india'] = ind
ST = json.load(open('tools/mapdata/india_states.geojson'))
out['jk'] = [rdpr([[round(x, 4), round(y, 4)] for x, y in r], .02) for f in ST['features'] if f['properties']['ST_NM'] == 'Jammu & Kashmir' for r in georings(f['geometry']) if len(r) > 100]
R = json.load(open(G + 'rivers.geojson'))
want = {'Indus', 'Jhelum', 'Chenab', 'Ravi', 'Beas', 'Sutlej', 'Satluj', 'Ganges', 'Padma', 'Brahmaputra', 'Jamuna', 'Meghna'}
riv = {}
for f in R['features']:
    n = f['properties'].get('name') or f['properties'].get('name_en')
    if n in want:
        g = f['geometry']; ls = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
        riv.setdefault(n, []).extend(rdp([[round(x, 4), round(y, 4)] for x, y in l], .01) for l in ls)
print({k: (len(v), sum(len(l) for l in v)) for k, v in riv.items()})
out['rivers'] = riv
json.dump(out, open('build/long02/geo.json', 'w'))
print({k: (len(v) if isinstance(v, list) else len(v)) for k, v in out.items()}, len(out['loc']), out['loc'][0], out['loc'][-1], out['punjab'][0], out['punjab'][-1])
