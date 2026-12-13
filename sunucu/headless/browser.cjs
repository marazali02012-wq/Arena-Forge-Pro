'use strict';
// A Playwright-shaped stand-in for the referee hosts: launch() -> newPage() -> addInitScript/goto/evaluate.
// Each page is one VM running a pack from pack.cjs. No browser process, no network, no rendering.
// Clock: performance.now/Date.now follow the referee's own step time (`last`), so a replay in a new
// process sees the same throttle timing as the first run (see README, af222Ok).
const vm=require('node:vm'),fs=require('node:fs');
const {load}=require('./vm-referee.cjs');
const EPOCH=1765600000000;
const SIM_SHIM='window.__afpSimNow=()=>last;';
const CLOCK=`(()=>{const D=Date,now=()=>__afpClock();
 globalThis.Date=class extends D{constructor(...a){a.length?super(...a):super(now())}static now(){return now()}};
 performance.now=()=>now()-${EPOCH};})()`;
function readPack(file,pin){
 const pack=JSON.parse(fs.readFileSync(file,'utf8'));
 if(pack.referee!==pin||!Array.isArray(pack.scripts))throw Error('wrong referee pack');
 return pack;
}
// gearSlots() reads `const GEAR_ITEMS={` from source text; the pack carries the same script text.
const packSource=pack=>pack.scripts.join('\n</script><script>\n');
function chromium(pack){
 return {async launch(){
  const pages=new Set();
  return {
   async newPage(){
    const inits=[];let env=null,closed=false;
    const page={
     on(){},async route(){},
     async addInitScript(fn,arg){inits.push([fn,arg])},
     async goto(){
      if(closed)throw Error('page closed');
      env=load('pack',{bundle:pack,shims:SIM_SHIM,before(ctx){
       ctx.__afpClock=()=>EPOCH+(typeof ctx.__afpSimNow==='function'?ctx.__afpSimNow():0);
       vm.runInContext(CLOCK,ctx);
       // Init scripts run before page scripts, as in Playwright.
       for(const [fn,arg] of inits)vm.runInContext('('+fn+')',ctx)(arg===undefined?undefined:JSON.parse(JSON.stringify(arg)));
      }});
      if(typeof env.win.afpFourSeat!=='function'&&typeof env.win.afpDuel!=='function')throw Error('referee closure missing');
     },
     async evaluate(fn,arg){
      if(closed||!env)throw Error('page closed');
      const f=vm.runInContext('('+fn+')',env.ctx);
      const r=await f(arg===undefined?undefined:JSON.parse(JSON.stringify(arg)));
      return r===undefined?undefined:JSON.parse(JSON.stringify(r));
     },
     async close(){closed=true;env=null;pages.delete(page)}
    };
    pages.add(page);return page;
   },
   async close(){for(const p of pages)await p.close()}
  };
 }};
}
module.exports={chromium,readPack,packSource};
