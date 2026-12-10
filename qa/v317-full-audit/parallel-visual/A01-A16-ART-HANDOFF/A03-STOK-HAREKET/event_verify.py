from pathlib import Path
import json,sys,collections
path,out=map(Path,sys.argv[1:3]);d=json.loads(path.read_text());assert len(d['runs'])==36
counts=collections.Counter();sources=collections.Counter();rows=[]
for r in d['runs']:
 prev=0;hp=3000; rec=[]
 for t in r['steps']:
  for f in t['frames']:
   if f['state']=={'walk':'walk','hurt':'hurt','normal':'attack'}[r['scenario']]:
    sources[r['scenario'],bool(f['candidate'])]+=1
  if r['scenario']=='normal' and t['attacks'][0]>prev:
   assert t['attacks'][0]==prev+1 and t['hp'][1]==hp-31
   frame=[f['candidate']['frame'] for f in t['frames'] if f['state']=='attack' and f['candidate']]
   assert frame==[9],r['key'];counts['m07_9']+=1;prev=t['attacks'][0];hp=t['hp'][1]
   rec.append({'t':round(t['t'],3),'frame':frame[0],'hp':hp})
 if r['scenario']=='normal':assert len(rec)==2;rows.append({'run':r['key'],'impacts':rec})
assert sources=={('walk',False):2280,('normal',True):828,('hurt',False):72}
assert counts['m07_9']==24
data={'sourceSHA':d['sha'],'24Impacts':rows,'actualModeDraws':{f'{k[0]}_{k[1]}':n for k,n in sources.items()}}
out.write_text(json.dumps(data,indent=2)+'\n')
