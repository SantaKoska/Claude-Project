# turns the tiles into metre grids around the Idukki arch dam. Origin = middle of the wall, x east, y north, z = elevation - 731 (the lake surface when nearly full: 2,400 ft)
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
B='/home/user/Claude-Project/build/inside03/geo/'; M=4.707   # metres per z15 pixel at this latitude
def dem(n):
    a=np.asarray(Image.open(B+'dem_%d.png'%n)).astype(np.float32); h=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    p=np.pad(h,1,mode='edge'); s=np.stack([p[i:i+h.shape[0],j:j+h.shape[1]] for i in range(3) for j in range(3)]); return np.median(s,0)-731   # the median removes single bad pixels on the shore
def samp(h,x,y):
    x=np.clip(x,0,h.shape[1]-1.01); y=np.clip(y,0,h.shape[0]-1.01); i=x.astype(int); j=y.astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); return (h[j,i]*(1-u)+h[j,i+1]*u)*(1-v)+(h[j+1,i]*(1-u)+h[j+1,i+1]*u)*v
d13,d14=dem(13),dem(14); Y13=(3871-int(open(B+'dem_13.txt').read().split()[2]))*1024-512   # z15 pixels from the top of the z13 mosaic to the z15 one
from scipy import ndimage as nd
for q in (d13,d14): b=(q<-728)|(q>620); i=nd.distance_transform_edt(b,return_distances=False,return_indices=True); q[:]=q[tuple(i)]
z14=lambda X,Y:samp(d14,256+(667+X/M)/2-.5,256+(411-Y/M)/2-.5); z13=lambda X,Y:samp(d13,(4096+667+X/M)/4-.5,(Y13+411-Y/M)/4-.5)
cc=np.array([(439-667)*M,(411-350)*M]); ca=np.array([.768,.640]); cd=np.array([-.640,.768])           # Cheruthoni: centre, along, downstream
rng=np.random.default_rng(4)
def noise(X,Y,L,seed):
    r=np.random.default_rng(seed).normal(0,1,(256,256)).astype(np.float32); r=np.pad(r,((0,1),(0,1)),mode='wrap'); x=(X/L)%256; y=(Y/L)%256; i=x.astype(int); j=y.astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); return (r[j,i]*(1-u)+r[j,i+1]*u)*(1-v)+(r[j+1,i]*(1-u)+r[j+1,i+1]*u)*v
dn=np.array([.916,.402]); al=np.array([.402,-.916])      # downstream and along the wall
def ground(X,Y,near=True):
    Z=z14(X,Y) if near else z13(X,Y); s=X*dn[0]+Y*dn[1]; a=X*al[0]+Y*al[1]
    lake=(Z<.8)&(Z>-28)&~((np.abs(a)<230)&(s>-25)&(s<700))
    Z=np.where(lake,-14,Z)
    # the gorge: a V that closes exactly on the ends of the arch, blended into the real valley
    w=47+118*np.clip((np.abs(a)-47)/118,0,None)*0; V=np.where(np.abs(a)<44,-164,-164+172*np.clip((np.abs(a)-44)/116,0,None)**1.08); V=np.minimum(V,70+.35*np.clip(np.abs(a)-200,0,None))
    k=np.clip(1-np.abs(s-12)/150,0,1); k=k*k*(3-2*k)*np.clip((330-np.abs(a))/120,0,1); k=np.minimum(1,k*1.9); Z=Z*(1-k)+np.where(k>0,np.maximum(V,np.where(np.abs(a)>150,Z,-400)),0)*k
    u=(X-cc[0])*ca[0]+(Y-cc[1])*ca[1]; v=(X-cc[0])*cd[0]+(Y-cc[1])*cd[1]; face=np.maximum(-(v-6)/.74-9,-112-.02*np.abs(v)); Z=np.where((np.abs(u)<335)&(v>-4)&(v<130),np.minimum(Z,face),Z); Z=np.where((np.abs(u)<300)&(v<=-4)&(v>-90),np.minimum(Z,-14),Z)
    dry=np.clip((Z+4)/10,0,1) if not near else np.where(Z>-13,1,0); 
    if near: Z=Z+dry*(noise(X,Y,46,1)*4.2+noise(X,Y,19,2)*1.9+noise(X,Y,8,3)*.8)*np.clip((np.hypot(s,a*.5)-20)/60,.25,1)
    return Z
def grid(x0,x1,y0,y1,st,near):
    xs=np.arange(x0,x1+st/2,st); ys=np.arange(y0,y1+st/2,st); X,Y=np.meshgrid(xs,ys); return xs,ys,ground(X.astype(np.float32),Y.astype(np.float32),near).astype(np.float32)
def crown(a): R=236.; return -40+R-np.sqrt(np.maximum(R*R-np.minimum(np.abs(a),200)**2,0))      # upstream face of the crest
def water(xs,ys,Z,near):
    X,Y=np.meshgrid(xs,ys); s_=X*dn[0]+Y*dn[1]; a_=X*al[0]+Y*al[1]; u=(X-cc[0])*ca[0]+(Y-cc[1])*ca[1]; v=(X-cc[0])*cd[0]+(Y-cc[1])*cd[1]
    m=(Z<1.2); m&=~((s_>crown(a_)+2)&(np.abs(a_)<420)&(s_<1500)); m&=~((v>-2)&(np.abs(u)<420)&(v<1500))
    if not near: m=((Z<.8)&(Z>-28))&~((s_>crown(a_)-10)&(np.abs(a_)<420)&(s_<1500))&~((v>-14)&(np.abs(u)<420)&(v<1500))
    L,n=nd.label(m); print('near' if near else 'far','Z at (-300,0):',Z[np.argmin(np.abs(ys)),np.argmin(np.abs(xs+300))]); c=np.bincount(L.ravel()); c[0]=0; k=L[np.argmin(np.abs(ys+260)),np.argmin(np.abs(xs+420))]; print('lake cells',c[k],'of',c.max()); return nd.binary_dilation(L==k,iterations=1)
xs,ys,Zn=grid(-1900,1300,-1000,1500,5,True); fx,fy,Zf=grid(-15800,11200,-14500,13500,36,False); Wn,Wf=water(xs,ys,Zn,True),water(fx,fy,Zf,False)
Zf=np.where(Wf&(Zf<.8),-14,Zf).astype(np.float32); kx,ky,Zk=grid(-11300,-8300,-6000,-3000,10,False); KX,KY=np.meshgrid(kx.astype(np.float32),ky.astype(np.float32)); ku=(KX+9936)*.814+(KY+4448)*.581; kv=-(KX+9936)*.581+(KY+4448)*.814; dry_=(kv>0)&(kv<700)&(np.abs(ku)<330); Zk=np.where(dry_&(kv<260),np.minimum(Zk,np.maximum(-(kv-6)/.74-9,-95)),Zk); Zk=np.where(dry_&(kv>=260)&(Zk<.8),np.minimum(Zk,-30),Zk); kw=(Zk<.8)&~dry_; Zk=np.where(kw,-14,Zk+noise(KX,KY,60,1)*3+noise(KX,KY,24,2)*1.5).astype(np.float32)
np.savez(B+'ground.npz',kx=kx,ky=ky,kz=Zk,kw=kw,nx=xs,ny=ys,nz=Zn,fx=fx,fy=fy,fz=Zf,nw=Wn,fw=Wf)
# a cut through the mountain: from the lake at Kulamavu west to the valley
p0=np.array([-9700.,-4500.]); best=None
for ang in np.arange(150,260,5):
    q=np.array([np.cos(np.radians(ang)),np.sin(np.radians(ang))]); r=np.arange(-500,3600,30.); z=z13((p0[0]+q[0]*r).astype(np.float32),(p0[1]+q[1]*r).astype(np.float32)); 
    if best is None or z[-25:].min()<best[1]: best=(ang,z[-25:].min(),r,z)
print('cut angle',best[0],'valley',best[1]); print(np.round(best[3][::8])); np.savez(B+'cut.npz',r=best[2],z=best[3])
print(Zn.shape,Zf.shape,Zn.min(),Zn.max(),Zf.min(),Zf.max())
def grade(im,sat,br):
    a=np.asarray(im).astype(np.float32)/255; a=np.clip((a-np.array([.045,.075,.085]))/np.array([.36,.36,.40]),0,1)**.78; im=Image.fromarray((a*255).astype('uint8')); return ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(sat)).enhance(br)
grade(Image.open(B+'sat_13.png'),1.35,1.0).resize([v*2 for v in Image.open(B+'sat_13.png').size],Image.LANCZOS).save(B+'tex13.jpg',quality=93); grade(Image.open(B+'sat_15.png'),1.35,1.0).resize((2048,1536),Image.LANCZOS).save(B+'tex15.jpg',quality=93)
