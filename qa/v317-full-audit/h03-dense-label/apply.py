from pathlib import Path
import hashlib,sys
i,o=map(Path,sys.argv[1:3]);s=i.read_bytes()
assert hashlib.sha256(s).hexdigest()=='6ce095500f21e05b2bb5d621bbca45cc127c1e006c03a090cd34b4ae78340ec1'
a="function af327Text(u,txt,color){try{addCombatText(laneX(u.x),laneY(u.lane,laneX(u.x))-48,txt,color);}catch(e){}}"
b="""function af327Text(u,txt,color){
  try{
    const x=laneX(u.x),y=laneY(u.lane,x)-48;
    // Collapse nearby repeat shield messages before they displace real damage numbers.
    const shield=playing&&txt==='EMİLDİ'&&u.heroType==='af37_iskelet_kalkanli'&&units.length>=8;
    const meta=shield?{team:u.team,lane:u.lane,origin:x}:null;
    if(meta&&combatTexts.some(t=>t.shieldLabel&&t.life>.16&&t.shieldLabel.team===meta.team&&
      t.shieldLabel.lane===meta.lane&&Math.abs(t.shieldLabel.origin-x)<64))return;
    addCombatText(x,y,txt,color,meta);
  }catch(e){}
}"""
c="  if(f.lane===0)x=af310AvoidArenaPills(x,y,half,size,f.team);"
d="""  const shieldOrigin=f.card==='af37_iskelet_kalkanli'&&units.length>=8?laneX(f.x0):null;
  if(shieldOrigin!==null&&af310BoneCaptionRects.some(q=>q.team===f.team&&q.lane===f.lane&&
    q.origin!==null&&Math.abs(q.origin-shieldOrigin)<64))return;
"""+c
q="const r={team:f.team,lane:f.lane,left:x-half,right:x+half,top:y-size-2,bottom:y+2};"
edits=[(a,b),(c,d),(q,q.replace("lane:f.lane,","lane:f.lane,origin:shieldOrigin,")),
("function addCombatText(x,y,text,color='#fff0c0'){","function addCombatText(x,y,text,color='#fff0c0',shieldLabel=null){"),
("const item={x,y,text:String(text),color,life:.68,max:.68};af310PlaceNewNumber(item);","const item={x,y,text:String(text),color,life:.68,max:.68};if(shieldLabel)item.shieldLabel=shieldLabel;af310PlaceNewNumber(item);")]
x=s
for left,right in edits:
 assert x.count(left.encode())==1,left
 x=x.replace(left.encode(),right.encode(),1)
z=x
for left,right in reversed(edits):
 assert z.count(right.encode())==1,right
 z=z.replace(right.encode(),left.encode(),1)
assert z==s
o.write_bytes(x)
print(hashlib.sha256(x).hexdigest())
