#!/usr/bin/env python3
"""Donduran Ok: bow preparation and one visual projectile. No damage changes."""
from pathlib import Path
import hashlib,sys
a,b=map(Path,sys.argv[1:]); orig=a.read_bytes()
assert hashlib.sha256(orig).hexdigest()=='a1bd2584b2ec7717dd348fb8f388a708b2b64484d1e1b3dd0f5c899a48c172bc'
s=orig.decode();rev=[]
def edit(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new,1);rev.append((new,old))
edit("  P.wt[W_]=thr*Hs;",'''  P.wt[W_]=thr*Hs;
  const m03=K.name==='af37_orman_okcu'&&!env.dead&&!env.stun?env.m03Draw||0:0;
  P.m03Draw=m03;
  if(m03){
    P.ry+=Hs*.023*m03;
    P.ch-=f*D2R*5*m03;
    P.hd+=f*D2R*2*m03;
    P.fa[O_]-=f*D2R*7*m03;
  }''')
edit("  const P=af285PoseOf(u);\n  if(u.heroType==='af37_agir_zirhli'&&P",'''  const P=af285PoseOf(u);
  if(u.heroType==='af37_orman_okcu'&&P&&!env.stun&&!u._afBattleGhost){
    const ease=x=>x*x*(3-2*x);
    if(P.s===AF285_WIND){
      env.m03Draw=ease(P.p);
      env.dbg={tau:-1+.975*ease(P.p)};env.eng=true;env.lunge=0;return;
    }
    if(P.s===AF285_CAST){
      env.m03Draw=1-ease(Math.min(1,P.p*3));
      env.dbg={tau:Math.min(1,.075+P.p*1.2)};env.eng=true;env.lunge=0;return;
    }
  }
  if(u.heroType==='af37_agir_zirhli'&&P''')
edit("""AF285_DEFS.af37_orman_okcu={
  group:7,role:'menzilli',status:'eklendi',name:'Donduran Ok',icon:'🏹',
  cd:5.2,first:1.3,wind:.27,cast:.35,rec:.20,retarget:true,sfx:['hit','bow'],
  desc:'Düşmana uzaktan buzlu ok gönderir. İsabet hedefin canını düşürür ve hareketini yavaşlatır.',
  plan(u){const t=af285Front(u,.28)[0];return t?{t}:null;},
  onCast(u,c){af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});},""","""const afM03Arrows=new WeakMap();
AF285_DEFS.af37_orman_okcu={
  group:7,role:'menzilli',status:'eklendi',name:'Donduran Ok',icon:'🏹',
  cd:5.2,first:1.3,wind:.27,cast:.35,rec:.20,retarget:true,sfx:['hit','bow'],
  desc:'Düşmana uzaktan buzlu ok gönderir. İsabet hedefin canını düşürür ve hareketini yavaşlatır.',
  plan(u){const t=af285Front(u,.28)[0];return t?{t}:null;},
  onCast(u,c){
    const f=af285Emit('scout_arrow',u,{x1:c.x,life:this.cast});
    afM03Arrows.set(f,{u,c,start:null,last:null});
  },""")
edit('/* ===== v2.98 SPRITE YETENEK EFEKTLERİ =====','''/* M03: draw only the local live Donduran Ok event, not the removed shared scout-arrow effect. */
const afM03PreviousArrowDraw=AF285_VFX.scout_arrow;
AF285_VFX.scout_arrow=function(f,p){
  const o=afM03Arrows.get(f);
  if(!o)return afM03PreviousArrowDraw?.(f,p);
  const {u,c}=o,t=c.t;
  if(!u||u.hp<=0||!units.includes(u)||u._af285C!==c||c.done||elapsed>=c.hitAt||
     !t||t.hp<=0||!units.includes(t)||t.team===u.team||t.lane!==f.lane)return;
  if(!o.start){
    const sv=af285Pos(u),st=u._af321;
    const from=st?.K&&st?.V?AF321.muzzlePoint(st.K,st.M,st.V):[sv.x+af285Dir(u)*sv.px*.2,sv.y-sv.top*.6];
    if(!from.every(Number.isFinite))return;
    o.start=[from[0],from[1],sv.px];
  }
  const v=af285Pos(t), [x0,y0,px]=o.start, x1=v.x,y1=v.y-v.top*.55;
  const q=Math.max(0,Math.min(.999,(elapsed-f.t0)/Math.max(.01,c.hitAt-f.t0)));
  const x=x0+(x1-x0)*q, y=y0+(y1-y0)*q-Math.sin(Math.PI*q)*Math.min(6,px*.14);
  const d=Math.atan2(y1-y0,x1-x0), length=Math.max(8,Math.min(15,px*.37));
  o.last={x,y,x0,y0,x1,y1,q,length,lane:t.lane};
  ctx.save();ctx.translate(x,y);ctx.rotate(d);ctx.globalAlpha*=.9;
  ctx.fillStyle='#205066';ctx.beginPath();ctx.moveTo(1,0);ctx.lineTo(-length*.39,-3.2);ctx.lineTo(-length*.39,-1.45);ctx.lineTo(-length,-1.1);ctx.lineTo(-length,1.1);ctx.lineTo(-length*.39,1.45);ctx.lineTo(-length*.39,3.2);ctx.closePath();ctx.fill();
  ctx.fillStyle='#b4efff';ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(-length*.42,-2.2);ctx.lineTo(-length*.35,0);ctx.lineTo(-length*.42,2.2);ctx.closePath();ctx.fill();
  ctx.fillStyle='#66c9e4';ctx.fillRect(-length*.9,-.52,length*.6,1.04);
  ctx.restore();
};
 /* ===== v2.98 SPRITE YETENEK EFEKTLERİ =====''')
back=s
for n,o in reversed(rev):
 assert back.count(n)==1;back=back.replace(n,o,1)
assert back.encode()==orig
b.write_bytes(s.encode())
print(hashlib.sha256(b.read_bytes()).hexdigest())
