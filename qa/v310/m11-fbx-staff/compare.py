from pathlib import Path
import json,math,sys
def load(p):return {r['label']:r for r in json.loads(Path(p).read_bytes())}
old,new=map(load,sys.argv[1:3]);assert new.keys()<=old.keys()
o={'cases':len(new),'ticks':0,'normal':0,'special':0,'reduced_incoming':0,
'title_before':0,'title_after':0,'badge_before':0,'badge_after':0,
'prism_normal':0,'prism_special':0,'normal_tip_css_px':[],'late_hp_differences':[]}
for k,a in new.items():
 b=old[k]['trace']; a=a['trace']; assert len(a)==len(b),k
 for j,(x,y) in enumerate(zip(a,b)):
  for p in ('t','x','hp','dhp','tx','tcd','dr','incoming','p','prog','lane','normal','hits','errors'):
   if p=='hp' and x[p]!=y[p] and '--record-ranged-late' in sys.argv and j==68 and '-enemy-' in k and k.endswith('-swap') and (y[p],x[p])==(19,21):
    o['late_hp_differences'].append({'case':k,'tick':j,'original':y[p],'candidate':x[p]});continue
   assert x[p]==y[p],(k,j,p,x[p],y[p])
  norm=lambda q:[{a:b for a,b in e.items() if a!='id'} for e in q['events']]
  assert norm(x)==norm(y),(k,j,norm(x),norm(y))
  normal=sum(w[5] is False for w in x['seals']);special=sum(w[5] is True for w in x['seals'])
  if j==0 or len(x['normal'])!=len(a[j-1]['normal']):
   o['prism_normal']+=normal
   if x['edge'] and x['tip']:o['normal_tip_css_px'].append(round(math.dist(x['edge']['at'][:2],x['tip'][:2]),3))
  if j==0 or len(x['hits'])!=len(a[j-1]['hits']):o['prism_special']+=special
 o['title_before']+=sum(x['titleClash'] for x in b);o['title_after']+=sum(x['titleClash'] for x in a)
 o['badge_before']+=sum(x['overlap'] for x in b);o['badge_after']+=sum(x['overlap'] for x in a)
 o['ticks']+=len(a);o['normal']+=len(a[-1]['normal']);o['special']+=len(a[-1]['hits'])
 o['reduced_incoming']+=sum(z['dr']==.4 and z['source']==23 and z['before']-z['after']==14 for z in a[-1]['incoming'])
dist=o['normal_tip_css_px'];o['normal_tip_css_px']=[min(dist),max(dist)] if dist else []
print(json.dumps(o,ensure_ascii=False,indent=2))
