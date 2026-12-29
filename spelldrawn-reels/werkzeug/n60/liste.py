import json
f='/root/.claude/projects/-home-user-Risk-of-Bonk/ac1b63f3-9fcb-5579-9c7f-74aebe5aa012.jsonl';B={};ALT={}
def nimm(t):
    try:j=json.loads(t)
    except Exception:return
    d=j.get('data') if isinstance(j,dict) else None
    for x in (d if isinstance(d,list) else [d]):
        if isinstance(x,dict) and x.get('id') and x.get('uuid') and x.get('providers'):
            if x['uuid'] not in B or x['id']>=B[x['uuid']]['id']:B[x['uuid']]=x
def walk(o):
    if isinstance(o,dict):
        if o.get('type')=='tool_use' and str(o.get('name','')).endswith('updateScheduledPost') and '"text":"ALT"' in o['input'].get('info',''): ALT[json.loads(o['input']['info'])['providers'][0]['network']]=o['input']['info']
        [walk(v) for v in o.values()]
    elif isinstance(o,list):[walk(v) for v in o]
    elif isinstance(o,str) and o.startswith('{"data":'):nimm(o)
for l in open(f):
    try:walk(json.loads(l))
    except json.JSONDecodeError:pass
A=sorted([d for d in B.values() if d['providers'][0]['status']=='PENDING' and not d.get('draft') and '2026-12-29T13'<=d['publicationDate']['dateTime']<'2027-06' and d['text']!='ALT'],key=lambda d:d['publicationDate']['dateTime'])
json.dump(A,open('gestoppt_sicherung.json','w'),ensure_ascii=False)
for k,v in ALT.items():print(k,v)
import collections;print(len(A),collections.Counter(d['providers'][0]['network'] for d in A))
print(' '.join(f"{d['id']}/{d['uuid']}/{d['providers'][0]['network'][0]}" for d in A))
