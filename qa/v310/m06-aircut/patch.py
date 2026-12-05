from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='49c666c19fbf46600183ef0fa23bd581640fb3a3a899796f92f7d31562690899'
a=Path(__file__).with_name('aircut.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<16000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit(" const m01GroundVfx={",""" const m06Aircut={src:'data:image/webp;base64,"""+base64.b64encode(a).decode()+"""',fw:68,fh:68,n:8,dur:.21,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m05_dagger_contact'?","const d=key==='m06_aircut'?m06Aircut:key==='m05_dagger_contact'?")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='afn_bulut_dalgici'&&!ranged&&style==='stab'&&sheet('m06_aircut')?.ok&&active.length<cap()&&scale()>=.05){
     const flip=u.x>target.x;
     emit('m06_aircut',cx+px*(flip?.23:-.23),cy-px*.10,Math.max(28,Math.min(47,px*1.10)),
       {minor:true,flip,alpha:.96,anchorX:.43,anchorY:.48});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='afn_alize_bicakli')sheet('m05_dagger_contact');","       if(u.heroType==='afn_alize_bicakli')sheet('m05_dagger_contact');\n       if(u.heroType==='afn_bulut_dalgici')sheet('m06_aircut');")
t=s
for x,y in reversed(edits):t=t.replace(y,x,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
