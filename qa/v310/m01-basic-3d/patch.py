from pathlib import Path
import hashlib,base64,sys
p,q=map(Path,sys.argv[1:]);src=p.read_bytes();s=src.decode();mod=[]
assert hashlib.sha256(src).hexdigest()=='82d71c53fa81b5f5e248160349f331a621d076674a63b1c8a98701ec04499063'
art=Path(__file__).with_name('steel-contact.webp').read_bytes()
assert art[:4]==b'RIFF' and art[8:12]==b'WEBP' and len(art)<14000
def edit(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b,1);mod.append((a,b))
edit(" const sheets=Object.create(null), lanePortalGate=new Array(6).fill(-Infinity);",""" const sheets=Object.create(null), lanePortalGate=new Array(6).fill(-Infinity);
 // M01 basic steel hit only; other cards still use their original AFX textures.
 const m01StandardContact={src:'data:image/webp;base64,"""+base64.b64encode(art).decode()+"""',fw:80,fh:80,n:8,dur:.20,blend:'source-over'};""")
edit("   const d=src()?.[key];","   const d=key==='m01_steel_contact'?m01StandardContact:src()?.[key];")
edit("   const [cx,cy,px]=point(target), style=af323Style(u)||'slash';","""   const [cx,cy,px]=point(target), style=af323Style(u)||'slash';
   if(u.heroType==='af37_kilicli_asker'&&!ranged&&style==='slash'&&sheet('m01_steel_contact')?.ok){
     const flip=u.x>target.x;
     // The miniature volume belongs on the contact side, not across the face.
     emit('m01_steel_contact',cx+px*(flip?.18:-.18),cy+px*.10,Math.max(15,Math.min(38,px*.81)),
       {minor:true,flip,alpha:.89,anchorX:.4,anchorY:.47});
     return;
   }""")
edit("       seen.add(u);\n       if(af323IsShooter(u))element(u).forEach(sheet);","       seen.add(u);\n       if(u.heroType==='af37_kilicli_asker')sheet('m01_steel_contact');\n       if(af323IsShooter(u))element(u).forEach(sheet);")
test=s
for a,b in reversed(mod):
 test=test.replace(b,a,1)
assert test.encode()==src
q.write_bytes(s.encode());print(hashlib.sha256(s.encode()).hexdigest())
