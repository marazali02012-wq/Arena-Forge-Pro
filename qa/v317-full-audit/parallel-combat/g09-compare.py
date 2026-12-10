from pathlib import Path
import itertools,json,sys,re
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
assert p['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p['rows'])==4
def covered(a,b):
 return max(a[0],b[0])<min(a[2],b[2]) and max(a[1],b[1])<min(a[3],b[3])
cases={}
for k,t in p['rows'].items():
 assert len(t)==108
 w,team,_=k.split('-');w=int(w);a=0 if team=='enemy' else 1; idx=1 if a==0 else 0
 count=total=drawn=0; max_em=0; overlaps=[]; clipped=[]; min_y=999
 for i,r in enumerate(t):
  prev=t[i-1]['stats'][idx] if i else 0
  event=r['portalStack']; count+=len(event); max_em=max(max_em,len(event)); step=sum(abs(int(x[2])) for x in event);total+=step
  assert r['stats'][idx]-prev==step,(k,i,r['stats'],prev,event)
  glyph=[x for x in r['paint'] if re.match(r'^[-+−]\d+$',x['t'])];drawn+=len(glyph)
  if glyph:min_y=min(min_y,min(x['rect'][1] for x in glyph))
  for x,y in itertools.combinations(glyph,2):
   if covered(x['rect'],y['rect']):overlaps.append([i,x,y])
  for x in glyph:
   if x['rect'][0]<0 or x['rect'][2]>w or x['rect'][1]<0:clipped.append([i,x])
 max_paint=max(len([x for x in r['paint'] if re.match(r'^[-+−]\d+$',x['t'])]) for r in t)
 assert max_paint>=3 and count>=6 and max_em>=2
 portal_loss=t[0]['portal'][a]-t[-1]['portal'][a]
 assert total==portal_loss,(k,total,portal_loss)
 cases[k]={'portalDamageTotal':total,'sharedHpLostFromFirstTick':portal_loss,'portalHitEmissions':count,'maxSimultaneousEmission':max_em,'paintedGlyphEventsAllTicks':drawn,'maxVisibleNumbers':max_paint,'minGlyphTop':min_y,'overlaps':overlaps,'clipped':clipped}
print(json.dumps({'sha':p['sha'],'rows':432,'cases':cases},indent=2))
assert all(not v['overlaps'] and not v['clipped'] for v in cases.values()),'G09 overlap/clip reproduced'
