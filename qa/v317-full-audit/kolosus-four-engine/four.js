// Isolated QA only: four private hands all deploy to the PvE ally side.
// Team metadata identifies the queue seat, not competitive unit behavior.
function createFourEngineProbe(engine,initial){
 const states=new Map(),last=new Map();
 function clone(s){return {...s,hand:[...s.hand],disc:[...s.disc],queue:[...s.queue],draws:[...s.draws]};}
 for(let s=1;s<=4;s++)states.set(s,clone(initial));
 let order=0;
 return {
  read(seat){return states.has(seat)?clone(states.get(seat)):null;},
  apply(row){
   const seat=row?.seat,team=seat%2?'A':'B';
   if(!states.has(seat)||row.team!==team)return {ok:false,code:'wrong_seat'};
   const {seq,order:o,cardId,lane,x}=row,prev=last.get(seat);
   if(!Number.isSafeInteger(o)||o<1||!Number.isSafeInteger(seq)||seq<1||
      !Number.isSafeInteger(cardId)||cardId<1||cardId>12||![0,1,2].includes(lane)||
      (x!==null&&(!Number.isFinite(x)||x<.035||x>.52)))return {ok:false,code:'invalid_row'};
   if(prev&&seq===prev.seq){
    if(o!==prev.order||cardId!==prev.cardId||lane!==prev.lane||x!==prev.x)return {ok:false,code:'sequence_conflict'};
    return {ok:true,duplicate:true,result:{...prev.result}};
   }
   if(o!==order+1||seq!==(prev?.seq??0)+1)return {ok:false,code:'sequence_gap'};
   const base=engine.read();
   let result;
   try{
    engine.write(clone(states.get(seat)));
    const r=engine.send({type:'playCard',side:'ally',cardId,lane,x});
    if(typeof r?.ok!=='boolean')throw new Error('missing engine verdict');
    result={ok:r.ok,code:r.code,type:r.type,cost:r.cost,unit:r.unit,spawnedCount:r.spawnedCount};
    if(result.ok)states.set(seat,clone(engine.read()));
   }finally{engine.write(base);}
   order=o;last.set(seat,{seq,order:o,cardId,lane,x,result});
   return {ok:true,result:{...result}};
  }
 };
}
