'use strict';
// FL2 (FL1 superset) — atlas minions: DISTANCE-STRIDE (screen px), FOOT-LOCK (planted-sole table) and INERTIAL-BLEND.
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
// A-atlas walk tables measured in game (px units = body heights), n walk frames.
const FLA={
 afn_kehribar_sovalye:{n:8,D:[0.216,0.049,0.006,0.025,0.086,0.087,0.108,0.251]},
 afn_zincir_kiran:{n:4,D:[0,0.226,0.145,0.138]},
 afn_kirik_kuklaci:{n:4,D:[0.227,0.01,0.329,0.234]},
 afn_donuk_mizrakci:{n:4,D:[0.029,0.153,0.147,0.098]},
 afn_kapi_ustasi:{n:4,D:[0.287,0.243,0.328,0.043]}
};
const PAW=26; // gece_yirticisi 32-frame paw atlas: measured planted-paw travel per cycle (was 48)
const helper=`
 /* CLAUDE-FL1: atlas DISTANCE-STRIDE + FOOT-LOCK + INERTIAL-BLEND (yalnız çizim). */
 const afFL=${JSON.stringify(FL)},afFLA=${JSON.stringify(FLA)},afFLStrideOnly={afn_alize_bicakli:1},afFLLock=1,afFLTau=.12;
 function afFLE(type){const D=afFL[type];return D?D.reduce((a,b)=>a+b,0):0;}
 function afFLEpx(type,px){const A=afFLA[type];if(A)return A.D.reduce((a,b)=>a+b,0)*px;const E=afFLE(type);return E?E*px/geometry[type].height:0;}
 function afFLStep(st,type,x,px,facing,moving){
   const Ep=afFLEpx(type,px);if(!Ep)return false;
   const dx=Number.isFinite(st.flX)?(x-st.flX)*facing:0;st.flX=x;
   if(moving&&dx>0&&dx<px*.5)st.walk=(st.walk+dx/Ep)%1;
   return true;
 }
 function afFLOffset(st,type,state,frame,px,now){
   const A=afFLA[type],D=A?A.D:afFL[type];if(!D)return 0;let target=0;const n=D.length,unit=A?px:px/geometry[type].height;if(A)frame=Math.min(n-1,Math.floor(st.walk*n));
   if(state==='walk'){const E=D.reduce((a,b)=>a+b,0);let P=0,m=0,c=0;for(let f=0;f<n;f++){if(f===frame)P=c;m+=c-E*(f+.5)/n;c+=D[f];}
     target=(P-E*st.walk-m/n)*unit*afFLLock*(afFLStrideOnly[type]?0:1);}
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
 ['     const sprite = afA04Draw(u,ctx,st,now,x,y,', '     const sprite = afA04Draw(u,ctx,st,now,x+facing*afFLOffset(st,type,moving?"walk":"idle",0,px,now),y,'],
 ['const sp=afA08Draw(u,ctx,st,now,x,y,', 'const sp=afA08Draw(u,ctx,st,now,x+facing*afFLOffset(st,type,moving?"walk":"idle",0,px,now),y,'],
 ['const sp=afA09Draw(u,ctx,st,now,x,y,', 'const sp=afA09Draw(u,ctx,st,now,x+facing*afFLOffset(st,type,moving?"walk":"idle",0,px,now),y,'],
 ['const sp=afA11Draw(u,ctx,st,now,x,y,', 'const sp=afA11Draw(u,ctx,st,now,x+facing*afFLOffset(st,type,moving?"walk":"idle",0,px,now),y,'],
 ['const sp=afA12Draw(u,ctx,st,now,x,y,', 'const sp=afA12Draw(u,ctx,st,now,x+facing*afFLOffset(st,type,moving?"walk":"idle",0,px,now),y,'],
];
module.exports={edits,FL,FLA,PAW};
