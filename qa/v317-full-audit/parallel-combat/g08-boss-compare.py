import json,sys
d=json.load(open(sys.argv[1]))
assert d['sha']=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777' and not d['errors']
assert {r['width'] for r in d['rows']}=={740,800}
out={}
for r in d['rows']:
 n=r['k0']; rows=r['steps']; death=rows[n];before=rows[n-1]
 assert before['live'] and before['bodyDraw']==1 and before['hp']==130
 assert death['graveExempt'] and death['hp']==0 and len(death['fallen'])==1
 assert death['fallen'][0][:3]==[False,'golem','boss.ancient_giant']
 assert all(x['hp']==0 and not x['live'] and x['bodyDraw']==0 and x['playing'] and not x['paused'] and not x['err'] for x in rows[n:])
 idx=next(i for i in range(n,len(rows)) if not rows[i]['fallen'])
 assert all(len(x['fallen'])==1 for x in rows[n:idx]) and not any(x['fallen'] for x in rows[idx:])
 tm=round(rows[idx]['elapsed']-death['elapsed'],2); assert tm==1.55 or tm==1.6
 hit=r['playerHit']; assert len(hit)==1 and hit[0]['dx']<hit[0]['range'] and hit[0]['loss']==130
 assert not r['results']
 out[r['width']]={'hit':hit,'freshRecordTTL':death['fallen'][0][3],'clearAfter':tm,'remainingFrames':len(rows)-idx,'normalBossHits':len(r['normal']),'specialBossHits':len(r['special']),'resultCount':len(r['results'])}
print(json.dumps(out,indent=2))
