from pathlib import Path
import hashlib,base64,json,sys
D=Path(__file__).resolve().parent
BASE='a262d3ed7ff3b78cc4595ddd8bdb6f4e5bd7c21aa799358d9ea951cf7d58dfd2'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(source,atlas,manifest,output):
 raw=source.read_bytes();assert sha(raw)==BASE,'wrong A11 source'
 m=json.loads(manifest.read_text());img=atlas.read_bytes();assert sha(img)==m['atlas_sha256']
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(img).decode())).replace('__BOXES__',json.dumps([x['bbox'] for x in m['frames']]))
 anchor="   if (type === 'afn_kok_titani' && !u._afBattleGhost)"
 edits=[('let afA02Image;',js+'\nlet afA02Image;'),('   if(battle)afBulkAtlasGet(type);',"   if(battle&&type==='afn_kapi_ustasi')afA12Preload();\n   if(battle)afBulkAtlasGet(type);"),(anchor,"   if(type==='afn_kapi_ustasi'){const sp=afA12Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,recovery);if(sp)return sp;}\n"+anchor)]
 # Receipt only on successful original repair or shield application. No gameplay changes.
 for a in ['afM52Sheet.set(c,{x:c.x,lane:c.lane});','if(afM52Wall(t,Math.ceil(t.maxHp*.17),3))afM52Sheet.set(c,{x:t.x,lane:c.lane});']:
  b=(a+'\n      u._afA12Cast=c;') if a.startswith('afM52Sheet') else 'if(afM52Wall(t,Math.ceil(t.maxHp*.17),3)){afM52Sheet.set(c,{x:t.x,lane:c.lane});u._afA12Cast=c;}'
  edits.append((a,b))
 for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:edits.append((a,"if(u.heroType==='afn_kapi_ustasi'&&(%s)>0)u._afA12ContactAt=elapsed;"%amount+a))
 s=raw.decode()
 for a,b in edits:assert s.count(a)==1,a;s=s.replace(a,b,1)
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1,a;rev=rev.replace(b,a,1)
 assert rev.encode()==raw,'rollback mismatch'
 with output.open('xb') as f:f.write(s.encode())
 print('source',sha(raw),'candidate',sha(s.encode()),'rollback exact')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
