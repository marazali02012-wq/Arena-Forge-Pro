"""Offline Astra QA delta for the exact 2773f20 combined HTML. No release changes."""
import hashlib
import sys
from pathlib import Path

BASE = 'c187e87ac447c46ef12d4bc78753d111abb62edc4e3d5450a72554dcaa5305e9'
EDITS = [
    ("""function af318SkinBegin(){af318SkinBudgetStart=performance.now();af318SkinMade=0;}""",
     """// Reserve first access for a skipped, overdue unit. Do not reorder painting.
let afSkinTurn=null,afSkinNext=null,afSkinWait=0;
function af318SkinBegin(){
 af318SkinBudgetStart=performance.now();af318SkinMade=0;
 afSkinTurn=afSkinNext;afSkinNext=null;afSkinWait=0;
}
function afSkinAnkle(K,M,i){
 const f=i?K.rig.fR:K.rig.fL,o=SH[i]*6;
 return M[o]*f[0]+M[o+2]*f[1]+M[o+4];
}"""),
    (""" const age=e?now-e.time:Infinity;
 if((!e||age>48||e.hits!==(key._afHits||0))&&af318SkinMade<4&&(af318SkinMade===0||now-af318SkinBudgetStart<7)){
   const n=af318SkinBake(K,M,V,cl,e);if(n){e=n;e.hits=key._afHits||0;af318SkinCache.set(key,e);af318SkinMade++;diag.cpuSkinBakes=(diag.cpuSkinBakes||0)+1;}
 }
 if(!e)return false;
 ctx.save();try{
   ctx.globalAlpha*=alpha;ctx.translate(V[4],V[5]);ctx.scale(V[0]/e.q,V[3]/e.q);""",
     """ const st=key._af321,phase=st?.p||0,side=phase<.5?0:1;
 const tick=st?.lastT,hits=key._afHits||0;
 const walking=st?.wW>.48&&st.wA<.1&&!st.hurt&&!key._af285S&&
    !K.rig.wings&&K.rig.fL&&K.rig.fR;
 const simAge=e?(tick-e.tick)*1000:Infinity;
 const age=e?Math.max(now-e.time,Number.isFinite(simAge)?simAge:0):Infinity;
 const changed=!e||e.hits!==hits||e.scale!==V[0]||e.lane!==key.lane;
 const due=changed||age>48||(walking&&simAge>=30&&phase!==e.phase);
 if(afSkinTurn===key)afSkinTurn=null;
 if(due&&(!afSkinTurn||changed)&&af318SkinMade<4&&(af318SkinMade===0||now-af318SkinBudgetStart<7)){
   const n=af318SkinBake(K,M,V,cl,e);
   if(n){
     e=n;e.hits=hits;e.tick=tick;e.scale=V[0];e.lane=key.lane;
     e.phase=phase;e.side=side;e.planted=!!walking;
     if(walking)e.ankle=afSkinAnkle(K,M,side);
     af318SkinCache.set(key,e);af318SkinMade++;diag.cpuSkinBakes=(diag.cpuSkinBakes||0)+1;
   }
 }else if(due&&age>afSkinWait){
   afSkinWait=age;afSkinNext=key;
 }
 if(!e)return false;
 // Only compensate short holds in the same support phase. Never drag a
 // planted foot through a turn, lunge, lane change, lift or teleport.
 let shift=0;
 if(walking&&e.planted&&!changed&&e.side===side&&phase%0.5<st.sf&&
    phase>=e.phase&&phase-e.phase<.24&&simAge>0&&simAge<100){
   const limit=K.Hs*.075;
   shift=V[0]*clamp(afSkinAnkle(K,M,side)-e.ankle,-limit,limit);
 }
 ctx.save();try{
   ctx.globalAlpha*=alpha;ctx.translate(V[4]+shift,V[5]);ctx.scale(V[0]/e.q,V[3]/e.q);""")
]

def build(source):
    if hashlib.sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected 2773f20 combined candidate')
    result=source
    for before,after in EDITS:
        if result.count(before.encode())!=1 or after.encode() in result:
            raise ValueError(before[:60])
        result=result.replace(before.encode(),after.encode())
    reverse=result
    for before,after in reversed(EDITS):
        reverse=reverse.replace(after.encode(),before.encode())
    if reverse!=source:
        raise ValueError('Unexpected changes')
    return result

if __name__=='__main__':
    result=build(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2],'xb') as f:
        f.write(result)
    print(hashlib.sha256(result).hexdigest())
