from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='71d164aebe4e727c4a43a0207fa5cb523eb697da42fbf1525798cb19e0066d4b'
art=Path(__file__).with_name('cloud-fbx.webp').read_bytes()
assert art[:4]==b'RIFF' and art[8:12]==b'WEBP' and len(art)<400000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit('<script data-bundled="af_new_minions.js">\n','<script data-bundled="af_new_minions.js">\nconst afM06LandTime=new WeakMap();\n')
edit(" const m05Id='afn_alize_bicakli';", """ const m06Id='afn_bulut_dalgici';
 const m06Src='data:image/webp;base64,"""+base64.b64encode(art).decode()+"""';
 let m06Image=null;
 function m06Load(){
   if(!m06Image){m06Image=new Image();m06Image.decoding='async';m06Image.src=m06Src;}
   return m06Image;
 }
 function m06Pose(u,now,age,recovery,realWind){
   if(u.heroType!==m06Id||u._afBattleGhost||u.hp<=0||(u.stunUntil||0)>now)return -1;
   const phase=(u._af285S|0),step=(n,t)=>Math.min(n-1,Math.max(0,Math.floor(n*t)));
   if(phase>=1&&phase<=3){
     const a=u._af285A,b=u._af285B;
     if(!Number.isFinite(a)||!Number.isFinite(b)||b<=a||now>b+.25)return -1;
     const p=(now-a)/(b-a);
     if(phase===3&&!(Math.abs(a-(afM06LandTime.get(u)??-9))<.085))return -1;
     return phase===1?24+step(6,p):phase===2?30+step(11,p):41+step(7,p);
   }
   if(age>=0&&age<recovery)return 9+step(15,age/recovery);
   if(realWind)return step(9,(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
   return -1;
 }
 const m05Id='afn_alize_bicakli';""")
edit("   if(battle&&type===m05Id)m05Load();","   if(battle&&type===m05Id)m05Load();\n   if(battle&&type===m06Id)m06Load();")
edit("invalid = false, facing = 0, m04Cell=-1, m05Cell=-1) {","invalid = false, facing = 0, m04Cell=-1, m05Cell=-1, m06Cell=-1) {")
edit("   if(m05Cell>=0&&ready(m05Image)", """   if(m06Cell>=0&&ready(m06Image)&&m06Image.naturalWidth===1088&&m06Image.naturalHeight===816){
     ctx.drawImage(m06Image,m06Cell%8*136,Math.floor(m06Cell/8)*136,136,136,-size*.5,0,size,size);
   }else if(m05Cell>=0&&ready(m05Image)""")
edit("   const m05Cell=state==='attack'?m05Pose(u,now,attackAge,recovery,realWind):-1;", """   const m05Cell=state==='attack'?m05Pose(u,now,attackAge,recovery,realWind):-1;
   const m06Cell=state==='attack'?m06Pose(u,now,attackAge,recovery,realWind):-1;""")
edit("u._afBattleGhostInvalid, u.facingDir,m04Cell,m05Cell);","u._afBattleGhostInvalid, u.facingDir,m04Cell,m05Cell,m06Cell);")
edit("    af285Dmg(u,t,u.atk*1.15,true,'#e0f9ff');","    af285Dmg(u,t,u.atk*1.15,true,'#e0f9ff');\n    afM06LandTime.set(u,elapsed);")
t=s
for a,b in reversed(edits):t=t.replace(b,a,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
