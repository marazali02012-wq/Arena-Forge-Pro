'use strict';
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs');
const ctx=vm.createContext({});
vm.runInContext(fs.readFileSync('../kolosus-four-engine/four.js','utf8').replace(
 'engine.send({type:\'playCard\',side:\'ally\',cardId,lane,x});',
 process.env.QA_COOP?'engine.send({type:\'playCard\',side:\'ally\',cardId,lane,x});':"engine.send({type:'playCard',side:'ally',cardId,lane,x},{seat,team});"),ctx);
const {teamCommand}=require('./team.cjs'),observed=[];
const state={energy:2,hand:[1],disc:[],queue:[],draws:[]};
const probe=ctx.createFourEngineProbe({read:()=>state,write:()=>{},send:(cmd,seat)=>{observed.push(seat?teamCommand(seat.team,cmd):cmd);return {ok:true};}},state);
[1,2,3,4].forEach(i=>assert.ok(probe.apply({seat:i,team:i%2?'A':'B',order:i,seq:1,cardId:1,lane:0,x:.39}).result.ok));
assert.deepEqual(observed.map(x=>x.side),['ally','enemy','ally','enemy']);
assert.deepEqual(observed.map(x=>x.x),[.39,.61,.39,.61]);
console.log('PASS four commands preserve two engine sides and mirror only B coordinates');
