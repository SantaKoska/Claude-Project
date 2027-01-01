# phrase starts from the sound alone: dynamic programming over pauses and syllable counts.  align.py file.wav -> align.json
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
skip=lambda a,b:sum(.9 for s in st if a<s<b and gap[s]>=.3)+sum(.3 for s in st if a<s<b and .12<=gap[s]<.3)
for k in range(1,len(ph)):
    D={}
    for s in cand:
        q=pen(s,k)
        if q>=INF: continue
        b=min(((c+miss(k-1,cum[s]-cum[p])+skip(p,s),p) for p,(c,_) in C[-1].items() if p<s and .25*S[k-1]*r<cum[s]-cum[p]<3.2*S[k-1]*r),default=None)
        if b: D[s]=(b[0]+q,b[1])
    C.append(D)
k=len(ph)-1; s=min(C[k],key=lambda s:C[k][s][0]+miss(k,cum[-1]-cum[s])+skip(s,N)); out=[s]
for k in range(len(ph)-1,0,-1): s=C[k][s][1]; out.append(s)
out=[round(a*.01,2) for a in out[::-1]]; json.dump(out,open('align.json','w'))
if __name__=='__main__': print('rate %.3f s/syllable'%r); [print(k,a,round(gap.get(int(round(a*100)),0),2),round((cum[int(round(b*100))]-cum[int(round(a*100))])/S[k]/r,2),p) for k,(a,b,p) in enumerate(zip(out,out[1:]+[N*.01-.01],ph))]
