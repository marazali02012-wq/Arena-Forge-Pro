'use strict';
const {chromium}=require('playwright'),fs=require('node:fs'),assert=require('node:assert/strict');
(async()=>{
 const p=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage']});
 try{
 const result=[];
 for(const path of process.argv.slice(2)){
  const html=fs.readFileSync(path,'utf8'),source=html.match(/^function setTrophyCounters\(value\)\{[^}]+\}/m)?.[0];
  assert(source,'expected exactly one production counter function');
  const page=await p.newPage();
  await page.setContent('<p id="homeTrophies">0</p><p id="homeTrophiesHub">0</p>');
  const data=await page.evaluate(async source=>{
    const fn=Function(source+';return setTrophyCounters;')(),ids=['homeTrophies','homeTrophiesHub'];
    const get=()=>ids.map(id=>document.getElementById(id)?.textContent??null);
    let records=0;const observer=new MutationObserver(r=>records+=r.length);
    observer.observe(document.body,{subtree:true,childList:true,characterData:true});
    let queries=0;const original=document.querySelectorAll;
    document.querySelectorAll=function(...args){queries++;return original.apply(this,args);};
    const pair=async (v,n=1)=>{for(let i=0;i<n;i++)fn(v);await Promise.resolve();const writes=records;records=0;return {value:get(),writes};};
    const same=await pair(71,1000), win=await pair(104), zero=await pair(-4), invalid=await pair('no');
    const old=document.getElementById(ids[1]);old.remove();await Promise.resolve();records=0;
    const missing=await pair(19);
    const replacement=document.createElement('b');replacement.id=ids[1];replacement.textContent='999';document.body.appendChild(replacement);
    await Promise.resolve();records=0; const remount=await pair(19);observer.disconnect();return {same,win,zero,invalid,missing,remount,queries};
  },source);
  await page.close();
  assert.deepEqual(Object.values(data).filter(v=>v.value).map(v=>v.value),[['71','71'],['104','104'],['0','0'],['0','0'],['19',null],['19','19']]);
  result.push(data);
 }
 assert.equal(result.length,2);
 assert.equal(result[0].same.writes,2000);assert(result[0].queries>=1000);
 assert.equal(result[1].same.writes,2);assert.equal(result[1].queries,0);assert.equal(result[1].invalid.writes,0);assert.equal(result[1].remount.writes,1);
 console.log(JSON.stringify({case:'actual DOM, exact function bytes, synthetic update sequence',before:result[0],after:result[1]},null,2));
 }finally{await p.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
