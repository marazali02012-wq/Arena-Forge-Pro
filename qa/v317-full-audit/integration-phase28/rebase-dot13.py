from pathlib import Path
import hashlib,re,subprocess,sys
H=lambda b:hashlib.sha256(b).hexdigest()
base=Path(sys.argv[1]).read_bytes(); src=Path(sys.argv[2]).read_bytes()
assert H(base)=='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
assert H(src)=='cd0c78f716bce1cf908cd699902934510c62941e8e346d642af6e9320f5ba537'
M47=[('''function af327Timed(u,vk,uk,val,dur,lowerIsStronger){
 if(!u||u.hp<=0)return false;const active=(u[uk]||0)>elapsed,cur=active?u[vk]:undefined;
 const stronger=!active||cur===undefined||(lowerIsStronger?val<cur:val>cur),equal=active&&cur===val;
 if(stronger){u[vk]=val;u[uk]=elapsed+dur;return true;}''','''const afM47HotOwner=new WeakMap(),afM47HotForeign=new WeakMap();
function af327Timed(u,vk,uk,val,dur,lowerIsStronger,m47Cast){
 if(!u||u.hp<=0)return false;const active=(u[uk]||0)>elapsed,cur=active?u[vk]:undefined;
 const stronger=!active||cur===undefined||(lowerIsStronger?val<cur:val>cur),equal=active&&cur===val;
 if(stronger){u[vk]=val;u[uk]=elapsed+dur;
  if(vk==='hot'&&uk==='hotUntil'){
   if(m47Cast)afM47HotOwner.set(u,{cast:m47Cast,until:u[uk]});
   else afM47HotOwner.delete(u);
  }
  return true;}'''),('''  if((u.hotUntil||0)>elapsed&&u.hp>0){u._hotAcc=(u._hotAcc||0)+u.hot*dt;if(u._hotAcc>=2){const h=Math.floor(u._hotAcc);u._hotAcc-=h;af327HealUnit(u,h,null);}}
  if(u.absorb&&(u.absorbUntil||0)<=elapsed)u.absorb=0;
  const ps=af327Pas(u);if(!ps||u.hp<=0)continue;const K=af332AbilMul(u);''','''  if((u.hotUntil||0)>elapsed&&u.hp>0){
   const prev=u._hotAcc||0,add=u.hot*dt,owner=afM47HotOwner.get(u);
   const own=!!owner&&owner.until>elapsed;
   // Maximum unrelated HP contribution; discard no live accumulator state.
   const foreign=(afM47HotForeign.get(u)??prev)+(own?0:add);
   u._hotAcc=prev+add;
   if(u._hotAcc>=2){
    const h=Math.floor(u._hotAcc);u._hotAcc-=h;
    const gained=af327HealUnit(u,h,null);
    if(own&&gained-Math.min(foreign,h)>.4)u._af285VineCastFlashAt=elapsed;
   }
   afM47HotForeign.set(u,Math.min(foreign,u._hotAcc));
  }
  if(u.absorb&&(u.absorbUntil||0)<=elapsed)u.absorb=0;
  const ps=af327Pas(u);if(!ps||u.hp<=0)continue;const K=af332AbilMul(u);'''),('''    af327HealUnit(t,t.maxHp*.04,u);
    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3);''','''    const gained=af327HealUnit(t,t.maxHp*.04,u);
    t._af285VineCastFlashAt=gained>.4?elapsed:-9;
    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3,false,c);'''),('''    const healed=Number.isFinite(u._af285LastHp)&&u.hp>u._af285LastHp+.4;
    if(healed)u._af285HealFlash=elapsed;
    const flash=elapsed-(u._af285HealFlash||-9)<.32;
    frame=flash?8+Math.min(3,Math.floor((elapsed-u._af285HealFlash)/.08)):4+(Math.floor(elapsed*7+u.x*13)%4);
  }
  u._af285LastHp=u.hp;''','''    const flashAt=u._af285VineCastFlashAt??-9;
    const flash=elapsed>=flashAt&&elapsed-flashAt<.32;
    frame=flash?8+Math.min(3,Math.floor((elapsed-flashAt)/.08)):4+(Math.floor(elapsed*7+u.x*13)%4);
  }'''),('if(AF285_CUE[k])AF285_CUE[k]=n;window.__AFP297RemovedFx=','if(AF285_CUE[k]&&k!=="vine_heal")AF285_CUE[k]=n;window.__AFP297RemovedFx=')]
M33=[("    if(t1){af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');af285Emit('bolt_hit',u,{x0:t1.x,life:.4});}","    if(t1){const abs=t1.absorb||0,dmg=af285Dmg(u,t1,u.atk*.85,true,'#f7e3b5');\n      af285Emit('bolt_hit',u,{x0:t1.x,life:.4,b:dmg>0||(t1.absorb||0)<abs?1:0});}"),("      af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5');af285Knock(u,t2,.014);af285Delay(u,t2,.22);\n      af285Emit('bolt_hit',u,{x0:t2.x,life:.45,a:1});","      const impactX=t2.x,abs=t2.absorb||0,dmg=af285Dmg(u,t2,u.atk*.70,true,'#f7e3b5');\n      af285Knock(u,t2,.014);af285Delay(u,t2,.22);\n      const contact=dmg>0||(t2.absorb||0)<abs;\n      af285Emit('bolt_hit',u,{x0:contact?impactX:t2.x,life:.45,a:1,b:contact?1:0});"),('AF285_VFX.bolt_hit=function(f,p){','const afM33NativeContact=function(f,p){'),("  ctx.globalAlpha=a*.8;ctx.strokeStyle='#c9302c';ctx.lineWidth=2;ctx.beginPath();ctx.arc(c.x,y,px*(.1+.3*p),0,Math.PI*2);ctx.stroke();\n};","  ctx.globalAlpha=a*.8;ctx.strokeStyle='#c9302c';ctx.lineWidth=2;ctx.beginPath();ctx.arc(c.x,y,px*(.1+.3*p),0,Math.PI*2);ctx.stroke();\n};\nAF285_VFX.bolt_hit=afM33NativeContact;"),('/* G06: use the real Donduran Ok event and standard arrow render. No legacy lines. */',"{\n const suppressed=AF285_VFX.bolt_hit;\n AF285_VFX.bolt_hit=function(f,p){\n  if(f.card==='af37_arbaletci'&&f.b===1)return afM33NativeContact(f,p);\n  return suppressed(f,p);\n };\n}\n/* G06: use the real Donduran Ok event and standard arrow render. No legacy lines. */")]
M47=[(a.encode(),b.encode()) for a,b in M47];M33=[(a.encode(),b.encode()) for a,b in M33]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 return s
def rev(e):return [(b,a) for a,b in reversed(e)]
for e,h in [(M47,'0fa93df7c5fd73be39e5ef17fcca694b53c9ecd0663610b24c449d8d0a7232f5'),(M33,'7f756561e887abefeeab6d60c1f82293ef02114c59a114ca3d968e30462fc11c')]:
 s=apply(base,e);assert H(s)==h,(H(s),h);assert apply(s,rev(e))==base;print('Exact Dot',h)
out=apply(src,M47+M33);assert out==apply(src,M33+M47);assert apply(out,rev(M47+M33))==src
pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=re.findall(pat,src,re.S|re.I),re.findall(pat,out,re.S|re.I);assert len(a)==len(b);changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];assert changed==[33],changed
subprocess.run(['node','--check'],input=b[33],check=True)
Path(sys.argv[3]).open('xb').write(out)
print('Candidate',H(out),len(out),changed,'reverse and order exact')
