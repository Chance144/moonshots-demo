import re,json,sys
def from_vtt(p):
    rows=[];last='';cur=None
    for line in open(p,encoding='utf-8'):
        line=line.strip()
        m=re.match(r'(\d+):(\d+):(\d+)\.\d+ -->',line)
        if m: cur=int(m[1])*3600+int(m[2])*60+int(m[3]);continue
        if not line or line.startswith(('WEBVTT','Kind','Language')) or cur is None: continue
        if re.search(r'<\d\d:',line): continue
        t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',line)).strip()
        if t and t!=last: rows.append((cur,t));last=t
    return rows
vid=sys.argv[1]
rows=from_vtt(vid+'.en.vtt') if len(sys.argv)<3 else [tuple(r) for r in json.load(open(vid+'.timed.json'))]
json.dump(rows,open(vid+'.rows.json','w'))
txt=' '.join(t for _,t in rows)
open(vid+'.txt','w').write(txt)
print(vid,len(rows),len(txt),rows[-1][0])
