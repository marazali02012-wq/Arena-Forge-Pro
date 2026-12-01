'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const out='arena-trial-evidence';fs.mkdirSync(out,{recursive:true});
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const src=fs.readFileSync('test/v310-m01-opposed.cjs','utf8');
const bt=String.fromCharCode(96),probe=src.split('const probe = '+bt+'\n')[1].split('\n'+bt+';\nconst html=base.replace(marker,probe+marker);')[0];
const extra=String.raw`
window.af310ArenaTrialQA={
  select(key){af349ArenaKeyForCurrentMode=()=>key;battlefieldCacheCanvas=null;battlefieldCacheKey='';},
  geometry(key){const g=afp295Geom(key),base=canvas.getBoundingClientRect(),scale=base.height/H;
    const rect=id=>{const e=document.getElementById(id),r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height};};
    const spells=['skill','skill2'].map(rect),hits=spells.map(r=>document.elementFromPoint((r.l+r.r)/2,(r.t+r.b)/2)?.closest('button')?.id||null);
    return {key,fieldBottom:base.top+g.F2b*scale,centers:[0,1,2].map(l=>base.top+laneY(l,W*.5)*scale),spells,hits,canvas:base.toJSON()};
  }
};
`;
const pages={};for(const k of ['baseline','candidate']){const s=fs.readFileSync('arena-trial/'+k+'.html','utf8');assert.equal(s.split(marker).length,2);pages[k]=s.replace(marker,probe+'\n'+extra+marker);}
const server=createServer((req,res)=>{const k=req.url.slice(1);res.writeHead(pages[k]?200:404,{'Content-Type':'text/html; charset=utf-8'});res.end(pages[k]||'');});
const keys=[0,1,2,3,4].flatMap(i=>['aftower'+i,'afboss'+i]);
async function main(){
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const browser=await chromium.launch({args:['--no-sandbox']});const records=[];
 try{
 for(const variant of ['baseline','candidate'])for(const width of [740,800]){
  const page=await browser.newPage({viewport:{width,height:360},hasTouch:true});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  await page.addInitScript(()=>localStorage.setItem('afpFtueOffV1','1'));
  await page.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await page.goto('http://127.0.0.1:'+server.address().port+'/'+variant,{waitUntil:'load',timeout:120000});
  await page.waitForFunction(()=>window.afp309BootReady===true&&!!window.af310ArenaTrialQA,{},{timeout:60000});
  const guest=page.locator('button[data-act="guest"]').first();await guest.click({timeout:30000});await guest.waitFor({state:'hidden',timeout:30000});
  for(const key of keys){
   await page.evaluate(k=>{window.af310ArenaTrialQA.select(k);window.af310AbilityAudit.duelSetup(2);},key);
   await page.waitForFunction(()=>window.af310AbilityAudit.sceneReady(),{},{timeout:45000});
   const g=await page.evaluate(k=>window.af310ArenaTrialQA.geometry(k),key);
   const label=variant+'-'+width+'-'+key;
   // The controlled fixture cancels the game RAF. Loading can finish asynchronously
   // after the first draw; explicitly paint and check actual pixels, not cache flags.
   // Preserve initial unready evidence and duration; never accept a blank capture.
   const paintStart=Date.now();
   const paint=await page.evaluate(()=>{
     const c=document.getElementById('game'),p=document.createElement('canvas');
     p.width=96;p.height=32;const g=p.getContext('2d',{willReadFrequently:true});
     const measure=()=>{g.drawImage(c,c.width*.15,c.height*.30,c.width*.70,c.height*.27,0,0,96,32);
       const d=g.getImageData(0,0,96,32).data;let dark=0;const colors=new Set();
       for(let i=0;i<d.length;i+=4){if(Math.max(d[i],d[i+1],d[i+2])<30||d[i+3]===0)dark++;colors.add((d[i]<<16)|(d[i+1]<<8)|d[i+2]);}
       return {dark:dark/(96*32),colors:colors.size};};
     return measure();
   });
   if(paint.dark>=.8||paint.colors<=100)await page.screenshot({path:out+'/'+label+'-initial-unready.jpg',type:'jpeg'});
   await page.waitForFunction(()=>{
     window.af310AbilityAudit.sceneReady();
     const c=document.getElementById('game'),p=document.createElement('canvas');p.width=96;p.height=32;
     const g=p.getContext('2d',{willReadFrequently:true});g.drawImage(c,c.width*.15,c.height*.30,c.width*.70,c.height*.27,0,0,96,32);
     const d=g.getImageData(0,0,96,32).data;let dark=0;const colors=new Set();
     for(let i=0;i<d.length;i+=4){if(Math.max(d[i],d[i+1],d[i+2])<30||d[i+3]===0)dark++;colors.add((d[i]<<16)|(d[i+1]<<8)|d[i+2]);}
     return dark/(96*32)<.8&&colors.size>100;
   },{},{timeout:15000});
   await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
   await page.screenshot({path:out+'/'+label+'.png'});
   g.paint={initial:paint,waitMs:Date.now()-paintStart};
   records.push({label,...g,errors:[...errors]});
   if(key==='aftower0'){
     for(let i=0;i<120;i++){const v=await page.evaluate(()=>window.af310AbilityAudit.duelStep());if([40,86,89,107,119].includes(i))await page.screenshot({path:out+'/'+label+'-combat-'+i+'.png'});if(i===119)records.at(-1).combat=v;}
   }
   await page.evaluate(()=>window.af310AbilityAudit.duelResult());
   fs.writeFileSync(out+'/measurements.json',JSON.stringify(records,null,2));
  }
  await page.close();
 }
 assert.equal(records.length,40);
 const failures=[];
 for(const c of records.filter(r=>r.label.startsWith('candidate'))){
  const b=records.find(r=>r.label===c.label.replace('candidate','baseline'));
  if(JSON.stringify(b.spells)!==JSON.stringify(c.spells))failures.push(c.label+' spell position/size changed');
  if(c.hits.join(',')!=='skill,skill2')failures.push(c.label+' spell hit-test '+c.hits.join(','));
  if(c.fieldBottom>Math.min(...c.spells.map(s=>s.t))-2)failures.push(c.label+' field overlaps spell HUD');
  if(c.errors.length)failures.push(c.label+' JS errors');
 }
 fs.writeFileSync(out+'/failures.json',JSON.stringify(failures,null,2));
 assert.deepEqual(failures,[]);
 }finally{await browser.close();server.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
