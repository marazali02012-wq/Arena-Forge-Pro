from pathlib import Path
import hashlib,sys,os,re,subprocess,json
sha=lambda b:hashlib.sha256(b).hexdigest()
DOT='81492cfdffa306aba6ca7104e4d56e3139aafcac7ef5dcdaac10214c6217161c'
BASE='42e6d80924e35d9a599e4683b10230a82a7cab4aa5a95307dd44672f46173e9c'
a=b'const afM41RingByCast=new WeakMap(),afM41RingBySheet=new WeakMap();'
b=b"  onCast(u,c){af285Emit('fireball',u,{x1:c.x,life:this.cast});},"
c=b'AF285_VFX.fireball=function(f,p){'
d=b'afM58Bites.push({uid:t.uid,source:u.uid,'
e=b'afM58Bites.some(b=>b.uid===v.uid)'
f=b'const af316Cuts=af316DepthCuts(af320Order);let af316Lane=-1;let af320BodyOrder=af320Order;'
g1=[(a,a[:-1]+b',afM41FlightOwner=new WeakMap();'),(b,b"  onCast(u,c){afM41FlightOwner.set(af285Emit('fireball',u,{x1:c.x,life:this.cast}),{caster:u,cast:c});},"),(c,c+b'\n  const owner=afM41FlightOwner.get(f);\n  if(owner&&!owner.cast.done&&(owner.caster._af285C!==owner.cast||!units.includes(owner.caster)))return;'),(d,d.replace(b'uid:t.uid,',b'uid:t.uid,target:t,')),(e,e.replace(b'b.uid===v.uid',b'b.target===v')),(f,f.replace(b'const af316Cuts=af316DepthCuts(af320Order);',b''))]
a=b"    af285Dmg(u,t,u.atk*.95,true,'#d4f8ff');"
b=b"    af285LibEmit(u,'fx_ice_slash',t.x,t.lane,.42,3,10,1.22);"
g2=[(a,b'    const absorb=t.absorb||0,ice=t._af264Ice||0;\n    const dealt='+a.strip()),(b,b'    if(dealt>0||(t.absorb||0)<absorb||(t._af264Ice||0)<ice)'+b.strip())]
a=b"  const ground=(f.card==='afn_ocak_dovucusu'&&name==='fx_302_forge'&&from===0&&to===15)||(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram')||(f.card==='af37_alev_muhafizi'&&name==='fx_fire_shield')||(f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice')||(f.card==='af37_buz_sovalyesi'&&name==='fx_ice_slash'&&from===0&&to===2);"
b=b'afM53Lines.set(u,{uid:u.uid,team:u.team,lane:u.lane,x0:u.x,x1:c.x,t0:elapsed,life:dur});'
c=b'const f=afM53Lines.get(v);\n  const p=f?(elapsed-f.t0)/f.life:-1;'
g3=[(a,a.replace(b'const ground=',b"const ground=(f.card==='afn_alize_bicakli'&&name==='fx_ice_slash'&&from===3&&to===10)||")),(b,b.replace(b'life:dur}',b'life:dur,cast:c}')),(c,c.replace(b'p=f?',b'p=f&&(f.cast.done||v._af285C===f.cast)?'))]
a=b'function af327Fx(f){const s=af327S;'
b=b"  if(k==='blink'){const [x,y]=af327Pt"
c=b"  if(u.isSummon&&u.hp>0&&elapsed>=u.summonUntil){u.hp=0;u.killedBy=null;u._expired=1;afV310WallAdd(u,2);af327Fx({kind:'blink',lane:u.lane,x0:u.x,life:.5,color:'#a6ff9c'});continue;}"
g4=[(a,b'const afM44M45HiddenExpiry=new WeakSet();\n'+a),(b,b.replace(b'{const',b'{if(afM44M45HiddenExpiry.has(f))continue;const')),(c,b"  if(u.isSummon&&u.hp>0&&elapsed>=u.summonUntil){u.hp=0;u.killedBy=null;u._expired=1;afV310WallAdd(u,2);const f={kind:'blink',lane:u.lane,x0:u.x,life:.5,color:'#a6ff9c'},owner=u._af285SummonBy?.heroType;if(u._afp177CaptiveBy&&(owner==='af37_nekromanci'||owner==='af37_ruh_cagirici'))afM44M45HiddenExpiry.add(f);af327Fx(f);continue;}")]
a=b"af285Emit('shadow_dash',u,{x0:from,x1:u.x,life:.35,a:exec?1:0});"
g5=[(a,a.replace(b'a:exec?',b'a:exec&&d>0?'))]
groups=[g1,g2,g3,g4];pins=['86527d1e24d94a3f87dca85c236aee0c2e1dc85c16e598ca2d32c63d643929c1','67026d92db0e830aa429f5429ed2447cb9c92f544894174f3d9290688d490b28','4b17d15e52dc19be394f72f771ffa0a5ef34909ea7938656e792e499f534f337','6b0f20f8de036a2d315c0d6d573523692aaa07aedbc1ef0333697c53e0311099']
def apply(s,ops):
 for a,b in ops:
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 return s
for idx,(src,dst) in enumerate(zip(sys.argv[1:3],sys.argv[3:5])):
 s=Path(src).read_bytes();assert sha(s)==[DOT,BASE][idx];out=s
 gs=groups+([g5] if idx else [])
 for j,g in enumerate(gs):
  out=apply(out,g)
  if idx==0:assert sha(out)==pins[j],(j,sha(out),pins[j])
 assert apply(out,[(b,a) for g in gs[::-1] for a,b in g[::-1]])==s
 pat=rb'<script\b[^>]*>(.*?)</script\s*>'
 x,y=[list(re.finditer(pat,b,re.I|re.S)) for b in [s,out]];assert len(x)==len(y)==116
 changed=[i for i,(a,b) in enumerate(zip(x,y)) if a[1]!=b[1]];assert changed==[33]
 for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True)
 with os.fdopen(os.open(dst,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as fh:fh.write(out)
 assert sha(Path(dst).read_bytes())==sha(out)
 print(json.dumps(dict(base=sha(s),candidate=sha(out),bytes=len(out),anchors=sum(map(len,gs)),changed=changed,reverse=True)))
