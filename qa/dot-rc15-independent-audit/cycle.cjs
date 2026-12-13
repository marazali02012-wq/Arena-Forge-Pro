'use strict';
const fs=require('node:fs'), assert=require('node:assert/strict'), crypto=require('node:crypto');
const {chromium,readPack}=require('./src/sunucu/headless/browser.cjs');
const pin='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b';
const modes=['arena','arena','four','four'];
const packs=Object.fromEntries(['arena','four'].map(m=>[m,readPack('./packs/'+m+'.engine.json',pin)]));
const mb=b=>+(b/1048576).toFixed(2);
function memory(){const m=process.memoryUsage(), s=fs.readFileSync('/proc/self/status','utf8');return {rss:mb(m.rss),heap:mb(m.heapUsed),hwm:+(Number(s.match(/VmHWM:\s+(\d+)/)[1])/1024).toFixed(2)}}
(async()=>{
 const histories=[];
 const run=async (m,i)=>{
  const b=await chromium(packs[m]).launch(), p=await b.newPage({viewport:{width:740,height:360}});
  const seed=4321+i,id='cycle'+i;
  await p.addInitScript(seed=>{localStorage.setItem('afpFtueOffV1','1');let s=seed;Math.random=()=>((s=Math.imul(1664525,s)+1013904223>>>0)/4294967296)},seed);
  await p.goto('about:blank');
  await p.evaluate(({m,seed,id})=>{window.referee=m==='arena'?afpDuel(true,id,seed,undefined,'arena'):afpFourSeat(true,id,seed);referee.start()}, {m,seed,id});
  return {b,p,m,i,id};
 };
 for(let wave=0;wave<6;wave++){
   const matches=[];
   for(const [i,m] of modes.entries())matches.push(await run(m,i));
   const opened=memory();
   const out=await Promise.all(matches.map(async({p,m,id})=>{
     const hash=crypto.createHash('sha256'); let stats=null;
     const seq=[0,0,0,0,0],seats=m==='arena'?2:4;
     for(let t=0;t<110;t++){
       const row=await p.evaluate(({m,seats,id,seq})=>{
         const s=referee.advance(20),v=[];
         for(let i=1;i<=seats;i++){
           const a=referee.viewFor(i);v.push(a);
           if(!s.verdict)for(const cardId of a.own.hand){
              const left=i<=(m==='arena'?1:2), side=left?'ally':'enemy';
              const cmd=m==='arena'?{cardId,lane:1,x:left?.35:.65,side}:{type:'play',matchId:id,seq:seq[i]+1,cardId,lane:1,x:left?.35:.65,side};
              if(referee.play(i,cmd)){seq[i]++;break}
           }
         }
         return {s,v,seq};
       },{m,seats,id,seq});
       stats=row.s; seq.splice(0,seq.length,...row.seq);
       hash.update(JSON.stringify(row,(k,v)=>k==='snapshotSeq'?undefined:v));
       if(stats.verdict)break;
     }
     assert(stats?.verdict); assert(seq.slice(1,1+seats).every(x=>x>0));
     return {m,elapsed:stats.elapsed,verdict:stats.verdict,seq,digest:hash.digest('hex')};
   }));
   if(wave)assert.deepEqual(out,histories[0]);
   histories.push(out);
   const terminal=memory();
   for(const r of matches)await r.b.close();
   matches.length=0;
   await new Promise(r=>setImmediate(r));
   global.gc();
   const after=memory();
   console.log(JSON.stringify({wave:wave+1,opened,terminal,after,out:wave?undefined:out}));
 }
})().catch(e=>{console.error(e);process.exitCode=1});
