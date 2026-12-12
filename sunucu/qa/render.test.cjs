const test=require('node:test'),assert=require('node:assert/strict'),{once}=require('node:events');
const http=require('node:http'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {spawn}=require('node:child_process'),{WebSocket}=require('ws');
const delay=ms=>new Promise(r=>setTimeout(r,ms));
test('real Render entry point, local auth fixture, 4 seats, referee tick, authenticated rejoin and bot transition',{timeout:155000},async t=>{
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'afp-host-'));
 const src=process.env.RENDER_SRC;
 require('../stage-server.cjs')(src,dir+'/server');
 const auth=http.createServer((req,res)=>{
   if(req.url.startsWith('/rest/v1/afp_server_combat_profiles')&&process.env.AFP_PACKAGE_HTML){
     const deck=JSON.parse(fs.readFileSync(process.env.AFP_PACKAGE_HTML,'utf8').match(/const AF3411_STARTER_MINION_IDS=(\[.*?\])/)[1]);
     const rows=[0,1,2,3].map(i=>{
       const profile=JSON.stringify({preparedDeckTypes:deck.slice(i).concat(deck.slice(0,i)),heroLevels:{},unlocked:Object.fromEntries(deck.map(k=>[k,true]))});
       return {user_id:'qa-account-'+i,revision:1,source:'server_progression_v1',profile,profile_sha256:require('node:crypto').createHash('sha256').update(profile).digest('hex')};
     });
     res.setHeader('content-type','application/json');res.end(JSON.stringify(rows));return;
   }
   const user=req.headers.authorization?.split(' ').pop();
   res.setHeader('content-type','application/json');
   res.end(JSON.stringify(req.url==='/auth/v1/user'?{id:user,is_anonymous:false}:[]));
 });
 auth.listen(0,'127.0.0.1');await once(auth,'listening');
 const port=23000+Math.floor(Math.random()*9999);
 const launch=()=>spawn(process.execPath,[dir+'/server/server.js'],{stdio:['ignore','pipe','inherit'],env:{
   ...process.env,NODE_PATH:src+'/node_modules:'+process.env.NODE_PATH,PORT:port,
   SUPABASE_URL:'http://127.0.0.1:'+auth.address().port,SUPABASE_SECRET_KEY:'local-only-test-secret',SUPABASE_PUBLISHABLE_KEY:'test',
   AFP_FOUR_DB:dir+'/journal.db',AFP_LOCAL_QA:'1',CHROMIUM:'/usr/bin/chromium'}});
 let child=launch();
 const sockets=[];
 t.after(()=>{sockets.forEach(s=>s.terminate());child.kill();auth.close();fs.rmSync(dir,{recursive:true,force:true})});
 child.stdout.on('data',()=>{});
 async function until(fn,limit=20000){
   const end=Date.now()+limit;
   while(!fn()){assert.equal(child.exitCode,null);if(Date.now()>end)throw Error('timeout '+fn);await delay(50)}
 }
 let ready=false;child.stdout.on('data',d=>{if(String(d).includes('listening'))ready=true});
 await until(()=>ready);
 if(process.env.AFP_PACKAGE_HTML)return require("./package-session.cjs")(t,port,process.env.AFP_PACKAGE_HTML);
 const connect=async(i,matchId)=>{
   const ws=new WebSocket('ws://127.0.0.1:'+port+'/ws');sockets.push(ws);
   ws.on('message',buf=>{
     const m=JSON.parse(buf);
     if(m.type==='server_error')throw Error(m.code);
     if(m.type==='lobby'&&!m.roster.players[m.seat-1].ready)ws.send(JSON.stringify({type:'ready',matchId:m.matchId}));
     ws.m=m;
   });
   await once(ws,'open');
   ws.send(JSON.stringify({modeId:'colossus',partySize:4,type:matchId?'rejoin':'hello',matchId,protocolVersion:1,buildId:'v3.60.26',clientVersionCode:316,accessToken:'test-account-'+i}));
   return ws;
 };
 for(let i=1;i<=4;i++){const s=await connect(i);await until(()=>s.m)}
 await until(()=>sockets.every(s=>s.m?.state?.snapshot.elapsed>0));
 assert.deepEqual(sockets.map(s=>s.m.seat),[1,2,3,4]);
 const capacity=async()=> (await (await fetch('http://127.0.0.1:'+port+'/health')).json()).colossusCapacity;
 assert.deepEqual(await capacity(),{capacity:1,reserved:1,blocked:0});
 const third=sockets[2],id=third.m.matchId;
 third.close();await until(()=>!sockets[0].m.roster.players[2].connected);
 const returned=await connect(3,id);await until(()=>returned.m?.state);assert.equal(returned.m.seat,3);
 returned.close();await until(()=>sockets[0].m.state.snapshot.units.length>0,45000);
 // Seat 1 receives a pre-mirrored board. Seat 4 sees canonical team B.
 await until(()=>sockets[3].m.state.snapshot.units.some(u=>u.team==='enemy'));
 assert(sockets[0].m.state.snapshot.units.some(u=>u.team==='ally'));
 // Simulate a persistent disk rejecting the next frame.
 const db=new (require('node:sqlite').DatabaseSync)(dir+'/journal.db');
 try{
   db.exec("CREATE TRIGGER unavailable BEFORE INSERT ON room_inputs BEGIN SELECT raise(ABORT,'disk unavailable'); END;");
   await until(()=>sockets[0].readyState===3);
   assert.deepEqual(await capacity(),{capacity:1,reserved:1,blocked:1});
   assert.equal(db.prepare('SELECT count(*) n FROM colossus_results').get().n,0);
   assert.equal(db.prepare('SELECT count(*) n FROM running_rooms').get().n,1);
   db.exec('DROP TRIGGER unavailable');
 }finally{db.close()}
 const oldTime=sockets[0].m.state.snapshot.elapsed;
 const exited=once(child,'exit');child.kill();await exited;
 ready=false;child=launch();
 child.stdout.on('data',d=>{if(String(d).includes('listening'))ready=true});
 await until(()=>ready);
 const back=await connect(3,id);
 await until(()=>back.m?.state?.snapshot.elapsed>oldTime,30000);
 assert.equal(back.m.seat,3);
 assert.equal(back.m.matchId,id);
 assert.deepEqual(await capacity(),{capacity:1,reserved:1,blocked:0});
});
