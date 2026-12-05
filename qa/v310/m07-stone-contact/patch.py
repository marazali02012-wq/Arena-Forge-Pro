from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]);r=p.read_bytes();s=r.decode();diff=[]
assert hashlib.sha256(r).hexdigest()=='50605042d928ae8c805b74b61819f7a61e7f2c3d8f33be501899b8e06146f8c5'
asset=Path(__file__).with_name('stone-contact.webp').read_bytes()
assert asset[:4]==b'RIFF' and asset[8:12]==b'WEBP' and len(asset)<16000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);diff.append((a,b))
edit(" const m01GroundVfx={",""" const m07StoneContact={src:'data:image/webp;base64,"""+base64.b64encode(asset).decode()+"""',fw:76,fh:76,n:8,dur:.22,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m06_aircut'?","const d=key==='m07_stone_contact'?m07StoneContact:key==='m06_aircut'?")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='afn_toprak_yarici'&&!ranged&&style==='smash'&&sheet('m07_stone_contact')?.ok&&active.length<cap()&&scale()>=.05){
     const flip=u.x>target.x;
     emit('m07_stone_contact',cx+px*(flip?.25:-.25),cy+px*.12,Math.max(28,Math.min(47,px*1.10)),
       {minor:true,flip,alpha:.97,anchorX:.42,anchorY:.53});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='afn_bulut_dalgici')sheet('m06_aircut');","       if(u.heroType==='afn_bulut_dalgici')sheet('m06_aircut');\n       if(u.heroType==='afn_toprak_yarici')sheet('m07_stone_contact');")
v=s
for a,b in reversed(diff):v=v.replace(b,a,1)
assert v.encode()==r
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
