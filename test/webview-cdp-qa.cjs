'use strict';
// Android WebView may expose only page-level CDP, not Chromium browser-level Target APIs.
const assert=require('node:assert/strict');
async function connectWebView(endpoint,{stage=()=>{},sleep=ms=>new Promise(r=>setTimeout(r,ms)),accept=t=>t.type==='page',attempts=40}={}){
 let target,last;
 for(let i=0;i<attempts;i++){
  try{
   const r=await fetch(endpoint+'/json/list',{signal:AbortSignal.timeout(2500)});
   if(!r.ok)throw Error('HTTP '+r.status);
   const list=await r.json();
   target=list.find(t=>accept(t)&&t.webSocketDebuggerUrl);
   if(target)break;
   last='targets '+JSON.stringify(list.map(t=>({type:t.type,url:t.url})));
  }catch(e){last=String(e);}
  if(i%5===0)stage('CDP discovery '+i+' '+last);
  await sleep(750);
 }
 assert.ok(target,'WebView page target not found: '+last);
 // Forwarded socket must remain on localhost, not the device's advertised hostname.
 const remote=new URL(target.webSocketDebuggerUrl),local=new URL(endpoint);
 assert.ok(remote.pathname.startsWith('/devtools/'),'unexpected target path');
 const socket=new WebSocket('ws://'+local.host+remote.pathname+remote.search);
 await new Promise((resolve,reject)=>{
  const timer=setTimeout(()=>{try{socket.close();}catch{}reject(Error('CDP WebSocket open timeout'));},5000);
  socket.addEventListener('open',()=>{clearTimeout(timer);resolve();},{once:true});
  socket.addEventListener('error',()=>{clearTimeout(timer);reject(Error('CDP WebSocket open failed'));},{once:true});
 });
 let seq=0;
 const pending=new Map(),handlers=new Map(),backlog=new Map();
 function emit(name,value){if(handlers.has(name)){for(const fn of handlers.get(name))fn(value);}else{if(!backlog.has(name))backlog.set(name,[]);backlog.get(name).push(value);}}
 socket.addEventListener('message',ev=>{
  const m=JSON.parse(String(ev.data));
  if(m.id){const p=pending.get(m.id);if(!p)return;pending.delete(m.id);clearTimeout(p.timer);if(m.error)p.reject(Error(m.error.message));else p.resolve(m.result);return;}
  if(m.method==='Runtime.exceptionThrown'){const e=m.params.exceptionDetails;emit('pageerror',Error(e.exception?.description||e.text));}
  if(m.method==='Runtime.consoleAPICalled'){const value=m.params.args.map(a=>a.value??a.description??'').join(' ');emit('console',{text:()=>value});}
 });
 socket.addEventListener('close',()=>{for(const p of pending.values()){clearTimeout(p.timer);p.reject(Error('CDP disconnected'));}pending.clear();});
 function send(method,params={}){
  return new Promise((resolve,reject)=>{
   const id=++seq,timer=setTimeout(()=>{pending.delete(id);reject(Error('CDP timeout: '+method));},12000);
   pending.set(id,{resolve,reject,timer});
   try{socket.send(JSON.stringify({id,method,params}));}catch(e){clearTimeout(timer);pending.delete(id);reject(e);}
  });
 }
 async function evaluate(fn,arg){
  const expression='('+fn.toString()+')('+(arg===undefined?'undefined':JSON.stringify(arg))+')';
  const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true,userGesture:true});
  if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);
  return r.result.value;
 }
 try{await send('Runtime.enable');}catch(e){socket.close();throw e;}
 return {
  evaluate,
  on(name,fn){if(!handlers.has(name))handlers.set(name,[]);handlers.get(name).push(fn);for(const v of backlog.get(name)||[])fn(v);backlog.delete(name);},
  async waitForFunction(fn,arg,{timeout=30000}={}){
   const deadline=Date.now()+timeout;
   while(Date.now()<deadline){if(await evaluate(fn,arg))return;await sleep(200);}
   throw Error('waitForFunction timeout: '+fn.toString().slice(0,200));
  },
  async close(){socket.close();}
 };
}
module.exports={connectWebView};
