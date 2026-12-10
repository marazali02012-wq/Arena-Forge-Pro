from pathlib import Path
import json,sys,math
a,b=[json.loads((Path(d)/'results.json').read_text()) for d in sys.argv[1:]]
assert a['sha']=='fdba4d5f0c1fe1bcce6b73977f3d9c0df3a53b1dade51bbe05825df57c713fa6'
assert b['sha']=='284e1b73b12a469b4d9202b4314e78c8af50f8256323c9be68018e67bbae6d4f'
assert len(a['rows'])==len(b['rows'])==2 and not (a['errors'] or b['errors'])
out={}
def types(r):return {k:sum(s[0]==k for s in r['sh']) for k in ('global','col','rig')}
def mech(r):return {k:r[k] for k in ('elapsed','playing','paused','x','hp','hpA','pulse','live','fallen','portal','err')}
def boss_draw(r):return [s for s in r['sh'] if s[0]=='col']
def covered(r):return bool(r['headOverlap'] and min(r['headOverlap']['values'])>=200 and r['drawOrder']==['minyon','boss'])
for p,q in zip(a['rows'],b['rows']):
 assert p['width']==q['width']
 assert all(p[k]==q[k] for k in ('start','normal','special','playerHit','results','k0'))
 for k in ('steps','history'):
  assert len(p[k])==len(q[k]) and all(mech(x)==mech(y) and x['drawOrder']==y['drawOrder'] and x['bossPos']==y['bossPos'] and boss_draw(x)==boss_draw(y) for x,y in zip(p[k],q[k])),(p['width'],k)
 t,b2=types(p['shadow']),types(q['shadow'])
 assert t['global']==b2['global']+1 and t['col']==b2['col']==1 and t['rig']==b2['rig']==0
 assert boss_draw(p['shadow'])==boss_draw(q['shadow']) and p['fallback']==q['fallback'] and types(q['fallback'])['col']==1
 assert p['missing']==q['missing'] and types(q['missing'])['global']>=1 and types(q['missing'])['col']==0
 assert all(not covered(r) for r in p['history']+q['history'])
 k=p['k0']
 assert sum(covered(r) for r in p['steps'][:k])==sum(covered(r) for r in q['steps'][:k])==2
 out[p['width']]={'liveBossShadows':[2,1],'allLiveShadowCalls':[t,b2],'removedOnlyOneSource':True,'sharedDisabled':[types(p['fallback']),types(q['fallback'])],'missingAtlas':[types(p['missing']),types(q['missing'])],'bossArtRealPathAndOrderIntact':True,'pairedMechanicsRows':len(p['steps'])+len(p['history']),'sameLaneTooCloseHeadCoverageUnchanged':2,'nativeBossRangeHeadCoverage':0,'damage':[p['normal'][0]['loss'],p['special'][0]['loss'],p['playerHit'][0]['loss']]}
print(json.dumps(out,indent=2))
