# real elevation (AWS terrain tiles) and Sentinel-2 cloudless imagery (EOX) for the Idukki area
import math,io,urllib.request,concurrent.futures as C,sys
import numpy as np
from PIL import Image
B='/home/user/Claude-Project/build/inside03/geo/'
def tl(lat,lon,z): n=2**z; return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
def grab(url):
    for _ in range(3):
        try: return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'terrain-render/1.0'}),timeout=25).read())).convert('RGB')
        except Exception as e: err=e
    print(url,err); return Image.new('RGB',(256,256))
def mosaic(kind,z,n,s,w,e):
    x0,y0=(int(v) for v in tl(n,w,z)); x1,y1=(int(v) for v in tl(s,e,z)); u={'dem':'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png','sat':'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/%d/%d/%d.jpg'}[kind]
    J=[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]; print(kind,z,len(J),'tiles',x0,y0,x1,y1); m=Image.new('RGB',((x1-x0+1)*256,(y1-y0+1)*256))
    with C.ThreadPoolExecutor(8) as p:
        for (x,y),im in zip(J,p.map(lambda q:grab(u%((z,q[0],q[1]) if kind=='dem' else (z,q[1],q[0]))),J)): m.paste(im,((x-x0)*256,(y-y0)*256))
    m.save(B+'%s_%d.png'%(kind,z)); open(B+'%s_%d.txt'%(kind,z),'w').write('%d %d %d %d %d'%(z,x0,y0,x1,y1)); return m
N,S,W,E=9.975,9.665,76.81,77.05
import os
mosaic('dem',13,N,S,W,E); mosaic('sat',15,9.856,9.832,76.955,76.990); mosaic('dem',14,9.87,9.82,76.94,77.0); mosaic('sat',15,9.856,9.832,76.955,76.990)
