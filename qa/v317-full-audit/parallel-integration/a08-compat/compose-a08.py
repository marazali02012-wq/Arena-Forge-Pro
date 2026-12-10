from pathlib import Path
from hashlib import sha256
import sys
base,out=map(Path,sys.argv[1:]); data=base.read_bytes(); raw=data.decode()
assert sha256(data).hexdigest()=='866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249'
edits=[]
def change(start,end):
 global raw
 assert raw.count(start)==1,(start,raw.count(start))
 raw=raw.replace(start,end,1);edits.append((start,end))
change('function afM59Draw(){', '''// A08 display only: join the inherited hook sprite and chain at the sampled hand socket.
const afM59FlightOwners=new WeakMap();
function afM59RasterSocket(u,a,d,dx,dy){
 const v=u._vis,s=a.px;
 if(v&&Number.isFinite(v.muzzleX)&&Number.isFinite(v.muzzleY)&&
    (v.muzzleX-a.x)*d>0&&Math.abs(v.muzzleX-a.x)<s*.85&&Math.abs(v.muzzleY-a.y)<s*1.2)
   return [v.muzzleX+d*s*.03*dx,v.muzzleY-s*.03*dy];
 return [a.x+d*s*(.18+.24*dx),a.y-s*(.58+.24*dy)];
}
function afM59FlightTip(A,B,O,d,p){
 const w=1-Math.min(1,p/.5)**2;
 const x=B[0]+(A[0]-O[0])*w;
 const y=B[1]+(A[1]-O[1])*w;
 return [(x-A[0])*d>=0?x:A[0],y];
}
function afM59Draw(){''')
change('  const A=[a.x+d*x*(.18+.24*dx),a.y-x*(.58+.24*dy)],B=[b.x,b.y-b.px*.43];',
       '  const o=af285At(c.lane,k.from),A=afM59RasterSocket(u,a,d,dx,dy),B=afM59FlightTip(A,[b.x,b.y-b.px*.43],[o.x,o.y-o.px*.43],d,p);')
change("    const visual=af285Emit('af310_hook_flight',u,{x1:u.x,life});",
       "    const visual=af285Emit('af310_hook_flight',u,{x1:u.x,life});\n    afM59FlightOwners.set(visual,u);")
change("""  af285FxFrame('fx_302_hook',frame,pos.x-dir*size*.195,pos.y-pos.px*.56+size*.26,
    size,.96,dir<0);""","""  let headX=pos.x,headY=pos.y;
  const owner=afM59FlightOwners.get(f),c=owner?._af285C,k=c?.data?.hook;
  if(owner){
    if(!k||k.visual!==f||c.done||c.lane!==owner.lane||!af285Free(owner)||owner._af285S!==AF285_CAST||elapsed>=k.end)return;
    const a=af285Pos(owner),d=af285Dir(owner),q=afM59Clamp((elapsed-k.at)/(k.end-k.at)),[dx,dy]=afM59Read(q),x=a.px;
    const o=af285At(c.lane,k.from),A=afM59RasterSocket(owner,a,d,dx,dy);
    const B=afM59FlightTip(A,[pos.x,pos.y-pos.px*.43],[o.x,o.y-o.px*.43],d,q);
    headX=B[0];headY=B[1]+pos.px*.43;
  }
  af285FxFrame('fx_302_hook',frame,headX-dir*size*.195,headY-pos.px*.56+size*.26,
    size,.96,dir<0);""")
reverse=raw
for a,b in reversed(edits):
 assert reverse.count(b)==1
 reverse=reverse.replace(b,a,1)
assert reverse.encode()==data and out.resolve()!=base.resolve()
out.write_bytes(raw.encode())
print(sha256(out.read_bytes()).hexdigest())
