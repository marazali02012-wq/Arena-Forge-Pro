"""Archive the rejected M02-only entrance; exact pre-trial HTML output."""
from pathlib import Path
import hashlib,sys,re
source,out=map(Path,sys.argv[1:]);old=source.read_bytes()
assert hashlib.sha256(old).hexdigest()=='2d8d926b7ee3b7a89dc20e9526c505cdde07d36500815fa71a6270dba83df3ef'
s=old.decode()
s,n=re.subn(r"^   m02_iron_entry:\{src:'data:image/webp;base64,[A-Za-z0-9+/=]+',fw:82,fh:82,n:8,dur:\.32,blend:'source-over'\},\n",'',s,flags=re.M)
assert n==1
a="""       if(u.heroType==='af37_agir_zirhli'&&!u.isSummon&&!u.isBoss&&!u.isCommander&&!u._afBattleGhost&&
          Number.isFinite(u.spawnedAt)&&Math.abs(elapsed-u.spawnedAt)<.24&&sheet('m02_iron_entry')?.ok){
         emit('m02_iron_entry',v.x,v.y+1,Math.min(58,Math.max(27,v.px*1.16)),
           {minor:true,anchorY:.69,flip:u.team==='enemy',alpha:.97});
       }else if(u.heroType==='af37_kilicli_asker'"""
b="""       if(u.heroType==='af37_kilicli_asker'"""
assert s.count(a)==1
s=s.replace(a,b,1)
assert hashlib.sha256(s.encode()).hexdigest()=='48b11bd43b2f278c7b6b7c86577c76ec2f42939797c705ae77a6919b1b6a0112'
out.write_bytes(s.encode())
