import sys,json
from pathlib import Path
src,dst=map(Path,sys.argv[1:]); j=json.loads(src.read_text())
assert j['fps']==30 and j['sha256']=='21b32d912da3cb93426d974fb945e86f5b2e86970acd2ce89905e0fbf9f1dcc2'
ref=j['actions']['Spell_Simple_Enter']['values'][0]
cl=lambda n,l,u:max(l,min(u,n))
out={}
for key,total in [('enter',17),('shoot',16),('exit',14)]:
 a=j['actions']['Spell_Simple_'+key.title()]
 assert (a['first'],a['last'],len(a['values']))==(1,total,total)
 rows=[]
 for i,r in enumerate(a['values']):
  def d(k,axis):return (r[k][axis]-r['pelvis'][axis])-(ref[k][axis]-ref['pelvis'][axis])
  w=.83
  if key=='enter':w=min(w,i*.145)
  if key=='exit':w=min(w,(total-1-i)*.18)
  rows.append([round(x,6) for x in (i,75+cl(d('hand_l',1)*68,-11,48),150+cl(-d('hand_l',2)*89,-48,8),0,168+cl(d('hand_r',1)*44,-14,15),140+cl(-d('hand_r',2)*58,-10,10),0,0,w)])
 out[key]=rows
dst.write_text(json.dumps(out,separators=(',',':'))+'\n')
