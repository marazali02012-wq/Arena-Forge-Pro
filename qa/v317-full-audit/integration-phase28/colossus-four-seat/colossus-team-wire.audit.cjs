'use strict';
const a=require('node:assert/strict'),{setTimeout:delay}=require('node:timers/promises');
const {TeamWire}=require('./colossus-team-wire.cjs');
const users=['a1','a2','b1','b2'],roomId='wire-pilot',type='af37_kilicli_asker';
const {Session,ids,MAX_TICKS}=require('./colossus-session.cjs').loadSession(process.env.EXACT_HTML);
const deck=[type,...ids.filter(id=>id!==type).slice(0,11)],stats={hp:100,atk:20,speed:.012,mass:100,power:20,period:1,level:1};
if(process.argv[2]==='worker'){
 const s=new Session({roomId,userIds:users,rosters:Object.fromEntries(users.map(u=>[u,ids])),statsFor:u=>u.startsWith('a')?{...stats,hp:300,atk:100}:stats,seed:1});
 require('node:readline').createInterface({input:process.stdin}).on('line',line=>{
  let events=[],error=null,damaged=false;try{const m=JSON.parse(line);switch(m.op){
   case 'connect':events=s.connect(m.socket,m.user,m.cursor,{replaceExisting:m.resume});break;
   case 'disconnect':events=s.disconnect(m.socket);break;
   case 'receive':events=s.receive(m.socket,m.message);if(m.message.type==='command'&&s.phase()==='started')events.push(...s.tick());break;
   case 'advance':for(let i=0;i<20&&s.phase()==='started';i++)events=s.tick();break;
   case 'finish':for(let i=0;i<MAX_TICKS&&s.phase()==='started';i++){events=s.tick();damaged||=events.some(e=>e.frame.shared?.objective.hp<e.frame.shared?.objective.maxHp);}a.equal(s.phase(),'ended');a.ok(damaged);break;
   default:throw Error('unknown_op');
  }}catch(e){error=e.message;}console.log(JSON.stringify({events,error,phase:s.phase(),damaged}));
 });
}else{
 const [endpoint,tokensJson]=process.argv.slice(2),tokens=JSON.parse(tokensJson);const wires=[],logs=[],sockets=[];
 async function until(fn,label){for(let i=0;i<400;i++){if(fn())return;await delay(20);}throw Error('timeout:'+label+':'+JSON.stringify(logs.map(x=>x.slice(-3))));}
 const same=seq=>wires.every(w=>w.client.view()?.sequence===seq);
 const play=i=>{const c=wires[i].client,v=c.view(),card=v.own.hand.find(c=>c.type===type&&c.cost<=v.own.gold);a.ok(card);c.play(card.id,i%2,.4);return card.cost;};
 (async()=>{try{
  for(let i=0;i<4;i++){logs[i]=[];sockets[i]=[];wires[i]=new TeamWire({endpoint,roomId,seat:i+1,token:tokens[i],createSocket:url=>{const ws=new WebSocket(url);sockets[i].push(ws);return ws;},onEvent:f=>logs[i].push(f)});wires[i].connect();}
  await until(()=>logs.every(l=>l.some(f=>f.type==='matched')),'match');wires.forEach(w=>w.client.ready());
  await until(()=>logs.every(l=>l.some(f=>f.state?.phase==='setup')),'setup');wires.forEach(w=>w.client.setup(deck));
  await until(()=>same(0),'initial');
  // An unknown token, stolen seat number, or duplicate non-resume join must
  // not displace an authenticated connection.
  for(const join of [{token:'unknown',seat:4},{token:tokens[0],seat:4},{token:tokens[3],seat:4}]){
   const stray=new WebSocket(endpoint);const outcome=new Promise((resolve,reject)=>{stray.addEventListener('open',()=>stray.send(JSON.stringify({type:'join',roomId,cursor:0,resume:false,...join})));stray.addEventListener('message',e=>resolve(JSON.parse(e.data)));stray.addEventListener('error',reject);});
   a.equal((await outcome).type,'join_rejected');stray.close();
  }
  const initial=wires.map(w=>w.client.view().own.gold);
  const cost=play(0);await until(()=>same(1),'command1');a.equal(wires[0].client.view().own.gold,initial[0]-cost);a.equal(wires[1].client.view().own.gold,initial[1]);
  // Real disconnect: seat four misses the next two commands.
  sockets[3][0].close();await until(()=>logs[0].some(f=>f.type==='state'&&f.state.players[3].online===false),'drop');
  play(1);await until(()=>wires.slice(0,3).every(w=>w.client.view()?.sequence===2),'command2');
  play(2);await until(()=>wires.slice(0,3).every(w=>w.client.view()?.sequence===3),'command3');a.equal(wires[3].client.cursor(),1);
  wires[3].connect({resume:true});await until(()=>same(3),'resume');a.equal(wires[3].client.cursor(),3);a.deepEqual(logs[3].filter(f=>f.type==='replay').flatMap(f=>f.events.map(e=>e.serverSequence)),[2,3]);
  // Overlapping authenticated replacement: old socket must not close new controller.
  wires[3].connect({resume:true});await until(()=>logs[3].filter(f=>f.type==='replay_end').length===2&&sockets[3][1].readyState===3,'overlap');
  a.equal(wires[3].client.cursor(),3);play(3);
  await until(()=>wires.every(w=>w.client.view()?.result),'terminal');
  const v=wires.map(w=>w.client.view());a.equal(new Set(v.map(x=>x.fingerprint)).size,1);a.deepEqual(v.map(x=>x.result.outcome),['win','win','loss','loss']);a.ok(v.every(x=>x.sequence===4));a.ok(logs.every(l=>l.filter(f=>f.type==='battle_end').length===1));a.ok(logs.every(l=>!l.some(f=>f.type==='wire_error')));
  console.log(JSON.stringify({fingerprint:v[0].fingerprint,outcomes:v.map(x=>x.result.outcome),sockets:sockets.map(s=>s.length),replayed:[2,3],unauthorizedJoinsRejected:3,sequence:v[0].sequence,terminalCounts:logs.map(l=>l.filter(f=>f.type==='battle_end').length)}));
 }finally{wires.forEach(w=>w.close());}})().catch(e=>{console.error(e.stack);process.exitCode=1;});
}
