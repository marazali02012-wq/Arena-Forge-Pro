from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='2925d75291f4ea0707b13c3e0e779151666dbb3d3cce3c1cb06f983da906efec'
a=Path(__file__).with_name('dagger-contact.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<15000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit(" const m01GroundVfx={",""" const m05DaggerContact={src:'data:image/webp;base64,"""+base64.b64encode(a).decode()+"""',fw:70,fh:70,n:8,dur:.175,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m04_horn_contact'?m04HornContact:key==='m02_basic_bash'?m02BasicBash:key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];",
"const d=key==='m05_dagger_contact'?m05DaggerContact:key==='m04_horn_contact'?m04HornContact:key==='m02_basic_bash'?m02BasicBash:key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='afn_alize_bicakli'&&!ranged&&style==='stab'&&sheet('m05_dagger_contact')?.ok&&active.length<cap()&&scale()>=.05){
     const flip=u.x>target.x;
     emit('m05_dagger_contact',cx+px*(flip?.25:-.25),cy+px*.045,Math.max(28,Math.min(46,px*1.09)),
       {minor:true,flip,alpha:.96,anchorX:.39,anchorY:.49});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='afn_sicrayan_kocbasi')sheet('m04_horn_contact');","       if(u.heroType==='afn_sicrayan_kocbasi')sheet('m04_horn_contact');\n       if(u.heroType==='afn_alize_bicakli')sheet('m05_dagger_contact');")
t=s
for x,y in reversed(edits):t=t.replace(y,x,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
