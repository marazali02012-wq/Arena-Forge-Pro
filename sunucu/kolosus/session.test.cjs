const test=require('node:test'), assert=require('node:assert/strict');
const {WebSocketServer,WebSocket}=require('ws');
const {once}=require('node:events');
const {createSession}=require('./session.cjs');
test('four sockets, private hands, reconnect, replay and final verdict',{timeout:5000},async t=>{
  const server=new WebSocketServer({host:'127.0.0.1',port:0,path:'/ws'});
  t.after(()=>{for(const s of server.clients)s.terminate(); server.close()});
  await once(server,'listening');
  let hp=2,starts=0,uid;
  const actions=[];
  const journal=require('./receipt.cjs').openJournal(':memory:');
  t.after(()=>journal.close());
  let matchId;
  const queue=require('./queue.cjs').createQueue(id=>{
    matchId=id;
    return createSession(id,{
    start(players){starts++;assert.equal(players.map(p=>p.team).join(''),'AABB')},
    viewFor(seat){return {hp,hand:[seat]}},
    play(seat,c){if(c.cardId!==seat)return false;actions.push([seat,c]);hp--;return true},
    verdict(){return hp===0?{winner:'A'}:null}
    },journal);
  });
  server.on('connection',s=>{queue.route(uid,s,{partySize:4,modeId:'colossus',matchId})});
  async function connect(id){
    uid=id;
    const s=new WebSocket('ws://127.0.0.1:'+server.address().port+'/ws');
    s.on('message',raw=>s.state=JSON.parse(raw));
    s.post=data=>s.send(JSON.stringify({matchId,...data}));
    await once(s,'message');return s;
  }
  async function until(s,check){while(!check(s.state))await once(s,'message')}
  const clients=[];
  for(const id of ['a','b','c','d'])clients.push(await connect(id));
  for(const s of clients)s.post({type:'ready'});
  await Promise.all(clients.map(s=>until(s,m=>m.type==='battle_state')));
  clients.forEach((s,i)=>assert.deepEqual(s.state.state.hand,[i+1]));
  const play={type:'play',seq:1,lane:1,x:.25,cardId:2,seat:1,side:'ally',damage:999};
  clients[1].post(play);clients[1].post(play);
  await until(clients[0],m=>m.state.hp===1);
  clients[2].close();
  await until(clients[0],m=>!m.roster.players[2].connected);
  clients[2]=await connect('c');
  assert.equal(clients[2].state.seat,3);
  clients[2].post(play);clients[2].post({...play,cardId:3});
  await Promise.all(clients.map(s=>until(s,m=>m.type==='battle_result')));
  clients.forEach(s=>assert.deepEqual(s.state.result,{matchId,winner:'A'}));
  assert.equal(starts,1);
  assert.deepEqual(actions,[[2,{cardId:2,lane:1,x:.25,side:'ally'}],[3,{cardId:3,lane:1,x:.75,side:'enemy'}]]);
});
