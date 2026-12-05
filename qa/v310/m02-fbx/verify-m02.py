from pathlib import Path
import json,math,hashlib,re,subprocess,sys
d=Path('.')
a=(d/'base.html').read_text();b=(d/'candidate.html').read_text()
rx=re.compile(r'<script\b([^>]*)>([\s\S]*?)</script\s*>',re.I)
s,t=rx.findall(a),rx.findall(b)
assert len(s)==len(t)
changed=[]
for i,((aa,x),(bb,y)) in enumerate(zip(s,t)):
 if x!=y:
  assert aa==bb and 'src=' not in aa
  p=Path('syntax-'+str(i)+'.js');p.write_text(y)
  subprocess.run(['node','--check',p],check=True);p.unlink();changed.append(i)
rx=re.compile(r'data:(?:image|font|audio)/[^,]+,[A-Za-z0-9+/=]+')
assert rx.findall(a)==rx.findall(b)
assert len(changed)==2
print('Syntax and embedded assets:',changed,len(rx.findall(b)),len(b.encode())-len(a.encode()),flush=True)
if len(sys.argv)<2:sys.exit()
j=lambda p:json.loads(Path(p).read_text())
oa,ob=j('old/results.json'),j('new/results.json')
cols='t phase p ward event hits actor ally targets other errors fallen'.split()
def compare(x,y):
 assert len(x)==len(y)
 for t,u in zip(x,y):assert all(t[k]==u[k] for k in cols),[(k,t[k],u[k]) for k in cols if t[k]!=u[k]]
assert len(oa)==len(ob)==8
summary=[]
for A,B in zip(oa,ob):
 assert A['label']==B['label'] and A['init']==B['init']
 assert A['errors']==B['errors']==[]
 compare(A['trace'],B['trace'])
 y=B['trace'];hit=next(el for el in y if el['event'] and el['hits'])
 assert all(not v for v in hit['victimReacts'][3:]) and hit['hits']==y[-1]['hits']
 assert abs(y[-1]['t']-hit['event']['t'])>=4
 sgn=1 if 'ally' in B['label'] else -1
 assert all((v['x']-u['x'])*sgn>.009 for u,v in zip(B['init']['targets'][:3],hit['targets'][:3]))
 assert hit['targets'][3]['x']==B['init']['targets'][3]['x']
 summary.append(dict(label=B['label'],ticks=len(y),hit=hit,sourcePhaseFrames=sum(i['guard'] is not None for i in y),maxGripGap=max(i['shieldGrip'] for i in y if i['shieldGrip'] is not None)))
nx,ny=j('old/negative.json'),j('new/negative.json')
for a,b in zip(nx,ny):assert a['mode']==b['mode'];compare(a['trace'],b['trace'])
result=dict(sourceSHA256=hashlib.file_digest(open('base.html','rb'),'sha256').hexdigest(),candidateSHA256=hashlib.file_digest(open('candidate.html','rb'),'sha256').hexdigest(),normal=summary,negative=[dict(mode=x['mode'],ticks=len(x['trace']),hp=x['trace'][-1]['targets'][0]['hp'],hits=x['trace'][-1]['hits'],reacts=x['trace'][-1]['victimReacts']) for x in ny])
Path('qa-results.json').write_text(json.dumps(result,indent=2))
print('M02 PASS',len(summary),len(ny),'total ticks paired',sum(x['ticks'] for x in summary)+sum(x['ticks'] for x in result['negative']))
