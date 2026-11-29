#!/usr/bin/env python3
"""M01 only: keep the ability label out of the strike silhouette."""
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'app/src/main/assets/www/index.html'
s=p.read_bytes()
if b'/* AF310_M01_CLEAR_LABEL */' in s:
    print('M01 label already applied');sys.exit(0)
a=b'''AF285_VFX.label=function(f,p){
  const def=AF285_DEFS[f.card];if(!def)return;'''
b=b'''AF285_VFX.label=function(f,p){
  const def=AF285_DEFS[f.card];if(!def)return;
  /* AF310_M01_CLEAR_LABEL: short wind-up cue, never cover a paired strike. */
  if(f.card==='af37_kilicli_asker'){
    const age=elapsed-f.t0,duration=Math.min(.30,def.wind*.85);
    if(!(age>=0&&age<duration))return;
    const group=units.filter(v=>v&&v.hp>0&&v.heroType===f.card&&v.team===f.team&&v.lane===f.lane&&Math.abs(v.x-f.x0)<.12);
    if(!group.length)return;
    const positions=group.map(af285Pos);
    const x0=positions.reduce((sum,v)=>sum+v.x,0)/positions.length;
    const size=Math.max(9,Math.min(11,H*.026)),y=Math.min(...positions.map(v=>v.y-Math.max(v.top||0,v.px||0)))-5;
    // Do not overlap upper battle HUD to force a label into a crowded lane.
    if(y-size-2<H*.15)return;
    const text=def.name.toLocaleUpperCase('tr-TR');
    ctx.font='900 '+size+'px system-ui,sans-serif';
    const half=ctx.measureText(text).width*.5+5,x=Math.max(half,Math.min(W-half,x0));
    ctx.globalAlpha=Math.min(1,age/.05,(duration-age)/.08);
    ctx.fillStyle='rgba(9,14,22,.72)';
    ctx.fillRect(x-half,y-size-2,half*2,size+4);
    af285Text(x,y,text,f.team==='ally'?'#bfe4ff':'#ffc4b8',size);
    return;
  }'''
if s.count(a)!=1:raise SystemExit('M01 label anchor mismatch')
p.write_bytes(s.replace(a,b,1))
print('M01 unobstructed wind-up label applied')
