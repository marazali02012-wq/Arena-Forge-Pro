window.colBossRecords={paint:[],normal:[],special:[],notices:[]};
const colR=window.colBossRecords,colDraw=afpDrawColossusBossV36074,colHit=af323ApplyHit,colDeal=af327DealDamage,colNotice=showNotice;
const colActive=()=>gameMode==='boss'&&!!window.__AFPColossusPvEContext?.active;
const colBoss=u=>u?._afpBossArtKey==='colossus.stone_golem';
afpDrawColossusBossV36074=function(u){
 const ok=colDraw.apply(this,arguments),p=u?._afp286c?.last;
 if(colActive()&&colBoss(u)&&colR.paint.length<350&&!colR.paint.some(q=>q.t===elapsed)){
  colR.paint.push({t:elapsed,x:u.x,hp:u.hp,kind:p?.kind||null,frame:p?.frame??null,ok:Boolean(ok),visible:!!u._vis});
 }
 return ok;
};
showNotice=function(s){
 if(colActive()&&colR.notices.length<60)colR.notices.push({t:elapsed,text:String(s)});
 return colNotice.apply(this,arguments);
};
af323ApplyHit=function(u,v){
 const hp=v.hp,ret=colHit.apply(this,arguments);
 if(colActive()&&(colBoss(u)||colBoss(v))&&hp>v.hp)colR.normal.push({t:elapsed,from:colBoss(u)?'boss':'ally',loss:hp-v.hp});
 return ret;
};
af327DealDamage=function(u,d,o){
 const ret=colDeal.apply(this,arguments);
 if(colActive()&&u.team==='ally'&&ret>0&&/^boss_/.test(o?.kind||''))colR.special.push({t:elapsed,kind:o.kind,loss:ret,lane:u.lane});
 return ret;
};
