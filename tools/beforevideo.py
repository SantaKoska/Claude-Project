# run before every video: our numbers now, then what Malayalam viewers watch. Usage: beforevideo.py ["search words" ...] (each search costs 100 of 10,000 daily units; at most 3 a day)
import json,urllib.request,urllib.parse,datetime as D,statistics as st,sys
U='https://youtube.googleapis.com/youtube/v3/'; g=lambda p:json.load(urllib.request.urlopen(U+p,timeout=30)); now=D.datetime.now(D.timezone.utc)
age=lambda s:(now-D.datetime.fromisoformat(s.replace('Z','+00:00'))).total_seconds()/3600
q=sys.argv[1:4]
c=g('channels?part=statistics&id=UC5YQ4qje0uHUj6Jq6Onb1PA')['items'][0]['statistics']; print('OURS: subscribers',c['subscriberCount'],'views',c['viewCount'])
ids=[i['contentDetails']['videoId'] for i in g('playlistItems?part=contentDetails&maxResults=30&playlistId=UU5YQ4qje0uHUj6Jq6Onb1PA')['items']]
for v in g('videos?part=snippet,statistics&id='+','.join(ids))['items']:
    s=v['statistics']; n=int(s.get('viewCount',0)); print(f"{age(v['snippet']['publishedAt']):6.0f}h {n:7d} v  likes {100*int(s.get('likeCount',0))/max(n,1):4.1f}%  {s.get('commentCount',0):>3} c  {v['snippet']['title'][:60]}")
for w in q:
    a=(now-D.timedelta(days=10)).strftime('%Y-%m-%dT%H:%M:%SZ')
    r=g('search?part=id&type=video&maxResults=50&order=viewCount&videoDuration=short&regionCode=IN&relevanceLanguage=ml&publishedAfter='+a+'&q='+urllib.parse.quote(w))['items']; I=[i['id']['videoId'] for i in r]
    if not I: print('\n##',w,': nothing'); continue
    V=g('videos?part=snippet,statistics&id='+','.join(I))['items']; C={}
    ch=list({v['snippet']['channelId'] for v in V})
    for x in g('channels?part=statistics&maxResults=50&id='+','.join(ch[:50]))['items']: C[x['id']]=int(x['statistics'].get('subscriberCount',0))
    print('\n##',w,'(last 10 days; views, hours, channel size, title)')
    for v in sorted(V,key=lambda v:-int(v['statistics'].get('viewCount',0)))[:22]: print(f"{int(v['statistics'].get('viewCount',0)):9d} {age(v['snippet']['publishedAt']):5.0f}h subs {C.get(v['snippet']['channelId'],0):8d}  {v['snippet']['channelTitle'][:20]} | {v['snippet']['title'][:80]}")
