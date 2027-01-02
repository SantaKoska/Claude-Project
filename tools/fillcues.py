# after the voice: cues.json (Malayalam phrase openings) + voice/align.json -> real cue times in ev.json; copies the voice to voice_cut.wav
# python3 tools/fillcues.py <build folder name> [indexes of cues listed out of time order, e.g. 24,25]
import json,re,sys,shutil,wave
B='build/'+sys.argv[1]+'/'; odd=set(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else set(); s=open(B+'voice/script.txt').read(); A=json.load(open(B+'voice/align.json')); w=wave.open(B+'voice/a.wav'); D=w.getnframes()/w.getframerate()
P=[]; i=0
for p in [p.strip() for p in re.split(r'(?<=[,.!?])\s+',s) if p.strip()]: j=s.index(p,i); P.append((j,len(p))); i=j+len(p)
assert len(P)==len(A),(len(P),len(A)); E=json.load(open(B+'ev.json')); C=json.load(open(B+'cues.json')); out=[]; i=0; nx=A[1:]+[D]
for k,c in enumerate(C):
    c=c[-1] if isinstance(c,list) else c; j=s.find(c,0 if k in odd else i); assert j>=0,(k,c)
    if k not in odd: i=j+1
    q=max(n for n,(a,_) in enumerate(P) if a<=j); f=(j-P[q][0])/P[q][1]; t=A[q]+f*(nx[q]-A[q]); out.append(round(t,2)); print(k,round(t,2),c,'' if f==0 else '(inside a phrase, %.0f%%)'%(100*f),'was',E['c'][k])
assert len(out)==len(E['c']); E['c']=out; E['end']=round(D+.35,2); E.pop('guess',None); json.dump(E,open(B+'ev.json','w')); shutil.copy(B+'voice/a.wav',B+'voice_cut.wav'); print('end',E['end'])
