window.qaG12=(()=>{
 const stop=()=>{if(af316Raf)cancelAnimationFrame(af316Raf)};
 let records=[],seed=0,labels=[],probes=[];
 const txt=ctx.fillText;
 ctx.fillText=function(s,x,y,...rest){
  if(['ÜST','ORTA','ALT','TOPRAK ÇIKIŞI','ÖN SINIR'].includes(s))labels.push([s,x,y,ctx.measureText(s).width,ctx.font,ctx.textBaseline]); return txt.call(this,s,x,y,...rest);
 };
 function cursor(x,y){const r=canvas.getBoundingClientRect();return{clientX:r.left+r.width*x/W,clientY:r.top+r.height*y/H};}
 const original=afV320CaptionSlot;
 afV320CaptionSlot=function(x,y,h,s,t){
  const q=original(x,y,h,s,t),p=(af310AbilityPillRects||[]).slice();
  const overlap=!!q&&q.y<=H*.31&&p.some(r=>r.t<q.y+6&&r.b>q.y-s-6&&q.x+h+4>r.l&&q.x-h-4<r.r);
  records.push({q,overlap,p,w:W,h:H,t});return q;
 };
 const make=(type,team,lane,x,uid)=>{
  const st=heroStats(type);
  return {uid,heroType:type,team,lane,x,hp:3000,maxHp:3000,atk:st.atk,cd:.22,attackPeriod:st.period,isRoster:true,speed:0,power:st.power,mass:st.mass,dots:{},showLabelUntil:0,spawnedAt:-20,facingDir:team==='ally'?1:-1,_af285R:10.2};
 };
 return {
  start(){window.__AFPOnlineContext=null;window.__AFPQueueFallbackBypass=true;window.__afVsPass=true;
    try{startGame('arena')}finally{window.__afVsPass=false;window.__AFPQueueFallbackBypass=false}stop();window.__AF321_FORCE_2D=true;af321Mode='2d';},
  ready(){draw(0);return window.__AFPBattleSceneArtReady===true;},
  setup(wide,crowded){
   stop();elapsed=10;last=performance.now();lastPresentedFrame=last;af285ResetBattleEffects();AFX.clear();fallenUnits=[];shots=[];af323Shots=[];af323Resolved=[];combatTexts=[];
   if(af332B?.ally&&af332B?.enemy)af332B.ally.hero=af332B.enemy.hero='valen';
   af330SeedRng(8434);seed=8434;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
   showNotice('Arena etkinliği · Savaş alanı yenilendi');
   window.__nativeRects=()=>['battleProEvent','battleProMode','notice'].flatMap(id=>{
      const el=document.getElementById(id);if(!el)return [];
      const r=el.getBoundingClientRect(),cs=getComputedStyle(el),c=canvas.getBoundingClientRect();
      if(r.width<=0||r.height<=0||cs.visibility==='hidden'||cs.display==='none'||+cs.opacity<=0)return [];
      return [{id,l:(r.left-c.left)*W/c.width,r:(r.right-c.left)*W/c.width,t:(r.top-c.top)*H/c.height,b:(r.bottom-c.top)*H/c.height}];
   });
   units=[make('afn_toprak_yarici','ally',0,.44,701),make('af37_tas_devi','enemy',0,.56,702)];
   if(crowded)for(let j=0;j<8;j++)units.push(make(j%2?'af37_buz_muhafizi':'af37_kizil_duellocu',j%2?'enemy':'ally',j<4?0:j%3,.22+j*.08,710+j));
   const cardId=battleHandSlots[0],type='archer';if(!battleCardMap[cardId])throw Error('no card');
   battleCardMap[cardId].type=type; gold=10;updateHUD();renderBattleRoster();
   const x=laneX(.31);afBattleDragState={moved:true,preview:false,cardId,type,...cursor(x,laneY(2,x)),ghostUnits:[]};
   probes=[];for(let l=0;l<3;l++)for(const pct of [.12,.31,.50,.57,.78]){const x=laneX(pct);probes.push(afBattleResolveGhostPlacement({type,cardId,...cursor(x,laneY(l,x))}));}
   draw(0);stop();
  },
  step(){stop();records=[];labels=[];enemyClock=eventClock=enemyEnergy=enemyGoldClock=0;tick(last+40);stop();return {ts:elapsed,seed,game:af330State,portal:[allySharedHP,enemySharedHP],units:units.map(u=>[u.uid,u.hp,u.x,u.lane,u._af285S||0,u._afHits||0]),rec:records.slice(),labels:labels.slice(),placement:probes,energy:gold,native:window.__nativeRects(),err:window.__afLastDrawError||null}},
  shot(){return canvas.toDataURL('image/webp',.79)}
 };
})();
