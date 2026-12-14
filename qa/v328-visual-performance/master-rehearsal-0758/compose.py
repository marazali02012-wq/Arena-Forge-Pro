"""Exact-anchor private renderer overlay; default verifies without writing HTML."""
import argparse, hashlib, json, mmap, os, re, subprocess
from pathlib import Path

PIN='f9304ffda349797e7e4f3d14b6b972f0ec4e399e1de7431eb626af7f4cd6ca05'
p=argparse.ArgumentParser()
p.add_argument('source',type=Path)
p.add_argument('manifest',type=Path)
p.add_argument('--output',type=Path)
p.add_argument('--fixture-dir',type=Path)
args=p.parse_args()
m=json.loads(args.manifest.read_text())
assert m['base']==PIN

def stream(view,a,b):
 for x in range(a,b,1024*1024):
  yield view[x:min(b,x+1024*1024)]

def chunks(view,n,patch):
 at=0
 for a,b,old,new in patch:
  yield from stream(view,at,a)
  yield new
  at=b
 yield from stream(view,at,n)

def digest(seq):
 h=hashlib.sha256()
 for x in seq:h.update(x)
 return h.hexdigest()

def binary(v,edits):
 out=[];k=0
 for x,y,_,new in edits:
  out.extend((v[k:x],new))
  k=y
 return b''.join(out)+v[k:]

with args.source.open('rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as v:
 n=len(v)
 assert digest(stream(v,0,n))==PIN
 merged=[];checked=[]
 for g in m['groups']:
  local=[]
  for a,b in g['edits']:
   old,new=a.encode(),b.encode()
   i=v.find(old)
   assert i>=0 and v.find(old,i+1)<0,(g['name'],a[:120])
   local.append((i,i+len(old),old,new))
  local.sort()
  assert all(a[1]<=b[0] for a,b in zip(local,local[1:])),g['name']
  candidate=digest(chunks(v,n,local))
  assert candidate==g['candidate'],(g['name'],candidate)
  merged.extend(local);checked.append({'group':g['name'],'anchors':len(local),'sha256':candidate})
 merged.sort()
 assert all(a[1]<=b[0] for a,b in zip(merged,merged[1:])), 'shared anchor intersection'
 outsha=digest(chunks(v,n,merged))
 if m.get('combined'): assert outsha==m['combined'],outsha
 # A reverse applied to the projected written segments must reproduce every original source interval.
 rev=hashlib.sha256()
 for a,b,old,new in merged:
  assert v[a:b]==old and old!=new
 at=0
 for a,b,old,new in merged:
  for block in stream(v,at,a):rev.update(block)
  rev.update(old)
  at=b
 for block in stream(v,at,n):rev.update(block)
 assert rev.hexdigest()==PIN
 covered=set();script_count=0
 for j in re.finditer(rb'<script\b[^>]*>(.*?)</script\s*>',v,re.I|re.S):
  i,end=j.span(1)
  ed=[(a-i,b-i,old,new) for a,b,old,new in merged if a>=i and b<=end]
  if not ed:continue
  part=v[i:end]
  changed=binary(part,ed)
  undo=[];skew=0
  for a,b,old,new in ed:
   z=a+skew
   assert changed[z:z+len(new)]==new
   undo.append((z,z+len(new),new,old))
   skew+=len(new)-(b-a)
  assert binary(changed,undo)==part
  check=subprocess.run(['node','--check'],input=changed,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
  assert check.returncode==0,check.stderr.decode(errors='replace')[-800:]
  script_count+=1;covered.update(a+i for a,_,_,_ in ed)
 assert covered=={a for a,_,_,_ in merged}

 if args.fixture_dir:
  args.fixture_dir.mkdir(mode=0o700)
  def clips(start,end,overlay, tail=0):
   l=v.find(start.encode());r=v.find(end.encode(),l+len(start.encode()))
   assert l>=0 and r>l,(start,end)
   r+=tail
   e=[(a-l,b-l,old,new) for a,b,old,new in merged if a>=l and b<=r]
   return binary(v[l:r],e) if overlay else v[l:r]
  g6=[
   ('const M50_BREATH=','// V310 M51 sample'),
   ('const M55_INTERACT=','// V310 M58 sample'),
   ('function afA09GlyphLive(','AF285_DEFS.afn_kirik_kuklaci='),
   ('function af264Hidden(','function af264Victims('),
   ('function af285Pos(','function af285Unit('),
   ('function af285Bite(','AF285_DEFS.afn_gece_yirticisi='),
   ('function afp177Release(','function afp177Devour(')]
  for flag,label in [(False,'master'),(True,'joined')]:
   (args.fixture_dir/(label+'.js')).write_bytes(b'\n'.join(clips(a,z,flag) for a,z in g6))
  x='const afM53PostImpactOwners'
  # Same exact renderer regions as the independent M14/M15 late dispatch check.
  def libgroup(overlay):
   l=v.find(x.encode());d=v.find(b'AF285_VFX.lib=function(f,p){',l);r=v.find(b'\n};',d)+3
   assert l>=0 and d>=l and r>d
   ed=[(a-l,b-l,old,new) for a,b,old,new in merged if a>=l and b<=r]
   return (binary(v[l:r],ed) if overlay else v[l:r])+b'\n'+clips('AF285_VFX.shadow_dash=function(f,p){','/* ---------- 3. GECE BÜYÜCÜSÜ',overlay,45)+clips('function af285CounterDamage(','AF285_DEFS.af37_savas_muhendisi=',overlay)
  cut0=clips('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)',False,48)
  i=v.find(b'(function(){const n=function(){};for(const k of ["glow",');j=v.find(b'\n',i)
  assert i>=0 and j>i
  (args.fixture_dir/'lib.json').write_text(json.dumps({'base':(cut0+v[i:j+1]).decode(),'baseSHA':PIN,'owners':libgroup(False).decode(),'ownersSHA':outsha,'candidate':libgroup(True).decode()}))
  cover=clips('AF285_DEFS.afn_kehribar_sovalye={','AF285_DEFS.afn_kiragi_dokuyucusu=',True)
  shared=clips('const AFP298_IMG = [];','(function(){const P=afp296Preload',True)
  (args.fixture_dir/'cover.json').write_text(json.dumps({'def':cover.decode(),'effect':shared.decode()}))
  blocks=[
   ('const AF290_ROLES=','function af290BasicReady'),('const AF59_SELECTED_IDS=','const AF273_RARITY='),
   ('var AF332_SPELLS={','var AF332_CLS_ICON='),('const HERO_SPELLS={','function secondarySpell()'),
   ('function af310DamageHudFloor','function af311UsesGrave'),('function af310DenseCaptionSlot','function af310DrawShadowCaptions'),
   ('function af311UsesGrave','function af316DepthOrdinary'),('function af317GraveClusters','function af360DrawDeploymentBoundaries'),
   ('function afp286FallenInfo','const AFPRaidSpiderWalkAtlasDataV36052='),('function attack(u,target){','function af323ApplyHit(u,target,damage,ambush=false){'),
   ('function af323UpdateShots(){','function af334CanRetainRangeTarget'),('function af267CanSim(){','function af267Friends'),
   ('function af327DealDamage(tgt,amount,o){','function af264HealAmount'),(' const HERO_PALETTES=[',' function heroReward(stage)')]
  stable={a:hashlib.sha256(clips(a,z,False)).hexdigest() for a,z in blocks}
  assert all(hashlib.sha256(clips(a,z,True)).hexdigest()==stable[a] for a,z in blocks)
  (args.fixture_dir/'stable.json').write_text(json.dumps(stable,indent=2))
  dashcuts=[
   ('function af285Retarget(u','function af285Cancel(u'),
   ('function af285PoseOf(u)','function af285PoseEnv('),
   ('window.__AF285Pose=function(u)','/* ---- çizim ---- */'),
   ('function af285StartTravel(u','const afA03Tunnels'),
   ('function af285ValidTarget(u','function af285BoneWall'),
   ('function afA05Draw(u','const afA08Atlas'),
   ('function afBulkDrawAtlas(', ' function preload('),
   ('const afBulkAtlases=','\n'),('const afV318AtlasBounds=','\n'),
   ('   { const ab = (!u._afBattleGhost',"if (type === 'afn_kehribar_sovalye'"),
   ("AF285_CONVERTED.add('af37_cuce_savasci');",'AF285_CUE.hammer_raise='),
   ('const AFP298_MAP = Object.freeze(', 'const AFP298_IMG'),
   ('  const I = af285Impact; af285Impact = ','\n})();'),
   ('function afp298Emit(u, c, when)', 'AF285_VFX.sheetfx')]
  segments=[]
  for a,z in dashcuts:
   l=v.find(a.encode());r=v.find(z.encode(),l+len(a.encode()))
   assert l>=0 and r>l,(a,z)
   segments.append((l,r+len(z.encode())))
  folded=[]
  for l,r in sorted(segments):
   if folded and l<=folded[-1][1]:folded[-1]=(folded[-1][0],max(r,folded[-1][1]))
   else:folded.append((l,r))
  bodies=[]
  for l,r in folded:
   edits=[(a-l,b-l,old,new) for a,b,old,new in merged if a>=l and b<=r]
   bodies.append(binary(v[l:r],edits))
  (args.fixture_dir/'dash-hammer.js').write_bytes(b'\n/* projection fence */\n'.join(bodies))


 if args.output:
  fd=os.open(args.output,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
  with os.fdopen(fd,'wb') as dst:
   for piece in chunks(v,n,merged):dst.write(piece)
 print(json.dumps({'base':PIN,'sha256':outsha,'bytes':n+sum(len(z)-len(a) for _,_,a,z in merged),'anchors':len(merged),'syntaxScripts':script_count,'groups':checked,'privateOutput':bool(args.output)}))
