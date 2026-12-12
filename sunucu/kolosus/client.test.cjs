const vm=require('node:vm'),assert=require('node:assert/strict'),fs=require('node:fs');
const html=fs.readFileSync(process.env.AFP_HTML,'utf8');
const scripts=[...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(x=>x[1]).filter(s=>s.includes('afpJoinFour')||s.includes('window.afpFourSeat=function'));
assert.equal(scripts.length,3);
scripts.forEach(s=>new vm.Script(s));
const client=fs.readFileSync(__dirname+'/client.js','utf8');
require('node:test')('official socket, no guest, four-seat handshake and same room rejoin',async()=>{
 let token='guest:x',socket,bind=0;
 const c={TRUSTED_WS_URL:'wss://example.test/ws',AFPModeNetworkV1:{sessionNeedsRefresh:()=>false},
  AFPOnlineSyncV68:{selfUserId:()=>'alice'},createHandshake:(modeId,o)=>({modeId,...o,accessToken:token}),
  WebSocket:class{constructor(url){socket=this;this.url=url}addEventListener(){}send(s){this.sent=JSON.parse(s)}},
  afpFourSeat:()=>({connect(){bind++}}),setTimeout:fn=>fn()};
 c.window=c;vm.runInNewContext(client,c);
 await assert.rejects(c.afpJoinFour(()=>{},()=>{}));assert(!socket);
 token='test';await c.afpJoinFour(()=>{},()=>{});socket.onopen();
 assert.equal(socket.sent.partySize,4);assert.equal(socket.url,c.TRUSTED_WS_URL);
 socket.onmessage({data:JSON.stringify({type:'match_found',matchId:'match',seed:1})});
 socket.onclose();socket.onopen();assert.equal(socket.sent.matchId,'match');assert.equal(socket.sent.type,'rejoin');assert.equal(bind,1);
});
