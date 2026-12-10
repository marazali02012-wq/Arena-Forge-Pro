from pathlib import Path
from hashlib import sha256
import sys
BASE='4ede02f15b2936a894c277b66479ba7462f1e32c9ebaa38e318e9690655d51f0'
# only top-lane captions: draw after HUD, then avoid actual HP bar rects.
OPS=[
('const af310ShadowCaptions=[],af310ShadowBadges=[];', '''const af310ShadowCaptions=[],af310ShadowBadges=[];
const afV320HealthRects=[],afV320CaptionRects=[];
function afV320CaptionSlot(x,y,half,size,team){
  const floor=H*.195+size+2,ceil=H*.58,lo=half,hi=W-half;
  if(lo>hi||floor>ceil)return null;
  const cx=v=>Math.max(lo,Math.min(hi,v)),cy=v=>Math.max(floor,Math.min(ceil,v));
  const rect=(x,y)=>({l:x-half,r:x+half,t:y-size-2,b:y+2});
  const clear=(a,b)=>a.r+3<=b.l||a.l>=b.r+3||a.b+2<=b.t||a.t>=b.b+2;
  const blocks=afV320HealthRects.concat(afV320CaptionRects);
  let best=null,cost=Infinity;
  const dir=team==='ally'?-1:1;
  const xs=[x,...[16,32,48,64,80,96].flatMap(d=>[x+d*dir,x-d*dir])];
  const ys=[y,y-size-6,y+size+6,y-2*(size+6),y+2*(size+6)];
  for(const b of blocks){xs.push(b.l-half-4,b.r+half+4);ys.push(b.t-5,b.b+size+5);}
  for(const yy of ys){const py=cy(yy);if(Math.abs(py-y)>Math.max(35,size*3))continue;
    for(const xx of xs){const px=cx(xx);if(Math.abs(px-x)>W*.23)continue;
      const r=rect(px,py);if(!blocks.every(b=>clear(r,b)))continue;
      if(af310AvoidArenaPills(px,py,half,size,team)!==px)continue;
      const c=Math.abs(px-x)+Math.abs(py-y)*1.6;
      if(c<cost){best={x:px,y:py,r};cost=c;}
    }
  }
  if(best){afV320CaptionRects.push(best.r);return best;}return null;
}'''),
('if((shadow||af310DenseCaptionMode||af310DenseCaptionPins.has(f))&&!af310ShadowFlush)', 'if((f.lane===0||shadow||af310DenseCaptionMode||af310DenseCaptionPins.has(f))&&!af310ShadowFlush)'),
('if(ram&&f.lane===0){\n    const r={team:f.team,left:x-half', 'if(f.lane===0){const q=afV320CaptionSlot(x,y,half,size,f.team);if(!q)return;x=q.x;y=q.y;}\n  if(ram&&f.lane===0){\n    const r={team:f.team,left:x-half'),
('let af367OnBar=false;if(barY<minTop){barY=minTop;}', 'let af367OnBar=false;if(barY<minTop){barY=minTop;}\n    if(hpRatio>0)afV320HealthRects.push({l:bx,r:bx+barW*hpRatio,t:barY,b:barY+barH});'),
('if(af310ShadowCaptions.length)af310ShadowBadges.push({x:cx,y:cy,r:rr});', 'if(af310ShadowCaptions.length)af310ShadowBadges.push({x:cx,y:cy,r:rr});\n      afV320HealthRects.push({l:cx-rr,r:cx+rr,t:cy-rr,b:cy+rr});'),
('const fits=(x,y)=>used.every(r=>Math.abs(r.x-x)>=r.half+half+3||Math.abs(r.y-y)>=size+5);', 'const fits=(x,y)=>used.every(r=>Math.abs(r.x-x)>=r.half+half+3||Math.abs(r.y-y)>=size+5)&&afV320CaptionRects.every(r=>x+half+3<=r.l||x-half-3>=r.r||y+3<=r.t||y-size-3>=r.b);'),
('af320Order.forEach(af320DrawHud);try{af310DrawShadowCaptions();}', 'afV320HealthRects.length=0;afV320CaptionRects.length=0;af320Order.forEach(af320DrawHud);try{af310DrawShadowCaptions();}')]
def apply(raw,qa=False):
 if not qa and sha256(raw).hexdigest()!=BASE:raise ValueError('Wrong V319 base')
 s=raw.decode('utf-8')
 for a,b in OPS:
  if s.count(a)!=1:raise ValueError(('context',a,s.count(a)))
  s=s.replace(a,b,1)
 r=s
 for a,b in reversed(OPS):
  if r.count(b)!=1:raise ValueError('Reverse mismatch')
  r=r.replace(b,a,1)
 if r.encode()!=raw:raise ValueError('Reverse hash mismatch')
 return s.encode()
if __name__=='__main__':
 a,b=map(Path,sys.argv[1:3]);v=apply(a.read_bytes(),qa='--qa' in sys.argv[3:]);
 with b.open('xb') as f:f.write(v)
 print(sha256(v).hexdigest())
