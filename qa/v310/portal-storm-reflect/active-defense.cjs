'use strict';
const fs=require('fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='whole-fx-registry.json']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const code=`window.__AF_ALL_FX_LIST=()=>{
 const effect=(table)=>Object.entries(table).map(([key,f])=>({key,noop:typeof f==='function'&&f.toString().split(' ').join('').endsWith('{}')}));
 const cards=PREP_HERO_TYPES.map(id=>{const d=AF285_DEFS[id],i=HERO_INFO[id], sheets=AFP298_MAP[id]||[];return {id,name:i.name,ability:d?.name||null,visual:d?.vis||null,sheets};});
 const heroes=Object.entries(AF332_HEROES).map(([id,h])=>({id,name:h.n||h.name||id,spells:(h.spells||[]).map(k=>{const s=AF332_SPELLS[k];return {id:k,name:s?.n,visual:s?.vfx,aim:s?.aim,upgrades:s?.up?.map(u=>u.lv)||[]};})}));
 return {cards,heroes,activeDodge:PREP_HERO_TYPES.filter(id=>!!AF327_PASSIVES[id]?.dodge),activeSpellDodge:heroes.flatMap(h=>h.spells.flatMap(s=>[1,4,7].flatMap(l=>af334Eff(AF332_SPELLS[s.id],l).ops.some(o=>o.dodge)?[[s.id,l]]:[]))),stages:Object.keys(typeof AF349_ARENA_SOURCE==='undefined'?{}:AF349_ARENA_SOURCE),cue:effect(AF285_CUE),minionEffects:effect(AF285_VFX),spellRuntime:Object.keys(typeof AFX==='undefined'?{}:AFX)};
};\n`;
(async()=>{
 const input=fs.readFileSync(source,'utf8');assert.equal(input.split(marker).length,2);
 const pageHtml=input.replace(marker,code+marker);const server=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(pageHtml);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));let b;
 try{
  b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
  const p=await b.newPage({viewport:{width:740,height:360}});let errors=[];p.on('pageerror',e=>errors.push(String(e)));
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady===true&&window.__AF_ALL_FX_LIST);
  const r=await p.evaluate(()=>window.__AF_ALL_FX_LIST());assert.deepEqual(errors,[]);
  assert.equal(new Set(r.cards.map(x=>x.id)).size,r.cards.length);assert.equal(r.cards.length,59);assert.deepEqual(r.activeDodge,[]);assert.deepEqual(r.activeSpellDodge,[]);
  fs.writeFileSync(out,JSON.stringify(r,null,2)+'\n');
  console.log({activeDodge:r.activeDodge,activeSpellDodge:r.activeSpellDodge,cards:r.cards.length,heroes:r.heroes.length,spells:r.heroes.flatMap(h=>h.spells).length,stages:r.stages.length,cue:r.cue.length,minionEffects:r.minionEffects.length,uniqueClasses:r.spellRuntime});
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
