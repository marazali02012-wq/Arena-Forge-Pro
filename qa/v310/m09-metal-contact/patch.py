from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='585ce942ad67b1b72a6ab81da23138424042e9a1d1df3a2224a3ac6fe98c3f11'
a=Path(__file__).with_name('metal.webp').read_bytes()
assert a.startswith(b'RIFF') and a[8:12]==b'WEBP' and len(a)<10000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit(' const m01GroundVfx={',""" const m09HammerContact={src:'data:image/webp;base64,"""+base64.b64encode(a).decode()+"""',fw:74,fh:60,n:8,dur:.24,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m08_needle'?","const d=key==='m09_hammer_contact'?m09HammerContact:key==='m08_needle'?")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='af37_cuce_savasci'&&!ranged&&style==='smash'&&sheet('m09_hammer_contact')?.ok&&active.length<cap()&&scale()>=.05){
     const flip=u.x>target.x;
     emit('m09_hammer_contact',cx+px*(flip?.19:-.19),cy+px*.075,Math.max(29,Math.min(48,px*1.14)),
       {minor:true,flip,alpha:.99,anchorX:.44,anchorY:.48});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='af37_golge_suikastci')sheet('m08_needle');","       if(u.heroType==='af37_golge_suikastci')sheet('m08_needle');\n       if(u.heroType==='af37_cuce_savasci')sheet('m09_hammer_contact');")
v=s
for x,y in reversed(edits):v=v.replace(y,x,1)
assert v.encode()==raw
with q.open('xb') as f:f.write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
