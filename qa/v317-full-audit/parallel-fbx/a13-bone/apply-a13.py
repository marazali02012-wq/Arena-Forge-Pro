import hashlib,sys
from pathlib import Path
def sha(data):return hashlib.sha256(data).hexdigest()
src,dst=map(Path,sys.argv[1:3]);data=src.read_bytes()
assert sha(data)=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777' and src.resolve()!=dst.resolve()
facet=Path(__file__).with_name('archived-facet.js').read_bytes()
assert facet.startswith(b'function afM16Facet(') and facet.strip().endswith(b'}')
function=b"""const afM16CueOwners=new WeakMap();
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
for a,b in ((before,after),(insert,facet+function+b'const afBulkFx4Draws=[afM16DrawConfirmed,afM49RootDraw,')):
 assert data.count(a)==1
 data=data.replace(a,b)
dst.write_bytes(data)
print(sha(data))
