'use strict';
// Diagnostic only: real AFPServerBattleEngine closure, mocked combat primitives.
// Does not issue verified receipts, choose a winner, or modify the shared HTML.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),a=require('node:assert/strict');
const SHA='80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d';
const rearTypes=new Set(['af37_golge_suikastci','afn_toprak_yarici']);
const fail=code=>{throw Error(code);};
function projectAction(row){
 if(!row||![1,2].includes(row.seat)||!Number.isSafeInteger(row.seq)||row.seq<1||!Number.isSafeInteger(row.receivedAt))fail('invalid_action');
 const p=row.payload;if(!p||typeof p!=='object'||Array.isArray(p))fail('invalid_payload');
 if(!Number.isInteger(p.lane)||p.lane<0||p.lane>2)fail('invalid_lane');
 const type=row.actionType,out={lane:p.lane};
 if(type==='playCard'){
  if(typeof p.heroType!=='string'||!/^[a-z0-9_-]{1,48}$/i.test(p.heroType))fail('invalid_card');
  if(p.deployMode!=='normal'&&p.deployMode!=='behind-enemy')fail('missing_deployment_intent');
  const rear=p.deployMode==='behind-enemy';if(rear&&!rearTypes.has(p.heroType))fail('invalid_rear_card');
  if(!Number.isFinite(p.x)||p.x<(rear?.13:.035)||p.x>(rear?.87:.52))fail('invalid_x');
  Object.assign(out,{heroType:p.heroType,deployMode:p.deployMode,x:row.seat===1?p.x:1-p.x});
 }else if(type==='castAbility'){
  if(!Number.isInteger(p.slot)||p.slot<0||p.slot>1||!Number.isFinite(p.x)||p.x<0||p.x>1)fail('invalid_ability');
  Object.assign(out,{slot:p.slot,x:row.seat===1?p.x:1-p.x});
 }else if(type!=='moveCommander')fail('unsupported_objective_action');
 return {seq:row.seq,seat:row.seat,at:row.receivedAt,type,payload:out};
}
function compile(record){
 if(!record||!record.body||!/^[0-9a-f]{64}$/.test(record.journalHash||''))fail('invalid_record');
 const j=record.body,h=j.header,t=j.terminal;
 if(j.verified!==false||j.scope!=='server_observed_peer_relay'||!Array.isArray(j.issues)||j.issues.length||h?.mode!=='colossus'||h.version!==1||!Array.isArray(h.players)||h.players.length!==2||!Number.isInteger(h.seed)||h.seed<1||h.seed>0xffffffff||!Number.isSafeInteger(h.startAt)||!Number.isSafeInteger(t?.endedAt)||t.endedAt<h.startAt||t.kind!=='consensus'||t.reason!=='objective'||!Array.isArray(j.actions)||j.actions.length>4608)fail('ineligible_journal');
 const ids=h.players.map((p,i)=>{if(!p||p.seat!==i+1||typeof p.userId!=='string'||!p.userId)fail('invalid_roster');return p.userId;});
 if(ids[0]===ids[1]||!h.matchId||!h.tournamentId||!h.recordId)fail('invalid_identity');
 let last=h.startAt;const seqs=[0,0];
 const actions=j.actions.map((row,i)=>{const p=projectAction(row);if(p.seq!==i+1||p.at<last||p.at>t.endedAt)fail('invalid_order');const n=row.payload._net;if(!n||n.matchId!==h.matchId||n.userId!==ids[p.seat-1]||n.seat!==p.seat||n.seq!==++seqs[p.seat-1])fail('invalid_network_sequence');last=p.at;return {...p,at:p.at-h.startAt};});
 // Deliberately omit peer outcome, claimed commander stats and all peer state.
 // DB-provided journalHash is a binding, not independently recomputed here.
 return {scope:'projected_input_not_verified',journalHash:record.journalHash,matchId:h.matchId,tournamentId:h.tournamentId,recordId:h.recordId,seed:h.seed,players:ids,observedDurationMs:t.endedAt-h.startAt,actions};
}
function prepare(raw){
 a.equal(crypto.createHash('sha256').update(raw).digest('hex'),SHA);
 const s=raw.toString('utf8'),start=s.indexOf('window.AFPServerBattleEngine=(function(){'),end=s.indexOf('/* v3.34.35: narrow bridge',start);a.ok(start>=0&&end>start);
 const original=s.slice(start,end),anchor="!['arena','secret','dark','flag'].includes(config.modeId)";
 a.equal(original.split(anchor).length,2);
 const candidate=original.replace(anchor,"!['arena','secret','dark','flag','colossus'].includes(config.modeId)");
 a.equal(candidate.replace("!['arena','secret','dark','flag','colossus'].includes(config.modeId)",anchor),original);new Function(candidate);
 // Verify actual rear rules and wire serialization in frozen source.
 a.ok(s.includes("assassin:'af37_golge_suikastci'"));a.ok(s.includes("earth:'afn_toprak_yarici'"));
 a.ok(s.includes("function af264RearCard(type){return type===AF264.assassin||type===AF264.earth;}"));
 a.ok(s.includes("deployMode:cmd.deployMode==='behind-enemy'?'behind-enemy':'normal'"));
 return {original,candidate};
}
function fixture(src){
 const calls=[],types=['archer',...rearTypes],deck=Array.from({length:12},(_,i)=>types[i%types.length]);
 const env={window:{},playing:false,gameMode:'',HERO_INFO:Object.fromEntries(types.map(t=>[t,{}])),af329:{},battleHandSlots:types.map((_,i)=>'c'+i),battleCardMap:Object.fromEntries(types.map((t,i)=>['c'+i,{type:t}])),af327E:{},af330State_:()=>({}),af330Command:c=>{calls.push(['ally',c]);return {ok:true};},af329Command:c=>{calls.push(['enemy',c]);return {ok:true};},af350DragBehindEnemyXs:(lane,t,x)=>[x],af327CastWhy:()=>'',af327Cast:(slot,lane,x)=>{calls.push(['enemy_spell',{slot,lane,x}]);return true;},af327MoveCommander:()=>true};
 env.window.AFPOnlineBattleInternal={startOnlineBattle:(mode,seed,opp,match,seat)=>{calls.push(['start',{mode,seed,match,seat}]);env.playing=true;env.gameMode='duel';return {playing:true};},createOnlineSnapshot:()=>({}),applyRemoteCommandRaw:()=>{throw Error('unexpected remote peer command');}};
 vm.createContext(env);vm.runInContext(src,env);return {api:env.window.AFPServerBattleEngine,calls,deck,env};
}
function audit(raw){
 const {original,candidate}=prepare(raw),checks=[];
 const old=fixture(original),next=fixture(candidate),cfg={modeId:'colossus',seed:42,matchId:'m',opponentCommander:{deck:next.deck}};
 a.throws(()=>old.api.start(cfg),/invalid_server_battle/);a.equal(next.api.start(cfg).playing,true);a.equal(next.calls[0][1].mode,'colossus');checks.push('colossus_bridge_start');
 for(const mode of ['arena','secret','dark','flag']){const x=fixture(original),y=fixture(candidate),c={...cfg,modeId:mode};a.deepEqual(JSON.parse(JSON.stringify(x.api.start(c))),JSON.parse(JSON.stringify(y.api.start(c))));a.deepEqual(x.calls,y.calls);checks.push('legacy_'+mode);}
 const makeRow=(seat,seq,type,payload)=>({seat,seq,receivedAt:1000+seq,actionType:type,payload:{...payload,_net:{matchId:'m',userId:'u'+seat,seat,seq:1},unitStats:{hp:99999,atk:9999},energyAfter:12,energyCapAfter:12,cost:0,level:30,unitX:.9}});
 for(const seat of [1,2])for(const [name,type,payload] of [['normal','playCard',{heroType:'archer',lane:1,x:.3,deployMode:'normal'}],['rear','playCard',{heroType:'af37_golge_suikastci',lane:1,x:.75,deployMode:'behind-enemy'}],['spell','castAbility',{lane:2,slot:1,x:.2}]]){
  const x=fixture(candidate);x.api.start(cfg);const row=makeRow(seat,1,type,payload),p=projectAction(row);
  for(const k of ['unitStats','energyAfter','energyCapAfter','cost','level','unitX','_net'])a.ok(!(k in p.payload));
  a.equal(p.payload.x,seat===1?payload.x:1-payload.x);a.equal(x.api.action(seat,p.type,p.payload).ok,true);a.equal(x.calls.at(-1)[1].x,p.payload.x);a.equal(x.api.action(seat,type,row.payload).code,'untrusted_stat');checks.push(name+'_seat'+seat);
 }
 const x=fixture(candidate);x.api.start(cfg);a.equal(x.api.action(1,'moveCommander',projectAction(makeRow(1,1,'moveCommander',{lane:1})).payload).ok,true);checks.push('move');
 for(const [name,type,p] of [['missing','playCard',{heroType:'archer',lane:1,x:.3}],['wrong_card','playCard',{heroType:'archer',lane:1,x:.7,deployMode:'behind-enemy'}],['bad_normal','playCard',{heroType:'archer',lane:1,x:.8,deployMode:'normal'}],['bad_lane','moveCommander',{lane:3}],['bad_spell','castAbility',{lane:1,slot:2,x:.4}],['concede','concede',{lane:1}]]){a.throws(()=>projectAction(makeRow(1,1,type,p)));checks.push('reject_'+name);}
 const rec={journalHash:'a'.repeat(64),body:{header:{version:1,mode:'colossus',seed:42,matchId:'m',tournamentId:'t',recordId:'r',startAt:1000,players:[{seat:1,userId:'u1',commander:{level:30}},{seat:2,userId:'u2',commander:{level:30}}]},terminal:{kind:'consensus',reason:'objective',winnerSeat:1,endedAt:2000},verified:false,scope:'server_observed_peer_relay',issues:[],actions:[makeRow(1,1,'moveCommander',{lane:1}),makeRow(2,2,'playCard',{heroType:'af37_golge_suikastci',lane:2,x:.7,deployMode:'behind-enemy'})]}};
 const plan=compile(rec);a.deepEqual(plan.actions.map(r=>r.at),[1,2]);a.ok(!JSON.stringify(plan).includes('winnerSeat'));a.ok(!JSON.stringify(plan).includes('commander'));a.equal(plan.scope,'projected_input_not_verified');checks.push('ordered_plan_without_peer_winner_or_profile');
 for(const [name,edit] of [['sequence',v=>v.body.actions[1].seq=3],['clock',v=>v.body.actions[1].receivedAt=999],['net',v=>v.body.actions[1].payload._net.userId='u1'],['issues',v=>v.body.issues=['missing_client_sequence']],['verified',v=>v.body.verified=true],['hash',v=>v.journalHash='bad']]){const v=JSON.parse(JSON.stringify(rec));edit(v);a.throws(()=>compile(v));checks.push('plan_reject_'+name);}
 return {sha:SHA,checks,passed:checks.length,scope:'Actual extracted bridge with mocked combat; projected input only. No trusted profiles, deterministic full engine, receipt or real match.'};
}
module.exports={prepare,projectAction,compile,audit};
if(require.main===module)console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2])),null,2));
