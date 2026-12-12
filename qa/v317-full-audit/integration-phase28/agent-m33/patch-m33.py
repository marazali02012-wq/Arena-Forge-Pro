# 8/8 controlled 740/800 Canvas; second-ring offset 8.70px -> <=0.01px.
# No change to damage, knock, delay, or existing #14 atlas. Separate candidate.
"""M33 local presentation: confirmed rings, second at pre-knock impact."""
from hashlib import sha256
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
CANDIDATE='7f756561e887abefeeab6d60c1f82293ef02114c59a114ca3d968e30462fc11c'
HUNKS=[("    if(t1){af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');af285Emit('bolt_hit',u,{x0:t1.x,life:.4});}", "    if(t1){const abs=t1.absorb||0,dmg=af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');\n      af285Emit('bolt_hit',u,{x0:t1.x,life:.4,b:dmg>0||(t1.absorb||0)<abs?1:0});}"), ("      af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5');af285Knock(u,t2,.014);af285Delay(u,t2,.22);\n      af285Emit('bolt_hit',u,{x0:t2.x,life:.45,a:1});", "      const impactX=t2.x,abs=t2.absorb||0,dmg=af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5');\n      af285Knock(u,t2,.014);af285Delay(u,t2,.22);\n      const contact=dmg>0||(t2.absorb||0)<abs;\n      af285Emit('bolt_hit',u,{x0:contact?impactX:t2.x,life:.45,a:1,b:contact?1:0});"), ('AF285_VFX.bolt_hit=function(f,p){', 'const afM33NativeContact=function(f,p){'), ("  ctx.globalAlpha=a*.8;ctx.strokeStyle='#c9302c';ctx.lineWidth=2;ctx.beginPath();ctx.arc(c.x,y,px*(.1+.3*p),0,Math.PI*2);ctx.stroke();\n};", "  ctx.globalAlpha=a*.8;ctx.strokeStyle='#c9302c';ctx.lineWidth=2;ctx.beginPath();ctx.arc(c.x,y,px*(.1+.3*p),0,Math.PI*2);ctx.stroke();\n};\nAF285_VFX.bolt_hit=afM33NativeContact;"), ('/* G06: use the real Donduran Ok event and standard arrow render. No legacy lines. */', "{\n const suppressed=AF285_VFX.bolt_hit;\n AF285_VFX.bolt_hit=function(f,p){\n  if(f.card==='af37_arbaletci'&&f.b===1)return afM33NativeContact(f,p);\n  return suppressed(f,p);\n };\n}\n/* G06: use the real Donduran Ok event and standard arrow render. No legacy lines. */")]
def apply(data, reverse=False):
    source, dest = (CANDIDATE, BASE) if reverse else (BASE, CANDIDATE)
    if sha256(data).hexdigest() != source:
        raise ValueError("source hash mismatch")
    for a,b in (reversed(HUNKS) if reverse else HUNKS):
        old,new = (b.encode(),a.encode()) if reverse else (a.encode(),b.encode())
        if data.count(old) != 1:
            raise ValueError("context must be unique")
        data = data.replace(old,new,1)
    if sha256(data).hexdigest() != dest:
        raise ValueError("output hash mismatch")
    return data
