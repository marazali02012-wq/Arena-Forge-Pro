// QA-only adapter for the single local ally seat. Do not wire into live clients.
function createKolosusV317Probe(adapter,{seat,team}){
  if(seat!==1||team!=='A')throw new Error('V317 probe only supports the local ally seat');
  let last=null, result=null;
  const no=code=>({ok:false,code});
  return {apply(row){
    if(row?.seat!==seat||row.team!==team)return no('wrong_seat');
    const {order,seq,cardId,lane,x}=row;
    if(!Number.isSafeInteger(order)||order<1||!Number.isSafeInteger(seq)||seq<1||
       !Number.isSafeInteger(cardId)||cardId<1||cardId>12||![0,1,2].includes(lane)||
       (x!==null&&(!Number.isFinite(x)||x<.035||x>.52)))return no('invalid_row');
    if(last&&seq===last.seq){
      if(order!==last.order||cardId!==last.cardId||lane!==last.lane||x!==last.x)return no('sequence_conflict');
      return {ok:true,duplicate:true,result:{...result}};
    }
    if(seq!==(last?.seq??0)+1||order<=(last?.order??0))return no('sequence_gap');
    const applied=adapter.send({type:'playCard',side:'ally',cardId,lane,x});
    if(typeof applied?.ok!=='boolean')throw new Error('missing engine verdict');
    result={ok:applied.ok,code:applied.code,cost:applied.cost,type:applied.type,spawnedCount:applied.spawnedCount,unit:applied.unit};
    last={order,seq,cardId,lane,x};
    return {ok:true,result:{...result}};
  }};
}
