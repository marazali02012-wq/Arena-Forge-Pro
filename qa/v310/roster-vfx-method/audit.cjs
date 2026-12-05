'use strict';
const fs=require('fs'),assert=require('node:assert/strict'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [source,out='whole-fx-registry.json']=process.argv.slice(2);
const marker='})();\n\n\n\n</script>\n<script id="v246HeroicHomeLayout">';
const code=`window.__AF_ALL_FX_LIST=()=>{
 const eventNames=fn=>typeof fn==='function'?String(fn).split("'").filter(k=>/^[a-z][a-z0-9_]+$/.test(k)).filter(k=>k in AF285_VFX):[];
 return PREP_HERO_TYPES.map(id=>{
  const i=HERO_INFO[id],d=AF285_DEFS[id]||null;
  const u={heroType:id,team:'ally',isRoster:true,level:1},profile=af290Unit(u);
  const visual=af323Style(u);
  const back=events=>events.map(key=>({key,active:typeof AF285_VFX[key]==='function'&&!String(AF285_VFX[key]).replaceAll(' ','').endsWith('{}')}));
  return {id,name:i.name,role:d?.role||null,delivery:profile?.delivery||null,normal:visual,ability:d?.name||null,
    wind:d?.wind??null,cast:d?.cast??null,rec:d?.rec??null,
    events:{wind:back(eventNames(d?.onWind)),cast:back(eventNames(d?.onCast)),impact:back(eventNames(d?.impact))},atlas:AFP298_MAP[id]||[]};
 });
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
  assert.equal(new Set(r.map(x=>x.id)).size,59);assert.equal(r.length,59);
  fs.writeFileSync(out,JSON.stringify(r,null,2)+'\n');
  console.log('59 live registry normal / skill routes, not visual acceptance');
 }finally{await b?.close();server.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
