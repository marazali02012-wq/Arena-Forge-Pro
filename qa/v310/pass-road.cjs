'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [src='../mod-04/flag-candidate.html',out='pass-road',width='800']=process.argv.slice(2);
fs.mkdirSync(out,{recursive:true});
const s=fs.readFileSync(src,'utf8'),mark='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';a.equal(s.split(mark).length,2);
const qa=`
window.PassV310QA={
 notice:(kind)=>af274Toast(kind?'Hatırlatma: alınmayı bekleyen günlük ödül var.':'İnternet bağlantısı geri geldi.',kind),
 road:()=>AF324.go('road'),
 trophies:n=>{profile.trophies=n;return settleTrophyRewards();},
 fixture:()=>{const p=afpSeasonPassState();profile.credits=window.AFPSeasonPass.price+250;profile.seasonPass.xp=0;saveProfile();return p;},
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
  await page.evaluate(()=>PassV310QA.fixture());
  const passBefore=await snap();
  const outcomes=await page.evaluate(()=>{const api=window.AFPSeasonPass;return {tooEarly:api.claim('free',1),train:api.recordBattle(true,'training'),forfeit:api.recordBattle(false,'arena',true),win:api.recordBattle(true,'arena'),premiumLocked:api.claim('premium',1)};});
  a.equal(outcomes.tooEarly.ok,false);a.equal(outcomes.train,0);a.equal(outcomes.forfeit,0);a.equal(outcomes.win,120);a.equal(outcomes.premiumLocked.ok,false);
  await page.evaluate(()=>window.AFP_OpenSeasonPass_v37870());
  const claimAll=page.locator('[data-afp-pass-act="claim-all"][data-track="free"]');
  await claimAll.waitFor({state:'visible'});a.equal(await claimAll.isEnabled(),true);await page.screenshot({path:out+'/pass-before.png'});
  await page.evaluate(()=>PassV310QA.notice('reward-reminder'));await claimAll.click();const passFree=await snap();a.equal(passFree.credits-passBefore.credits,60);a.deepEqual(passFree.pass.claimedFree,[1]);a.equal(await claimAll.isEnabled(),false);
  const premium=await page.evaluate(()=>{const api=window.AFPSeasonPass;return {dupFree:api.claim('free',1),buy:api.unlock(),dupBuy:api.unlock(),claim:api.claim('premium',1),duplicate:api.claim('premium',1),price:api.price};});
  const passAfter=await snap();a.equal(premium.dupFree.ok,false);a.equal(premium.buy.ok,true);a.equal(premium.dupBuy.ok,false);a.equal(premium.claim.ok,true);a.equal(premium.duplicate.ok,false);a.equal(passAfter.credits,passFree.credits-premium.price+110);a.deepEqual(passAfter.pass.claimedPremium,[1]);
  await page.evaluate(()=>window.AFP_OpenSeasonPass_v37870());
  const reminderVisibility=await page.locator('#af274Toast').evaluate(el=>getComputedStyle(el).visibility);
  const claimVisible=await page.locator('body>#hubToast').isVisible();
  await page.screenshot({path:out+'/pass-after.png'});
  await page.evaluate(()=>PassV310QA.notice(''));const connectivityVisibility=await page.locator('#af274Toast').evaluate(el=>getComputedStyle(el).visibility);

  const subs=await page.evaluate(()=>{const qa=PassV310QA;qa.trophies(24);const below=qa.snap();qa.trophies(100);const at=qa.snap();qa.trophies(100);return {below,at,repeat:qa.snap()};});
  a.equal(subs.below.credits,passAfter.credits);a.equal(subs.at.credits-subs.below.credits,175);
  a.deepEqual(subs.at.claimed,[25,100]);a.deepEqual(subs.at.unitClaims,[25,100]);
  for(const id of ['afn_kehribar_sovalye','af37_golge_avcisi'])a.equal(subs.at.shards[id]-(subs.below.shards[id]||0),3);
  a.deepEqual(subs.at,subs.repeat);
  await page.keyboard.press('Escape');await page.evaluate(()=>PassV310QA.road());
  await page.waitForFunction(()=>document.querySelector('#af4Screen[data-screen="road"]'));
  const icon=page.locator('#afxRoad .af228-reward[data-afx-rd="b100"] img').first();
  if(await icon.count())await icon.evaluate(img=>img.decode().catch(()=>{}));
  const shadow=await icon.count()?await icon.evaluate(img=>({width:img.naturalWidth,height:img.naturalHeight,placeholder:window.AFArt.isPlaceholder(img.src)})):null;
  await page.screenshot({path:out+'/road.png'});
  console.log('VISUAL',JSON.stringify({reminderVisibility,claimVisible,connectivityVisibility,shadow}));

  await page.reload({timeout:90000});await page.waitForFunction(()=>window.afp309BootReady&&window.PassV310QA,{},{timeout:90000});
  const reloaded=await snap();a.equal(reloaded.credits,subs.at.credits);a.deepEqual(reloaded.claimed,[25,100]);a.deepEqual(reloaded.pass.claimedFree,[1]);a.deepEqual(reloaded.pass.claimedPremium,[1]);a.deepEqual(errs,[]);
  fs.writeFileSync(out+'/trace.json',JSON.stringify({passBefore,outcomes,passFree,premium,passAfter,subs,reloaded,errs,reminderVisibility,claimVisible,connectivityVisibility,shadow}));
  console.log('PASS ROAD TEST PASS',JSON.stringify({xp:passAfter.pass.xp,free:60,premium:110,price:premium.price,road:175,thresholds:reloaded.claimed}));
 }finally{await browser?.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
