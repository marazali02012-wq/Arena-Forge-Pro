from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]); orig=p.read_bytes();s=orig.decode(); edits=[]
assert hashlib.sha256(orig).hexdigest()=='0b38ca3b82f51253755e9fd3b213489e2320388ea37be38bcc6329f6f975612f'
img=Path(__file__).with_name('sword3d.webp').read_bytes()
assert img[:4]==b'RIFF' and img[8:12]==b'WEBP' and len(img)<21000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
lead="""    afM01React(u,t,af285Dmg(u,t,u.atk*.65,true,'#ffcc97'),'chest');
    af285Emit('bone_wall',u,{x0:t.x,life:.28});"""
echo="""      afM01React(p,t,af285Dmg(p,t,p.atk*.48,true,'#ffdfad'),'head');
      af285Emit('bone_wall',u,{x0:t.x,life:.30});"""
edit(lead,lead.replace("af285Emit('bone_wall',u,{x0:t.x,life:.28});","afM01SetAnchor(af285Emit('bone_wall',u,{x0:t.x,life:.28}),u,0);"))
edit(echo,echo.replace("af285Emit('bone_wall',u,{x0:t.x,life:.30});","afM01SetAnchor(af285Emit('bone_wall',u,{x0:t.x,life:.30}),p,1);"))
edit("function af285Draw(){","""// M01 only. Exported 3D geometry is pre-rendered: no new graphics context.
const afM01ThreeAtlas=new Image(),afM01ThreeAnchors=new WeakMap();
afM01ThreeAtlas.src='data:image/webp;base64,"""+base64.b64encode(img).decode()+"""';
function afM01SetAnchor(event,actor,row){
  if(actor.heroType==='af37_kilicli_asker')afM01ThreeAnchors.set(event,{actor,row,dir:af285Dir(actor),origin:null});
}
function afM01ThreeDraw(event){
  const vfx=afM01ThreeAnchors.get(event),im=afM01ThreeAtlas;
  if(!vfx||!im.complete||im.naturalWidth!==384||im.naturalHeight!==384)return false;
  const age=elapsed-event.t0, span=vfx.row?.175:.195;
  if(!(age>=0&&age<=span))return false;
  if(!vfx.origin){
    const u=vfx.actor,v=u._vis,st=u._af321;
    if(u.hp<=0||u.lane!==event.lane||!st?.K||!st?.M||!st?.V||!v||!st.P?.m01Grip)return false;
    const tip=AF321.tipPoint(st.K,st.M,st.V),reach=af285At(event.lane,event.x0);
    if(!tip.every(Number.isFinite)||Math.abs(reach.x-tip[0])>v.px*1.18||Math.abs(v.y-tip[1])>v.px*1.45)return false;
    vfx.origin={x:tip[0],y:tip[1],size:Math.max(18,Math.min(66,v.px*1.43))};
  }
  const p=age/span,i=Math.min(7,Math.floor(p*8+1e-7)),{x,y,size}=vfx.origin;
  ctx.translate(x,y);if(vfx.dir<0)ctx.scale(-1,1);
  ctx.globalAlpha*=1-.9*p*p;
  ctx.drawImage(im,i%4*96,(vfx.row*2+(i>>2))*96,96,96,-size/2,-size/2,size,size);
  return true;
}
function af285Draw(){""")
edit("      if(f.k!=='ability_burst'||!af310CloudBurst(f,p))fn(f,p);","      if((f.k!=='bone_wall'||f.card!=='af37_kilicli_asker'||!afM01ThreeDraw(f))&&(f.k!=='ability_burst'||!af310CloudBurst(f,p)))fn(f,p);")
original=s
for a,b in reversed(edits):
 assert original.count(b)==1
 original=original.replace(b,a,1)
assert original.encode()==orig
q.write_bytes(s.encode());print(hashlib.sha256(q.read_bytes()).hexdigest())
