window.queenAuditLevel=()=>{const r=afpBossRaidState();r.level=5;r.activeLevel=0;};
const qR=window.queenAuditData={paint:[],hits:[],notice:[],linked:[],labels:[],numbers:0,poisonSamples:0,webSamples:0};
const qDraw=afp286DrawBossRig,qHit=af323ApplyHit,qNotice=showNotice,qFrameDraw=draw,qText=addCombatText;
const qIs=u=>u?._afpBossArtKey==='boss.spider_queen',qMode=()=>gameMode==='boss'&&!window.__AFPColossusPvEContext?.active;
afp286DrawBossRig=function(u){
 const ok=qDraw.apply(this,arguments);
 if(qMode()&&qIs(u)&&qR.paint.length<1000){
  const l=u._afp286?.last,prev=qR.paint.at(-1);
  if(!prev||elapsed-prev.t>=.10)qR.paint.push({t:elapsed,x:u.x,hp:u.hp,ok,kind:l?.type||null,
    visualClass:u._vis?.cls||null,pulse:u.attackPulse||0,walk:u._afp286?.a?.wW||0});
 }
 return ok;
};
af323ApplyHit=function(u,v){
 const h=v.hp,k=qHit.apply(this,arguments);
 if(qMode()&&(qIs(u)||qIs(v))&&v.hp<h)qR.hits.push({t:elapsed,from:qIs(u)?'queen':'ally',loss:h-v.hp});
 return k;
};
showNotice=function(s){if(qMode()&&qR.notice.length<90)qR.notice.push({t:elapsed,s:String(s)});return qNotice.apply(this,arguments);};
addCombatText=function(x,y,txt,...other){
 if(qMode()){if(/^-\d/.test(String(txt)))qR.numbers++;
  else if(['ZEHİR','AĞA TAKILDI','KRALİÇE ZEHİRİ'].includes(txt))qR.labels.push(txt);}
 return qText.call(this,x,y,txt,...other);
};
draw=function(...args){
 const k=qFrameDraw.apply(this,args);
 if(!playing||!qMode())return k;
 qR.poisonSamples+=units.filter(u=>u.team==='ally'&&af317QuietMinion(u)&&u.spiderPoisonUntil>elapsed).length;
 qR.webSamples+=units.filter(u=>u.team==='ally'&&af317QuietMinion(u)&&u.spiderWebUntil>elapsed).length;
 const u=units.find(qIs);
 const prev=qR.linked.at(-1);
 if(u&&qR.linked.length<1000&&(!prev||elapsed-prev.t>.15))
  qR.linked.push({t:elapsed,queen:u.hp/u.maxHp,portal:enemySharedHP/TOWER_MAX_HP});
 return k;
};
