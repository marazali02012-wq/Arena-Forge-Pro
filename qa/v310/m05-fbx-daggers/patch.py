from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='83e190128d30cb3eee553049d200a90fbfcd3acdaa0561bd9f01cbede3d0ab15'
art=Path(__file__).with_name('alize-fbx.webp').read_bytes()
assert art[:4]==b'RIFF' and art[8:12]==b'WEBP' and len(art)<420000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit(" const m04Id='afn_sicrayan_kocbasi';", """ const m05Id='afn_alize_bicakli';
 const m05Src='data:image/webp;base64,"""+base64.b64encode(art).decode()+"""';
 let m05Image=null;
 function m05Load(){
   if(!m05Image){m05Image=new Image();m05Image.decoding='async';m05Image.src=m05Src;}
   return m05Image;
 }
 function m05Pose(u,now,age,recovery,realWind){
   if(u.heroType!==m05Id||u._afBattleGhost||u.hp<=0||(u.stunUntil||0)>now)return -1;
   const phase=(u._af285S|0),step=(n,t)=>Math.min(n-1,Math.max(0,Math.floor(n*t)));
   if(phase>=1&&phase<=3){
     const a=u._af285A,b=u._af285B;
     if(!Number.isFinite(a)||!Number.isFinite(b)||b<=a||now>b+.25)return -1;
     const p=(now-a)/(b-a);
     if(phase===3&&!(u._af290RearUntil>now))return -1;
     return phase===1?24+step(8,p):phase===2?32+step(8,p):40+step(8,p);
   }
   if(age>=0&&age<recovery)return 9+step(15,age/recovery);
   if(realWind)return step(9,(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
   return -1;
 }
 const m04Id='afn_sicrayan_kocbasi';""")
edit("   if(battle&&type===m04Id)m04Load();","   if(battle&&type===m04Id)m04Load();\n   if(battle&&type===m05Id)m05Load();")
edit("invalid = false, facing = 0, m04Cell=-1) {","invalid = false, facing = 0, m04Cell=-1, m05Cell=-1) {")
edit("   if(m04Cell>=0&&ready(m04Image)", """   if(m05Cell>=0&&ready(m05Image)&&m05Image.naturalWidth===1152&&m05Image.naturalHeight===864){
     ctx.drawImage(m05Image,m05Cell%8*144,Math.floor(m05Cell/8)*144,144,144,-size*.5,0,size,size);
   }else if(m04Cell>=0&&ready(m04Image)""")
edit("   const m04Cell=state==='attack'?m04Pose(u,now,attackAge,recovery,realWind):-1;", """   const m04Cell=state==='attack'?m04Pose(u,now,attackAge,recovery,realWind):-1;
   const m05Cell=state==='attack'?m05Pose(u,now,attackAge,recovery,realWind):-1;""")
edit("u._afBattleGhostInvalid, u.facingDir,m04Cell);","u._afBattleGhostInvalid, u.facingDir,m04Cell,m05Cell);")
t=s
for a,b in reversed(edits):t=t.replace(b,a,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
