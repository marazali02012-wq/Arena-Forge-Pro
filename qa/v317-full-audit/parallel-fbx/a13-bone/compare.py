import json,sys,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
a,b,game=map(Path,sys.argv[1:4])
A=json.loads((a/'trace.json').read_text());B=json.loads((b/'trace.json').read_text())
src=game.read_bytes()
assert hashlib.sha256(src).hexdigest()==A['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert B['sha']=='1a7cd7a3359d95e57a0c0e8d92d46924e2995ee6a9f965673aaa0cbadf21593d'
k=b'"af37_iskelet_savasci":{"m":16,"model":"arms","normal":'
assert src.count(k)==1
i=src.index(k)+len(k)
keys,_=json.JSONDecoder().raw_decode(src[i:i+1800].decode('utf8',errors='ignore'))
assert keys==json.loads(Path(__file__).with_name('archived-keys.json').read_text()) and len(keys)==14
results={}
assert A['rows'].keys()==B['rows'].keys()
for key,aa in A['rows'].items():
 w,team,lane,c=key.split('-');lane=int(lane); bb=B['rows'][key]
 assert len(aa)==len(bb)==56
 for j,(x,y) in enumerate(zip(aa,bb)):
  assert {k:v for k,v in x.items() if k!='marks'}=={k:v for k,v in y.items() if k!='marks'},(key,j)
  assert not x['marks'] and x['portal']==[39819,39819]
 dead=[u for u in bb[-1]['members'] if u[1]<=0]
 assert all(u[6] for u in dead)
 ends=bb[-1]['graves'];n={'empty':1,'front':1,'behind':1,'twin':2,'normal':0}[c]
 assert len(ends)==len(dead)==n and all(g[1]==team and g[2]==lane for g in ends),key
 assert sorted(round(g[0],7) for g in ends)==sorted(round(u[2],7) for u in dead),key
 assert sum(u[5] for u in bb[-1]['members'])==3-n,key
 marks=[(j,m) for j,r in enumerate(bb) for m in r['marks']]
 actual={u[0]:u for u in bb[-1]['members']}
 increments=[(i,r['target'][0]-bb[i-1]['target'][0]) for i,r in enumerate(bb) if i and r['target'][0]<bb[i-1]['target'][0]]
 prior=bb[-1]['target']
 assert prior[3]==3000,key
 seen=set(m[3] for _,m in marks)
 if c in ('front','behind','twin'):
  assert len(seen)==(2 if c=='twin' else 1) and len(increments)==len(seen),key
  for j,m in marks:
   u=actual[m[3]]
   assert m[0]==lane and bb[j]['target'][2]==lane and m[2]==bb[j]['target'][1],(key,j,m)
   assert (m[2]-u[2])*m[1]>0 and not u[5],(key,j,m)
  assert [i for i,_ in increments]==([8,14] if c=='twin' else [8]),key
  assert set(i for i,_ in increments)==set(min(j for j,m in marks if m[3]==u) for u in seen),key
 elif c=='empty':
  assert not marks and not increments and prior[2]!=lane,key
 else:
  assert increments and not marks and any(u[8] for r in bb for u in r['members']),key
 results[key]=dict(graves=n,survivors=3-n,hit= increments,marked_sources=sorted(seen),specific_cue_frames=len(marks))
m=dict(cases=len(results),equal_mechanical_ticks=len(results)*56,archived_normal_sample_keys=len(keys),
       directed_weapon_death_cues=sum(len(v['marked_sources']) for v in results.values()),
       authored_cue_frames=sum(v['specific_cue_frames'] for v in results.values()))
print(m)
if len(sys.argv)>4:
 assert len(results)==60
 dst=Path(sys.argv[4]);dst.mkdir(exist_ok=True)
 img=Image.new('RGB',(980,1100),'#211e1e')
 for row,(w,t,l,c) in enumerate(((740,'ally',0,'behind'),(800,'enemy',1,'front'),(740,'ally',0,'twin'),(800,'enemy',1,'empty'))):
  for col,(directory,tag) in enumerate(((a,'Once'),(b,'Sonra'))):
   p=Image.open(directory/f'{w}-{t}-{l}-{c}-{c}.webp').convert('RGB')
   # Both panels share the same camera; focus on the rig, gravestone and near enemy.
   cx,cy=p.width/2,p.height*(.235 if l==0 else .38)
   crop=p.crop((int(cx-235),int(cy-88),int(cx+235),int(cy+88))).resize((490,184),Image.Resampling.LANCZOS)
   x,y=col*490,row*275
   img.paste(crop,(x,y+25))
   ImageDraw.Draw(img).text((x+7,y+7),f'{tag} | {w}x360 | {t} L{l+1} | {c}',fill='white')
 img.save(dst/'A13-KANIT.webp',quality=92)
 (dst/'SUMMARY.json').write_text(json.dumps({'base':A['sha'],'candidate':B['sha'],'metrics':m,'cases':results},separators=(',',':'))+'\n')
