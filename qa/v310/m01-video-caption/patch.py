"""Keep the M1 skill title readable when the actual 6 and 4 damage numbers rise."""
from pathlib import Path
import hashlib,sys
p,q=map(Path,sys.argv[1:])
raw=p.read_bytes();s=raw.decode();ed=[]
assert hashlib.sha256(raw).hexdigest()=='37e6c7c776c2af5ce29c6cd244e39eeed90817745beac535ca414bf2e8c53666'
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);ed.append((a,b))
edit("function af310DrawShadowCaptions(){","""function af310M01ReadableCaption(x,y,half,size,team){
  // Damage numbers are primary. Use their real render offsets and keep the M1 title behind its own actor.
  const boxes=af310ShadowBadges.map(b=>({l:b.x-b.r-2,r:b.x+b.r+2,t:b.y-b.r-2,b:b.y+b.r+2}));
  ctx.save();
  try{
    const em=Math.round(Math.max(11,Math.min(14,H*.019))*af328TextScale());
    ctx.font='1000 '+em+'px system-ui';
    for(const t of combatTexts){
      if(t.life<=.09||!/^[+−-][0-9]{1,5}$/.test(t.text))continue;
      const d=af310NumberDisplay(t);
      if(Math.abs(d.x-x)>W*.26||Math.abs(d.y-y)>55)continue;
      const m=ctx.measureText(t.text),w=m.width*.5+5;
      boxes.push({l:d.x-w,r:d.x+w,t:d.y-(m.actualBoundingBoxAscent||em)-5,b:d.y+(m.actualBoundingBoxDescent||2)+4});
    }
  }finally{ctx.restore();}
  const fits=(a,b)=>a-half>=0&&a+half<=W&&b>=H*.13&&b<=H*.76&&boxes.every(r=>a+half<=r.l||a-half>=r.r||b+2<=r.t||b-size-2>=r.b);
  if(fits(x,y))return [x,y];
  let best=null,last=Infinity;
  const dir=team==='ally'?-1:1;
  for(const dy of [0,-12,-24,12,21])for(const dd of [0,12,24,36,48,60,-12,-24,-36]){
    const a=x+dir*dd,b=y+dy;
    if(!fits(a,b))continue;
    const d=Math.abs(dd)+Math.abs(dy)*1.45+(dd<0?10:0);
    if(d<last){last=d;best=[a,b];}
  }
  return best;
}
function af310DrawShadowCaptions(){""")
edit("  if((shadow||af310DenseCaptionMode||af310DenseCaptionPins.has(f))&&!af310ShadowFlush)","  const swordTitle=f.card==='af37_kilicli_asker';\n  if((swordTitle||shadow||af310DenseCaptionMode||af310DenseCaptionPins.has(f))&&!af310ShadowFlush)")
edit("""  if(f.lane===0)x=af310AvoidArenaPills(x,y,half,size,f.team);
  if(af310DenseCaptionMode||af310DenseCaptionPins.has(f)){""","""  if(f.lane===0)x=af310AvoidArenaPills(x,y,half,size,f.team);
  if(swordTitle&&!af310DenseCaptionMode&&!af310DenseCaptionPins.has(f)){
    const slot=af310M01ReadableCaption(x,y,half,size,f.team);if(!slot)return;
    [x,y]=slot;
    if(f.lane===0){
      const a=af310AvoidArenaPills(x,y,half,size,f.team);
      if(a!==x){const next=af310M01ReadableCaption(a,y,half,size,f.team);if(!next||next[0]!==a||next[1]!==y)return;x=a;}
    }
  }
  if(af310DenseCaptionMode||af310DenseCaptionPins.has(f)){""")
for a,b in reversed(ed):s=s.replace(b,a,1)
assert s.encode()==raw
for a,b in ed:s=s.replace(a,b,1)
q.write_text(s);print(hashlib.sha256(q.read_bytes()).hexdigest())
