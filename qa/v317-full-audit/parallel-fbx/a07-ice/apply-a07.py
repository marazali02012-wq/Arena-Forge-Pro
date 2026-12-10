from pathlib import Path
from hashlib import sha256
import sys
a,b=map(Path,sys.argv[1:]); base=a.read_bytes(); s=base.decode()
assert sha256(base).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
ed=[]
def r(x,y):
 global s
 assert s.count(x)==1,(x,s.count(x))
 s=s.replace(x,y,1);ed.append((x,y))
r("AF285_DEFS.af37_buz_elementali={","const afA07IceContact=new WeakMap(); // visual confirmation associated with this cast only\nAF285_DEFS.af37_buz_elementali={")
r("""  onCast(u){af285Emit('frost_wave',u,{x1:u.x+af285Dir(u)*.115,life:this.cast+.2});},
  impact(u){""","""  onCast(u){af285Emit('frost_wave',u,{x1:u.x+af285Dir(u)*.115,life:this.cast+.2});},
  impact(u,c){""")
r("""      .sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x)).slice(0,3);
    let shattered=0;""","""      .sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x)).slice(0,3);
    if(c&&victims.length){
      const visualTarget=victims.includes(c.t)?c.t:victims[0];
      afA07IceContact.set(c,visualTarget.x);
    }
    let shattered=0;""")
r("""    else if (e.at === 'front') x = u.x + dir * .06;
    const tx""","""    else if (e.at === 'front') x = u.x + dir * .06;
    if(u.heroType==='af37_buz_elementali'&&e.s===23&&when==='impact'){
      const contact=afA07IceContact.get(c);
      if(!Number.isFinite(contact))continue;
      x=contact;
    }
    const tx""")
old=s
for x,y in reversed(ed):
 assert old.count(y)==1
 old=old.replace(y,x,1)
assert old.encode()==base and a.resolve()!=b.resolve()
b.write_bytes(s.encode());print(sha256(b.read_bytes()).hexdigest())
