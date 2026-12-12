from pathlib import Path
import hashlib,base64,json,sys
D=Path(__file__).resolve().parent
BASE='7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(source,atlas,manifest,output):
 raw=source.read_bytes();assert sha(raw)==BASE,'wrong A07 source'
 m=json.loads(manifest.read_text());img=atlas.read_bytes();assert sha(img)==m['atlas_sha256']
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(img).decode())).replace('__BOXES__',json.dumps([x['bbox'] for x in m['frames']])).replace('__SOCKETS__',json.dumps([x['socket_estimate'] for x in m['frames']]))
 anchor="   if (type === 'afn_kok_titani' && !u._afBattleGhost)"
 edits=[('let afA02Image;',js+'\nlet afA02Image;'),('   if(battle)afBulkAtlasGet(type);',"   if(battle&&type==='afn_zincir_kiran')afA08Preload();\n   if(battle)afBulkAtlasGet(type);"),(anchor,"   if(type==='afn_zincir_kiran'){const sp=afA08Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,recovery);if(sp)return sp;}\n"+anchor)]
 for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:edits.append((a,"if(u.heroType==='afn_zincir_kiran'&&(%s)>0)u._afA08ContactAt=elapsed;"%amount+a))
 a="const old=t.absorb||0,dealt=af285Dmg(u,t,u.atk*1.14,true,'#ffe2a4');"
 edits.append((a,a+"\n  if(u.heroType==='afn_zincir_kiran'&&(dealt>0||(t.absorb||0)<old))u._afA08HookAt=elapsed;"))
 s=raw.decode()
 for a,b in edits:assert s.count(a)==1,a;s=s.replace(a,b,1)
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1,a;rev=rev.replace(b,a,1)
 assert rev.encode()==raw,'rollback mismatch'
 with output.open('xb') as f:f.write(s.encode())
 print('source',sha(raw),'candidate',sha(s.encode()),'rollback exact')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
