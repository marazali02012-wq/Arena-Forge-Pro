#!/usr/bin/env python3
"""Classify actual passive-gate logs only; never force or rename a renderer profile."""
import argparse, collections, json
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('trace',type=Path);a=p.parse_args()
s=json.loads(a.trace.read_text());assert not s['overflow'], "truncated observer"
events=s['events'];by=collections.defaultdict(list)
for r in events:
 if r['key']=='scoutFx':by[(r.get('role'),r.get('event'),r.get('source'))].append(r)
output=[]
for (role,ident,source),rsp in by.items():
 out={'role':role,'event':ident,'source':source,'frames':len({q['frame'] for q in rsp})}
 if out['frames']<3 or ident is None or not source:continue
 fprev={q['frame'] for q in rsp}
 realdraw=[q for q in events if q['key']=='arrowDraw' and q['event']==ident and q['source']==source and q['frame'] in fprev]
 def visible(actor):return actor and actor['bodyVisible'] and actor['health']>0 and not(actor['hidden'] or actor['captive'])
 ready=[q for q in rsp if visible(q['actor']) and q['actor']['hasPose']]
 missing=[q for q in rsp if visible(q['actor']) and not q['actor']['hasPose'] and not q['actor']['rig']['assetReady']]
 legacy=[q for q in events if q['key']=='legacyBody' and q['frame'] in {r['frame'] for r in missing} and q['uid']==source and visible(q)]
 cast=[q for q in events if q['key']=='realCast' and q['event']==ident and q['uid']==source]
 damage=[q for q in events if q['key']=='realSpecialDamage' and q['uid']==source and rsp[0]['t']<=q['t']<=rsp[-1]['t']+.4]
 frameset=lambda seq:{q['frame'] for q in seq}
 drawn=frameset(realdraw);readyf=frameset(ready);fallback=frameset(legacy)
 out.update(ready=len(readyf),readyDraws=len(readyf&drawn),naturalFallback=len(fallback),fallbackDraws=len(fallback&drawn),attestedCast=len(cast),damageEvents=damage,observedRigFailures=sum(q['rig']['assetFailed'] for q in legacy))
 if len(fallback)>=3 and not (fallback&drawn):out['candidateScenario']='visible legacy/fallback source drops rendered arrow (verify exact screenshot and authoritative same event)'
 elif len(readyf)>=3 and (readyf & drawn):out['candidateScenario']='visible ready control only; missing rig not reproduced here'
 else:out['candidateScenario']='inconclusive, no acceptance'
 output.append(out)
print(json.dumps({'ua':s['ua'],'renderModeMetadata':s['mode'],'lowGraphics':s['low'],'groups':output,
 'closure':'Observation alone cannot certify platform, valid official match, saved snapshot or mechanical equivalence; verify test context and screenshots.'},ensure_ascii=False,indent=2))
raise SystemExit(0 if output else 2)
