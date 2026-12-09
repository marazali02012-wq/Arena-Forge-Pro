window.echoBossSamples=[];
window.echoAuditPrep=()=>{for(const t of PREP_HERO_TYPES){profile.unlocked[t]=true;profile.heroLevels[t]=20;}};
const af317EchoTraceDraw=draw;
draw=function(...args){
 const ret=af317EchoTraceDraw.apply(this,args);
 if(!playing||gameMode!=='echo')return ret;
 const b=units.find(u=>u._af205Boss&&u.hp>0);
 if(!b)return ret;
 const last=window.echoBossSamples.at(-1);
 if(last&&elapsed-last.t<.11)return ret;
 if(window.echoBossSamples.length>=1000)return ret;
 const near=units.filter(o=>o!==b&&o.hp>0&&Math.abs(o.x-b.x)<.18&&Math.abs(o.lane-b.lane)<=1&&o._vis);
 window.echoBossSamples.push({t:elapsed,card:b.heroType,hp:b.hp,atk:b.atk,x:b.x,lane:b.lane,
  px:b._vis?.px||0,maxNear:Math.max(0,...near.map(o=>o._vis.px||0)),n:near.length,pulse:b.attackPulse||0});
 return ret;
};
window.echoAuditFinal=()=>{
 const r=af203Run;
 if(!playing||gameMode!=='echo'||r.wave!==1||r.enemies.size)throw Error('not a fresh Echo run');
 r.wave=3;af203BeginWave(r);
};
