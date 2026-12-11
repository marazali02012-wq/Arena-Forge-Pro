'use strict';
// stdin is a trusted harness control pipe, not a remote protocol.
const {ColossusAdapter}=require('./colossus-adapter.cjs');
const readline=require('node:readline');
const ids=['fixture-1','fixture-2','fixture-3','fixture-4'];
const adapter=new ColossusAdapter({roomId:'p0-fixture',userIds:ids,
validateSetup:d=>d&&Array.isArray(d.deck)&&d.deck.length===12&&new Set(d.deck).size===12&&d.deck.every(v=>typeof v==='string')?{deck:d.deck}:null,
validateCommand:(d,id,setup)=>d?.type==='play'&&Number.isInteger(d.lane)&&d.lane>=0&&d.lane<3&&setup.deck.includes(d.card)?{type:'play',lane:d.lane,card:d.card}:null});
readline.createInterface({input:process.stdin,crlfDelay:Infinity}).on('line',line=>{try{const r=JSON.parse(line);let events;switch(r.op){case 'connect':events=adapter.connect(r.socket,r.id,r.afterSequence);break;case 'resume':events=adapter.connect(r.socket,r.id,r.afterSequence,{replaceExisting:true});break;case 'disconnect':events=adapter.disconnect(r.socket);break;case 'receive':events=adapter.receive(r.socket,r.message);break;case 'finish':events=adapter.finish(r.result);break;default:throw Error('invalid_control');}console.log(JSON.stringify({events}));}catch(e){console.log(JSON.stringify({error:e.message}));}});
