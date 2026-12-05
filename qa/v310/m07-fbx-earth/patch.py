from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='e0805e25a639f07f97e017964e11b03d29903ea61d77c2fbc695c72dfffd286d'
img=Path(__file__).with_name('earth-fbx.webp').read_bytes()
assert img[:4]==b'RIFF' and img[8:12]==b'WEBP' and len(img)<215000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit("const afM06LandTime=new WeakMap();","const afM06LandTime=new WeakMap();\nconst afM07EmergeTime=new WeakMap();")
edit(" const m06Id='afn_bulut_dalgici';",""" const m07Id='afn_toprak_yarici';
 const m07Src='data:image/webp;base64,"""+base64.b64encode(img).decode()+"""';
 let m07Image=null;
 function m07Load(){
   if(!m07Image){m07Image=new Image();m07Image.decoding='async';m07Image.src=m07Src;}
   return m07Image;
 }
 function m07Pose(u,now,age,recovery,realWind){
   if(u.heroType!==m07Id||u._afBattleGhost||u.hp<=0||(u.stunUntil||0)>now)return -1;
   const phase=u._af285S|0,step=(n,t)=>Math.min(n-1,Math.max(0,Math.floor(n*t)));
   if(phase===2||(u._af285TunnelUntil||0)>now)return -1;
   if(phase===1||phase===3){
     const a=u._af285A,b=u._af285B;
     if(!Number.isFinite(a)||!Number.isFinite(b)||b<=a||now>b+.25)return -1;
     const p=(now-a)/(b-a);
     if(phase===3&&Math.abs(a-(afM07EmergeTime.get(u)??-9))>=.085)return -1;
     return phase===1?24+step(6,p):30+step(10,p);
   }
   if(age>=0&&age<recovery)return 9+step(15,age/recovery);
   if(realWind)return step(9,(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
   return -1;
 }
 const m06Id='afn_bulut_dalgici';""")
edit("   if(battle&&type===m06Id)m06Load();","   if(battle&&type===m06Id)m06Load();\n   if(battle&&type===m07Id)m07Load();")
edit("m04Cell=-1, m05Cell=-1, m06Cell=-1) {","m04Cell=-1, m05Cell=-1, m06Cell=-1, m07Cell=-1) {")
edit("   if(m06Cell>=0&&ready(m06Image)", """   if(m07Cell>=0&&ready(m07Image)&&m07Image.naturalWidth===640&&m07Image.naturalHeight===400){
     ctx.drawImage(m07Image,m07Cell%8*80,Math.floor(m07Cell/8)*80,80,80,-size*.5,0,size,size);
   }else if(m06Cell>=0&&ready(m06Image)""")
edit("   const m06Cell=state==='attack'?m06Pose(u,now,attackAge,recovery,realWind):-1;","""   const m06Cell=state==='attack'?m06Pose(u,now,attackAge,recovery,realWind):-1;
   const m07Cell=state==='attack'?m07Pose(u,now,attackAge,recovery,realWind):-1;""")
edit("u.facingDir,m04Cell,m05Cell,m06Cell);","u.facingDir,m04Cell,m05Cell,m06Cell,m07Cell);")
edit("    af285AreaHit(u,u.x,.094,.97,true,3,5);","    af285AreaHit(u,u.x,.094,.97,true,3,5);\n    afM07EmergeTime.set(u,elapsed);")
t=s
for a,b in reversed(edits):t=t.replace(b,a,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
