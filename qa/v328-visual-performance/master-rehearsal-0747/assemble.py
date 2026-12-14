"""Compose controlled verified render variants on the exact private R4, never production."""
from pathlib import Path
import hashlib,re,subprocess,sys
r,b,o,p,m36,out=map(Path,sys.argv[1:])
sha=lambda x:hashlib.sha256(x).hexdigest()
def read(path,digest):
 v=path.read_bytes();assert sha(v)==digest,(path.name,sha(v));return v
base=read(r,'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743')
six=read(b,'3f113fd7742b3afef89957353ac7b756da755485502ef9348c43b9cb1e34a2eb')
owners=read(o,'06f223c828035ffdb4fa9376f254490550ab231ac82a43fa4e9d53b2507a1f52')
pair=read(p,'a9e6c065469e238e35904b0bcff50727b94e78cf9bf7dd4eb3923e36e94f9bd8')
def section(v,start,end):
 assert v.count(start)==1,start
 i=v.index(start)
 j=v.index(end,i+len(start))
 return v[i:j]
def line(v,marker):
 i=v.index(marker);a=v.rfind(b'\n',0,i)+1;b=v.index(b'\n',i)
 return v[a:b]
def swap(v,edits):
 for old,new in edits:
  assert v.count(old)==1,(old[:150],v.count(old))
  v=v.replace(old,new,1)
 return v
def pairseg(oldStart,newStart,end):
 return section(base,oldStart,end),section(owners,newStart,end)
edits=[
 (b'AF285_DEFS.af37_golge_buyucusu={',b'const afM42ContactOwner=new WeakMap();\nAF285_DEFS.af37_golge_buyucusu={'),
 pairseg(b"    af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.5,9,11,1.3);",b"    const contact=af285LibEmit(u,'fx_shadow_strike',t.x,t.lane,.5,9,11,1.3);",b'\n  },'),
 (b'const afM51Queue=new WeakMap();',b'const afM51Queue=new WeakMap(),afM51HealFxOwner=new WeakMap();'),
 pairseg(b'      if(afM51Heal(v,v.maxHp*',b'      if(afM51Heal(v,v.maxHp*',b"\n    }"),
]
# M25's earlier ground predicate is preserved: change only the unique owner/position tail.
old=b'  const pos=ayazBreak?(ayaz?.last||c):flaskImpact?(followFlask?af285Pos(victim):c):ground?c:(t?af285Pos(t):c);'
left=owners.index(b'  const healImpact=')
right=owners.index(b'\n',owners.index(b'  const pos=healImpact?',left))
new=owners[left:right]
new=new.replace(b'afp179IsBuried(healOwner)))',b"afp179IsBuried(healOwner)||af264Buried(healOwner)||(healOwner._afp177CaptiveUntil||0)>elapsed||(playing&&healOwner.team==='enemy'&&af264Hidden(healOwner))))")
assert old in six and b"af264Buried(healOwner)" in new
edits.append((old,new))
# M41 receipt must precede (not enter) M57's body-only capture clause.
m57=line(six,b"if(e.at==='body'){AFP298_BODYFX.set(u,f);")
prefix=line(pair,b"afM41RingBySheet.set(f,ring);")
edits.extend([
 (b'AF285_DEFS.af37_ates_buyucusu={',b'const afM41RingByCast=new WeakMap(),afM41RingBySheet=new WeakMap();\nAF285_DEFS.af37_ates_buyucusu={'),
 (line(base,b"af285Emit('ember_ring',u,{x0:x,lane,life:def.ringDelay"),line(pair,b'afM41RingByCast.set(c,{x,lane});')+b'\n'+line(base,b"af285Emit('ember_ring',u,{x0:x,lane,life:def.ringDelay")),
 (m57,prefix+b'\n'+m57),
 (b"  const at = af285At(f.lane, bond ? bond.t.x : f.x0), px = at.px;",line(pair,b"const ember=f.card===")+b'\n'+line(pair,b"const at = af285At(ember?.lane")),
 (b'AF285_DEFS.afn_mantar_davulcusu={',b'const afM56TempoReceipt=new WeakSet();\nAF285_DEFS.afn_mantar_davulcusu={'),
 (line(base,b"af327Timed(t,'_af267Tempo','_af267TempoUntil',.73,2.7,true);"),line(pair,b'const prev=t._af267Tempo,until=')+b'\n'+line(base,b"af327Timed(t,'_af267Tempo','_af267TempoUntil',.73,2.7,true);")+b'\n'+line(pair,b'afM56TempoReceipt.add(c);')),
 (line(base,b"!afA10ClockFieldReceipt.has(c))continue;"),line(base,b"!afA10ClockFieldReceipt.has(c))continue;")+b'\n'+line(pair,b'!afM56TempoReceipt.has(c))continue;')),
])
n=swap(six,edits)
assert swap(n,[(b,a) for a,b in reversed(edits)])==six
assert n.count(b'afM57SheetOwner.set(f,u)')==1 and n.count(b'afM41RingBySheet.set(f,ring)')==1
def m36patch(buf):
 cmd=['node','-e',"const fs=require('fs');process.stdout.write(require(process.argv[1]).patch(fs.readFileSync(0,'utf8')))",str(m36.resolve())]
 return subprocess.run(cmd,input=buf,stdout=subprocess.PIPE,check=True).stdout
assert sha(m36patch(base))=='326912c09814128ce84b342d6de1ec761be2044a10bfe7f6f4598d12e62ab5c6'
final=m36patch(n)
assert sha(final)=='f9304ffda349797e7e4f3d14b6b972f0ec4e399e1de7431eb626af7f4cd6ca05'
assert final.count(b'const followShadow=')==1
for digest,buf in [('pre-M36',n),('master',final)]:
 print(digest,sha(buf),len(buf))
with out.open('xb') as f:f.write(final)
