import hashlib,base64,sys
from pathlib import Path
p,q=map(Path,sys.argv[1:]);old=p.read_bytes();s=old.decode();edits=[]
assert hashlib.sha256(old).hexdigest()=='48b11bd43b2f278c7b6b7c86577c76ec2f42939797c705ae77a6919b1b6a0112'
a=Path(__file__).with_name('iron-footprint.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<22000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit(" const m01GroundVfx={",""" const m01GroundVfx={
   m02_iron_entry:{src:'data:image/webp;base64,"""+base64.b64encode(a).decode()+"""',fw:82,fh:82,n:8,dur:.32,blend:'source-over'},""")
edit("""       const v=u._vis;
       if(u.heroType==='af37_kilicli_asker'&&!u._afBattleGhost&&Number.isFinite(u.spawnedAt)&&""","""       const v=u._vis;
       if(u.heroType==='af37_agir_zirhli'&&!u.isSummon&&!u.isBoss&&!u.isCommander&&!u._afBattleGhost&&
          Number.isFinite(u.spawnedAt)&&Math.abs(elapsed-u.spawnedAt)<.24&&sheet('m02_iron_entry')?.ok){
         emit('m02_iron_entry',v.x,v.y+1,Math.min(58,Math.max(27,v.px*1.16)),
           {minor:true,anchorY:.69,flip:u.team==='enemy',alpha:.97});
       }else if(u.heroType==='af37_kilicli_asker'&&!u._afBattleGhost&&Number.isFinite(u.spawnedAt)&&""")
z=s
for x,y in reversed(edits):z=z.replace(y,x,1)
assert z.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
