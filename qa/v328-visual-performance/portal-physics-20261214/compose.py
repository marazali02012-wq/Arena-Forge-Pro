from pathlib import Path
import hashlib, re, subprocess, sys, os
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='26f00f9ae2f724be2ab19b8df27ed3de324e8d6a48a4d035bf8459ad4561e9aa'
# Fixed normalized world coordinates; no viewport, art-loading or DOM dependence in simulation.
# Shared portal art has the same perspective template; mouth is just outside the existing attack stop.
HELPER='''// Shared camera-perspective portal mouths, in normalized world X.
// Art is rendered at laneX(x)=W*(.08+.84*x); no visible guides are drawn.
const AF328_PORTAL_MOUTH=Object.freeze([.103,.075,.047]);
function af328UsesPortalGeometry(){
  // Echo is an open-exit field; guild and Colossus have separate boss objectives.
  return gameMode!=='echo'&&!afpGuildRun()&&!(gameMode==='boss'&&window.__AFPColossusPvEContext?.active);
}
function af328PortalFloor(lane,team,legacy=.035){
  if(!af328UsesPortalGeometry()||!Number.isInteger(lane)||lane<0||lane>2)return legacy;
  return Math.max(legacy,AF328_PORTAL_MOUTH[lane]);
}
function af328PortalClamp(u,x){
  if(!u||!Number.isFinite(x)||!Number.isInteger(u.lane)||u.lane<0||u.lane>2||(u.team!=='ally'&&u.team!=='enemy')||!af328UsesPortalGeometry())return x;
  // Captive units and fixed special bosses keep their authored placement.
  if(u._afp177CaptiveBy||u.isBoss||u.enemyType==='boss'||u._af205Boss||u._afp263Boss)return x;
  const l=u.lane,m=AF328_PORTAL_MOUTH[l],a=AF305_PORTAL_LINE[l],ally=u.team==='ally';
  const lo=allyTowerHP[l]>0?(ally?m:a):-Infinity;
  const hi=enemyHP[l]>0?1-(ally?a:m):Infinity;
  return Math.max(lo,Math.min(hi,x));
}
function af328PortalClampUnits(){if(!af328UsesPortalGeometry())return;for(const u of units)if(u&&u.hp>0)u.x=af328PortalClamp(u,u.x);}
'''
def compose(raw):
 assert sha(raw)==BASE
 s=raw.decode('utf8'); edits=[]
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:140],s.count(a));s=s.replace(a,b,1);edits.append((a,b))
 def fn(name, changes):
  i=s.index('function '+name+'(');j=s.index('\n}',i)+2
  old=s[i:j];new=old
  for a,b in changes:
   assert new.count(a)==1,(name,a,new.count(a));new=new.replace(a,b,1)
  sub(old,new)
 sub('const AF305_PORTAL_LINE=[.1207,.0925,.0646];','const AF305_PORTAL_LINE=[.1207,.0925,.0646];\n'+HELPER)
 fn('af265DeployLimit', [('return Math.max(.08,Math.min(.52,foe-.075,max));','return Math.max(af328PortalFloor(lane,team,.08),Math.min(.52,foe-.075,max));')])
 fn('findHeroicDeploymentX', [('const desired=Math.max(.035,Math.min(limit,requested));','const floor=af328PortalFloor(lane,team),desired=Math.max(floor,Math.min(limit,requested));'),('for(let candidate=.035;','for(let candidate=floor;')])
 fn('af350EmergencyAllyDeploymentX',[('const desired=Math.max(.035,Math.min(limit,Number.isFinite(requestedX)?requestedX:profile.defaultX));','const floor=af328PortalFloor(lane,\'ally\'),desired=Math.max(floor,Math.min(limit,Number.isFinite(requestedX)?requestedX:profile.defaultX));'),('for(let x=.035;','for(let x=floor;'),('if(x<=limit+.001)candidates.push(x);','if(x>=af328PortalFloor(lane,\'ally\',.02)&&x<=limit+.001)candidates.push(x);'),('candidates[0]||.035','candidates[0]||floor')])
 fn('af214LanePlacement',[('const minimum=.035,','const minimum=af328PortalFloor(lane,team),'),('q0=.005-minOff;','pad=af328PortalFloor(lane,team,.005),padEnd=Math.max(.12,pad+maxOff-minOff),q0=pad-minOff;'),('Math.max(.005,Math.min(.12,q+o))','Math.max(pad,Math.min(padEnd,q+o))'),('Math.min(.12-maxOff,.1)','Math.min(padEnd-maxOff,Math.max(.1,pad-minOff))'),('Math.max(.005,Math.min(.12,bq+o))','Math.max(pad,Math.min(padEnd,bq+o))')])
 fn('findEnemySpawnX',[('for(const x of candidates){','const edge=1-af328PortalFloor(lane,\'enemy\',.008);\n  for(const raw of candidates){\n    const x=liveQueen?Math.min(edge,raw):raw-(.992-edge);')])
 fn('findAllySpawnX',[('const cap=Math.max(.02,Math.min(.82,furthest-.065));','const floor=af328PortalFloor(lane,\'ally\',.02),cap=Math.max(floor,Math.min(.82,furthest-.065));'),('for(let x=.055;','for(let x=Math.max(.055,floor);'),('candidates.push(.02);','candidates.push(floor);')])
 sub('units.push({team,lane,x:.02,hp:52','units.push({team,lane,x:af328PortalFloor(lane,team,.02),hp:52')
 sub("units.push({team:'ally',lane,x:.02,hp:stats.hp","units.push({team:'ally',lane,x:af328PortalFloor(lane,'ally',.02),hp:stats.hp")
 fn('af327FreePost',[('const lo=team===\'ally\'?.035:.70,hi=team===\'ally\'?.30:.965;','const lo=team===\'ally\'?af328PortalFloor(lane,team):.70,hi=team===\'ally\'?.30:1-af328PortalFloor(lane,team);')])
 # Preserve the original clone fallback spacing, and use one common resolver for the preview and actual normal deployment.
 fn('af350EmergencyAllyFormationBase',[('const bases=[.068,.056,.044,.032,.020,.008],offsets=[.012,-.003,-.003];','const floor=af328PortalFloor(lane,\'ally\',.005),shift=floor-.005,bases=[.068,.056,.044,.032,.020,.008].map(x=>x+shift),offsets=[.012,-.003,-.003];')])
 fn('afBattleGhostXs', [('const desired=Math.max(.035,Math.min(limit,requestedX-.012));','const floor=af328PortalFloor(lane,\'ally\'),desired=Math.max(floor,Math.min(limit,requestedX-.012));'),('for(let a=.035;','for(let a=floor;'),('x>=.035&&x<=limit','x>=floor&&x<=limit'),('return emergency?[Math.min(.08,anchor+.012),Math.max(.005,anchor-.003),Math.max(.005,anchor-.003)]:[Math.min(limit,anchor+.012),Math.max(.035,anchor-.003),Math.max(.035,anchor-.003)];','const pad=af328PortalFloor(lane,\'ally\',.005);\n  return emergency?[Math.min(pad+.075,anchor+.012),Math.max(pad,anchor-.003),Math.max(pad,anchor-.003)]:[Math.min(limit,anchor+.012),Math.max(floor,anchor-.003),Math.max(floor,anchor-.003)];')])
 # Preserve actual clone deployment rule; only move the rear pad and scan start forward.
 a=s.index('     const enemies=units.filter(u=>u.team===\'enemy\'&&u.lane===cmd.lane&&u.hp>0);',s.index('function af330ApplyAllyPlay('));b=s.index('\n   }\n   const created=[];',a)
 old=s[a:b];new=old
 for x,y in [
  ('limit=Math.max(.08,','floor=af328PortalFloor(cmd.lane,\'ally\'),limit=Math.max(af328PortalFloor(cmd.lane,\'ally\',.08),'),
  ('Math.max(.035,Math.min(limit,cmd.x-.012))','Math.max(floor,Math.min(limit,cmd.x-.012))'),
  ('for(let a=.035;','for(let a=af328PortalFloor(cmd.lane,\'ally\',.035);'),
  ('x>=.035&&x<=limit','x>=floor&&x<=limit'),
  ('Math.min(.08,anchor+.012)','Math.min(af328PortalFloor(cmd.lane,\'ally\',.005)+.075,anchor+.012)'),
  ('Math.max(.005,anchor-.003)','Math.max(af328PortalFloor(cmd.lane,\'ally\',.005),anchor-.003)'),
  ('Math.max(.035,anchor-.003)','Math.max(floor,anchor-.003)')]:
  assert x in new,x;new=new.replace(x,y)
 sub(old,new)
 # The existing stop is retained. Avoid crossing it and then walking back while striking.
 fn('moveUnitWithSpacing',[('let next=Math.max(.025,Math.min(.965,u.x+delta));','let next=af328PortalClamp(u,Math.max(.025,Math.min(.965,u.x+delta)));'),('const oldX=u.x;u.x=next;','const oldX=u.x;u.x=af328PortalClamp(u,next);')])
 fn('af305HoldLine',[('const line=af305Line(u),d=line-u.x;','u.x=af328PortalClamp(u,u.x);\n  const line=af305Line(u),d=line-u.x;')])
 # Preserve fixed boss, Echo march-out, and guild objectives; clamp ordinary direct dash/knockback paths at tick boundaries.
 sub('  units.sort((a,b)=>a.x-b.x);','  af328PortalClampUnits();\n  units.sort((a,b)=>a.x-b.x);')
 sub('elapsed+=dt;afp177Step(dt);afp179Step(dt);af264Step();af285Step(dt);enemyClock+=dt;','elapsed+=dt;afp177Step(dt);afp179Step(dt);af264Step();af285Step(dt);af328PortalClampUnits();enemyClock+=dt;')
 sub('  // Normalize animation intensity against expected travel distance.','  af328PortalClampUnits();\n  // Normalize animation intensity against expected travel distance.')
 # Clamp initial position before spawn events. For unrelated modes the helper returns the original x.
 sub('function af264Start(u,desiredX){\n  if(u._af264Born)return;','function af264Start(u,desiredX){\n  u.x=af328PortalClamp(u,u.x);\n  if(u._af264Born)return;')
 # Make portal area splash follow the same lane stop (otherwise upper lane becomes unreachable).
 fn('af334TryAreaPortalSplash',[('const atPortalLine=attackingEnemyPortal?u.x>=.895:u.x<=.105;','const line=af305Line(u),atPortalLine=af328UsesPortalGeometry()?(attackingEnemyPortal?u.x>=line-1e-6:u.x<=line+1e-6):(attackingEnemyPortal?u.x>=.895:u.x<=.105);')])
 # exact rollback for all edits (including nested functions) using reverse order
 reverse=s
 for a,b in reversed(edits):
  assert reverse.count(b)==1,b[:120];reverse=reverse.replace(b,a,1)
 assert reverse.encode()==raw
 return s.encode(),len(edits)
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();out,n=compose(raw)
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in (raw,out)];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 print(sha(out),len(out),n,changed,'exact reverse')
