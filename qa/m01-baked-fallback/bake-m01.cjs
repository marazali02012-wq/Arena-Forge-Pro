const fs=require('node:fs'),{createServer}=require('node:http'),{chromium}=require('playwright');
const [file,out]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
(async()=>{
 const server=createServer((q,r)=>{r.setHeader('Content-Type','text/html');fs.createReadStream(file).pipe(r);});
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const b=await chromium.launch({executablePath:process.env.B,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{
  const p=await b.newPage({viewport:{width:740,height:360}});
  await p.route(/https?:\/\/(?!127\.0\.0\.1)/,r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port,{waitUntil:'domcontentloaded',timeout:120000});
  await p.waitForFunction(()=>window.afp309BootReady&&AF321.get('af37_kilicli_asker'),null,{timeout:90000});
  const data=await p.evaluate(()=>{
   const api=AF321,K=api.get('af37_kilicli_asker'),px=128,w=256,h=224,x=w/2,y=170,k=px/K.Hs;
   if(K.img.naturalWidth!==512||K.img.naturalHeight!==256||!api.hasGL())throw Error(JSON.stringify(api.diag));
   const hardware=document.createElement('canvas').getContext('webgl');
   const driver=hardware?.getExtension('WEBGL_debug_renderer_info');
   const renderer=driver?hardware.getParameter(driver.UNMASKED_RENDERER_WEBGL):'unknown';
   const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');
   const raw=K.img.src;
   const poses=[null,...Array.from({length:7},(_,i)=>-1+i/7),...Array.from({length:9},(_,i)=>i/8)];
   const frames=[];
   for(const [id,tau] of poses.entries()){
    const st=api.newState();st.stunPh=0;
    const M=api.pose(K,st,{t:0,dt:0,X:x,facing:1,vCss:0,pxCss:px,k,eng:tau!==null,cd:0,period:1.03,hits:0,hitAt:-99,flash:0,hp:100,stun:false,ranged:false,flight:.12,dead:false,deathT:0,cls:'hero',lunge:0,dbg:{tau,wW:0,wE:0,p:0}});
    const V=api.view(K,x,y,k,K.rig.f);const clear=()=>g.clearRect(0,0,w,h);
    clear();api.draw2D(g,K,M,V,1,null,null);
    const flat=c.toDataURL().split(',')[1];
    clear();api.begin();api.push(K,M,V,1,null,[st.P.cx,st.P.cy],null);
    if(!api.flush(g,w,h,1,[0,h])||!api.diag.drawCalls)throw Error('No real draw');
    const mesh=c.toDataURL().split(',')[1];
    frames.push({id,tau,flat,mesh});
   }
   return {w,h,x,y,px,renderer,raw,frames};
  });
  for(const f of data.frames){for(const kind of ['flat','mesh'])fs.writeFileSync(out+'/'+kind+'-'+String(f.id).padStart(2,'0')+'.png',Buffer.from(f[kind],'base64')); delete f.flat;delete f.mesh;}
  fs.writeFileSync(out+'/original-rig.webp',Buffer.from(data.raw.split(',')[1],'base64'));delete data.raw;
  fs.writeFileSync(out+'/meta.json',JSON.stringify(data,null,2));
  console.log(JSON.stringify(data));
 }finally{await b.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
