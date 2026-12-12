#!/usr/bin/env python3
"""Isolated Phase 28 M16 / İskelet Savaşçı cue verification, not a release.

Input: python m16-son-kemik-cue.py /private/exact-nine.html /private/archived-facet.js
Use --stream only to a distinct private destination. Original remains untouched.
Facet is the original procedural function, a byte-identical contiguous fragment
of repository blob 76f74176d4caf70aafea010286e90b4da3465ab8. No third-party asset,
new pose, visual redraw or changes to gameplay. General bone_wall stays disabled.
The original normal-swing CC0 motion is not imported by this recipe.

740/800 local Canvas: 20 A/B pairs / 40 real-engine controlled cases / 2280 ticks.
Real crossbow strikes killed unedited-HP M16, graves and HP/range state identical.
8 positive real 2-HP hits, right/left direction validated, 72 actual cue paints;
12 full-shield/immune/absent pairs have zero candidate cue paints.
Initial QA comparator indexed target coordinate as HP; corrected against unchanged
raw 740 traces. No visual/device/network/natural full-match or shared integration claim.
"""
from pathlib import Path
import hashlib,subprocess,sys,re,json
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
FACET='58dbee23864796c7e3750fc2ef462e512e87950a5562338421dbc728793117e3'
sha=lambda d:hashlib.sha256(d).hexdigest()
stock=Path(sys.argv[1]).read_bytes();assert sha(stock)==BASE
facet=Path(sys.argv[2]).read_bytes();assert sha(facet)==FACET
assert facet.startswith(b'function afM16Facet(') and facet.strip().endswith(b'}')
defs=b"""const afM16CueOwners=new WeakMap();
function afM16DrawConfirmed(){
 if(af285Lite())return;
 for(const f of af285Fx){
  const z=afM16CueOwners.get(f); if(!z)continue;
  const p=(elapsed-f.t0)/f.life;if(!(p>=0&&p<.77))continue;
  const a=af285At(f.lane,f.x0),b=af285At(f.lane,z.origin),s=Math.min(a.px,59);
  const gap=Math.min(s*.42,Math.abs(a.x-b.x)*.60);
  afM16Facet(a.x-z.dir*gap,a.y-s*.43,s,z.dir,p/.77,true);
 }
}
"""
before=b"""    af285Dmg(u,t,u.atk*.65,true,'#f6e4bd');
    af285Emit('bone_wall',u,{x0:t.x,life:.44});"""
after=b"""    const dealt=af285Dmg(u,t,u.atk*.65,true,'#f6e4bd');
    const f=af285Emit('bone_wall',u,{x0:t.x,life:.44});
    if(dealt>0)afM16CueOwners.set(f,{origin:u.x,dir:Math.sign(t.x-u.x)||af285Dir(u),uid:u.uid});"""
insert=b'const afBulkFx4Draws=[afM49RootDraw,'
changed=b'const afBulkFx4Draws=[afM16DrawConfirmed,afM49RootDraw,'
edits=((before,after),(insert,facet+defs+changed))
p=stock
for a,b in edits:
 assert p.count(a)==1 and p.count(b)==0
 p=p.replace(a,b,1)
out=p;rev=p
for a,b in edits[::-1]:
 assert rev.count(b)==1
 rev=rev.replace(b,a,1)
assert rev==stock
assert sha(out)=='9ef78f98de8386d32d78c002f6749ad827f83897ab30c5352925147c6d12c986'
if '--stream' in sys.argv:sys.stdout.buffer.write(out)
else:
 code=[m.group(1) for m in re.finditer(rb'<script\b[^>]*>([\s\S]*?)</script>',out,re.I) if b'function afM16DrawConfirmed()' in m.group(1)]
 assert len(code)==1
 subprocess.run(['node','--check'],input=code[0],check=True)
 print(json.dumps({'stock':sha(stock),'candidate':sha(out),'archiveFacet':sha(facet),'reverseExact':True,'bytesDelta':len(out)-len(stock),'needle':'archived positive-only cue, legacy shared bone_wall still suppressed'}))
