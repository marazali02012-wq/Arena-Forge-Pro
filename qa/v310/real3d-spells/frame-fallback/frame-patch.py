from pathlib import Path
import sys
src, out = map(Path, sys.argv[1:3])
reverse='--reverse' in sys.argv[3:]
changes=[]
changes.append((
'function afV310RealSpellsBegin(){afV310RealSpellFrame=false;afV310RealEmberDraws=0;}',
'''// Only Canvas primitives actually hidden by a successful mesh get a rollback callback.
const afV310RealUnderlays=[];
function afV310RealHold(draw){afV310RealUnderlays.push(draw);}
function afV310RealSpellsBegin(){afV310RealUnderlays.length=0;afV310RealSpellFrame=false;afV310RealEmberDraws=0;}'''))
changes.append(('''function afV310RealSpellsComposite(){
 const s=afV310RealSpellSurface;if(!afV310RealSpellFrame||!s||s.lost())return;
 ctx.save();
 try{ctx.globalAlpha=1;ctx.drawImage(s.canvas,0,0,W,H);}catch(_){afV310RealSpellSurface=null;}
 finally{ctx.restore();}
}''','''function afV310RealSpellsComposite(){
 const s=afV310RealSpellSurface;let committed=false;
 if(afV310RealSpellFrame&&s&&!s.lost()){
  ctx.save();
  try{ctx.globalAlpha=1;ctx.drawImage(s.canvas,0,0,W,H);committed=!s.lost();}
  catch(_){afV310RealSpellSurface=null;}
  finally{ctx.restore();}
 }
 try{if(!committed)for(const draw of afV310RealUnderlays)draw();}
 finally{afV310RealUnderlays.length=0;}
}'''))
changes.append(('''     if(!f._realMeteorHere)paint(ctx,s.img,s.fw,s.fh,frame,x+(blue?1:-1)*fall*.20,y-fall,height,height,.5,s.ground?.[frame]??.78,!blue,s.blend,1);''','''     const flight=()=>paint(ctx,s.img,s.fw,s.fh,frame,x+(blue?1:-1)*fall*.20,y-fall,height,height,.5,s.ground?.[frame]??.78,!blue,s.blend,1);
     if(f._realMeteorHere)afV310RealHold(flight);else flight();'''))
changes.append(('''  if((u._af327BuffUntil||0)>now&&!afV310RealEmberDraw(u,v,now))af327Ring(cx,v.y+2,v.px*.44,v.px*.14,u._af327BuffColor||'#ffcf62',.5+.3*Math.sin(now*7),2);''','''  if((u._af327BuffUntil||0)>now){
   const ring=()=>af327Ring(cx,v.y+2,v.px*.44,v.px*.14,u._af327BuffColor||'#ffcf62',.5+.3*Math.sin(now*7),2);
   if(afV310RealEmberDraw(u,v,now))afV310RealHold(ring);else ring();
  }'''))
changes.append(('''   f._afxTravelDrawn=hammer||AFX.travel(f,tp)||realMeteor;
   if(f._afxTravelDrawn)continue;''','''   f._afxTravelDrawn=hammer||AFX.travel(f,tp)||realMeteor;
   if(f._afxTravelDrawn){
    if(hammer)afV310RealHold(()=>{
     if(!AFX.travel(f,tp))af327Glow(sx+(cx-sx)*tp,sy+(cy-sy)*tp,px*.3,col,1);
    });
    // Atlas unavailable: the original aim + simple meteor must remain available too.
    if(realMeteor&&!f._realMeteorAtlas)afV310RealHold(()=>{
     const yy=Math.max(H*.08,cy-H*.55)+(cy-Math.max(H*.08,cy-H*.55))*tp*tp,xx=cx+(1-tp)*W*.05;
     af327Glow(xx,yy,px*.45,col,1);ctx.save();ctx.globalAlpha=.6;ctx.strokeStyle=col;ctx.lineWidth=4;
     ctx.beginPath();ctx.moveTo(xx,yy);ctx.lineTo(xx+W*.03,yy-px*1.2);ctx.stroke();ctx.restore();
     af327Ring(cx,cy+1,rr,rr*.32,col,.35+.4*tp,1.5);
    });
    continue;
   }'''))
# Keep atlas availability local (not a property of the native event).
changes[-1]=(changes[-1][0],changes[-1][1].replace(
  'f._afxTravelDrawn=hammer||AFX.travel(f,tp)||realMeteor;',
  'const drewTravel=!hammer&&AFX.travel(f,tp);\n   f._afxTravelDrawn=hammer||drewTravel||realMeteor;').replace('!f._realMeteorAtlas','!drewTravel'))
data=src.read_bytes()
for old,new in ([(b,a) for a,b in changes[::-1]] if reverse else changes):
 old,new=old.encode(),new.encode()
 if data.count(old)!=1:raise ValueError(old[:150])
 data=data.replace(old,new,1)
out.write_bytes(data)
