"""Root-pinned M59 render-only source recipe; stdout only."""
from pathlib import Path
import hashlib,sys
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
anchor=b'const afM59FlightOwners=new WeakMap();'
insert=b"""
const afM59LastDrawnSocket=new WeakMap(),afM59ReelSocket=new WeakMap();
function afM59RememberSocket(k,a,d,A,lane){
 if(a.px>0)afM59LastDrawnSocket.set(k,{t:elapsed,lane,d,x:(A[0]-a.x)*d/a.px,y:(A[1]-a.y)/a.px});
}
function afM59ReelAnchor(k,u,a,d,dx,dy){
 const s=a.px,A=afM59RasterSocket(u,a,d,dx,dy);
 if(!(s>0))return A;
 const x=(A[0]-a.x)*d/s,y=(A[1]-a.y)/s;
 let r=afM59ReelSocket.get(k);
 if(!r||r.d!==d){
  const c=u._af285C,h=c?.data?.hook;
  const f=c?.done&&c.data.contact===k.t&&c.lane===k.fx.lane&&h?.visual.b===1?afM59LastDrawnSocket.get(h):null;
  const ok=f&&f.lane===k.fx.lane&&f.d===d&&f.t<=k.start&&k.start-f.t<=.12;
  r={d,t:elapsed,x:ok?f.x:x,y:ok?f.y:y};
  afM59ReelSocket.set(k,r);
 }else if(elapsed>r.t){
  const n=Math.hypot(x-r.x,y-r.y)*s;
  const m=n>0?Math.min(1,Math.min(1.5,42*(elapsed-r.t))/n):1;
  r.x+=(x-r.x)*m;r.y+=(y-r.y)*m;r.t=elapsed;
 }
 return [a.x+d*s*r.x,a.y+s*r.y];
}"""
pairs=[(anchor,anchor+insert),
 (b"if(n)out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);",b"if(n){afM59RememberSocket(k,a,d,A,c.lane);out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);}"),
 (b'const A=[a.x+d*s*(.16+dx*.24),a.y-s*(.47+dy*.18)],B=[b.x,b.y-b.px*.48];',b'const A=afM59ReelAnchor(k,u,a,d,dx,dy),B=[b.x,b.y-b.px*.48];')]
c=s
for old,new in pairs:
 assert c.count(old)==1
 c=c.replace(old,new,1)
hold=c
for old,new in reversed(pairs):
 assert c.count(new)==1
 c=c.replace(new,old,1)
assert c==s
hash=hashlib.sha256(hold).hexdigest()
assert hash=='2a68bbd7de9afeeecabd1a6c5ed22c084a91574e41b003d57e65596c7dd19536',hash
if '--hash-only' in sys.argv:print(hash)
else:sys.stdout.buffer.write(hold)
