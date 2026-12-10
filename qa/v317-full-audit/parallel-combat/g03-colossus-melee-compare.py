#!/usr/bin/env python3
import json,sys
from pathlib import Path
old,probe=(json.loads(Path(x,'results.json').read_text()) for x in sys.argv[1:3])
assert not old['errors'] and not probe['errors']
for a,b in zip(old['rows'],probe['rows'],strict=True):
 assert a['width']==b['width']
 counts={}
 for stage in ('hist','steps'):
  matched=list(zip(a[stage],b[stage],strict=True))
  same=0; changed=0; covered=0; fully=0; target=0
  for x,y in matched:
   xo=x['drawOrder'];yo=y['drawOrder']
   assert {k:v for k,v in x.items() if k!='drawOrder'}=={k:v for k,v in y.items() if k!='drawOrder'}, (stage,x,y)
   if x['headOverlap'] and all(v>224 for v in x['headOverlap']['values']) and xo==['minyon','boss']:
     fully+=1
   if xo!=yo:
    assert xo==['minyon','boss'] and yo==['boss','minyon'], (xo,yo)
    assert x['live'] and x['hp']>0 and x['mTarget'] and abs(x['x']-x['mX'])<=x['mRange'] and x['engine']=='2d',x
    changed+=1
    covered+=int(bool(x['headOverlap']) and all(v>224 for v in x['headOverlap']['values']))
   else:
    same+=1
   target+=int(x['mTarget'] and x['mEng']==1)
  counts[stage]={'paired':len(matched),'sameDrawOrder':same,'swapped':changed,'m01CoveredAndSwapped':covered,'stockFullyCovered':fully,'m01Engaged':target}
 print(json.dumps({'width':a['width'],'counts':counts,'naturalCapture':a['closest'],'damageEvents':a['steps'][-1]['events']},ensure_ascii=False))
