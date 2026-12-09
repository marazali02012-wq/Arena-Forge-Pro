'use strict';
// Freeze each QA seat's own ID-to-card mapping by permuting only known native deck cards.
function makeSeatDecks(source,firstIds,hand){
 if(source.length!==12||new Set(source.map(x=>x.id)).size!==12||
    firstIds.length!==4||new Set(firstIds).size!==4||hand.length!==5||new Set(hand).size!==5||!(firstIds.every(id=>source.some(c=>c.id===id))&&hand.every(id=>source.some(c=>c.id===id))))throw Error('invalid native deck');
 const ids=source.map(c=>c.id).sort((a,b)=>a-b);
 if(ids.some((id,i)=>id!==i+1))throw Error('non-native IDs');
 return firstIds.map(id=>{
  const order=[source.find(c=>c.id===id),...source.filter(c=>c.id!==id)];
  const cards=Object.fromEntries(order.map((c,i)=>[i+1,{...c,id:i+1,slotIndex:i%2}]));
  const start=[1,...hand.filter(id=>id!==1)].slice(0,5);
  const queue=ids.filter(id=>!start.includes(id));
  return {cards,hand:start,queue,disc:[],draws:[]};
 });
}
if(typeof module!=='undefined')module.exports={makeSeatDecks};
