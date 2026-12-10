from pathlib import Path
import json,hashlib,sys
p,engine,archive=map(Path,sys.argv[1:4])
j=json.loads((p/'trace.json').read_bytes()); raw=engine.read_bytes()
assert j['sha']==hashlib.sha256(raw).hexdigest()
kb=archive.read_bytes()
assert hashlib.sha256(kb).hexdigest()=='d5b6cee5242ffd4cd1951d1ef91b1b8e7d7f0b3e93c075dd06e2eb02a6b22799'
embedded=json.JSONDecoder().raw_decode(raw.split(b'const M55_INTERACT=',1)[1][:4096].decode('latin-1'))[0]
assert len(embedded)==40 and embedded==json.loads(kb)
assert len(j['rows'])==60
r={}
for key,rows in j['rows'].items():
 width,team,lane,*rest=key.split('-'); lane=int(lane); case='-'.join(rest)
 assert len(rows)==155
 assert all(q['portal']==[39819,39819] and q['caster'][1]==3000 and all(t['hp']==3000 for t in q['targets']) for q in rows),key
 allowed=set() if case=='pre-depart' else {703} if case=='immune' else {702,703}
 marks=[(i,q,m) for i,q in enumerate(rows) for m in q['marks']]
 assert {m['uid'] for _,_,m in marks}==allowed,(key,{m['uid'] for _,_,m in marks})
 for i,q,m in marks:
   t=next(v for v in q['targets'] if v['uid']==m['uid'])
   assert t['immune']<=q['t']<t['slow'] and m['until']>q['t'] and t['lane']==m['lane'] and t['receipt']==m['at'],(key,i,m,t)
   assert (m['kind']=='stun')==(t['stun']>q['t']),(key,i,m,t)
 field=[(i,f) for i,q in enumerate(rows) for f in q['fields']]
 if case=='pre-depart': assert not field and not any(q['actualFields'] for q in rows),key
 else:
   assert field and all(f['lane']==lane and f['life']==2.6 and f['age']>=0 and f['age']<2.6 for _,f in field),key
   assert len({f['x'] for _,f in field})==1 and not rows[-1]['actualFields'] and not rows[-1]['fields'],key
   for uid in allowed:
    valid=[(i,q,next(t for t in q['targets'] if t['uid']==uid)) for i,q in enumerate(rows)
           if next(t for t in q['targets'] if t['uid']==uid)['receipt'] is not None]
    idx,first,t=valid[0]
    assert abs(t['stun']-first['t']-.52)<1e-8 and abs(t['slow']-first['t']-.38)<1e-8 and t['tempo']==1.55,(key,idx,t)
    assert len({q['stun'] for _,_,q in valid if q['stun']>0})==1,key # never re-stun in same field
 if case.startswith('post-'):
   changes=[(i,q) for i,q in enumerate(rows) if q['mutationAt'] is not None]
   assert changes,key
   i,after=changes[0]; prev=rows[i-1]['targets'][0]; assert prev['receipt'] is not None,key
   assert all(t['targets'][0]['receipt']==prev['receipt'] and t['targets'][0]['slow']<=prev['slow'] for _,t in changes),key
   if case=='post-immune':assert not any(g['uid']==702 for _,q,g in marks if q['mutationAt'] is not None),key
   # Former recipient can retain a previous slowing mark only until its original expiry, not a new field pulse.
 assert all(q['targets'][n]['receipt'] is None for q in rows for n in (2,3,4)),key
 hands=[h for q in rows for h in q['hands']]
 assert hands and all(h['uid']==701 and h['lane']==lane and 0<=h['key']<=39 for h in hands),key
 r[key]={'field_draws':len(field),'marked_uids':sorted(allowed),'target_mark_draws':len(marks),
         'hand_frames':len(hands),'hand_key_range':[min(h['key'] for h in hands),max(h['key'] for h in hands)]}
print(json.dumps({'sha':j['sha'],'archived_keys':40,'cases':len(r),'ticks':sum(len(q) for q in j['rows'].values()),'result':r},indent=2))
