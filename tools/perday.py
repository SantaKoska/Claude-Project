import json,urllib.request,datetime as D,statistics as st,collections
U='https://youtube.googleapis.com/youtube/v3/'; g=lambda p:json.load(urllib.request.urlopen(U+p,timeout=30))
ids=[];t=''
while 1:
    r=g('playlistItems?part=contentDetails&maxResults=50&playlistId=UU5YQ4qje0uHUj6Jq6Onb1PA'+('&pageToken='+t if t else '')); ids+=[i['contentDetails']['videoId'] for i in r['items']]; t=r.get('nextPageToken')
    if not t: break
V=[]
for k in range(0,len(ids),50):
    for i in g('videos?part=snippet,statistics&id='+','.join(ids[k:k+50]))['items']:
        d=D.datetime.fromisoformat(i['snippet']['publishedAt'].replace('Z','+00:00'))+D.timedelta(hours=5.5); V.append((d,int(i['statistics'].get('viewCount',0)),i['snippet']['title'][:48]))
V.sort(); day=collections.defaultdict(list)
for v in V: day[v[0].date()].append(v)
now=max(day)
for name,f in (('all',lambda d:True),('last 30d',lambda d:(now-d).days<=30)):
    for lab,c in (('1/day',lambda n:n==1),('2/day',lambda n:n==2),('3+/day',lambda n:n>2)):
        X=[x for d,x in day.items() if f(d) and c(len(x))]; a=[v[1] for x in X for v in x]
        if a: print(name,lab,'days',len(X),'median/video',st.median(a),'median/day',st.median([sum(v[1] for v in x) for x in X]),'share>5k %.0f%%'%(100*sum(q>5000 for q in a)/len(a)))
H=lambda h:'before 3PM' if h<15 else '3-7PM' if h<19 else '7PM+'
b=collections.defaultdict(list)
for d,v,_ in V:
    if (now-d.date()).days<=30: b[H(d.hour)].append(v)
for k,v in b.items(): print('last30',k,len(v),st.median(v))
P2=[x for d,x in sorted(day.items()) if len(x)>=2 and (now-d).days<=45]
for x in P2: print(x[0][0].date(),[(v[0].strftime('%H:%M'),v[1],v[2][:28]) for v in x])
