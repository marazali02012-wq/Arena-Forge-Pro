'use strict';
function need(x,m){if(!x)throw Error(m);}
function eq(a,b,m){need(JSON.stringify(a)===JSON.stringify(b),m);}
function cut(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);need(i>=0&&j>i,'extract '+a);return s.slice(i,j);}
async function audit(original,wire,wireJournal,createJournal){
 const base=wire(original),full=wireJournal(original,wire);need(full.edits.length===49,'edit count');new Function(full.source);
 let back=full.source;for(const [a,b] of [...full.edits].reverse()){need(back.split(b).length===2,'reverse');back=back.replace(b,a);}need(back===original,'reverse original');
 const checks=[];
 function fixture(src,mode='colossus',limits={}){
  let now=10000;const sent=[],relayed=[],outcomes=[],journal=createJournal(limits);
  const ws1={userId:'u1',roomId:'r'},ws2={userId:'u2',roomId:'r'};
  const commander=uid=>({hero:'hero',level:1,abilities:[{id:'a',level:1},{id:'b',level:1}],deck:Array(12).fill('card'),netRev:1,userId:uid,name:'private'});
  const room={id:'r',recordId:'row',modeId:mode,...(mode==='colossus'?{tournamentId:'t'}:{}),status:'started',seats:{1:'u1',2:'u2'},setups:new Map([['u1',commander('u1')],['u2',commander('u2')]]),clients:new Map([['u1',{seat:1,socket:ws1}],['u2',{seat:2,socket:ws2}]]),sockets:[ws1,ws2],lastActionAt:new Map(),actionSeq:0,concedeFrom:0};
  const init=journal.begin(room,123,10000);
  const deps={activeRooms:new Map([['r',room]]),Date:{now:()=>now},ktJournal:journal,send:(ws,type,payload)=>sent.push({type,payload}),relayAction:(r,p,frame)=>relayed.push(frame),ACTIONS_PER_SECOND:12,finishRoom:(r,x)=>{r.status='finished';outcomes.push(x);r.ktActionJournal=journal.seal(r,x,now);},ktRouting:null,sendFinalVerdict:()=>{}};
  const fn=new Function(...Object.keys(deps),cut(src,'const UNIT_STAT_LIMITS =','function finalDigest(')+'\n'+cut(src,'async function handleMessage(',"wss.on('connection'")+'\nreturn handleMessage;')(...Object.values(deps));
  async function act(seat,seq,type='moveCommander',payload={lane:1},opts={}){now=opts.now??now+100;const ws=opts.ws||[null,ws1,ws2][seat];const net=seq===null?{}:{_net:{seq,matchId:'spoof',userId:'spoof',seat:9}};await fn(ws,{type:'action',actionType:type,payload:{...payload,...net}});}
  function seal(outcome={kind:'consensus',reason:'objective',winnerSeat:1}){return journal.seal(room,outcome,now);}
  return {room,init,journal,act,seal,sent,relayed,outcomes};
 }
 const f=fixture(full.source);need(f.init.ok,'start');await f.act(1,1);await f.act(2,1,'playCard',{lane:2,heroType:'card',cardId:'card',level:1});await f.act(1,2,'castAbility',{lane:0,slot:0});const j=f.seal();
 eq(j.actions.map(a=>[a.seq,a.seat,a.actionType]),[[1,1,'moveCommander'],[2,2,'playCard'],[3,1,'castAbility']],'order');
 eq(j.actions.map(a=>a.payload._net.userId),['u1','u2','u1'],'auth identity');need(j.issues.length===0&&!j.verified,'not verified');checks.push('ordered_authenticated_actions');
 need(!JSON.stringify(j).includes('private')&&!JSON.stringify(j).includes('spoof'),'private or spoof fields');checks.push('minimized_header');
 f.relayed[0].payload.lane=2;f.room.setups.get('u1').deck[0]='changed';need(j.actions[0].payload.lane===1&&j.header.players[0].commander.deck[0]==='card','alias');need(Object.isFrozen(j.actions[0].payload)&&Object.isFrozen(j.header.players[0].commander.deck),'freeze');checks.push('immutable_copy');
 need(f.seal({kind:'disputed'})===j,'seal idempotent');need(!f.journal.append(f.room,{seq:4},10400).ok,'sealed append');checks.push('terminal_immutable');
 const invalid=fixture(full.source);await invalid.act(1,1,'invalid');await invalid.act(1,1,'moveCommander',{lane:99});await invalid.act(1,1);await invalid.act(1,2,'moveCommander',{lane:1},{now:10301});need(invalid.seal().actions.length===1&&invalid.room.actionSeq===1,'invalid action recorded');checks.push('rejected_and_rate_limited_not_recorded');
 const stale=fixture(full.source);let rejected=false;try{await stale.act(1,1,'moveCommander',{lane:1},{ws:{userId:'u1',roomId:'r'}});}catch(e){rejected=e.message==='stale_room_socket';}need(rejected&&stale.seal().actions.length===0,'stale socket');checks.push('stale_socket_excluded');
 const concede=fixture(full.source);await concede.act(2,1,'concede');await concede.act(2,2,'concede');need(concede.seal({kind:'consensus',reason:'concede',winnerSeat:1}).actions.length===1,'repeat concede');checks.push('concede_once');
 const overflow=fixture(full.source,'colossus',{maxActions:2});await overflow.act(1,1);await overflow.act(2,1);await overflow.act(1,2);need(overflow.room.status==='finished'&&overflow.relayed.length===2&&overflow.room.actionSeq===2&&overflow.room.ktActionJournal.issues.includes('journal_capacity')&&overflow.outcomes.length===1,'overflow');checks.push('bounded_fail_closed');
 const bytes=fixture(full.source,'colossus',{maxChars:1});await bytes.act(1,1);need(bytes.relayed.length===0&&bytes.room.status==='finished','byte cap');checks.push('character_budget');
 const missing=fixture(full.source);await missing.act(1,null);await missing.act(2,4);await missing.act(2,4);const mj=missing.seal();need(mj.issues.includes('missing_client_sequence')&&mj.issues.includes('client_sequence_gap_or_repeat')&&mj.actions.length===3,'sequence diagnostic');checks.push('missing_or_repeated_sequence_flagged');
 const clock=fixture(full.source);await clock.act(1,1,'moveCommander',{lane:1},{now:9900});await clock.act(2,1,'moveCommander',{lane:1},{now:9800});const cj=clock.seal();need(cj.issues.includes('before_start')&&cj.issues.includes('clock_regression'),'clock diagnostics');checks.push('clock_flags');
 const gap=fixture(full.source);gap.room.actionSeq=2;need(gap.seal().issues.includes('server_sequence_gap'),'gap');checks.push('server_gap_flag');
 const old=fixture(base.source,'arena'),next=fixture(full.source,'arena');for(const x of [old,next]){await x.act(1,1);await x.act(2,1);await x.act(1,2,'concede');}eq(old.relayed,next.relayed,'Arena relay');eq(old.sent,next.sent,'Arena responses');need(next.seal()===null,'Arena journal');checks.push('ordinary_arena_unchanged');
 return {checks,edits:full.edits.length,scope:'actual extracted relay action handler, mocked transport; process-local journal, no combat verification'};
}
module.exports={audit};
if(require.main===module){const fs=require('node:fs'),crypto=require('node:crypto'),bytes=fs.readFileSync(process.argv[2]);need(crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')==='324d891a17a559e8013bcda0c88279010cd46fa1','wrong source');audit(bytes.toString('utf8'),require('./wire-server.cjs').wire,require('./journal-wire.cjs').wireJournal,require('./action-journal.cjs').createJournal).then(r=>console.log(JSON.stringify(r,null,2))).catch(e=>{console.error(e);process.exitCode=1;});}
