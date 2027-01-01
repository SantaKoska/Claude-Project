import base64,json,re,urllib.request,concurrent.futures as C
t=open('script.txt').read(); ph=[p.strip() for p in re.split(r'(?<=[,.!?])\s+',t) if p.strip()]
Q='This is a Malayalam narration of exactly these numbered phrases, in this order. For every phrase give the second (two decimals) at which it starts being spoken. Answer only JSON: a list of numbers, one per phrase, increasing.\n'+'\n'.join('%d. %s'%x for x in enumerate(ph))
def j(m):
    b=json.dumps({'contents':[{'parts':[{'inline_data':{'mime_type':'audio/wav','data':base64.b64encode(open('a.wav','rb').read()).decode()}},{'text':Q}]}],'generationConfig':{'responseMimeType':'application/json'}}).encode()
    try: r=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent'%m,data=b,headers={'Content-Type':'application/json'}),timeout=100)); return json.loads(''.join(p.get('text','') for p in r['candidates'][0]['content']['parts']))
    except Exception as e: return repr(e)
with C.ThreadPoolExecutor(3) as p: R=list(p.map(j,['gemini-3.5-flash-lite','gemini-flash-latest','gemini-flash-latest']))
json.dump(R,open('ts.json','w'))
for r in R: print(r if isinstance(r,str) else len(r))
for i,q in enumerate(ph): print(i,[r[i] if not isinstance(r,str) and i<len(r) else None for r in R],q)
