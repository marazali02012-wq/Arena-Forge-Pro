'use strict';
// FL1 — atlas minions: DISTANCE-STRIDE (screen px), FOOT-LOCK (planted-sole table) and INERTIAL-BLEND.
// Render only: unit x, speed, targets, damage, timing and saves are untouched. Flying/wheeled/other paths unchanged.
// D = planted-sole backward travel per walk frame in atlas units, measured from each walk atlas (qa/phase28-claude-fbx).
const FL={
 af37_golge_suikastci:[26, 3.5, 9.0, 0, 23, 2, 0, 3],
 afn_ayaz_kalkanlisi:[4.5, 46.0, 0, 0, 0, 41.0, 0, 7.5],
 afn_buz_zurnacisi:[52.5, 17.5, 1.5, 10, 0, 0, 1.5, 52],
 afn_firtina_baglayici:[3.5, 37.5, 0.5, 41.0, 0, 37.5, 0.5, 39.0],
 afn_kar_fenercisi:[3.5, 29, 0, 45.0, 3.5, 30.5, 0, 46.5],
 afn_kutup_kiricisi:[1.5, 4.0, 0.5, 11.5, 0, 13.0, 0.5, 0],
 afn_mantar_davulcusu:[3, 38.5, 0, 25.5, 38, 10.5, 0, 28.5],
 afn_ocak_dovucusu:[56.5, 43.0, 0, 0, 0, 30, 0, 15],
 afn_sedef_pervane:[0, 7.5, 54.0, 15.0, 2.5, 0, 54.0, 0],
 afn_toprak_yarici:[0.5, 5.0, 0, 16, 12.5, 7.0, 0, 0],
 afn_alize_bicakli:[48.5, 11.5, 5.5, 14, 19.5, 16.0, 0, 18.5]
};
const PAW=26; // gece_yirticisi 32-frame paw atlas: measured planted-paw travel per cycle (was 48)
const helper=`
 /* CLAUDE-FL1: atlas DISTANCE-STRIDE + FOOT-LOCK + INERTIAL-BLEND (yalnız çizim). */
 const afFL=${JSON.stringify(FL)},afFLStrideOnly={afn_alize_bicakli:1},afFLLock=1,afFLTau=.05;
 function afFLE(type){const D=afFL[type];return D?D.reduce((a,b)=>a+b,0):0;}
 function afFLStep(st,type,x,px,facing,moving){
   const E=afFLE(type);if(!E)return false;
   const dx=Number.isFinite(st.flX)?(x-st.flX)*facing:0;st.flX=x;
   if(moving&&dx>0&&dx<px*.5)st.walk=(st.walk+dx/(E*px/geometry[type].height))%1;
   return true;
 }
 function afFLOffset(st,type,state,frame,px,now){
   const D=afFL[type];if(!D)return 0;let target=0;
   if(state==='walk'){const E=afFLE(type);let P=0,m=0,c=0;for(let f=0;f<8;f++){if(f===frame)P=c;m+=c-E*(f+.5)/8;c+=D[f];}
     target=(P-E*st.walk-m/8)*px/geometry[type].height*afFLLock*(afFLStrideOnly[type]?0:1);}
   const dt=Math.max(0,Math.min(.1,now-(Number.isFinite(st.flT)?st.flT:now)));st.flT=now;
   if(st.flF!==frame||st.flS!==state){st.flB=(Number.isFinite(st.flO)?st.flO:target)-target;st.flF=frame;st.flS=state;}
   st.flB=(st.flB||0)*Math.exp(-dt/afFLTau);st.flO=target+st.flB;
   return st.flO;
 }
`;
const edits=[
 [" function draw(u, ctx, now, x, y, px) {\n   const type = u.heroType;", helper+" function draw(u, ctx, now, x, y, px) {\n   const type = u.heroType;"],
 ["   if (moving) st.walk = (st.walk + distance / geometry[type].stride) % 1;", "   if (!afFLStep(st, type, x, px, facing, moving) && moving) st.walk = (st.walk + distance / geometry[type].stride) % 1;"],
 ["       if(dx>=0 && dx<px*2) st.pawPhase=((st.pawPhase||0)+dx/(48.0*sc))%1;", "       if(dx>=0 && dx<px*2) st.pawPhase=((st.pawPhase||0)+dx/("+PAW+".0*sc))%1;"],
 ["   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, x, y, px,", "   const afFLx = x + facing * afFLOffset(st, type, useSpecial ? 'skill' : state, frame, px, now);\n   const sprite = drawFrame(ctx, type, useSpecial ? 'skill' : state, frame, afFLx, y, px,"],
];
module.exports={edits,FL,PAW};
