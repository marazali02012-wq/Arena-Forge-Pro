from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]); raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='62fcd6217d2627c0ea98848da551794ace43ab00f201ad850c5f61db9ce075cb'
asset=Path(__file__).with_name('needle.webp').read_bytes()
assert asset[:4]==b'RIFF' and asset[8:12]==b'WEBP' and len(asset)<10000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);edits.append((a,b))
edit(' const m01GroundVfx={',""" const m08Needle={src:'data:image/webp;base64,"""+base64.b64encode(asset).decode()+"""',fw:72,fh:56,n:8,dur:.18,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m07_stone_contact'?","const d=key==='m08_needle'?m08Needle:key==='m07_stone_contact'?")
edit(" function hit(u,target,ranged){"," function hit(u,target,ranged,first=false){")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='af37_golge_suikastci'&&!first&&!ranged&&style==='stab'&&sheet('m08_needle')?.ok&&active.length<cap()&&scale()>=.05){
     const flip=u.x>target.x;
     emit('m08_needle',cx+px*(flip?.20:-.20),cy+px*.055,Math.max(28,Math.min(44,px*1.04)),
       {minor:true,flip,alpha:.99,anchorX:.44,anchorY:.51});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='afn_toprak_yarici')sheet('m07_stone_contact');","       if(u.heroType==='afn_toprak_yarici')sheet('m07_stone_contact');\n       if(u.heroType==='af37_golge_suikastci')sheet('m08_needle');")
edit("if(dealt>0){if(ambush)af273Signal(u,target);try{AFX.hit(u,target,ranged);}catch(_){}}","if(dealt>0){if(ambush)af273Signal(u,target);try{AFX.hit(u,target,ranged,ambush);}catch(_){}}")
back=s
for a,b in reversed(edits):back=back.replace(b,a,1)
assert back.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
