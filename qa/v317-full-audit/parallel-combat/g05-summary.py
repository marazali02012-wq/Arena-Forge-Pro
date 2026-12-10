from pathlib import Path
import json,sys,math,collections
p=json.loads((Path(sys.argv[1])/'trace.json').read_text())
out={}
for k,t in p['rows'].items():
 group=collections.defaultdict(list); hits=[]
 for i,r in enumerate(t):
  b=r['bounds']
  if r['phase']: label='special-'+str(r['phase'])
  elif i<8:label='idle'
  elif r['walk']>.45 and not any(e[2]=='hit' for e in r['log']):label='walk'
  elif [o for o in b['ops'] if o[-1]==144]:label='normal-atlas'
  else:label='idle-engaged'
  group[label].append((i,b))
  for e in r['log']:hits.append([i,e,r['enemyHp'],b['ops'],b['h'],b['footGap']])
 res={}
 for label,rs in group.items():
  one=lambda k:[round(min(v[k] for _,v in rs),3),round(max(v[k] for _,v in rs),3)]
  res[label]={'frames':len(rs),'first':rs[0][0],'alphaHeight':one('h'),'alphaWidth':one('w'),'coreHeight':one('coreH'),'outerAlphaPx':one('peripheralAlphaPx'),'footGap':one('footGap'),'visLaneDiff':one('groundDelta'),'bodyScale':one('px'),'sourceCellWidths':sorted({o[2] for i,v in rs for o in v['ops']})}
 deltas=[(i+1,round(abs(b['bounds']['h']-a['bounds']['h']),3),a['phase'],b['phase'],round(a['bounds']['h'],3),round(b['bounds']['h'],3)) for i,(a,b) in enumerate(zip(t,t[1:]))]
 out[k]={'phases':res,'hits':hits,'heightPops':sorted(deltas,key=lambda x:x[1],reverse=True)[:14]}
print(json.dumps({'sha':p['sha'],'cases':out},indent=2))
