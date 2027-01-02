# what Malayalam viewers are watching right now, without paid searches (about 45 of 10,000 daily units). hotnow.py [hours, default 30]
# For each channel: its last uploads, views per hour against the channel's own middle value. Then the words that several channels share.
import json,re,sys,urllib.request,datetime as D,statistics as st,concurrent.futures as F
H=float(sys.argv[1]) if len(sys.argv)>1 else 30
CH={'alexplain':'UC3oKOKlDjM93TKyKLSCOWSQ','JR Studio':'UCBzCFxPguqG_j35bW9AOKGQ','Mallu Analyst':'UC4Mxrr6it6tn6FMsvoyk_-Q','Julius Manuel':'UC5qax5If3UY5RX8rRtJay2Q','Kerala Business Katha':'UCELYmEKepEGttVZ5E84lf_g','Anurag Talks':'UCOIXIiJdwJ_DBFZmXRG1PcQ','EnganeWorks':'UCIGzcEDq6VkIYMdY6WSvXTw','Baiju N Nair':'UC46bBqt3sf_0jpb0_EV3_sA','Tech Travel Eat':'UCeoRAN5sr02w8_9aFWxIM4g',
    'Asianet News':'UCf8w5m0YsRa8MHQ5bwSGmbw','Manorama News':'UCP0uG-mcMImgKnJz-VjJZmQ','24 News':'UCup3etEdjyF1L3sRbU-rKLw','MediaOne':'UC-f7r46JhYv78q5pGrO6ivA'}
U='https://youtube.googleapis.com/youtube/v3/'; g=lambda p:json.load(urllib.request.urlopen(U+p,timeout=30)); now=D.datetime.now(D.timezone.utc)
def one(kv):
    n,c=kv; ids=[]; tok=''
    try:
        for _ in range(3 if n in ('Asianet News','Manorama News','24 News','MediaOne') else 1):
            r=g('playlistItems?part=contentDetails&maxResults=50&playlistId=UU'+c[2:]+tok); ids+=[i['contentDetails']['videoId'] for i in r['items']]; tok='&pageToken='+r.get('nextPageToken','')
            if tok=='&pageToken=': break
        V=[]
        for k in range(0,len(ids),50): V+=g('videos?part=snippet,statistics&id='+','.join(ids[k:k+50]))['items']
    except Exception as e: return n,repr(e),[]
    R=[]
    for v in V:
        h=max(.7,(now-D.datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z','+00:00'))).total_seconds()/3600); w=int(v['statistics'].get('viewCount',0)); R.append((w/h,h,w,v['snippet']['title'],v['id'],int(v['statistics'].get('likeCount',0))))
    return n,None,R
A=[]
with F.ThreadPoolExecutor(6) as p:
    for n,err,R in p.map(one,CH.items()):
        if err or not R: print('!',n,err or 'no videos'); continue
        m=st.median(r[0] for r in R) or 1; A+=[(r[0]/m,r[0],r[1],r[2],n,r[3],r[4],r[5]) for r in R if r[1]<=H]
print('last %.0f h, strongest against the channel\'s own middle value\n  x-middle  views/h  age  views  channel | title'%H)
for x in sorted(A,reverse=True)[:32]: print(f'{x[0]:7.1f}x {x[1]:8.0f} {x[2]:4.0f}h {x[3]:8d}  {x[4]} | {x[5][:110]}  [{x[6]}]')
W={}
for x in A:
    for w in set(re.findall(r'[\u0d00-\u0d7f]{4,}|[A-Za-z]{4,}',x[5].lower())): W.setdefault(w,{}).setdefault(x[4],[]).append(x[3])
stop=set('news malayalam live kerala asianet manorama mediaone shorts video latest today breaking exclusive updates with from this that kerala_news'.split())
print('\nwords shared by 3 or more channels (channels, videos, views)')
for w,d in sorted(((w,d) for w,d in W.items() if len(d)>=3 and w not in stop),key=lambda q:-sum(map(sum,q[1].values())))[:28]: print(f'{len(d)} ch {sum(map(len,d.values())):3d} v {sum(map(sum,d.values())):9d}  {w}')
