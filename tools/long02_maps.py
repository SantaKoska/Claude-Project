"""Long 02 map imagery: NASA Blue Marble NG (public domain) for South Asia, Sentinel-2 cloudless 2016 (EOX, CC BY 4.0) for Kashmir.
Writes build/long02/maps/{sasia,kashmir}.jpg and bounds.json (normalised Web Mercator X0,Y0,X1,Y1)."""
import json, math, os, sys, io, time, urllib.request
from PIL import Image, ImageEnhance
OUT = 'build/long02/maps'; os.makedirs(OUT, exist_ok=True); TILES = 'build/tiles'; os.makedirs(TILES, exist_ok=True)
src = open('tools/yatra_data.py').read()
start, end = src.index('def get('), src.index('# ---- outlines')
exec(src[start:end].replace("os.path.join(OUT, name + '.jpg')", "os.path.join(OUT, name + '.jpg')"), globals())
UA = {'User-Agent': 'reel-map-builder/1.0'}
B = {}
B['sasia'] = gibs_merc('sasia', 55.0, 5.0, 98.0, 38.5, 8192)
B['kashmir'] = eox_mosaic('kashmir', 72.6, 32.2, 78.4, 36.2, 9)
json.dump(B, open(OUT + '/bounds.json', 'w'), indent=1); print(B)
