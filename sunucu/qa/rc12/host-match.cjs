// Local integration only. Run as a standalone process after server-db-chain.
const fs=require('node:fs'),assert=require('node:assert/strict'),{once}=require('node:events');
const {randomUUID}=require('node:crypto'),{DatabaseSync}=require('node:sqlite');
const {setTimeout:delay}=require('node:timers/promises');
const {WebSocketServer}=require('ws');
async function run(){
 assert.equal(process.env.AFP_DISPOSABLE_DB,'yes');
 assert(process.env.PGHOST.startsWith('/tmp/'));
 const html=fs.readFileSync(process.env.AFP_PACKAGE_HTML);
 require('../../rc1/stage-client.cjs').assertPackage(html);
 const pg=new(require('pg').Client)();await pg.connect();
 const users=Array.from({length:4},()=>randomUUID());
 const dir=fs.mkdtempSync('/tmp/rc12-'),file=dir+'/host.db';
 const service={
  from:()=>({select:()=>({in:()=>({data:[]})})}), // equal starter decks
  async rpc(name,p){
   assert.equal(name,'afp_four_result');
   return (await pg.query('select afp_four_result($1,$2,$3) data',[p.p_room,p.p_players,p.p_winner])).rows[0];
  }
 };
 const create=require('../../kolosus/host.cjs').factory({...process.env,AFP_LOCAL_QA:'1',AFP_FOUR_DB:file},service);
 const queue=require('../../kolosus/queue.cjs').createQueue(create);
 // Timestamp the server-side disconnect and actual journal inserts on the same clock.
 // Browser notification and timer callbacks may lag well behind a server tick.
 const db=new DatabaseSync(file);
 db.exec(`CREATE TABLE bot_times(seat INTEGER, ms INTEGER);
  CREATE TRIGGER observe_bots AFTER INSERT ON room_inputs
  WHEN json_array_length(new.input,'$[2]')>0 BEGIN
   INSERT INTO bot_times SELECT value,round(unixepoch('subsec')*1000)
   FROM json_each(new.input,'$[2]');
  END;`);
 let disconnectedAt;
 const server=require('node:http').createServer((req,res)=>{
  if(req.url!=='/'){res.writeHead(404);return res.end()}
  res.setHeader('Content-Type','text/html; charset=UTF-8');res.end(html);
 });
 server.listen(0,'127.0.0.1');await once(server,'listening');
 const origin='127.0.0.1:'+server.address().port;
 const ws=new WebSocketServer({server});
 ws.on('connection',(socket,req)=>{
  const url=new URL(req.url,'http://'+origin);
  if(url.pathname==='/2'&&!url.searchParams.has('id')){
   socket.once('close',()=>{disconnectedAt=Date.now()});
  }
  queue.route(users[Number(url.pathname.slice(1))],socket,{modeId:'colossus',partySize:4,matchId:url.searchParams.get('id')});
 });
 const browser=await require('playwright').chromium.launch({executablePath:process.env.CHROMIUM,args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
 const errors=[];
 try{
  const pages=await Promise.all(users.map(async()=>{
   const page=await browser.newPage({viewport:{width:740,height:360}});
   page.on('pageerror',e=>errors.push(e.message));
   await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
   await page.goto('http://'+origin+'/',{timeout:90000});return page;
  }));
  async function connect(i){
   await pages[i].evaluate(url=>{
    const socket=new WebSocket(url+(window.room?'?id='+room:''));
    socket.onmessage=e=>{
     const m=JSON.parse(e.data);if(m.type!=='match_found')return;
     window.room=m.matchId;
     window.f??=afpFourSeat(false,m.matchId,m.seed);f.connect(socket);
    };
   },'ws://'+origin+'/'+i);
  }
  for(let i=0;i<4;i++)await connect(i);
  await Promise.all(pages.map(p=>p.waitForFunction(()=>window.fourState,null,{timeout:60000})));
  const room=await pages[0].evaluate(()=>room);
  const seat=await pages[2].evaluate(()=>fourState.seat);
  console.log('started',room,'drop seat',seat);
  for(let i=0;i<8;i++){
   await Promise.all(pages.map(p=>p.evaluate(()=>fourState.seq||f.play(1))));
   await delay(1200);
  }
  assert((await Promise.all(pages.map(p=>p.evaluate(()=>fourState.seq)))).every(n=>n>0));
  await pages[2].evaluate(()=>f.drop());
  await pages[0].waitForFunction(n=>!fourState.connected[n-1],seat);
  assert(Number.isFinite(disconnectedAt));
  const bots=()=>db.prepare('select ms from bot_times where seat=? order by ms').all(seat);
  while(!bots().length&&Date.now()-disconnectedAt<45000)await delay(100);
  assert(bots().length,'no bot takeover within 45 seconds');
  const elapsed=bots()[0].ms-disconnectedAt;
  console.log('first bot journal delay ms',elapsed);
  assert(elapsed>=25000,'bot took over before the disconnect grace period');
  await delay(Math.max(0,30000-(Date.now()-disconnectedAt)));
  const revision=await pages[0].evaluate(()=>fourState.revision);
  await connect(2);
  await pages[2].waitForFunction(r=>fourState.revision>r&&fourState.connected[fourState.seat-1],revision);
  assert.equal(await pages[2].evaluate(()=>fourState.seat),seat);
  const count=bots().length;
  await delay(5000);assert.equal(bots().length,count);
  console.log('bot ticks',count,'rejoined',seat);
  await Promise.all(pages.map(p=>p.waitForFunction(()=>fourState.result,null,{timeout:300000})));
  const results=await Promise.all(pages.map(p=>p.evaluate(()=>fourState.result)));
  for(const r of results)assert.deepEqual(r,results[0]);
  await delay(1000);
  const {rows}=await pg.query('select result_json, array_agg(user_id order by seat) roster from afp_mode_matches m join afp_mode_match_players p on p.match_id=m.id where server_room_id=$1 group by m.id',[room]);
  assert.equal(rows.length,1);assert.equal(rows[0].result_json.winner,results[0].winner);
  assert.deepEqual(rows[0].roster,users);assert.deepEqual(errors,[]);
  console.log('4/4',results[0].winner,'PostgreSQL roster and verdict verified');
 }finally{
  await browser.close();await pg.end();db.close();server.close();
  fs.rmSync(dir,{recursive:true,force:true});
 }
}
run().then(()=>process.exit(0),e=>{console.error(e);process.exit(1)});
