import hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='e8fb3e42ec6dccfd09edf7619ecd16fa0891292d9158a304581e2be4c4dbb7d2'
def rep(a,b):
 global src
 a,b=a.encode(),b.encode()
 assert src.count(a)==1,(a,src.count(a))
 src=src.replace(a,b)
rep("function addCombatText(x,y,text,color='#fff0c0'){",
    """const afAuditNumericText=/^[+\\-\\u2212]\\d{1,5}$/;
function addCombatText(x,y,text,color='#fff0c0'){
  const sourceX=x,sourceY=y;""")
rep("const item={x,y,text:String(text),color,life:.68,max:.68};af310PlaceNewNumber(item);combatTexts.push(item);",
    "const item={x,y,sourceX,sourceY,text:String(text),color,life:.68,max:.68};af310PlaceNewNumber(item);combatTexts.push(item);")
rep("""function drawCombatTexts(dt){try{af263DrawBossDeaths();}catch(_){} /* v3.60.263 AN */
  for(const t of combatTexts){
    t.life-=dt;t.y-=27*dt;const alpha=Math.max(0,t.life/t.max);ctx.save();ctx.globalAlpha=alpha;""","""function afAuditCombatTextBudget(active){
  const nums=active.filter(t=>afAuditNumericText.test(t.text));
  // Compact only the noisy exchanges. Ordinary 1v1 hits stay exactly as before.
  if(!playing||(nums.length<8&&(units.length<12||nums.length<5)))return null;
  const kept=new Set(),seen=[];
  const numCap=LOW_POWER_DEVICE?5:7;
  const status=active.filter(t=>!afAuditNumericText.test(t.text)).map(t=>af310NumberDisplay(t));
  const sorted=nums.slice().sort((a,b)=>{
    const value=t=>+t.text.slice(1);
    return Math.log2(value(b)+1)-Math.log2(value(a)+1)+(b.life-a.life)*4;
  });
  for(const t of sorted){
    const d=af310NumberDisplay(t),sx=t.sourceX??t.x,sy=t.sourceY??t.y;
    if(d.y<H*.16||d.y>H*.72)continue;
    if(status.some(q=>Math.abs(q.x-d.x)<37&&Math.abs(q.y-d.y)<12))continue;
    if(seen.some(q=>Math.abs(q.x-d.x)<27&&Math.abs(q.y-d.y)<13))continue;
    if(seen.filter(q=>Math.abs(q.sx-sx)<53&&Math.abs(q.sy-sy)<35).length>=2)continue;
    kept.add(t);seen.push({x:d.x,y:d.y,sx,sy});
    if(kept.size>=numCap)break;
  }
  return kept;
}
function drawCombatTexts(dt){try{af263DrawBossDeaths();}catch(_){} /* v3.60.263 AN */
  for(const t of combatTexts){t.life-=dt;t.y-=27*dt;}
  combatTexts=combatTexts.filter(t=>t.life>0);
  const budget=afAuditCombatTextBudget(combatTexts);
  for(const t of combatTexts){
    const number=afAuditNumericText.test(t.text);
    if(budget&&number&&!budget.has(t))continue;
    const alpha=Math.max(0,t.life/t.max);ctx.save();ctx.globalAlpha=alpha;""")
rep("ctx.lineWidth=4;ctx.strokeStyle='rgba(10,8,15,.95)';ctx.shadowColor='#000';ctx.shadowBlur=LOW_POWER_DEVICE?0:3;const display=af310NumberDisplay(t);",
    "ctx.lineWidth=budget&&number?2.5:4;ctx.strokeStyle='rgba(10,8,15,.95)';ctx.shadowColor='#000';ctx.shadowBlur=LOW_POWER_DEVICE||budget&&number?0:3;const display=af310NumberDisplay(t);")
rep("ctx.shadowColor=t.color;ctx.shadowBlur=LOW_POWER_DEVICE?0:7;ctx.fillStyle=t.color;ctx.fillText(t.text,display.x,display.y);ctx.restore();\n  }\n  combatTexts=combatTexts.filter(t=>t.life>0);",
    "ctx.shadowColor=t.color;ctx.shadowBlur=LOW_POWER_DEVICE||budget&&number?0:7;ctx.fillStyle=t.color;ctx.fillText(t.text,display.x,display.y);ctx.restore();\n  }")
rep(":' SAHADA! Bossu yenmeden bu karşılaşmayı tamamlayamazsın.'));",
    ":gameMode==='campaign'?' SAHADA! Bossu yen veya rakip portalını yık.':' SAHADA! Bossu yenmeden bu karşılaşmayı tamamlayamazsın.'));")
Path(sys.argv[2]).write_bytes(src)
