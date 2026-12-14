import json,re,sys
sys.path.insert(0,'.')
spec=json.load(open('raw/spec.json'))
d=json.load(open('data/episodes.json'))
def hms(s):return '%02d:%02d:%02d'%(s//3600,s%3600//60,s%60)
new=[]
for vid,sp in spec.items():
    rows=json.load(open('raw/%s.rows.json'%vid)); info=json.load(open('raw/%s.info.json'%vid))
    full=''; idx=[]
    for s,t in rows:
        t=t.replace('&gt;&gt;','>>')
        idx.append((len(full),s)); full+=t+' '
    full=re.sub(r'\s+',' ',full)
    norm=lambda x:re.sub(r'\s+',' ',x).lower()
    low=full.lower(); qs=[]
    for q in sp['q']:
        i=low.find(norm(q)); assert i>=0,(vid,q)
        # timestamp: nearest row start at or before i (full not collapsed identical to idx offsets only if no double spaces)
        ts=0
        for off,s in idx:
            if off<=i: ts=s
        qs.append({'text':full[i:i+len(q)],'timestamp':hms(ts//120*120),'speaker':'Moonshots panelist'})
    assert len(qs)==10
    ud=info['upload_date']
    new.append({'id':vid,'title':sp['title'],'url':'https://www.youtube.com/watch?v='+vid,'thumbnail':'https://i.ytimg.com/vi/%s/hqdefault.jpg'%vid,'uploadDate':'%s-%s-%s'%(ud[:4],ud[4:6],ud[6:]),'durationSec':int(info['duration']),'summary':sp['summary'] if 'summary' in sp else sp['sum'],'quotes':qs,'transcript':re.sub(r'\s+',' ',' '.join(t for _,t in rows).replace('&gt;&gt;','>>'))})
    print(vid,len(sp['sum'].split()),'words')
eps=sorted(new+d['episodes'],key=lambda e:e['uploadDate'],reverse=True)  # full archive: keep every episode
d['episodes']=eps
json.dump(d,open('data/episodes.json','w'),indent=2,ensure_ascii=False); open('data/episodes.json','a').write('\n')
print([e['id'] for e in eps])
