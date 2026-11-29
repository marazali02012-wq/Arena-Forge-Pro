#!/usr/bin/env python3
"""M01 only: attack readability and Yan Yana visual timing. No combat coefficients altered."""
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'app/src/main/assets/www/index.html'
s=p.read_bytes()
if b'/* AF310_M01_ANIMATION */' in s:
    print('M01 already applied');sys.exit(0)
a=b'''function af285PoseEnv(u,env){
  const P=af285PoseOf(u);
  if(!P){
    if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt){
      const phase=Math.max(0,Math.min(1,(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)));
      env.dbg={tau:-1+.99*phase};
      env.eng=true;
    }
    return;
  }'''
b=b'''function af285PoseEnv(u,env){
  const P=af285PoseOf(u);
  if(!P){
    const m01=u.heroType==='af37_kilicli_asker'&&!env.stun;
    const assistAge=elapsed-u._af310M01AssistAt;
    if(m01&&u.hp>0&&assistAge>=0&&assistAge<.26){
      env.dbg={tau:assistAge/.26};env.eng=true;env.lunge=0;return;
    }
    if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt){
      const phase=Math.max(0,Math.min(1,(elapsed-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt)));
      const motion=m01?phase*phase*(3-2*phase):phase;
      env.dbg={tau:-1+.99*motion};
      if(m01)env.lunge=Math.min(env.lunge||0,.12);
      env.eng=true;
    }
    return;
  }'''
if s.count(a)!=1:raise SystemExit('M01 pose anchor mismatch')
s=s.replace(a,b,1)
i=s.index(b'AF285_DEFS.af37_kilicli_asker={')
j=s.index(b'\nfor(const type of Object.keys(AF285_DEFS))',i)
d=s[i:j]
def replace(d,a,b):
    if d.count(a)!=1:raise SystemExit('M01 ability anchor mismatch: '+str(a))
    return d.replace(a,b,1)
d=replace(d,b"  plan(u){",b'''  /* AF310_M01_ANIMATION */
  pose(s,p){
    if(s===AF285_WIND)return {tau:-1+.45*p};
    if(s===AF285_CAST)return {tau:p<=.85?-.55+.55*p/.85:.25*(p-.85)/.15};
    return {tau:.25+.75*p};
  },
  plan(u){''')
d=replace(d,b"af285Emit('bone_wall',u,{x0:t.x,life:.28});",b"af285Emit('af310_m01_cut',u,{x0:t.x,life:.24,a:0});")
d=replace(d,b"      p.attackAnim=.2;",b"      p.attackAnim=.2;\n      if(p.heroType==='af37_kilicli_asker')p._af310M01AssistAt=elapsed;")
d=replace(d,b"af285Emit('bone_wall',u,{x0:t.x,life:.30});",b"af285Emit(p.heroType==='af37_kilicli_asker'?'af310_m01_cut':'bone_wall',u,{x0:t.x,life:.24,a:1});")
fx=b'''/* M01 only: two visible, mirrored diagonal strikes at the real target.
   No new hit, displacement, damage or timing is introduced. */
AF285_VFX.af310_m01_cut=function(f,p){
  const at=af285At(f.lane,f.x0),dir=f.team==='ally'?1:-1;
  const q=at.px,sign=f.a===1?-1:1,alpha=Math.max(0,1-p);
  ctx.save();ctx.translate(at.x,at.y-q*.47);ctx.scale(dir,sign);
  ctx.lineCap='round';
  ctx.globalAlpha=.72*alpha;ctx.strokeStyle='#d9a65b';ctx.lineWidth=Math.max(2,q*.095);
  ctx.beginPath();ctx.moveTo(-q*.30,-q*.37);ctx.quadraticCurveTo(q*.20,-q*.10,q*.32,q*.34);ctx.stroke();
  ctx.globalAlpha=.95*alpha;ctx.strokeStyle='#fff3d0';ctx.lineWidth=Math.max(1,q*.037);
  ctx.beginPath();ctx.moveTo(-q*.30,-q*.37);ctx.quadraticCurveTo(q*.20,-q*.10,q*.32,q*.34);ctx.stroke();
  ctx.restore();
};
'''
s=s[:i]+fx+d+s[j:]
p.write_bytes(s)
print('M01 visual patch applied; Yan Yana damage and timing preserved')
