import base64,json,sys,urllib.request,urllib.error,concurrent.futures as C
Q='Listen to this Malayalam narration. 1) Do not transcribe. 2) List any word mispronounced, skipped or added against the SCRIPT. 3) At which seconds, if any, does the speaker sound like a different person, or the tone or pitch jump? 4) Rate naturalness 1-10 and say why in one sentence. SCRIPT:\n'+open('script.txt').read()
def j(f):
    b=json.dumps({'contents':[{'parts':[{'inline_data':{'mime_type':'audio/wav','data':base64.b64encode(open(f,'rb').read()).decode()}},{'text':Q}]}]}).encode()
    for m in ('gemini-3.5-flash-lite','gemini-flash-latest'):
        try: r=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent'%m,data=b,headers={'Content-Type':'application/json'}),timeout=45))['candidates'][0]; return f+' ['+m+'] '+str(r.get('finishReason'))+'\n'+''.join(p.get('text','') for p in r['content']['parts'])
        except Exception as e: err=repr(e)
    return f+' '+err
with C.ThreadPoolExecutor(3) as p:
    for r in p.map(j,['a.wav']): print(r,'\n======')
