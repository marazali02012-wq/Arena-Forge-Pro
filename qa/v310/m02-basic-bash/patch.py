from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='b9b03bbe0c103badb418237d8a496f2ee0a914dee7dc6f8dffa511e688467746'
a=Path(__file__).with_name('bash.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<15000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit(" const m01GroundVfx={",""" const m02BasicBash={src:'data:image/webp;base64,"""+base64.b64encode(a).decode()+"""',fw:74,fh:74,n:8,dur:.21,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];",
"const d=key==='m02_basic_bash'?m02BasicBash:key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='af37_agir_zirhli'&&!ranged&&style==='bash'&&sheet('m02_basic_bash')?.ok){
     const flip=u.x>target.x;
     emit('m02_basic_bash',cx+px*(flip?.27:-.27),cy+px*.13,Math.max(17,Math.min(35,px*.92)),
       {minor:true,flip,alpha:.96,anchorX:.39,anchorY:.50});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='af37_kilicli_asker')sheet('m01_steel_contact');","       if(u.heroType==='af37_kilicli_asker')sheet('m01_steel_contact');\n       if(u.heroType==='af37_agir_zirhli')sheet('m02_basic_bash');")
t=s
for x,y in reversed(edits):t=t.replace(y,x,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
