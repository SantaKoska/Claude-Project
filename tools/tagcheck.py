import json,urllib.request,urllib.parse,re,collections,statistics as st
U='https://youtube.googleapis.com/youtube/v3/'; g=lambda p:json.load(urllib.request.urlopen(U+p,timeout=30))
def ups(pl,n=100):
    ids=[];t=''
    while len(ids)<n:
        r=g('playlistItems?part=contentDetails&maxResults=50&playlistId='+pl+('&pageToken='+t if t else '')); ids+=[i['contentDetails']['videoId'] for i in r['items']]; t=r.get('nextPageToken')
        if not t: break
    V=[]
    for k in range(0,len(ids),50):
        for i in g('videos?part=snippet,statistics,contentDetails&id='+','.join(ids[k:k+50]))['items']:
            s=i['snippet']; d=i['contentDetails'].get('duration',''); V.append((int(i['statistics'].get('viewCount',0)),set(x.lower() for x in re.findall(r'#([\w\u0D00-\u0D7F\u200c\u200d]+)',s['title']+' '+s['description'])),s['title'],d,len(s.get('tags',[]))))
    return V
V=ups('UU5YQ4qje0uHUj6Jq6Onb1PA'); m=st.median(v[0] for v in V); print('OURS',len(V),'median',m)
print('by count of hashtags:',{k:(len(x),st.median(x)) for k,x in sorted(((k,[v[0] for v in V if (min(len(v[1]),6))==k]) for k in range(7))) if x})
C=collections.defaultdict(list)
for v in V:
    for h in v[1]: C[h].append(v[0])
for h,x in sorted(C.items(),key=lambda q:-len(q[1]))[:22]: print(h,len(x),'median',st.median(x),'without',st.median([v[0] for v in V if h not in v[1]]))
print('top 8 ours:'); [print(v[0],sorted(v[1]),v[2][:45]) for v in sorted(V,key=lambda v:-v[0])[:8]]
for h in ('alexplain','AnuragTalks1','ShariqueSamsudheen','TheMalluAnalyst','KeralaBusinessKatha'):
    try:
        c=g('channels?part=contentDetails,snippet&forHandle='+h)['items'][0]; W=ups(c['contentDetails']['relatedPlaylists']['uploads'],50)
        t=collections.Counter(x for v in W for x in v[1]); print('\n',c['snippet']['title'],len(W),'median tags/video',st.median(len(v[1]) for v in W),t.most_common(8)); [print('  ',v[0],sorted(v[1])[:6],v[2][:50]) for v in sorted(W,key=lambda v:-v[0])[:3]]
    except Exception as e: print(h,repr(e))
