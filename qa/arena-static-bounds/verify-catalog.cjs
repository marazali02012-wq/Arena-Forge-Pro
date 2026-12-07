'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright'),crypto=require('node:crypto');
const [file,out]=process.argv.slice(2),before=fs.readFileSync(file,'utf8'),sha=crypto.createHash('sha256').update(before).digest('hex');
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';assert.equal(before.split(marker).length,2);
const probe=`
window.afQaAssetBounds=async()=>{
 const by=new Map(),wanted=PREP_HERO_TYPES.slice();
 for(const [id,item] of Object.entries(AF311_BATTLE_SPRITES)){
  const src=item.image?.src;if(src?.startsWith('data:image/'))by.set(src,[...(by.get(src)||[]),'battle:'+id]);
 }
 for(const id of wanted){
  const src=window.AFArt?.get('minion.full.'+id)||window.AFArt?.get('minion.core.'+id)||HERO_PORTRAITS[id];
  if(src?.startsWith('data:image/'))by.set(src,[...(by.get(src)||[]),'ghost:'+id]);
 }
 const key=src=>{
  const n=src.length;
  return n+':'+[.03,.13,.23,.33,.43,.53,.63,.73,.83,.93].map(x=>src.slice(Math.floor(n*x),Math.floor(n*x)+8)).join('');
 };
 const result={},bad=[],col=[];
 for(const [src,names] of by){
  try{
   const img=new Image();img.src=src;await img.decode();
   const k=key(src),entry={width:img.naturalWidth,height:img.naturalHeight,meta:af320Measure(img),owners:names};
   if(k in result)col.push(names);
   else if(entry.meta)result[k]=entry;else bad.push({names,error:'empty alpha'});
  }catch(e){bad.push({names,error:String(e)});}
 }
 const a=document.createElement('canvas');a.width=8;a.height=10;
 const c=a.getContext('2d');c.fillStyle='white';c.fillRect(2,3,4,5);
 const u=new Image();u.src=a.toDataURL();await u.decode();
 const fallback=af320Measure(u),candidateMiss=typeof af320MeasureCatalog!=='function'||af320MeasureCatalog(u)===null;
 return {listed:wanted.length,inputs:by.size,table:result,errors:bad,collisions:col,unknownFallback:{fallback,candidateMiss}};
};`;
new Function(probe);
(async()=>{
const html=before.replace(marker,probe+'\n'+marker);
const s=createServer((_,r)=>{r.setHeader('Content-Type','text/html; charset=utf-8');r.end(html);});
await new Promise(r=>s.listen(0,'127.0.0.1',r));
const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-gpu','--disable-webgl','--disable-dev-shm-usage']});
try{
 const p=await b.newPage({viewport:{width:740,height:360}}),errors=[];
 p.on('pageerror',e=>errors.push(String(e)));await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
 await p.goto('http://127.0.0.1:'+s.address().port+'/',{waitUntil:'domcontentloaded',timeout:90000});
 await p.waitForFunction(()=>window.afQaAssetBounds&&window.afp309BootReady,null,{timeout:90000});
 const r=await p.evaluate(()=>afQaAssetBounds()); 
 fs.writeFileSync(out,JSON.stringify({...r,sourceSha:sha,pageErrors:errors},null,2)+'\n');
 assert(r.unknownFallback.candidateMiss&&r.unknownFallback.fallback.b.x===2&&r.unknownFallback.fallback.b.y===3&&r.unknownFallback.fallback.b.w===4&&r.unknownFallback.fallback.b.h===5);assert(r.listed===59&&r.inputs>=59&&!r.collisions.length&&!errors.length,JSON.stringify({listed:r.listed,inputs:r.inputs,collisions:r.collisions,errors}));
 console.log({listed:r.listed,unique:r.inputs,stored:Object.keys(r.table).length,errors:r.errors,collisions:r.collisions});
}finally{await b.close();s.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
