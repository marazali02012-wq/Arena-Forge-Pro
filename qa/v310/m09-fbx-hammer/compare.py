from pathlib import Path
import hashlib,json,math
def read(f):return json.loads(Path(f,'results.json').read_text())
def equal(a,b,volume=False,cold=False):
 dy=set()
 def go(x,y,t=()):
  if isinstance(x,dict):
   assert set(x)==set(y),(t,set(x)^set(y))
   for k in x:
    if k not in ('anim','volume'):go(x[k],y[k],t+(k,))
  elif isinstance(x,list):
   if volume and t[-1:]==('paints',):
    x=[r for r in x if r['type']!='metal'];y=[r for r in y if r['type']!='metal']
   assert len(x)==len(y),(t,len(x),len(y))
   for i,(v,w) in enumerate(zip(x,y)):go(v,w,t+(i,))
  elif x!=y:
   assert t[-1] in ('y',) and set(t)&{'vis','paints','visuals'} and isinstance(x,(float,int)) and isinstance(y,(float,int)),(t,x,y)
   delta=round(y-x,4)
   if cold and abs(delta)>2.01:
    assert abs(abs(delta)-3.3333)<.001 and 'paints' in t,(t,delta)
   else:assert abs(delta)<=2.01,(t,delta)
   dy.add(delta)
 go(a,b);return sorted(dy)
out={}
for name,rootA,rootB,n in [('main','qa-before','qa-after',18),('low','low-before','low-after',6),('entry','entry-before','entry-after',6)]:
 a,b=read(rootA),read(rootB)
 assert len(a)==len(b)==n,(name,len(a),len(b))
 cases=[]
 for x,y in zip(a,b):
  if name=='main':
   # Baseline has no runtime facets by design; JSON schema is unchanged after stripping these.
   for f in x['trace']:f.setdefault('volume',[])
  d=equal(x,y,volume=name=='main',cold=name!='entry' and not cases)
  tr=y['trace'];eps=0
  item={'case':y.get('label',y.get('kind')),'steps':len(tr),'delta_y':d}
  if name!='entry':
   mode=y['mode'];h=tr[-1]['hits'];nx=tr[-1]['normal']
   vol=sum(len(r['volume']) for r in tr)
   item['facets']=vol
   named={'hard','fast','immune','gate'}
   if mode in named:
    v=h[0];r=next(s for s in tr if s['t']==v['t']);p=r['anim']
    assert v['before']-v['after']==(0 if mode=='immune' else 13) and p and p['fp']==27,(mode,v,p)
    gap=math.dist(p['left'],p['right']);assert gap<10,(mode,gap)
    assert not vol and (mode=='immune' or any(z['type']=='forge' for s in tr for z in s['paints'])),mode
    item['same_tick_source']=27;item['grip_gap_px']=round(gap,3)
   elif mode in ('basic','absorb','lethal'):
    old=[f for f in x['trace']]
    hits=[]
    for v in nx:
     j=next(j for j,s in enumerate(tr) if s['t']==v['t']);r=tr[j];p=r['anim']
     assert p and p['fp']==15,(mode,r)
     p0=old[j]['anim']
     if p0 and p0['ground'] is not None and p['ground'] is not None:
      eps=max(eps,abs(p['footL'][1]-p['ground']-p0['footL'][1]+p0['ground']),abs(p['footR'][1]-p['ground']-p0['footR'][1]+p0['ground']))
     if name=='main' and mode=='basic':
      assert 8<=len(r['volume'])<=48,(mode,r['volume'])
      assert not any(q['type']=='metal' for q in r['paints'])
      origin=r['volume'][0][1:3];dist=math.dist(origin,p['hammer']);assert dist<=13,(y['label'],dist,origin,p['hammer'])
      hits.append([len(r['volume']),round(dist,3)])
     if name=='low':assert not r['volume'] and any(q['type']=='metal' for q in r['paints'])
    if mode=='absorb':assert not vol
    item['contact_face_count_and_origin_delta_px']=hits
    assert eps<.08,(mode,eps)
    item['foot_baseline_max_delta_px']=round(eps,5)
   else:
    assert not vol,(mode,vol)
    if mode in ('other','empty'):assert not any((r['anim'] or {}).get('src') for r in tr)
    if mode in ('cancel','vanish'):assert not any((r['anim'] or {}).get('fp',-1) is not None and (r['anim'] or {}).get('fp',-1)>=27 for r in tr)
   item['damage']=[v['before']-v['after'] for v in nx+h]
  cases.append(item)
 out[name]={'cases':cases,'steps':sum(c['steps'] for c in cases)}
q,r=[read('strict-'+name) for name in ('before','after')]
assert len(q)==len(r)==1 and not equal(q[0],r[0],volume=True)
out['strict_first_replay']={'cases':1,'steps':len(q[0]['trace']),'delta_y':[]}
out['sha256']={f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in ('before.html','after.html','m09-onizleme.mp4')}
Path(__file__).with_name('verified.json').write_text(json.dumps(out,indent=2)+'\n')
print({name:data['steps'] for name,data in out.items() if name!='sha256'})
