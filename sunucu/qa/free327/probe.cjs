const {chromium}=require('playwright'),fs=require('fs'),crypto=require('crypto');
const {compile,openDuel}=require('../../duel/referee.cjs');
const [mode,variant]=process.argv.slice(2);
const file=process.env.AFP_FOUR_HTML;
async function main(){
 const prep=variant==='packed';
 let html=prep?fs.readFileSync(process.env.AFP_PACKED_DIR+'/'+mode+'.html','utf8'):mode==='arena'?compile(file):fs.readFileSync(file);
 if(!prep&&mode==='four'&&crypto.createHash('sha256').update(html).digest('hex')!=='35ebb6a9a465aabe3f062fb00fbceb32c11d3098cb1a628bd27c5ec83798403b')throw Error('pin');
 if(prep&&crypto.createHash('sha256').update(html).digest('hex')!==({arena:'736b65beffb766da8b3f6857f73bce66f818c85c42e9e8afac7658a286ccee5c',four:'e4e29920e24c2682eb97be42c890aa8bb70610ea346234dd5785f36efb192db1'})[mode])throw Error('packed pin');
 global.gc();
 const b=await chromium.launch({executablePath:process.env.CHROMIUM,args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
 let server;
 try{
 const id='memory327',seed=4321;
 let game;
 if(mode==='arena')game=await openDuel(b,html,{mode,id,seed});
 else{
 server=require('http').createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html)});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const page=await b.newPage({viewport:{width:740,height:360}});
 await page.addInitScript(seed=>{localStorage.setItem('afpFtueOffV1','1');Math.random=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)},seed);
 await page.goto('http://127.0.0.1:'+server.address().port+'/');
 await page.evaluate(([id,seed])=>{window.f=afpFourSeat(true,id,seed);f.start()},[id,seed]);
 game={step:n=>page.evaluate(n=>f.advance(n),n),view:i=>page.evaluate(i=>f.viewFor(i),i),play:(i,c)=>page.evaluate(([i,c])=>f.play(i,c),[i,c])};
 }
 const hash=crypto.createHash('sha256'),seq=[0,0,0,0,0];
 let stats;
 for(let tick=0;tick<1800;tick+=20){
 stats=await game.step(20);
 hash.update(JSON.stringify(stats));
 for(let i=1;i<=(mode==='arena'?2:4);i++){
 const v=await game.view(i);
 hash.update(JSON.stringify(v,(k,v)=>k==='snapshotSeq'?undefined:v));
 if(!stats.verdict)for(const cardId of v.own.hand){
 const left=i<=(mode==='arena'?1:2);
 if(await game.play(i,{type:'play',matchId:id,seq:seq[i]+1,cardId,lane:1,x:mode==='arena'||left?.35:.65,side:left?'ally':'enemy'})){seq[i]++;break}
 }
 }
 if(stats.verdict)break;
 }
 console.log({mode,variant,seq,verdict:stats.verdict,digest:hash.digest('hex')});
 if(!seq.slice(1,mode==='arena'?3:5).every(Boolean))throw Error('inactive seats');
 }finally{server?.close();await b.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1});
