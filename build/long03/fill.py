# real cue times of the long film: cues.json (name, phrase opening) + voice/align.json -> ev.json
import json,re,shutil,wave
B='build/long03/'; s=open(B+'voice/script.txt').read(); A=json.load(open(B+'voice/align.json')); w=wave.open(B+'voice/a.wav'); D=w.getnframes()/w.getframerate(); P=[]; i=0
for p in [p.strip() for p in re.split(r'(?<=[,.!?])\s+',s) if p.strip()]: j=s.index(p,i); P.append((j,len(p))); i=j+len(p)
assert len(P)==len(A); E=json.load(open(B+'ev.json')); C=json.load(open(B+'cues.json')); i=0; nx=A[1:]+[D]; K={}; old=E['k']
for n,c in C:
    j=s.find(c,i); assert j>=0,(n,c); i=j+1; q=max(k for k,(a,_) in enumerate(P) if a<=j); f=(j-P[q][0])/P[q][1]; K[n]=round(A[q]+f*(nx[q]-A[q]),2)
    if f>0: print('inside a phrase',n,round(f,2),c)
assert set(K)==set(old),set(K)^set(old); v=list(K.values()); assert v==sorted(v); g=[b-a for a,b in zip(v,v[1:])]; print('shortest gaps',sorted(zip(g,K))[:6]); E.update(k=K,end=round(D+.35,2)); E.pop('guess',None); json.dump(E,open(B+'ev.json','w')); shutil.copy(B+'voice/a.wav',B+'voice_cut.wav'); print('end',E['end'])
