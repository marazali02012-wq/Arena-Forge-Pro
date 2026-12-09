"""Keep upper-corridor minion damage text below the HUD. Rendering only."""
from pathlib import Path
import hashlib,sys
i,o=map(Path,sys.argv[1:3]); base=i.read_bytes()
assert hashlib.sha256(base).hexdigest()=='effc56bc2bbfcdde38e5085e6b9d9d9f71dbf07c93bcf90a6d57e63742774b65'
r0="""function af310NumberDisplay(t){
  const shift=af310NumberOffsets.get(t);
  return shift&&shift.w===W&&shift.h===H?{x:t.x+shift.dx,y:t.y+shift.dy}:t;
}"""
r1="""function af310DamageHudFloor(t){return t.upperMinionDamage?Math.ceil(H*.184):-Infinity;}
function af310NumberDisplay(t){
  const shift=af310NumberOffsets.get(t);
  const shifted=shift&&shift.w===W&&shift.h===H;
  const x=shifted?t.x+shift.dx:t.x,y=shifted?t.y+shift.dy:t.y;
  const floor=af310DamageHudFloor(t);
  return y<floor?{x,y:floor}:shifted?{x,y}:t;
}"""
changes=[
(r0,r1),
("""function drawCombatTexts(dt){try{af263DrawBossDeaths();}catch(_){} /* v3.60.263 AN */
  for(const t of combatTexts){""",
"""const af310UpperSlots=new WeakMap();
const af310UpperSteps=[0,14,-14,28,-28,42,-42,56,-56,70,-70,84,-84,98,-98,112,-112];
function af310UpperDamageSlot(t,base,used,size){
  const half=Math.ceil(ctx.measureText(t.text).width*.5)+4;
  const fits=(x,y)=>used.every(r=>Math.abs(r.x-x)>=r.half+half+2||Math.abs(r.y-y)>=size+4);
  const keep=af310UpperSlots.get(t);
  let x=base.x,y=base.y;
  if(keep?.w===W&&keep.h===H&&fits(keep.x,base.y+keep.dy)){
    x=keep.x;y=base.y+keep.dy;
  }else{
    search:for(const dy of [0,size+5]){
      for(const dx of af310UpperSteps){
        const px=Math.max(half,Math.min(W-half,base.x+dx)),py=base.y+dy;
        if(!fits(px,py))continue;
        x=px;y=py;
        af310UpperSlots.set(t,{x,dy,w:W,h:H});
        break search;
      }
    }
  }
  used.push({x,y,half});
  return {x,y};
}
function drawCombatTexts(dt){try{af263DrawBossDeaths();}catch(_){} /* v3.60.263 AN */
  const upperSlots=[];
  for(const t of combatTexts){"""),
("const display=af310NumberDisplay(t);ctx.strokeText(t.text,display.x,display.y);",
"""const base=af310NumberDisplay(t),display=t.upperMinionDamage?
      af310UpperDamageSlot(t,base,upperSlots,Math.round(Math.max(11,Math.min(14,H*.019))*af328TextScale())):base;
    ctx.strokeText(t.text,display.x,display.y);"""),
("function addCombatText(x,y,text,color='#fff0c0',shieldLabel=null){","function addCombatText(x,y,text,color='#fff0c0',shieldLabel=null,upperMinionDamage=false){"),
("if(shieldLabel)item.shieldLabel=shieldLabel;af310PlaceNewNumber(item);","if(shieldLabel)item.shieldLabel=shieldLabel;if(upperMinionDamage)item.upperMinionDamage=true;af310PlaceNewNumber(item);"),
("  addCombatText(x,y,txt,color);\n  const c=window.__AFPOnlineContext;","  addCombatText(x,y,txt,color,null,u.lane===0);\n  const c=window.__AFPOnlineContext;"),
("typeof v.color==='string'&&/^#[0-9a-f]{6}$/i.test(v.color)?v.color:'#ffb35a');","typeof v.color==='string'&&/^#[0-9a-f]{6}$/i.test(v.color)?v.color:'#ffb35a',null,v.lane===0);")
]
out=base
for a,b in changes:
 assert out.count(a.encode())==1,a
 out=out.replace(a.encode(),b.encode(),1)
rev=out
for a,b in reversed(changes):
 assert rev.count(b.encode())==1,b
 rev=rev.replace(b.encode(),a.encode(),1)
assert rev==base
o.write_bytes(out)
print(hashlib.sha256(out).hexdigest())
