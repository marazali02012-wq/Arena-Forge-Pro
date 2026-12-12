from pathlib import Path
import hashlib,base64,json,sys
D=Path(__file__).resolve().parent
BASE='038e12d08c865cf2885186336f5c85e32bc3d85b421dab33f82f9004beaba1e9'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(source,atlas,manifest,output):
 raw=source.read_bytes();assert sha(raw)==BASE,'wrong A08 source'
 m=json.loads(manifest.read_text());img=atlas.read_bytes();assert sha(img)==m['atlas_sha256']
 js=(D/'draw.js').read_text().replace('__ATLAS__',json.dumps('data:image/png;base64,'+base64.b64encode(img).decode())).replace('__BOXES__',json.dumps([x['bbox'] for x in m['frames']])).replace('__SOCKETS__',json.dumps([x['socket_estimate'] for x in m['frames']]))
 anchor="   if (type === 'afn_kok_titani' && !u._afBattleGhost)"
 edits=[('let afA02Image;',js+'\nlet afA02Image;'),('   if(battle)afBulkAtlasGet(type);',"   if(battle&&type==='afn_kirik_kuklaci')afA09Preload();\n   if(battle)afBulkAtlasGet(type);"),(anchor,"   if(type==='afn_kirik_kuklaci'){const sp=afA09Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,recovery);if(sp)return sp;}\n"+anchor)]
 for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:edits.append((a,"if(u.heroType==='afn_kirik_kuklaci'&&(%s)>0)u._afA09ContactAt=elapsed;"%amount+a))
 # Anchor existing braided visual effects to current rendered controller; fallback to stock if not drawn.
 for a,b in [
  ("A=[a.x+d*s*(.12+wx*.22),a.y-s*(.53+wy*.23)],B=", "A=(u._afA09Socket?.t===elapsed&&u._afA09Socket.lane===u.lane)?u._afA09Socket.xy:[a.x+d*s*(.12+wx*.22),a.y-s*(.53+wy*.23)],B="),
  ("A=[a.x+af285Dir(u)*a.px*(.19+x*.22),a.y-a.px*(.60+y*.27)],B=", "A=(u._afA09Socket?.t===elapsed&&u._afA09Socket.lane===u.lane)?u._afA09Socket.xy:[a.x+af285Dir(u)*a.px*(.19+x*.22),a.y-a.px*(.60+y*.27)],B=")]:edits.append((a,b))
 s=raw.decode()
 for a,b in edits:assert s.count(a)==1,a;s=s.replace(a,b,1)
 rev=s
 for a,b in reversed(edits):assert rev.count(b)==1,a;rev=rev.replace(b,a,1)
 assert rev.encode()==raw,'rollback mismatch'
 with output.open('xb') as f:f.write(s.encode())
 print('source',sha(raw),'candidate',sha(s.encode()),'rollback exact')
if __name__=='__main__':build(*map(Path,sys.argv[1:]))
