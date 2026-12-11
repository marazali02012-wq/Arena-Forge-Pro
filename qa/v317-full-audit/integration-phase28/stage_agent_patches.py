#!/usr/bin/env python3
"""Stage three independently verified Phase 28 agent patches, not visual acceptance.
Usage: python stage_agent_patches.py BASE9.html EXACT13.html STAGED16.html
The previous candidate is immutable. Reject altered patch preimages or hash mismatches.
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
BASE9='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
BASE13='1f8506d75deaa58c6944af719800d6dabadfed66c60e85af15072e006aaa131c'
EXPECTED={'M04':'2d3680229e83244aff5e10f32802eb87a167f4339e35d4cfd4fb9c15c49b0b3e','M06':'ce02f6280bb76517dbbfcbba6e01b8cf24e2bc109ab77fee350fa19836690a8b','M07':'8bb4b6bd99c4f34d80fe8e444ffc765e33511a29234ff3bb7750bb4075d93ebd'}
def apply(s,ops):
 for a,b in ops:
  if s.count(a)!=1:raise ValueError(('nonunique preimage',a[:100],s.count(a)))
  s=s.replace(a,b,1)
 return s
def recipes(stock):
 start=b'AF285_DEFS.afn_sicrayan_kocbasi={'
 end=b'\nconst afA03Tunnels = new WeakMap();'
 i=stock.index(start);j=stock.index(end,i);block=stock[i:j];assert stock.count(start)==1
 marker=b'  onCast(u,c){af285StartTravel(u,c,.27,this.cast);},'
 edit=b"  check(u,c){\n    const t=c.t;\n    if(t&&!t.isBarrier&&af285ValidTarget(u,t,.31)&&af285Dir(u)*(t.x-u.x)>=-.006)return true;\n    const next=this.plan(u);\n    if(!next)return false;\n    c.t=next.t;c.x=next.t.x;c.lane=next.t.lane;\n    af285Stat(u.heroType,'retarget');\n    return true;\n  },\n"
 assert block.count(marker)==1
 meta=re.search(rb'"afn_bulut_dalgici":\{"m":6,[^\n]+?"phases":\[\[24,6\],\[30,11\],null\],"anchor":',stock)
 assert meta and len(meta[0])<550
 header=b'<script data-bundled="af_new_minions.js">\n'
 gate=b'   if(d.m===5&&phase===3&&!(u._af290RearUntil>now))return null;'
 impact=b"    af285Dmg(u,t,u.atk*1.15,true,'#e0f9ff');"
 assert stock.index(b'AF285_DEFS.afn_bulut_dalgici={')<stock.index(impact)<stock.index(b'for(const [type,def] of Object.entries(AF285_DEFS))',stock.index(impact))
 old=b'AF285_VFX.tunnel_dirt = function(f, progress) {\n  const bond'
 new=b"AF285_VFX.tunnel_dirt = function(f, progress) {\n  if (f.team === 'enemy') return;\n  const bond"
 return {'M04':[(block,block.replace(marker,edit+marker))], 'M06':[(meta[0],meta[0].replace(b'[[24,6],[30,11],null]',b'[[24,6],[30,11],[41,7]]')),(header,header+b'const afM06LandCast=new WeakMap();\n'),(gate,gate+b'\n   if(d.m===6&&phase===3&&(!u._af285C||afM06LandCast.get(u)!==u._af285C))return null;'),(impact,b"    if(af285Dmg(u,t,u.atk*1.15,true,'#e0f9ff')>0)afM06LandCast.set(u,c);")], 'M07':[(old,new)]}
def main():
 nine,base=map(lambda p:Path(p).read_bytes(),sys.argv[1:3]);assert H(nine)==BASE9 and H(base)==BASE13
 groups=recipes(nine);standalone={};out=base;ops=[]
 for name,edits in groups.items():
  separate=apply(nine,edits);assert H(separate)==EXPECTED[name];assert apply(separate,[(b,a) for a,b in reversed(edits)])==nine;standalone[name]=H(separate)
  out=apply(out,edits);ops+=edits
 assert apply(out,[(b,a) for a,b in reversed(ops)])==base
 # Changing the order of these disjoint source edits cannot change candidate bytes.
 import itertools
 for order in itertools.permutations(groups):
  r=base
  for name in order:r=apply(r,groups[name])
  assert r==out,order
 pattern=rb'<script\b([^>]*)>(.*?)</script\s*>'
 x,y=re.findall(pattern,base,re.S|re.I),re.findall(pattern,out,re.S|re.I);assert len(x)==len(y)==116
 changed=[i for i,(a,b) in enumerate(zip(x,y)) if a!=b]
 for i in changed:subprocess.run(['node','--check'],input=y[i][1],check=True)
 with Path(sys.argv[3]).open('xb') as f:f.write(out)
 print(json.dumps({'base':BASE13,'candidate':H(out),'bytes':len(out),'standalone':standalone,'changed_scripts':changed,'rollback_exact':True,'all_six_orders_equal':True,'syntax':'PASS','status':'STAGED_NOT_ACCEPTED'},indent=2))
if __name__=='__main__':main()
