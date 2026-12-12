from pathlib import Path
import hashlib,base64,json,sys
D=Path(__file__).resolve().parent
BASE='433e2eea4767c9b3545e058cb6e9a85cd151f24e0f8adb3885191d10270e55c5'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(source,atlas,manifest,output):
 raw=source.read_bytes();assert sha(raw)==BASE,'wrong A10 source'
 m=json.loads(manifest.read_text());img=atlas.read_bytes();assert sha(img)==m['atlas_sha256']
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(img).decode())).replace('__BOXES__',json.dumps([x['bbox'] for x in m['frames']]))
 anchor="   if (type === 'afn_kok_titani' && !u._afBattleGhost)"
 edits=[('let afA02Image;',js+'\nlet afA02Image;'),('   if(battle)afBulkAtlasGet(type);',"   if(battle&&type==='afn_donuk_mizrakci')afA11Preload();\n   if(battle)afBulkAtlasGet(type);"),(anchor,"   if(type==='afn_donuk_mizrakci'){const sp=afA11Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,recovery);if(sp)return sp;}\n"+anchor)]
 a="function af323Launch(u,target,damage,tower){"
 edits.append((a,a+"\n  if(u.heroType==='afn_donuk_mizrakci')u._afA11LaunchAt=elapsed;"))
 a="af285Emit('scout_arrow',u,{x1:c.data.next?.x??c.x,life:this.cast});"
 edits.append((a,a+'\n    u._afA11Cast=c;'))
 for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:edits.append((a,"if(u.heroType==='afn_donuk_mizrakci'&&(%s)>0)u._afA11ContactAt=elapsed;"%amount+a))
 s=raw.decode()
 for a,b in edits:assert s.count(a)==1,a;s=s.replace(a,b,1)
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1,a;rev=rev.replace(b,a,1)
 assert rev.encode()==raw,'rollback mismatch'
 with output.open('xb') as f:f.write(s.encode())
 print('source',sha(raw),'candidate',sha(s.encode()),'rollback exact')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
