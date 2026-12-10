from pathlib import Path
import json,sys,math
p=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:]]
assert p[0]['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
assert len(p)==2 and set(p[0]['rows'])==set(p[1]['rows']) and len(p[0]['rows'])==4
def immutable(r):
 return {k:r[k] for k in ('ts','gameRng','portal')}|{k:{n:r[k][n] for n in ('hp','x','hit','hitAt','stun','dir','phase','team','cd','period','hitFlash','tau','wA','fx')} for k in ('a','b')}
cases={}
for k,a in p[0]['rows'].items():
 b=p[1]['rows'][k]
 assert len(a)==len(b)==92 and all(immutable(x)==immutable(y) for x,y in zip(a,b)),k
 assert all(row['a']['fx']=='af37_kilicli_asker' and row['b']['fx']=='af37_kilicli_asker' for row in a)
 peaks=[max(x[s]['hurt'] or 0 for x in v for s in ('a','b')) for v in (a,b)]
 assert 0<peaks[0]<=.10 and peaks[1]>peaks[0]*1.5,(k,peaks)
 during=[]
 for i,(row,prior) in enumerate(zip(a[1:],a),1):
  for s in ('a','b'):
   z,q=row[s],prior[s]
   if z['hp']<q['hp'] and z['stun']<=row['ts']:
    if z['hit']>q['hit'] and i+2<len(a):
     ts=[a[j][s]['tau'] for j in (i,i+1,i+2)]
     during.append({'i':i,'s':s,'kind':'simultaneous-hit','tau':ts})
    elif q['tau'] is not None and q['tau']>=0:
     during.append({'i':i,'s':s,'kind':'during-recovery','tau':[q['tau'],z['tau']]})
 assert during and all(all(t is not None and t>=0 for t in e['tau']) and e['tau']==sorted(e['tau']) for e in during),(k,during)
 cases[k]={'peakCurrent':peaks[0],'peakLegacyControl':peaks[1],'hpLossAtStrikeOrRecovery':during,'hpAtEnd':[a[-1][s]['hp'] for s in ('a','b')],'hitsAtEnd':[a[-1][s]['hit'] for s in ('a','b')]}
print(json.dumps({'sha':[v['sha'] for v in p],'equalRows':4*92,'cases':cases},indent=2))
