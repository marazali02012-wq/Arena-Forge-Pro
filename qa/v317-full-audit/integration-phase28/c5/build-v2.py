from pathlib import Path
import hashlib,json,subprocess,sys
BASE='6ec31c85fd72f0c58fc0f39496b8579ef410ca75b0a7e36771b471fcfd0b1ac1'
OLD='''function af34034MeleeFlankOffset(u,px){
  if(!u)return 0;
  let offset=0;
  if(u._afTower===1&&u._afEng===1&&Number.isFinite(u._afPortalSlot)&&u._afPortalSlot>0&&!u._afMeleeFlankSide){
    offset+=((u._afPortalSlot%2)?-Math.ceil(u._afPortalSlot/2):u._afPortalSlot/2)*Math.min(px*.3,H*.03); // v3.60.305: 8 yuva üst/alt sırayla (v304 bandına sıkışır)
  }else if(u._afMeleeFlankSide){
    const blend=Math.max(0,Math.min(1,+u._afMeleeFlankBlend||0));
    // v3.40.44: up to four staggered side bands each side of the lane center.
    offset+=u._afMeleeFlankSide*Math.min(px*.22,H*.018)*blend;
  }
  // v3.78.41: generic crowd bypass has its own temporary side offset. It also
  // works when a lane has no enemy target (e.g. a queue behind a portal attacker).
  if(u._afCrowdPassActive===1&&Number.isFinite(u._afCrowdPassSide)){
    const cb=Math.max(0,Math.min(1,+u._afCrowdPassBlend||0));
    offset+=u._afCrowdPassSide*Math.min(px*.34,H*.028)*cb;
  }
  return offset;
}'''.encode('utf-8')
NEW='''const afC5FlankVisual=new WeakMap();
function af34034MeleeFlankOffset(u,px){
  if(!u)return 0;
  // Smooth the three logical coefficients, not the pixel offset. All same-tick
  // consumers share the pose but may use different px (body, depth, grave).
  let portal=0,flank=0,crowd=0;
  if(u._afTower===1&&u._afEng===1&&Number.isFinite(u._afPortalSlot)&&u._afPortalSlot>0&&!u._afMeleeFlankSide){
    portal=(u._afPortalSlot%2)?-Math.ceil(u._afPortalSlot/2):u._afPortalSlot/2;
  }else if(u._afMeleeFlankSide){
    flank=u._afMeleeFlankSide*Math.max(0,Math.min(1,+u._afMeleeFlankBlend||0));
  }
  if(u._afCrowdPassActive===1&&Number.isFinite(u._afCrowdPassSide)){
    crowd=u._afCrowdPassSide*Math.max(0,Math.min(1,+u._afCrowdPassBlend||0));
  }
  const p=Math.min(px*.3,H*.03),f=Math.min(px*.22,H*.018),c=Math.min(px*.34,H*.028);
  let s=afC5FlankVisual.get(u);
  const dt=s?elapsed-s.t:Infinity;
  if(!s||dt<0||dt>.5){s={t:elapsed,p:portal,f:flank,c:crowd};afC5FlankVisual.set(u,s);}
  else if(dt>0){
    const jump=Math.abs((portal-s.p)*.3+(flank-s.f)*.22+(crowd-s.c)*.34),a=jump>.9?1:Math.min(1,dt*14);
    s.p+=(portal-s.p)*a;s.f+=(flank-s.f)*a;s.c+=(crowd-s.c)*a;s.t=elapsed;
  }
  return s.p*p+s.f*f+s.c*c;
}'''.encode('utf-8')
sha=lambda x:hashlib.sha256(x).hexdigest()
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE;assert raw.count(OLD)==1 and NEW not in raw
 new=raw.replace(OLD,NEW,1);assert new.count(NEW)==1 and new.replace(NEW,OLD,1)==raw
 out=Path(sys.argv[2]);
 with out.open('xb') as f:f.write(new)
 i=new.index(NEW);a=new.rfind(b'<script',0,i);a=new.index(b'>',a)+1;b=new.index(b'</script>',i);p=out.with_suffix('.js');p.write_bytes(new[a:b]);subprocess.run(['node','--check',str(p)],check=True);p.unlink()
 print(json.dumps({'base':BASE,'candidate':sha(new),'delta':len(new)-len(raw),'rollback':True,'syntax':True}))
