'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [src='pass-road-candidate.html',out='minion-fragments',width='800']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const s=fs.readFileSync(src,'utf8'),mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';a.equal(s.split(mark).length,2);
const qa=`
window.PassV310QA={
 upgradeTest(t){
  const po=Object.keys(AFP182_PASS_ONLY_LEVELS).find(k=>afp182PassOnly(k));
  const blockedBefore=profile.shards[po]||0, blocked=addHeroShards(po,3),blockedAfter=profile.shards[po]||0;
  const balance=()=>({pieces:profile.shards[t]||0,credits:profile.credits,level:heroLevel(t),power:af132Pu(t)});
  const start=balance(), req=af132ShardReq(t), gate=upgradeSelectedHero(t),afterGate=balance();
  const g=af132Group(t);af132GiveRunes({[g]:af132PuCost(t)*5});const steps=Array.from({length:5},()=>af132PowerUp(t));
  profile.shards[t]=req-1;const short=balance();const reject=upgradeSelectedHero(t);const afterReject=balance();
  addHeroShards(t,1);const ready=balance();const granted=upgradeSelectedHero(t);const finish=balance();
  return {po,blockedBefore,blocked,blockedAfter,start,req,gate,afterGate,steps,short,reject,afterReject,ready,granted,finish};
 },
 level:t=>heroLevel(t),
 snap:()=>({credits:profile.credits, shards:{...profile.shards}, claimed:(profile.trophyRewardsClaimed||[]).slice(), unitClaims:(profile.trophyHeroRewardsClaimed||[]).slice(), pass:afpSeasonPassState(), cups:profile.trophies})
};
`;
(async()=>{
 const server=createServer((_,res)=>{res.setHeader('content-type','text/html; charset=utf-8');res.end(s.replace(mark,qa+mark));});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let browser;
 try{
  browser=await chromium.launch({executablePath:'/tmp/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});const page=await browser.newPage({viewport:{width:Number(width),height:360},locale:'tr-TR'}),errs=[];
  const snap=()=>page.evaluate(()=>PassV310QA.snap());
  page.on('pageerror',e=>errs.push(String(e)));await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port,{timeout:100000});
  await page.waitForFunction(()=>window.afp309BootReady&&window.PassV310QA,{},{timeout:90000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.waitFor({state:'visible'});await guest.click();await guest.waitFor({state:'hidden'});
  const fixture=await page.evaluate(()=>{const a=window.AFPSeasonPass;for(let i=0;i<3;i++)a.recordBattle(true,'arena');return {choice:a.reward('free',3), state:a.state()};});
  a.equal(fixture.state.level,3);a.equal(fixture.choice.kind,'shard');a.equal(fixture.choice.unit,'af37_kilicli_asker');a.equal(fixture.choice.amount,2);
  const before=await snap();await page.evaluate(()=>window.AFP_OpenSeasonPass_v37870());await page.screenshot({path:out+'/before.png'});
  const r=await page.evaluate(()=>{const a=window.AFPSeasonPass;return {claim:a.claim('free',3),duplicate:a.claim('free',3)};});
  a.ok(r.claim.ok);a.equal(r.duplicate.ok,false);const after=await snap();
  const changed=Object.keys(after.shards).filter(k=>(after.shards[k]||0)!==(before.shards[k]||0));
  a.deepEqual(changed,[fixture.choice.unit]);a.equal(after.shards[fixture.choice.unit]-before.shards[fixture.choice.unit],2);
  await page.evaluate(()=>window.AFP_OpenSeasonPass_v37870());await page.screenshot({path:out+'/after.png'});
  const up=await page.evaluate(t=>PassV310QA.upgradeTest(t),fixture.choice.unit);
  a.ok(up.po);a.equal(up.blocked,false);a.equal(up.blockedAfter,up.blockedBefore);a.deepEqual(up.start,up.afterGate);
  a.ok(up.steps.every(x=>x.ok&&!x.leveled));a.equal(up.steps.at(-1).pu,5);a.deepEqual(up.short,up.afterReject);
  a.equal(up.ready.pieces,up.req);a.ok(up.granted.ok);a.equal(up.finish.level,up.ready.level+1);a.equal(up.finish.pieces,0);a.equal(up.ready.credits-up.finish.credits,50);
  await page.screenshot({path:out+'/level.png'});
  await page.reload({timeout:90000});await page.waitForFunction(()=>window.afp309BootReady&&window.PassV310QA,{},{timeout:90000});
  const reloaded=await snap();for(const k of new Set([...Object.keys(reloaded.shards),...Object.keys(after.shards)]))a.equal(reloaded.shards[k]||0,k===fixture.choice.unit?0:after.shards[k]||0,k);a.deepEqual(reloaded.pass.claimedFree,[3]);a.equal(await page.evaluate(t=>PassV310QA.level(t),fixture.choice.unit),up.finish.level);a.deepEqual(errs,[]);
  fs.writeFileSync(out+'/trace.json',JSON.stringify({fixture,before,after,reloaded,r,up,errs}));console.log('DIRECTED SHARD PASS',JSON.stringify({unit:fixture.choice.unit,qty:2}));
 }finally{await browser?.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
