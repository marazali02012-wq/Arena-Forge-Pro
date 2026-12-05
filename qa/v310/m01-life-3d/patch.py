from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);old=p.read_bytes();s=old.decode(); edits=[]
assert hashlib.sha256(old).hexdigest()=='da53c4a1bb9f2cecbef79cdbd829af07090a936aa7f1d7ba2d05dc822242847a'
def enc(n):
 data=Path(__file__).with_name(n+'.webp').read_bytes()
 assert data[:4]==b'RIFF' and data[8:12]==b'WEBP' and len(data)<14000
 return base64.b64encode(data).decode()
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit(" let gate=new WeakMap();",""" const m01GroundVfx={
   m01_planted_entry:{src:'data:image/webp;base64,"""+enc('entry')+"""',fw:72,fh:72,n:8,dur:.31,blend:'source-over'},
   m01_fallen_iron:{src:'data:image/webp;base64,"""+enc('death')+"""',fw:68,fh:68,n:8,dur:.26,blend:'source-over'}
 };
 let gate=new WeakMap();""")
edit("   const d=key==='m01_steel_contact'?m01StandardContact:src()?.[key];","   const d=key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];")
edit("   emit(UNDEAD.test(key)?'death_dissolve_necro':'death_dissolve',x,y,px*1.25,{minor:true,alpha:.57});","""   if(key==='af37_kilicli_asker'&&!u._afBattleGhost&&sheet('m01_fallen_iron')?.ok){
     emit('m01_fallen_iron',x,u._vis?.y??(y+px*.52),Math.min(48,Math.max(18,px*1.02)),
       {minor:true,anchorY:.64,flip:u.team==='enemy',alpha:.93});
     return;
   }
   emit(UNDEAD.test(key)?'death_dissolve_necro':'death_dissolve',x,y,px*1.25,{minor:true,alpha:.57});""")
edit("   CORE.forEach(sheet);","   CORE.forEach(sheet);\n   Object.keys(m01GroundVfx).forEach(sheet);")
edit("""       emit(u.team==='ally'?'summon_circle':'summon_circle_red',v.x,v.y,v.px*1.45,
         {minor:true,anchorY:.57,alpha:.76});""","""       if(u.heroType==='af37_kilicli_asker'&&!u._afBattleGhost&&Number.isFinite(u.spawnedAt)&&
           Math.abs(elapsed-u.spawnedAt)<.24&&sheet('m01_planted_entry')?.ok){
         emit('m01_planted_entry',v.x,v.y,Math.min(55,Math.max(22,v.px*1.22)),
           {minor:true,anchorY:.64,flip:u.team==='enemy',alpha:.95});
       }else emit(u.team==='ally'?'summon_circle':'summon_circle_red',v.x,v.y,v.px*1.45,
         {minor:true,anchorY:.57,alpha:.76});""")
t=s
for a,b in reversed(edits):t=t.replace(b,a,1)
assert t.encode()==old
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
