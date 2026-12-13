// Real Chromium storage across restarts. Fake session identities, no external service.
const {chromium}=require('playwright');
const fs=require('node:fs'), assert=require('node:assert/strict');
const dir=fs.mkdtempSync(require('node:os').tmpdir()+'/afp-profile-');
const key='arenaForgeProProfileV19', session='afpSupabaseSessionV1';
const marker='arenaForgeProOpenMatchV1';
const abandoned=JSON.stringify({mode:'arena',at:1760000000000,pen:20,id:'disk-test'});
let ready=false;
const server=require('node:http').createServer((req,res)=>{
 res.setHeader('Content-Type','text/html; charset=utf-8');
 if(ready)fs.createReadStream(process.env.AFP_HTML).pipe(res);
 else res.end('<html></html>');
});
async function boot(uid, pending, start){
 const ctx=await chromium.launchPersistentContext(dir,{executablePath:process.env.CHROMIUM,
   args:['--disable-gpu','--disable-dev-shm-usage'],serviceWorkers:'block',viewport:{width:800,height:360}});
 try {
  const page=ctx.pages()[0], errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  ready=false;
  const url='http://127.0.0.1:'+server.address().port+'/';
  await ctx.route('**/*',r=>r.request().url()===url?r.continue():r.abort());
  await page.goto(url);
  await page.evaluate(({session,uid,marker,pending,key,start})=>{
    if(uid)localStorage.setItem(session,JSON.stringify({access_token:'fixture',user:{id:uid}}));
    else localStorage.removeItem(session);
    if(start)localStorage.setItem(key,JSON.stringify({credits:910,level:4,xp:30,wins:1,battles:2,trophies:100,unlocked:{archer:true},heroLevels:{archer:1}}));
    if(pending)localStorage.setItem(marker,pending);
  },{session,uid,marker,pending,key,start});
  ready=true;
  await page.reload({timeout:90000});
  await page.waitForFunction(()=>window.afp309BootReady,null,{timeout:45000});
  const row=await page.evaluate(({key,marker})=>{
    const p=JSON.parse(localStorage.getItem(key)), a=window.AFPLocalProfileV165;
    return [a.active(),a.isCurrentContext(),p?.trophies,localStorage.getItem(marker),!!p?.af362LastSettledOpenMatch];
  },{key,marker});
  console.log(row,errors.slice(0,2));
  assert.deepEqual(errors,[]);
  return row;
 }finally{await ctx.close()}
}
(async()=>{
 server.listen(0,'127.0.0.1');
 await require('node:events').once(server,'listening');
 const expected=['guest',true,80,null,true];
 assert.deepEqual(await boot(null,abandoned,true),expected);
 assert.deepEqual(await boot('alice'),['alice',true,0,null,false]);
 assert.deepEqual(await boot(null),expected);
 assert.deepEqual(await boot(null,abandoned),expected);
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>{server.close();fs.rmSync(dir,{recursive:true,force:true})});
