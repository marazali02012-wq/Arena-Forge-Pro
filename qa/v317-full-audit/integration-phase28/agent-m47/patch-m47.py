# Isolated 740/800 native Canvas: 8/8 controlled three-arm cases.
# Foreign false flashes 54 -> 0 per width. Healing and 11 other muted cues intact.
# No follower, natural full-match, Android or shared-candidate acceptance.
"""M47 local healing presentation only; retains native health/accounting."""
import hashlib
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
ATTRIBUTION='6786400f8e1bea9b6faa0dad33e8a7f5876b70673f0bec6e0bd9ba5e1005a8ea'
HUNKS=[["function af327Timed(u,vk,uk,val,dur,lowerIsStronger){\n if(!u||u.hp<=0)return false;const active=(u[uk]||0)>elapsed,cur=active?u[vk]:undefined;\n const stronger=!active||cur===undefined||(lowerIsStronger?val<cur:val>cur),equal=active&&cur===val;\n if(stronger){u[vk]=val;u[uk]=elapsed+dur;return true;}","const afM47HotOwner=new WeakMap(),afM47HotForeign=new WeakMap();\nfunction af327Timed(u,vk,uk,val,dur,lowerIsStronger,m47Cast){\n if(!u||u.hp<=0)return false;const active=(u[uk]||0)>elapsed,cur=active?u[vk]:undefined;\n const stronger=!active||cur===undefined||(lowerIsStronger?val<cur:val>cur),equal=active&&cur===val;\n if(stronger){u[vk]=val;u[uk]=elapsed+dur;\n  if(vk==='hot'&&uk==='hotUntil'){\n   if(m47Cast)afM47HotOwner.set(u,{cast:m47Cast,until:u[uk]});\n   else afM47HotOwner.delete(u);\n  }\n  return true;}"],["  if((u.hotUntil||0)>elapsed&&u.hp>0){u._hotAcc=(u._hotAcc||0)+u.hot*dt;if(u._hotAcc>=2){const h=Math.floor(u._hotAcc);u._hotAcc-=h;af327HealUnit(u,h,null);}}\n  if(u.absorb&&(u.absorbUntil||0)<=elapsed)u.absorb=0;\n  const ps=af327Pas(u);if(!ps||u.hp<=0)continue;const K=af332AbilMul(u);","  if((u.hotUntil||0)>elapsed&&u.hp>0){\n   const prev=u._hotAcc||0,add=u.hot*dt,owner=afM47HotOwner.get(u);\n   const own=!!owner&&owner.until>elapsed;\n   // Maximum unrelated HP contribution; discard no live accumulator state.\n   const foreign=(afM47HotForeign.get(u)??prev)+(own?0:add);\n   u._hotAcc=prev+add;\n   if(u._hotAcc>=2){\n    const h=Math.floor(u._hotAcc);u._hotAcc-=h;\n    const gained=af327HealUnit(u,h,null);\n    if(own&&gained-Math.min(foreign,h)>.4)u._af285VineCastFlashAt=elapsed;\n   }\n   afM47HotForeign.set(u,Math.min(foreign,u._hotAcc));\n  }\n  if(u.absorb&&(u.absorbUntil||0)<=elapsed)u.absorb=0;\n  const ps=af327Pas(u);if(!ps||u.hp<=0)continue;const K=af332AbilMul(u);"],["    af327HealUnit(t,t.maxHp*.04,u);\n    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3);","    const gained=af327HealUnit(t,t.maxHp*.04,u);\n    t._af285VineCastFlashAt=gained>.4?elapsed:-9;\n    af327Timed(t,'hot','hotUntil',t.maxHp*.16/3,3,false,c);"],["    const healed=Number.isFinite(u._af285LastHp)&&u.hp>u._af285LastHp+.4;\n    if(healed)u._af285HealFlash=elapsed;\n    const flash=elapsed-(u._af285HealFlash||-9)<.32;\n    frame=flash?8+Math.min(3,Math.floor((elapsed-u._af285HealFlash)/.08)):4+(Math.floor(elapsed*7+u.x*13)%4);\n  }\n  u._af285LastHp=u.hp;","    const flashAt=u._af285VineCastFlashAt??-9;\n    const flash=elapsed>=flashAt&&elapsed-flashAt<.32;\n    frame=flash?8+Math.min(3,Math.floor((elapsed-flashAt)/.08)):4+(Math.floor(elapsed*7+u.x*13)%4);\n  }"]]
def apply_attribution(data,reverse=False):
    a,b=(ATTRIBUTION,BASE) if reverse else (BASE,ATTRIBUTION)
    if hashlib.sha256(data).hexdigest()!=a: raise ValueError("source hash")
    for old,new in (reversed(HUNKS) if reverse else HUNKS):
        if reverse: old,new=new,old
        x,y=old.encode(),new.encode()
        if data.count(x)!=1: raise ValueError("source context")
        data=data.replace(x,y,1)
    if hashlib.sha256(data).hexdigest()!=b: raise ValueError("result hash")
    return data

# The late V297 suppression must preserve M47's vine cue only.
CANDIDATE='0fa93df7c5fd73be39e5ef17fcca694b53c9ecd0663610b24c449d8d0a7232f5'
CUE_BEFORE=b'if(AF285_CUE[k])AF285_CUE[k]=n;window.__AFP297RemovedFx='
CUE_AFTER=b'if(AF285_CUE[k]&&k!=="vine_heal")AF285_CUE[k]=n;window.__AFP297RemovedFx='
def apply(data, reverse=False):
    expected, result=(CANDIDATE,BASE) if reverse else (BASE,CANDIDATE)
    if hashlib.sha256(data).hexdigest()!=expected: raise ValueError('source hash')
    if not reverse: data=apply_attribution(data)
    x,y=(CUE_AFTER,CUE_BEFORE) if reverse else (CUE_BEFORE,CUE_AFTER)
    if data.count(x)!=1 or data.count(y)!=0: raise ValueError('cue context')
    data=data.replace(x,y,1)
    if reverse: data=apply_attribution(data,True)
    if hashlib.sha256(data).hexdigest()!=result: raise ValueError('result hash')
    return data
