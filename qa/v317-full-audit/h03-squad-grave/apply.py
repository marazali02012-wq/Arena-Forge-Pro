from pathlib import Path
import hashlib,sys
i,o=map(Path,sys.argv[1:3]);s=i.read_bytes()
assert hashlib.sha256(s).hexdigest()=='2d6c9209c16df90cac5e84fc6b022ac8cc257455c7f77b04001efc7cb6fb3f72'
queue='fallenUnits.push({grave:true,team:u.team,lane:u.lane,x:u.x,_af310VisualDX:'
tx='units:list,shellShots,projectiles,abilityFx,af285Fx:af285NetFx()'
rx='    units=mirrored;'
edits=[
 (queue,queue.replace('grave:true,','grave:true,af310DeathId:u.heroType&&window.__AFPOnlineContext?.authority?af330Uid(u):0,')),
 (tx,tx+''',graves:fallenUnits.filter(f=>f.grave&&f.af310DeathId&&f.life>0&&f.heroType&&HERO_INFO[f.heroType]).slice(-40)
      .map(f=>({id:f.af310DeathId,type:f.heroType,team:f.team,lane:f.lane,x:f.x,dx:f._af310VisualDX||0,y:f.graveYOffset||0,life:f.life}))'''),
 (rx,rx+'''
    // These are short-lived, read-only render markers. Unit disappearance is not a death signal.
    if(Array.isArray(snapshot.graves)){
      const marks=[],seen=new Set();
      const delay=Number.isFinite(snapshot.elapsed)?Math.max(0,elapsed-snapshot.elapsed):0;
      for(const f of snapshot.graves.slice(0,40)){
        if(!f||!Number.isSafeInteger(f.id)||f.id<1||f.id>100000000||seen.has(f.id)||
          !['ally','enemy'].includes(f.team)||!Number.isInteger(f.lane)||f.lane<0||f.lane>2||
          !Number.isFinite(f.x)||f.x<0||f.x>1||!Number.isFinite(f.life)||f.life<=delay||f.life>2.45||
          typeof f.type!=='string'||!Object.prototype.hasOwnProperty.call(HERO_INFO,f.type))continue;
        const team=f.team==='ally'?'enemy':'ally';
        if(units.some(u=>u.uid===f.id&&u.team===team&&u.hp>0))continue;
        seen.add(f.id);
        const ref=af320Resolve({heroType:f.type,team,isRoster:true});
        marks.push({grave:true,af310DeathId:f.id,team,lane:f.lane,x:1-f.x,
          _af310VisualDX:-clamp(f.dx,-.15,.15),graveYOffset:clamp(f.y,-30,30),
          life:f.life-delay,max:2.45,heroType:f.type,graveId:f.type,ref});
      }
      fallenUnits=fallenUnits.filter(f=>!f.grave).concat(marks);
    }
''')]
b=s
for a,c in edits:
 assert b.count(a.encode())==1,a
 b=b.replace(a.encode(),c.encode(),1)
r=b
for a,c in reversed(edits):
 assert r.count(c.encode())==1
 r=r.replace(c.encode(),a.encode(),1)
assert r==s
o.write_bytes(b)
print(hashlib.sha256(b).hexdigest())
