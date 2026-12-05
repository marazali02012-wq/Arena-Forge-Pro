from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='db3dffca1293259137bfaf40b7aed35cbbcf82147a40703329579dc1ede22c86'
img=Path(__file__).with_name('shadow-fbx.webp').read_bytes()
assert img[:4]==b'RIFF' and img[8:12]==b'WEBP' and len(img)<500000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit("const afM07EmergeTime=new WeakMap();","const afM07EmergeTime=new WeakMap();\nconst afM08ContactTime=new WeakMap();")
edit(" const m07Id='afn_toprak_yarici';",""" const m08Id='af37_golge_suikastci';
 const m08Src='data:image/webp;base64,"""+base64.b64encode(img).decode()+"""';
 let m08Image=null;
 function m08Load(){
   if(!m08Image){m08Image=new Image();m08Image.decoding='async';m08Image.src=m08Src;}
   return m08Image;
 }
 function m08Pose(u,now,age,recovery,realWind){
   if(u.heroType!==m08Id||u._afBattleGhost||u.hp<=0||(u.stunUntil||0)>now||(u._af264Stealth||0)>now||(u._af285AirUntil||0)>now)return -1;
   const phase=u._af285S|0,step=(n,t)=>Math.min(n-1,Math.max(0,Math.floor(n*t)));
   if(phase){
     const a=u._af285A,b=u._af285B;
     if(!Number.isFinite(a)||!Number.isFinite(b)||b<=a||now>b+.25)return -1;
     const p=(now-a)/(b-a);
     if(phase===3&&Math.abs(a-(afM08ContactTime.get(u)??-9))>=.08)return -1;
     return phase===1?20+step(7,p):phase===2?27+step(4,p):31+step(9,p);
   }
   if(age>=0&&age<recovery)return 8+step(12,age/recovery);
   if(realWind)return step(8,(now-u._af290WindAt)/(u._af290WindEnd-u._af290WindAt));
   return -1;
 }
 const m07Id='afn_toprak_yarici';""")
edit("   if(battle&&type===m07Id)m07Load();","   if(battle&&type===m07Id)m07Load();\n   if(battle&&type===m08Id)m08Load();")
edit("m06Cell=-1, m07Cell=-1) {","m06Cell=-1, m07Cell=-1, m08Cell=-1) {")
edit("   if(m07Cell>=0&&ready(m07Image)","""   if(m08Cell>=0&&ready(m08Image)&&m08Image.naturalWidth===1024&&m08Image.naturalHeight===640){
     ctx.drawImage(m08Image,m08Cell%8*128,Math.floor(m08Cell/8)*128,128,128,-size*.5,(feet-121)*scale,size,size);
   }else if(m07Cell>=0&&ready(m07Image)""")
edit("   const m07Cell=state==='attack'?m07Pose(u,now,attackAge,recovery,realWind):-1;","""   const m07Cell=state==='attack'?m07Pose(u,now,attackAge,recovery,realWind):-1;
   const m08Cell=state==='attack'?m08Pose(u,now,attackAge,recovery,realWind):-1;""")
edit("u.facingDir,m04Cell,m05Cell,m06Cell,m07Cell);","u.facingDir,m04Cell,m05Cell,m06Cell,m07Cell,m08Cell);")
edit("    af285Dmg(u,t,u.atk*(soft?1.5:1.2),true,'#e6c8ff');","    af285Dmg(u,t,u.atk*(soft?1.5:1.2),true,'#e6c8ff');\n    afM08ContactTime.set(u,elapsed);")
t=s
for a,b in reversed(edits):t=t.replace(b,a,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
