import base64,hashlib,sys
from pathlib import Path
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();changes=[]
assert hashlib.sha256(raw).hexdigest()=='2b97a686ce55316a106e3f0ddda453a061d02e77c4c1ed7a36ea1585ba293ef7'
img=Path(__file__).with_name('ram-fbx.webp').read_bytes()
assert img[:4]==b'RIFF' and img[8:12]==b'WEBP' and len(img)<180000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);changes.append((a,b))
edit(" const frames = 8;\n const imgs = new Map(), motion = new WeakMap();", """ const frames = 8;
 const imgs = new Map(), motion = new WeakMap();
 const m04Id='afn_sicrayan_kocbasi';
 const m04Src='data:image/webp;base64,"""+base64.b64encode(img).decode()+"""';
 let m04Image=null;
 function m04Load(){
   if(!m04Image){m04Image=new Image();m04Image.decoding='async';m04Image.src=m04Src;}
   return m04Image;
 }
 function m04Pose(u,now,age,recovery,realWind){
   if(u._afBattleGhost||u.heroType!==m04Id||(u.stunUntil||0)>now)return -1;
   const phase=(u._af285S|0),step=(n,t)=>Math.min(n-1,Math.max(0,Math.floor(n*t)));
   if(phase>=1&&phase<=3){
     const a=u._af285A,b=u._af285B;
     if(!Number.isFinite(a)||!Number.isFinite(b)||b<=a||now>b+.25)return -1;
     const t=(now-a)/(b-a);
     return phase===1?24+step(6,t):phase===2?30+step(12,t):42+step(6,t);
   }
   if(age>=0&&age<recovery)return 9+step(15,age/recovery);
   if(realWind)return step(9,(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
   return -1;
 }""")
edit("   get(type, 'idle');\n   if (battle)", "   get(type, 'idle');\n   if(battle&&type===m04Id)m04Load();\n   if (battle)")
edit("invalid = false, facing = 0) {\n   const img = get(type, state);","invalid = false, facing = 0, m04Cell=-1) {\n   const img = get(type, state);")
edit("   if (bm) { const sc = img._afBmCell; ctx.drawImage(bm,", """   if(m04Cell>=0&&ready(m04Image)&&m04Image.naturalWidth===640&&m04Image.naturalHeight===480){
     ctx.drawImage(m04Image,m04Cell%8*80,Math.floor(m04Cell/8)*80,80,80,-size*.5,0,size,size);
   }else if (bm) { const sc = img._afBmCell; ctx.drawImage(bm,""")
edit("   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir);",
"""   const m04Cell=state==='attack'?m04Pose(u,now,attackAge,recovery,realWind):-1;
   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px, u.team, alpha, u._afBattleGhostInvalid, u.facingDir,m04Cell);""")
t=s
for a,b in reversed(changes): t=t.replace(b,a,1)
assert t.encode()==raw
q.write_bytes(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
