'use strict';
// Standalone stdio fixture. No listeners, sockets, production login or public endpoint.
const {createInterface}=require('node:readline');
const {createFourSeatRoom}=require('../kolosus-roster-probe/room.cjs');
const {createMatchState}=require('../kolosus-match-state/match-state.cjs');
const {createCardIntake}=require('../kolosus-match-state/card-intake.cjs');
const room=createFourSeatRoom(), match=createMatchState(room,{maxHp:100});
const ids=['a1','b1','a2','b2'], players=ids.map(id=>room.join(id));
ids.forEach((id,i)=>room.ready(id,players[i].generation));
if(!match.start().ok)throw new Error('invalid fixture');
const intake=createCardIntake(room,match);
const rl=createInterface({input:process.stdin});
rl.on('line',line=>{
 const req=JSON.parse(line);
 if(req.op==='card')console.log(JSON.stringify(intake.submit(ids[req.seat-1],players[req.seat-1].generation,req.card)));
 else if(req.op==='peek')console.log(JSON.stringify(intake.peek()));
 else if(req.op==='ack')console.log(JSON.stringify(intake.ack(req.order)));
 else throw new Error('invalid fixture command');
});
