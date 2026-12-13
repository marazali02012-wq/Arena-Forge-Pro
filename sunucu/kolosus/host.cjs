'use strict';
const fs=require('node:fs'),crypto=require('node:crypto'),http=require('node:http');
const {createSession}=require('./session.cjs');
const {openJournal}=require('./receipt.cjs');
const PIN='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
function factory(env,admin,pg){
 // AFP_REFEREE_ENGINE=vm runs the packed referee in a Node VM (sunucu/headless); default stays Chromium.
 const vmh=env.AFP_REFEREE_ENGINE==='vm'?require('../headless/browser.cjs'):null;
 const pack=vmh?.readPack(env.AFP_FOUR_PACK,PIN);
 if(pack&&pack.mode!=='four')throw Error('wrong four-seat pack');
 const html=pack?vmh.packSource(pack):fs.readFileSync(env.AFP_FOUR_HTML);
 if(!pack&&crypto.createHash('sha256').update(html).digest('hex')!==PIN)throw Error('wrong referee build');
 if(!pg&&!env.AFP_FOUR_DB)throw Error('persistent referee database required');
 const slots=require('./profiles.cjs').gearSlots(html);
 const journal=pg||openJournal(env.AFP_FOUR_DB);
 // A room is recovered only by the engine that started it (VM sim clock vs Chromium differ in RNG use; user rule 13.12.2026).
 const log=pg||require('./recovery.cjs').recovery(env.AFP_FOUR_DB,pack?PIN+':vm-sim':PIN);
 const max=Number(env.AFP_FOUR_MAX??1);
 if((pg&&max!==1)||!Number.isSafeInteger(max)||max<1)throw Error('invalid referee capacity');
 const savedRooms=log.rooms();
 if(savedRooms.length>max)throw Error('insufficient recovery capacity');
 let syncing=false;
 async function sync(){
   if(syncing)return;
   syncing=true;
   try{
     const {pending}=await journal.deliver(admin);
     if(pending)console.warn('[colossus] result sync pending',pending);
   }catch{console.warn('[colossus] journal unavailable')}
   finally{syncing=false}
 }
 setInterval(sync,15000).unref();void sync();
 const {chromium}=pack?{chromium:vmh.chromium(pack)}:require('playwright');
 // The VM pack needs no page server.
 const server=pack?null:http.createServer((req,res)=>{
   if(req.url!=='/'){res.writeHead(404);res.end();return}
   res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html);
 });
 server?.listen(0,'127.0.0.1');server?.unref();
 let count=0,blocked=0;
 function createMatch(id,users,release,saved){
   if(count>=max)throw Error('referee_capacity');
   count++;
   const seed=saved?.seed??crypto.randomInt(1,2147483647),sockets=new Set(),offline=new Map();
   let durable=Boolean(saved),browser,page,cache,task,closed=false,busy=false,lastBot=0;
   const expire=setTimeout(()=>stop(1011),60000);
   function stop(code){
     if(closed)return;
     closed=true;clearTimeout(expire);clearInterval(task);
     // Keep the four accounts reserved until an unresolved journal can be
     // recovered. Releasing them would allow two matches for one account.
     if(durable){
       blocked++;
       console.error('[colossus] durable room requires recovery',id);
     }else{release();count--}
     for(const ws of sockets)ws.close(code);
     if(browser)void browser.close().catch(()=>{});
   }
   async function update(steps,play,bots=[],expected){
     const next=await page.evaluate(([steps,play,bots])=>{
       const f=window.referee;
       const accepted=play?f.play(...play):false;
       for(const seat of bots){
         const v=f.viewFor(seat),left=seat<=2;
         for(const cardId of v.own.hand){
           if(f.play(seat,{cardId,lane:Math.floor(v.snapshot.elapsed/3)%3,side:left?'ally':'enemy',x:left?.35:.65}))break;
         }
       }
       return {accepted,stats:f.advance(steps),views:[1,2,3,4].map(i=>f.viewFor(i))};
     },[steps,play,bots]);
     if(closed)throw Error('room closed');
     if(play&&!next.accepted){
       if(expected!==undefined)throw Error('rejected replay');
       return false;
     }
     await log.record(id,[steps,play,bots],next,expected);
     cache=next;
     return true;
   }
   async function frame(){
     if(busy||closed)return;
     busy=true;
     try{
       await session.step(async roster=>{
         const now=Date.now(),bots=[];
         for(const p of roster.players){
           if(p.connected)offline.delete(p.seat);
           else if(!offline.has(p.seat))offline.set(p.seat,now);
           else if(now-offline.get(p.seat)>=25000&&now-lastBot>=3000)bots.push(p.seat);
         }
         if(bots.length)lastBot=now;
         await update(1,null,bots);
       });
       if(cache.stats.verdict){clearInterval(task);void sync();setTimeout(()=>stop(1000),25000)}
     }catch{stop(1011)}finally{busy=false}
   }
   const session=createSession(id,{
     async start(){
       try{
         const profiles=saved?saved.profiles:await require('./profiles.cjs').loadProfiles(admin,users,slots);
         browser=await chromium.launch({executablePath:env.CHROMIUM,chromiumSandbox:env.AFP_LOCAL_QA!=='1',
          args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
         if(closed){await browser.close();throw Error('room closed')}
         page=await browser.newPage({viewport:{width:740,height:360}});
         await page.addInitScript(seed=>{
           localStorage.setItem('afpFtueOffV1','1');
           let state=seed;
           Math.random=()=>((state=Math.imul(1664525,state)+1013904223>>>0)/4294967296);
         },seed);
         await page.goto(server?'http://127.0.0.1:'+server.address().port+'/':'about:blank');
         await page.evaluate(([id,seed,profiles])=>{window.referee=afpFourSeat(true,id,seed,profiles);referee.start()},[id,seed,profiles]);
         if(closed)throw Error('room closed');
         if(!saved){durable=true;await log.begin(id,{users,profiles,seed})}
         if(saved?.events.length){
           for(const event of saved.events)await update(...JSON.parse(event.input),event.digest);
         }else await update(0);
         if(saved){delete saved.profiles;delete saved.events}
         clearTimeout(expire);task=setInterval(frame,100);
       }catch(e){stop(1011);throw e}
     },
     async play(i,cmd){
       try{return await update(0,[i,cmd])}
       catch(e){stop(1011);throw e}
     },
     viewFor:i=>cache.views[i-1],verdict:()=>cache.stats.verdict
   },{async commit(...args){try{await journal.commit(...args);durable=false;log.clean()}catch(e){stop(1011);throw e}}});
   if(saved)session.restore(users,saved.events).catch(e=>{
     console.error('[colossus] recovery failed',id,e.message);stop(1011);
   });
   return {attach(uid,ws){
     if(closed||!users.includes(uid))return {ok:false};
     ws.fourMatched=true;sockets.add(ws);ws.once('close',()=>sockets.delete(ws));
     ws.send(JSON.stringify({type:'match_found',matchId:id,seed,partySize:4,modeId:'colossus'}));
     const entry=session.attach(uid,ws);
     // A successful rejoin starts a new disconnect window, even between ticks.
     if(entry.ok)offline.delete(entry.seat);
     return entry;
   }};
 };
 createMatch.saved=savedRooms;
 createMatch.status=()=>({capacity:max,reserved:count,blocked});
 return createMatch;
}
module.exports={factory};
