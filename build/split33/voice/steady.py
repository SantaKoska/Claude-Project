# pitch steadiness: steady.py file.wav ... (the liked Charon voices: median about 113 Hz, sd 1.9-2.4 semitones)
import wave,numpy as np,sys
def load(f): w=wave.open(f); return w.getframerate(),np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
def f0(x,sr):
    o=[]; n=int(.05*sr); h=int(.02*sr)
    for i in range(0,len(x)-n,h):
        y=x[i:i+n]-x[i:i+n].mean()
        if np.sqrt((y**2).mean())<.03: o.append(np.nan); continue
        F=np.fft.rfft(y*np.hanning(n),2*n); r=np.fft.irfft(abs(F)**2)[:n]; r/=r[0]; lo,hi=int(sr/320),int(sr/65); k=lo+r[lo:hi].argmax(); m=r[k]
        for d in (k//2,k//3):
            if d>lo and r[d-2:d+3].max()>.88*m: k=d
        o.append(sr/k if m>.45 else np.nan)
    return np.array(o)
for f in sys.argv[1:]:
    sr,x=load(f); p=f0(x,sr); W=int(3/.02); m=[np.nanmedian(p[i:i+W]) for i in range(0,len(p)-W//2,W)]; print(f,round(len(x)/sr,1),'s median',round(float(np.nanmedian(p))),[int(v) if v==v else 0 for v in m],'sd',round(float(np.nanstd(12*np.log2(np.array(m)/np.nanmedian(p)))),2))
