'use strict';
// Claude 13.12.2026 · 1v1 native duel drop rule: rejoin within the window, otherwise the server bot plays the seat;
// both seats offline past ABORT ends the match unsettled. Runs the pinned referee pack in a Node VM.
// usage: AFP_DUEL_PACK=…/arena.engine.json node --test sunucu/duel/bot-takeover.test.cjs
const test=require('node:test'),assert=require('node:assert/strict'),{EventEmitter}=require('node:events');
const pack=process.env.AFP_DUEL_PACK;
process.env.AFP_DUEL_BOT_MS='1500';process.env.AFP_DUEL_ABORT_MS='2500';process.env.AFP_DUEL_BOT_GAP_MS='300';
const profiles=require('../kolosus/profiles.cjs');
profiles.loadProfiles=async()=>[null,null];
const ref=require('./referee.cjs'),open=ref.openDuel;let bots=0;
ref.openDuel=async(...a)=>{const g=await open(...a),b=g.bot;g.bot=async s=>{bots++;return b(s)};return g};
const {factory}=require('./host.cjs');
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function sock(){const w=Object.assign(new EventEmitter(),{readyState:1,nativeDuel:true,bufferedAmount:0,msgs:[],
 send(raw){this.msgs.push(JSON.parse(raw))},close(){if(this.readyState===3)return;this.readyState=3;this.emit('close')}});return w}
const admin={from:()=>({select:()=>({in:async(_c,ids)=>({data:ids.map(user_id=>({user_id,server_managed:true}))})})}),rpc:async()=>({data:0})};
function setup(){
 const host=factory({AFP_REFEREE_ENGINE:'vm',AFP_DUEL_PACK:pack},admin);
 const a=sock(),b=sock();
 return {host,a,b,players:[{ws:a,user:{id:'u1'},trophies:1},{ws:b,user:{id:'u2'},trophies:1}]};
}
const matchId=ws=>ws.msgs.find(m=>m.type==='match_found')?.matchId;
test('production defaults stay 25 s bot and 60 s abort',()=>{
 const src=require('node:fs').readFileSync(__dirname+'/host.cjs','utf8');
 assert.match(src,/AFP_DUEL_BOT_MS\)\|\|25000/);assert.match(src,/AFP_DUEL_ABORT_MS\)\|\|60000/);
});
test('dropped seat is played by the server bot after the window; partner keeps receiving state',{skip:!pack,timeout:60000},async()=>{
 const {host,a,b,players}=setup();bots=0;
 await host.start('arena',players);await sleep(400);
 b.close();const before=a.msgs.length;
 await sleep(1000);assert.equal(bots,0,'no bot inside the window');
 await sleep(2500);assert.ok(bots>0,'bot took the seat');
 assert.ok(a.msgs.length>before&&a.msgs.at(-1).type!=='battle_result'||a.msgs.some(m=>m.type==='battle_result'),'partner still served');
 assert.ok(host.has('u1'),'match still running');
 a.close();await sleep(3000);assert.equal(host.has('u1'),false,'both offline aborts');
});
test('rejoin inside the window restores the seat without a bot',{skip:!pack,timeout:60000},async()=>{
 const {host,a,b,players}=setup();bots=0;
 await host.start('arena',players);await sleep(400);const id=matchId(a);
 b.close();await sleep(700);
 const b2=sock();host.rejoin(b2,'u2',id);
 assert.equal(b2.msgs[0].type,'rejoin_ok');assert.equal(b2.msgs[0].matchId,id);
 await sleep(2500);assert.equal(bots,0);assert.ok(b2.msgs.some(m=>m.type==='battle_state'),'rejoined socket gets state');
 assert.throws(()=>host.rejoin(sock(),'intruder',id),/rejoin_not_available/);
 a.close();b2.close();await sleep(3000);assert.equal(host.has('u2'),false);
});
