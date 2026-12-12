"""Pinned M40 visual receipt assay. No writes to the game, no network or browser."""
import hashlib,json,mmap,sys,subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
PINS={
 'f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5': ('3.60.325 / RC1.3F final private transfer',92547781),
 '40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e': ('3.60.324 / RC1.2 isolated prior baseline',92541377),
 '50bd17e865f7e82f5f4db4e9ad7aded102eb0970fe8a0856c2598ee1a222da96': ('3.60.325 / RC1.3 private transfer',92545784),
}
A=b"""    if(valid(c.t))af285Dmg(u,c.t,u.atk*.72,false,'#62b1ff');
    const second=c.data.second;
    af285Later(.12,()=>{if(valid(second))af285Dmg(u,second,u.atk*.57,false,'#9be9ff');});"""
B=b"""    let marked=false;
    const hit=(v,amount,color)=>{
      const lane=v.lane,x=v.x,shield=v.absorbUntil>elapsed?v.absorb||0:0,ice=v._af264IceUntil>elapsed?v._af264Ice||0:0;
      const dealt=af285Dmg(u,v,amount,false,color);
      if(!marked&&(dealt>0||(v.absorb||0)<shield||(v._af264Ice||0)<ice)){
        marked=true;
        af285Emit('sheetfx',u,{lane,x0:x,x1:x,life:.8,a:21,b:0});
      }
    };
    if(valid(c.t))hit(c.t,u.atk*.72,'#62b1ff');
    const second=c.data.second;
    af285Later(.12,()=>{if(valid(second))hit(second,u.atk*.57,'#9be9ff');});"""
C=b"af37_mavi_buyucu:      [{s:21, an:'center', at:'tgt',  when:'impact', w:1.25, life:.8}],"
E=C.replace(b"when:'impact'",b"when:'m40_confirmed_contact'")
HUNKS=((A,B),(C,E))
def sha(*parts):
 h=hashlib.sha256()
 for p in parts:h.update(p)
 return h.hexdigest()
def cut(raw,a,b):
 i=raw.find(a);assert i>=0 and raw.find(a,i+1)<0,a
 j=raw.find(b,i+len(a));assert i<j<=i+6000,(a,b)
 return raw[i:j]
def build(source):
 with open(source,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as d:
  stock=sha(d);assert stock in PINS and len(d)==PINS[stock][1],stock
  positions=[]
  for old,new in HUNKS:
   at=d.find(old);assert at>=0 and d.find(old,at+1)<0 and d.find(new)<0,old[:50]
   positions.append((at,old,new))
  h=hashlib.sha256();rev=hashlib.sha256();p=0
  with memoryview(d) as v:
   for i,a,b in sorted(positions):
    h.update(v[p:i]);rev.update(v[p:i]);h.update(b);rev.update(a);p=i+len(a)
   h.update(v[p:]);rev.update(v[p:]);assert rev.hexdigest()==stock
  keys=[
   ('handler',b'AF285_DEFS.af37_mavi_buyucu={',b'\n\nAF285_DEFS.af37_muhendis_nisanci'),
   ('finder',b'function af285Hittable(',b'\nfunction af285Allies'),
   ('ice',b'function af264IceHit(',b'\n}'),
   ('incoming',b'function af327Incoming(',b'\nfunction af327DealDamage'),
   ('damage',b'function af327DealDamage(',b'\nfunction af264HealAmount'),
   ('dmg',b'function af285Dmg(',b'\nfunction af285Stun'),
   ('impact',b'function af285Impact(u,def,c){',b'\n}'),
   ('flow',b'function af285Later(','\n/* ---- görsel olay kuyruğu'.encode()),
   ('emit',b'function af285Emit(',b'\nfunction af285NetFx'),
   ('effects',b'function af285Effect(',b'\nfunction af285AreaHit'),
   ('sheet',b'function afp298Emit(u, c, when)',b'\nAF285_VFX.sheetfx ='),
   ('painter',b'AF285_VFX.sheetfx = function',b'\n/* Lav Golemi:'),
   ('pos',b'function af285Pos(',b'\nfunction af285Unit'),
   ('glow',b'function af327Glow(',b'\nfunction af327Ring'),
   ('cleanup',b'(function(){const n=function(){};for(const k of ["glow"',b'/* G06:'),
   ('colors',b'var AF285_COLORS=',b'\nfunction af285Effect('),
  ]
  old={k:cut(d,a,b)+(b'\n}' if b==b'\n}' else b'') for k,a,b in keys}
  old['map']=C
  new=old.copy()
  for a,b in HUNKS:
   hits=[k for k,s in new.items() if a in s];assert len(hits)==1
   k=hits[0];assert new[k].count(a)==1;new[k]=new[k].replace(a,b)
  rev=new.copy()
  for a,b in reversed(HUNKS):
   hits=[k for k,s in rev.items() if b in s];assert len(hits)==1
   k=hits[0];assert rev[k].count(b)==1;rev[k]=rev[k].replace(b,a)
  assert rev==old
  assert b'AF285_VFX.sheetfx' in old['painter'] and b'if (e.when !== when' in old['sheet']
  verify=dict(source=stock,version=PINS[stock][0],candidate=h.hexdigest(),rollback=stock,delta=sum(len(b)-len(a) for a,b in HUNKS),offsets=[dict(offset=i,old=sha(a),new=sha(b)) for i,a,b in positions],scope='Controlled width/lane/team geometry, actual handler/damage/shields/observer/emitter/cleanup and sheet painter command calls. Not a browser, native match, or physical-device test.')
  payload=[{k:b.decode() for k,b in side.items()} for side in (old,new)]
  return verify,payload
if __name__=='__main__':
 r,src=build(sys.argv[1])
 out=subprocess.run(['node',str(D/'fixture.cjs')],input=json.dumps(src),text=True,capture_output=True)
 if out.returncode:sys.stderr.write(out.stderr);raise SystemExit(out.returncode)
 r.update(json.loads(out.stdout))
 print(json.dumps(r,indent=2))
