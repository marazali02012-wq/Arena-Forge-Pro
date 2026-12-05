from pathlib import Path
import base64,hashlib,sys
p,q=map(Path,sys.argv[1:]);raw=p.read_bytes();s=raw.decode();edits=[]
assert hashlib.sha256(raw).hexdigest()=='5a10979d6ab5c945db8b4caf118e3c3eff1e467b0a9554fa1be86551b8387f07'
a=Path(__file__).with_name('horn-contact.webp').read_bytes()
assert a[:4]==b'RIFF' and a[8:12]==b'WEBP' and len(a)<15000
def edit(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y,1);edits.append((x,y))
edit("const AFX=(function(){","const afM04VisibleContacts=new WeakMap();\nconst AFX=(function(){")
edit(" const m01GroundVfx={",""" const m04HornContact={src:'data:image/webp;base64,"""+base64.b64encode(a).decode()+"""',fw:72,fh:72,n:7,dur:.19,blend:'source-over'};
 const m01GroundVfx={""")
edit("const d=key==='m02_basic_bash'?m02BasicBash:key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];",
"const d=key==='m04_horn_contact'?m04HornContact:key==='m02_basic_bash'?m02BasicBash:key==='m01_steel_contact'?m01StandardContact:m01GroundVfx[key]||src()?.[key];")
edit("   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';","""   if(u.heroType==='afn_sicrayan_kocbasi'&&!ranged&&style==='bash'&&sheet('m04_horn_contact')?.ok&&active.length<cap()&&scale()>=.05){
     const flip=u.x>target.x;
     const first=!!u._af222P?.includes('first');
     emit('m04_horn_contact',cx+px*(flip?.32:-.32),cy+px*.09,Math.max(first?38:24,Math.min(first?58:46,px*(first?1.39:1.12))),
       {minor:true,flip,alpha:.96,anchorX:.42,anchorY:.51});
     if(first)afM04VisibleContacts.set(target,{u,at:elapsed});
     return;
   }
   let key=['bow','bullet'].includes(style)?'sparks_light':style==='cast'||ranged?element(u)[0]:MELEE[style]||'slash_arc';""")
edit("       if(u.heroType==='af37_agir_zirhli')sheet('m02_basic_bash');","       if(u.heroType==='af37_agir_zirhli')sheet('m02_basic_bash');\n       if(u.heroType==='afn_sicrayan_kocbasi')sheet('m04_horn_contact');")
edit("if(P.includes('first')){af222Add({k:'burst',x,y,r:px*1.2,life:.6,color:'#ffd36b'});af222Add({k:'slash',x,y,r:px,life:.6,color:'#ffe9a0',n:2});B('first','İLK KAN');}",
"""if(P.includes('first')){
      const m04=u.heroType==='afn_sicrayan_kocbasi'?{m04Source:u,m04Target:target}:{};
      af222Add({k:'burst',x,y,r:px*1.2,life:.6,color:'#ffd36b',...m04});
      af222Add({k:'slash',x,y,r:px,life:.6,color:'#ffe9a0',n:2,...m04});B('first','İLK KAN');}""")
edit("    const fn=AF222_DRAW[f.k];if(!fn)continue;","""    const m04=f.m04Target&&afM04VisibleContacts.get(f.m04Target);
    if(m04&&m04.u===f.m04Source&&Math.abs(m04.at-f.t0)<.001)continue;
    const fn=AF222_DRAW[f.k];if(!fn)continue;""")
t=s
for x,y in reversed(edits):t=t.replace(y,x,1)
assert t.encode()==raw
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
