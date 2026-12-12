#!/usr/bin/env node
// Execute the exact AFQV renderer tween under controlled RAF times, no browser/account.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),A=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2]);
const sha=crypto.createHash('sha256').update(raw).digest('hex');
A.equal(sha,'d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b');
const s=raw.toString(), i=s.indexOf('function tween(el,to,fmtFn){'),j=s.indexOf('function setNum(el,val){',i);
const exact=s.slice(i,j);
A.ok(i>=0&&j>i&&s.indexOf('function tween(el,to,fmtFn){',i+1)<0);
let frame, timer, timerDelay;
const ctx={document:{body:{classList:{contains:()=>false}}},performance:{now:()=>0},
 requestAnimationFrame:f=>{frame=f;return 2},setTimeout:(f,t)=>{timer=f;timerDelay=t;return 3},
 cancelAnimationFrame:()=>{},clearTimeout:()=>{}};
vm.createContext(ctx);vm.runInContext(exact,ctx);
const e={dataset:{v:'45'},textContent:'+45'};ctx.tween(e,120,n=>'+'+n);
A.equal(e.dataset.v,120);A.equal(e.textContent,'+45');
frame(500);A.equal(e.textContent,'+119');A.equal(e.dataset.v,120);
frame(650);A.equal(e.textContent,'+120');A.equal(e.dataset.v,120);
const f={dataset:{v:'45'},textContent:'+45'};ctx.tween(f,120,n=>'+'+n);frame(500);A.equal(f.textContent,'+119');A.equal(timerDelay,770);timer();A.equal(f.textContent,'+120');
console.log(JSON.stringify({sha,tween_sha256:crypto.createHash('sha256').update(exact).digest('hex'),result:'PASS',target:120,visible_at_500ms:119,visible_at_650ms:120,timeout_fallback_ms:770,scope:'Actual AFQV tween source, isolated controlled RAF/timeout, no rendered browser claim'}));
