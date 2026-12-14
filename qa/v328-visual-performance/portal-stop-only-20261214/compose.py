from pathlib import Path
import hashlib,re,sys,subprocess
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='26f00f9ae2f724be2ab19b8df27ed3de324e8d6a48a4d035bf8459ad4561e9aa'
OLD='function af305Line(u){const l=Math.max(0,Math.min(2,u&&Number.isInteger(u.lane)?u.lane:1));return u&&u.team===\'ally\'?1-AF305_PORTAL_LINE[l]:AF305_PORTAL_LINE[l];}'
NEW='''// V328 stop-only pilot: keep deployment unchanged; use the existing perspective plus clearance.
function af328StopEnabled(){return gameMode!=='echo'&&!afpGuildRun()&&!(gameMode==='boss'&&window.__AFPColossusPvEContext?.active);}
function af305Line(u){const l=Math.max(0,Math.min(2,u&&Number.isInteger(u.lane)?u.lane:1));const p=AF305_PORTAL_LINE[l]+(af328StopEnabled()?.015:0);return u&&u.team==='ally'?1-p:p;}
function af328StopClamp(u,x){
  if(!af328StopEnabled()||!u||!Number.isFinite(x)||!Number.isInteger(u.lane)||u.lane<0||u.lane>2||(u.team!=='ally'&&u.team!=='enemy')||u.isBoss||u.enemyType==='boss'||u._af205Boss||u._afp263Boss||u._afp177CaptiveBy)return x;
  const ally=u.team==='ally';if((ally?enemyHP:allyTowerHP)[u.lane]<=0)return x;
  const stop=af305Line(u);return ally?Math.min(x,stop):Math.max(x,stop);
}
function af328StopClampUnits(){if(!af328StopEnabled())return;for(const u of units)if(u&&u.hp>0)u.x=af328StopClamp(u,u.x);}'''
EDITS=[(OLD,NEW),
('let next=Math.max(.025,Math.min(.965,u.x+delta));','let next=af328StopClamp(u,Math.max(.025,Math.min(.965,u.x+delta)));'),
('const oldX=u.x;u.x=next;','const oldX=u.x;u.x=af328StopClamp(u,next);'),
('  const line=af305Line(u),d=line-u.x;if(Math.abs(d)<.0008)', '  u.x=af328StopClamp(u,u.x);\n  const line=af305Line(u),d=line-u.x;if(Math.abs(d)<.0008)'),
('  const atPortalLine=attackingEnemyPortal?u.x>=.895:u.x<=.105;','  const line=af305Line(u),atPortalLine=af328StopEnabled()?(attackingEnemyPortal?u.x>=line-1e-6:u.x<=line+1e-6):(attackingEnemyPortal?u.x>=.895:u.x<=.105);'),
('  units.sort((a,b)=>a.x-b.x);','  af328StopClampUnits();\n  units.sort((a,b)=>a.x-b.x);'),
('elapsed+=dt;afp177Step(dt);afp179Step(dt);af264Step();af285Step(dt);enemyClock+=dt;','elapsed+=dt;afp177Step(dt);afp179Step(dt);af264Step();af285Step(dt);af328StopClampUnits();enemyClock+=dt;'),
('  // Normalize animation intensity against expected travel distance.','  af328StopClampUnits();\n  // Normalize animation intensity against expected travel distance.')]
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE
 s=raw.decode();out=s
 for a,b in EDITS:
  assert out.count(a)==1,a;out=out.replace(a,b,1)
 rev=out
 for a,b in reversed(EDITS):
  assert rev.count(b)==1,b;rev=rev.replace(b,a,1)
 assert rev==s
 out=out.encode();p=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(p,v,re.I|re.S)) for v in (raw,out)];assert len(a)==len(b)==116
 changes=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changes==[33],changes
 subprocess.run(['node','--check'],input=b[33][1],check=True)
 with open(sys.argv[2],'xb') as f:f.write(out)
 print(sha(out),len(out),changes,'reverse PASS')
