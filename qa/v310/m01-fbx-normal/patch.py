from pathlib import Path
import hashlib,json,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='9d69e010efd659802f4005a29601687fe8b4e83f08298737b589190061801cfb'
d=Path(__file__).parent
keys=json.loads((d/'normal-keys.json').read_text())
assert keys['clip']=='Sword_Regular_C' and keys['contactFrame']==21
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit("function m01Keys(shot){","const M01_NORMAL_C_KEYS="+json.dumps(keys['keys'],separators=(',',':'))+";\nfunction m01Keys(shot){")
edit("  const m01=K.name==='af37_kilicli_asker'&&K.restArm&&!env.dead&&!env.stun&&env.m01Ult?m01Keys(env.m01Ult):null;",
"""  const m01=K.name==='af37_kilicli_asker'&&K.restArm&&!env.dead&&!env.stun?
    (env.m01Ult?m01Keys(env.m01Ult):env.m01NormalC&&tau!==null&&wA>.005?m01Sample(M01_NORMAL_C_KEYS,tau,3):null):null;
  P.m01NormalC=!!(m01&&m01[6]>.001&&!env.m01Ult&&env.m01NormalC);""")
edit("""  if(!P){
    if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt){""","""  if(!P){
    env.m01NormalC=u.heroType==='af37_kilicli_asker'&&!env.m01Ult&&!env.stun&&!u._afBattleGhost&&u.hp>0;
    if(u._af290WindEnd>elapsed&&u._af290WindEnd>u._af290WindAt){""")
edit("   if(u.heroType==='af37_kilicli_asker'&&!ranged&&style==='slash'&&sheet('m01_steel_contact')?.ok){\n     const flip=u.x>target.x;","   if(u.heroType==='af37_kilicli_asker'&&!ranged&&style==='slash'&&sheet('m01_steel_contact')?.ok){\n     const flip=u.x>target.x;")
edit("{minor:true,flip,alpha:.89,anchorX:.4,anchorY:.47});","{minor:true,flip,alpha:.89,anchorX:.4,anchorY:.47,bladeOwner:u,bladeLane:u.lane});")
edit(" function paint(ctx,img,fw,fh,frame,x,y,width,height,anchorX,anchorY,flip,blend,alpha){",(d/'volume.js').read_text()+"\n function paint(ctx,img,fw,fh,frame,x,y,width,height,anchorX,anchorY,flip,blend,alpha){")
edit("   active=active.filter(e=>{\n     const s=e.s,age=", "   let m01Meshes=0;\n   active=active.filter(e=>{\n     const s=e.s,age=")
edit("     paint(ctx,s.img,s.fw,s.fh,frame,x,y,e.size,e.height||e.size,e.anchorX,anchor,e.flip,s.blend,e.alpha);",
"""     if(e.key==='m01_steel_contact'&&m01Meshes<4&&e.bladeOwner?.lane===e.bladeLane){
       if(!e.bladeOrigin){
         const st=e.bladeOwner._af321;
         if(st?.P?.m01NormalC&&st.K&&st.V&&st.M){
           const t=AF321.tipPoint(st.K,st.M,st.V);
           if(t?.length===2&&t.every(Number.isFinite)&&Math.hypot(t[0]-x,t[1]-y)<=e.size*.60){
             e.bladeOrigin=[x+(t[0]-x)*.52,y+(t[1]-y)*.52];
           }
         }
         if(!e.bladeOrigin)e.bladeOrigin=[x,y];
       }
       if(af310M01NormalDrawVolume(e,age,e.bladeOrigin[0],e.bladeOrigin[1])){m01Meshes++;return true;}
     }
     paint(ctx,s.img,s.fw,s.fh,frame,x,y,e.size,e.height||e.size,e.anchorX,anchor,e.flip,s.blend,e.alpha);""")
v=s
for x,y in reversed(edits):v=v.replace(y,x,1)
assert v.encode()==raw
with q.open('xb') as f:f.write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
