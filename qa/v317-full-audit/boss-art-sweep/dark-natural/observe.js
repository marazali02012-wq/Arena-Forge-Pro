window.imperatorTrace=[];
const afpImparatorTraceDraw=draw;
draw=function(...args){
 const v=afpImparatorTraceDraw.apply(this,args);
 if(!playing||gameMode!=='duel'||window.imperatorTrace.length>=170)return v;
 const b=units.find(u=>u._afp263Boss==='afp263:boss_bosluk_imparatoru');
 if(b){const a=b._afp286?.last;
  window.imperatorTrace.push({t:elapsed,type:a?.type||(b._afp263Last?.id==='boss_bosluk_imparatoru'?'own-atlas-fallback':null),state:a?.state||null,frame:a?.frame??null,cls:b._vis?.cls??null,hp:b.hp,x:b.x});}
 return v;
};
