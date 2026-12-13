'use strict';
// Prototype: run the shipped client's inline scripts in a Node VM without a browser.
// Images are replaced by a 1px gif (as lean327.cjs does); rendering calls are no-ops.
// The referee closure (kolosus/native.js) is inserted at the same anchor build-p0.cjs uses.
const fs=require('fs'),vm=require('vm'),path=require('path'),crypto=require('crypto');
const {createEnvironment}=require('./dom-stub.cjs');
const ANCHOR='window.AFPOnlineBattleInternal={';
const GIF='data:image/gif;base64,R0lGODlhAQABAAAAACw=';
function extract(html){
 const out=[];const re=/<script([^>]*)>([\s\S]*?)<\/script>/g;let m;
 while((m=re.exec(html))){
  const attr=m[1];
  if(/\bsrc=/.test(attr))continue;
  const t=/type=["']?([^"'\s>]+)/.exec(attr)?.[1];
  if(t&&!/javascript|module/i.test(t))continue;
  out.push(m[2].replace(/data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+/g,GIF));
 }
 return out;
}
function load(htmlPath,{nativePath,shims='',seed=1,html:given,before,bundle:given2}={}){
 // A packed bundle (pack.cjs) carries the scripts already; the 121 MB HTML is never loaded.
 const bundle=given2??(/\.engine\.json$/.test(htmlPath)&&!given?JSON.parse(fs.readFileSync(htmlPath,'utf8')):null);
 const html=bundle?'':given??fs.readFileSync(htmlPath,'utf8');
 const scripts=bundle?bundle.scripts.slice():extract(html);
 const native=fs.readFileSync(nativePath??path.join(__dirname,'../kolosus/native.js'),'utf8');
 // A built referee (sunucu/duel, 35ebb6a9) already carries afpFourSeat; then only the shims go in.
 const built=scripts.some(c=>/window\.afp(FourSeat|Duel)=function\(/.test(c));
 let inserted=0;
 for(let i=0;i<scripts.length;i++){
  const at=scripts[i].indexOf(ANCHOR);
  if(at>=0){scripts[i]=scripts[i].slice(0,at)+shims+'\n'+(built?'':native)+'\n'+scripts[i].slice(at);inserted++}
 }
 if(inserted!==1)throw Error('anchor count '+inserted);
 const win=createEnvironment();
 let s=seed>>>0;
 const ctx=vm.createContext(win);
 if(before)before(ctx);
 else vm.runInContext(`Math.random=(()=>{let s=${s};return()=>(s=Math.imul(1664525,s)+1013904223>>>0)/4294967296})();`,ctx);
 const errors=[];
 scripts.forEach((code,i)=>{
  try{vm.runInContext(code,ctx,{filename:'inline-'+i+'.js'})}
  catch(e){errors.push({i,msg:String(e&&e.message||e).slice(0,200)})}
 });
 // Flush zero-delay timers queued during boot, the way a page load would.
 for(let round=0;round<5;round++){
  const due=[...win.__timers.list.entries()].filter(([,t])=>t.ms<=0);
  if(!due.length)break;
  for(const [id,t] of due){win.__timers.list.delete(id);try{typeof t.f==='function'&&t.f(...t.a)}catch(e){errors.push({timer:id,msg:String(e.message).slice(0,200)})}}
 }
 return {win,ctx,errors,scriptCount:scripts.length,built};
}
module.exports={load,extract};
if(require.main===module){
 const t0=Date.now();
 const r=load(process.argv[2],{shims:process.env.AFP_SHIM||''});
 const mem=process.memoryUsage();
 console.log(JSON.stringify({scripts:r.scriptCount,errors:r.errors.length,firstErrors:r.errors.slice(0,8),
  hasFourSeat:typeof r.win.afpFourSeat,ms:Date.now()-t0,rssMiB:+(mem.rss/2**20).toFixed(1),heapMiB:+(mem.heapUsed/2**20).toFixed(1)}));
}
