# plain transcript of a voice, to compare with its script: transcribe.py file.wav
import base64,json,sys,urllib.request
b=json.dumps({'contents':[{'parts':[{'inline_data':{'mime_type':'audio/wav','data':base64.b64encode(open(sys.argv[1],'rb').read()).decode()}},{'text':'Transcribe this Malayalam narration word for word in Malayalam script. Only the words heard.'}]}]}).encode()
for m in ('gemini-flash-latest','gemini-3.5-flash-lite'):
    try: r=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent'%m,data=b,headers={'Content-Type':'application/json'}),timeout=50)); print(m,'\n',''.join(p.get('text','') for p in r['candidates'][0]['content']['parts'])); break
    except Exception as e: print(m,repr(e))
