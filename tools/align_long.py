# align.py for long voices (minutes): the same method, but each phrase is only searched within +-W s of where its syllables say it should be.  align_long.py file.wav [W] -> align.json
import re,json,sys,wave,numpy as np
ph=[p.strip() for p in re.split(r'(?<=[,.!?])\s+',open('script.txt').read()) if p.strip()]
def syl(s):
    n=0
    for i,c in enumerate(s):
        o=ord(c); nx=s[i+1:i+2]
        if 0xd05<=o<=0xd14: n+=1
        elif 0xd15<=o<=0xd39 and nx!='്': n+=1
    return max(n,2)
w=wave.open(sys.argv[1]); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; h=int(sr*.01); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); on=e>.010; N=len(on)
# fill gaps under 50 ms
i=0
while i<N:
    if not on[i]:
        j=i
        while j<N and not on[j]: j+=1
        if j-i<5: on[i:j]=True
        i=j
    else: i+=1
cum=np.concatenate([[0],np.cumsum(on)*.01]); st=[i for i in range(N) if on[i] and (i==0 or not on[i-1])]; gap={}
for s in st:
    k=s-1
    while k>=0 and not on[k]: k-=1
    gap[s]=(s-1-k)*.01
S=[syl(p) for p in ph]; r=cum[-1]/sum(S); cand=sorted(set(st)|set(i for i in range(0,N,5) if on[i])); INF=1e9
def pen(s,k):   # cost of phrase k starting at s
    if k==0: return 0 if s==st[0] else INF
    g=gap.get(s,0); end=ph[k-1][-1]
    return (0 if g>=.3 else 2 if g>=.15 else 9) if end in '.!?' else (0 if g>=.06 else 1.3)
C=[{st[0]:(0,None)}]
def miss(k,t): z=t/(S[k]*r); return 6*abs(np.log(max(z,.05)))**1.6
sk=np.zeros(N+1)
for s_ in st: sk[s_]+=.9 if gap[s_]>=.3 else .3 if gap[s_]>=.12 else 0
sk=np.cumsum(sk); skip=lambda a,b:sk[b-1]-sk[a]
W=float(sys.argv[2]) if len(sys.argv)>2 else 22.; exp_=np.cumsum([0]+S)*r; cumc=cum[cand]; lc=lambda k:cand[np.searchsorted(cumc,exp_[k]-W):np.searchsorted(cumc,exp_[k]+W)]
for k in range(1,len(ph)):
    D={}; PV=np.array(sorted(C[-1])); PC=np.array([C[-1][p][0] for p in PV]); Pc=cum[PV]; m_=S[k-1]*r
    for s in lc(k):
        q=pen(s,k)
        if q>=INF: continue
        t_=cum[s]-Pc; ok=(PV<s)&(t_>.25*m_)&(t_<3.2*m_); b=None
        if ok.any(): pv=PV[ok]; co=PC[ok]+6*np.abs(np.log(np.maximum(t_[ok]/m_,.05)))**1.6+sk[s-1]-sk[pv]; q_=int(co.argmin()); b=(float(co[q_]),int(pv[q_]))
        if b: D[s]=(b[0]+q,b[1])
    C.append(D)
k=len(ph)-1; s=min(C[k],key=lambda s:C[k][s][0]+miss(k,cum[-1]-cum[s])+skip(s,N)); out=[s]
for k in range(len(ph)-1,0,-1): s=C[k][s][1]; out.append(s)
out=[round(a*.01,2) for a in out[::-1]]; json.dump(out,open('align.json','w'))
if __name__=='__main__': print('rate %.3f s/syllable'%r); [print(k,a,round(gap.get(int(round(a*100)),0),2),round((cum[int(round(b*100))]-cum[int(round(a*100))])/S[k]/r,2),p) for k,(a,b,p) in enumerate(zip(out,out[1:]+[N*.01-.01],ph))]
