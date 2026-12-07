'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),{chromium}=require('playwright');
const [factory,out,...dirs]=process.argv.slice(2);
const records=Object.fromEntries(dirs.flatMap(d=>fs.readdirSync(d).filter(n=>n.endsWith('.webp')).sort().map(n=>{
 const stem=n.slice(0,-5),meta=JSON.parse(fs.readFileSync(path.join(d,stem+'.json')));
 const [, ,w,h]=meta.crop;
 return [stem,[meta.style,w,h,0,0,fs.readFileSync(path.join(d,n)).toString('base64')]];
})));
(async()=>{
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--disable-webgl','--disable-gpu']});
 try{
  const p=await b.newPage();await p.addScriptTag({content:fs.readFileSync(factory,'utf8')});
  const r=await p.evaluate(async records=>{
   const errors=[], decoded=[], attempts=[], releases=[], reserved=[];
   let clock=0,pendingReal=0,peakReal=0;
   const ck=(expr,msg)=>{if(!expr)errors.push(msg);};
   const pool=afCreateAttackBitmapPool({limit:6_000_000,quietMs:1200,maxPending:2,now:()=>clock,decode:async s=>{
    pendingReal++;peakReal=Math.max(peakReal,pendingReal);
    try{
     const chars=atob(s),data=new Uint8Array(chars.length);
     for(let i=0;i<data.length;i++)data[i]=chars.charCodeAt(i);
     const img=await createImageBitmap(new Blob([data],{type:'image/webp'}));decoded.push(img);return img;
    }finally{pendingReal--;}
   }});
   const active=Object.keys(records);
   for(const k of active.slice(0,3))pool.get(k,records[k]);
   ck(pool.stats().pending===2,'two pending slots');
   await Promise.all(active.slice(0,3).map(k=>pool.wait(k)));
   for(let round=0;round<4;round++){
    for(const k of active){
     const before=pool.stats();
     pool.get(k,records[k]);
     const img=await pool.wait(k);
     const after=pool.stats();reserved.push(after.bytes);
     if(img){
      const c=document.createElement('canvas');c.width=32;c.height=32;const g=c.getContext('2d',{willReadFrequently:true});
      g.drawImage(img,0,0,records[k][1],records[k][2],0,0,32,32);
      ck(g.getImageData(0,0,32,32).data.some((v,i)=>i%4===3&&v>0),'real canvas pixels '+k);
     }
     ck(after.bytes<=6_000_000,'pool quota');
     if(round===0)ck(before.evictions===after.evictions,'hot asset was evicted');
     attempts.push({k,round,loaded:!!img,after});
     if(round>0)clock+=1300;
    }
    clock+=1300;
   }
   const sick=['bad',128,128,0,0,'bm90LWEtcGljdHVyZQ=='];
   pool.releaseReady();pool.get('bad',sick);await pool.wait('bad');
   ck(!pool.peek('bad')&&pool.stats().bytes===0&&pool.stats().pending===0,'failed decode budget returned');
   const matching=active[0],wrong=[...records[matching]];wrong[1]++;
   pool.get('wrong',wrong);await pool.wait('wrong');
   ck(!pool.peek('wrong')&&pool.stats().bytes===0,'bad dimensions budget/close');
   const stats=pool.stats();
   ck(stats.evictions>0&&decoded.every(x=>x.width===0),'evicted decoded assets closed');
   ck(peakReal<=2,'max 2 real promises');
   ck(attempts.filter(a=>a.round>0).every(a=>a.loaded),'cold groups eventually served');
   ck(attempts.some(a=>a.round===0&&!a.loaded),'pressure actually reached');
   return {errors,stats,peakReal,decodes:decoded.length,peakObserved:Math.max(...reserved),attempts};
  },records);
  fs.writeFileSync(out,JSON.stringify(r,null,2));
  assert(!r.errors.length,r.errors.join('\n'));console.log(JSON.stringify({...r,attempts:r.attempts.length}));
 }finally{await b.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
