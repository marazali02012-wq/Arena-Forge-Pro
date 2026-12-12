const {chromium}=require('playwright'),fs=require('node:fs'),http=require('node:http'),assert=require('node:assert/strict');
module.exports=async function(t,port,source){
 const html=fs.readFileSync(source);
 const website=http.createServer((req,res)=>{
   if(req.url!=='/'){res.writeHead(404);res.end();return}
   res.setHeader('Content-Type','text/html; charset=utf-8');res.end(html);
 });
 website.listen(0,'127.0.0.1');await require('node:events').once(website,'listening');
 const browser=await chromium.launch({executablePath:'/usr/bin/chromium',args:['--disable-gpu','--proxy-server=127.0.0.1:9','--disable-dev-shm-usage']});
 t.after(async()=>{await browser.close();website.close()});
 const errors=[];
 const clients=await Promise.all([1,2,3,4].map(async i=>{
   const p=await browser.newPage({viewport:{width:i%2?740:800,height:360}});
   p.on('pageerror',e=>{console.warn('client',i,e.message);errors.push(e.message)});
   await p.addInitScript(port=>{
     localStorage.setItem('afpFtueOffV1','1');
     const Original=WebSocket;
     window.WebSocket=class extends Original{
       constructor(url){
         if(url!=='wss://arena-forge-online-server.onrender.com/ws')throw Error('unexpected socket');
         super('ws://127.0.0.1:'+port+'/ws');window.qaSocket=this;
       }
     };
   },port);
   await p.goto('http://127.0.0.1:'+website.address().port+'/',{timeout:90000});
   return p;
 }));
 for(const [i,p] of clients.entries()){
   await p.evaluate(async i=>{
     const id='qa-account-'+i;
     localStorage.setItem('afpSupabaseSessionV1',JSON.stringify({access_token:id,expires_at:Date.now()/1000+3600,user:{id}}));
     await window.afpJoinFour(s=>window.qaStatus=s,()=>{});
   },i);
   if(i<3)await p.waitForFunction(()=>window.qaStatus?.includes('/4'),null,{timeout:10000});
 }
 await Promise.all(clients.map(p=>p.waitForFunction(()=>window.fourState?.elapsed>0,null,{timeout:40000})));
 const states=await Promise.all(clients.map(p=>p.evaluate(()=>window.fourState)));
 assert.deepEqual(states.map(s=>s.seat),[1,2,3,4]);
 await clients[2].evaluate(()=>qaSocket.close());
 await clients[0].waitForFunction(()=>!fourState.connected[2]);
 await clients[2].waitForFunction(r=>fourState.revision>r&&fourState.connected[2]&&fourState.seat===3,states[2].revision);
 assert.deepEqual(errors,[]);
};
