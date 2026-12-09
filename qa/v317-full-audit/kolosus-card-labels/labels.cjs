'use strict';
function validateCardLabels(hands,source){
 if(!Array.isArray(hands)||!Array.isArray(source)||hands.length!==4||source.length!==4)throw Error('invalid seat labels');
 return hands.map((hand,i)=>{
  const raw=source[i];
  if(!Array.isArray(raw)||raw.length!==hand.length)throw Error('invalid hand labels');
  const map=new Map();
  for(const item of raw){
   const {id,cost,name}=item;
   if(!hand.includes(id)||map.has(id)||!Number.isInteger(cost)||cost<1||cost>12||
     typeof name!=='string'||name.trim()!==name||!name||name.length>64||/[\u0000-\u001F\u007F]/.test(name))throw Error('invalid card label');
   map.set(id,{id,name,cost});
  }
  return hand.map(id=>map.get(id));
 });
}
function forSeat(data,seat){return (data?.[seat-1]??[]).map(card=>({...card}));}
module.exports={validateCardLabels,forSeat};
