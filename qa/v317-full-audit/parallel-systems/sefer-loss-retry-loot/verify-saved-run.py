"""Validate preserved browser evidence against source's AFK and first-level reward rules."""
from pathlib import Path
from hashlib import sha256
import json,sys
src=Path(sys.argv[1]).read_bytes()
v=json.loads(Path(sys.argv[2]).read_text())
assert sha256(src).hexdigest()==v['sha256']
for token in [b'function afIsAfkLoss(won,isDraw){try{return !won&&!isDraw&&!(+matchStats.deployed>0)&&!(+matchStats.spells>0);',b'baseCreditGain=afkLoss?0:Math.round((isDraw?40:(win?100:40))*af329m)',b'function af326LevelReward(level){return 50*level;}',b'for(let l=2;l<=lv;l++)',b'profile.credits||0)+80+stage*2)',b'if(v.claimed[key])return {given:false,notes:[]};']:
 assert token in src,token
before,loss,retry,win=[v[k]['state'] if k in ('loss','win') else v[k] for k in ('before','loss','retryStart','win')]
l,w=v['loss']['result'],v['win']['result']
assert v['width']==740 and not v['errors']
assert l['v']=='loss' and l['stats']['deployed']==l['stats']['spells']==l['gain']['credits']==l['gain']['tp']==0
assert l['stats']['portalTaken']==39819
assert v['retryLabel'].strip()=='TEKRAR DENE' and retry['mode']=='campaign' and retry['playing']
assert before['story']['level']==loss['story']['level']==retry['story']['active']==1
assert before['credits']==loss['credits']==retry['credits']==250
assert before['book']==loss['book']==retry['book']=={'items':[],'claimed':False,'shards':0}
assert loss['ledger']==retry['ledger'] and loss['ledger']['tokens']==0 and loss['ledger']['losses']==1
assert loss['story']['history']==retry['story']['history']
assert w['v']=='win' and w['stats']['deployed']>0 and w['stats']['towerDamage']==39819 and w['gain']['levels']==1
assert win['credits']-retry['credits']==w['gain']['credits']==100+(80+2)+50*2==282
assert win['story']['level']==2 and win['story']['active']==0
assert [(x['level'],x['result']) for x in win['story']['history']]==[(1,'win'),(1,'loss')]
assert win['ledger']['tokens']==win['ledger']['wins']==win['ledger']['losses']==1
assert [x['tokens'] for x in win['ledger']['history']]==[1,0]
assert win['cups']==before['cups']==0
assert win['book']=={'items':[{'id':'H1','hero':'ruul','slot':'main','rar':'common','lv':1,'src':'storybook:1'}],'claimed':True,'shards':2}
assert len(v['reopened'])==2
for re in v['reopened']:
 for k in ['story','credits','cups','ledger','book']:assert re[k]==win[k],k
print(json.dumps({'source':v['sha256'],'width':740,'lossAFK':{'sec':l['sec'],'credits':l['gain']['credits']},'retryStage':retry['story']['active'],'win':{'sec':w['sec'],'credits':{'normal':100,'chapter':82,'accountLv2':100},'book':win['book'],'page':1},'reopened':2,'pageErrors':0},ensure_ascii=False))
