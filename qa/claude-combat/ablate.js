
window.afAblate=()=>{let out_fx;
 const ACC={drawParticles:{g:()=>typeof drawParticles==='function'?drawParticles:null,s:f=>{drawParticles=f}},drawShots:{g:()=>typeof drawShots==='function'?drawShots:null,s:f=>{drawShots=f}},drawCombatTexts:{g:()=>typeof drawCombatTexts==='function'?drawCombatTexts:null,s:f=>{drawCombatTexts=f}},drawAmbientEffects:{g:()=>typeof drawAmbientEffects==='function'?drawAmbientEffects:null,s:f=>{drawAmbientEffects=f}},af222DrawProcs:{g:()=>typeof af222DrawProcs==='function'?af222DrawProcs:null,s:f=>{af222DrawProcs=f}},af285Draw:{g:()=>typeof af285Draw==='function'?af285Draw:null,s:f=>{af285Draw=f}},af327DrawFx:{g:()=>typeof af327DrawFx==='function'?af327DrawFx:null,s:f=>{af327DrawFx=f}},af332DrawFxExtra:{g:()=>typeof af332DrawFxExtra==='function'?af332DrawFxExtra:null,s:f=>{af332DrawFxExtra=f}},af332DrawZones:{g:()=>typeof af332DrawZones==='function'?af332DrawZones:null,s:f=>{af332DrawZones=f}},af321DrawTrails:{g:()=>typeof af321DrawTrails==='function'?af321DrawTrails:null,s:f=>{af321DrawTrails=f}},af321DrawProjectiles:{g:()=>typeof af321DrawProjectiles==='function'?af321DrawProjectiles:null,s:f=>{af321DrawProjectiles=f}},af328DrawTeamMarks:{g:()=>typeof af328DrawTeamMarks==='function'?af328DrawTeamMarks:null,s:f=>{af328DrawTeamMarks=f}},af310DrawShadowCaptions:{g:()=>typeof af310DrawShadowCaptions==='function'?af310DrawShadowCaptions:null,s:f=>{af310DrawShadowCaptions=f}},afp295DrawGroundShadows:{g:()=>typeof afp295DrawGroundShadows==='function'?afp295DrawGroundShadows:null,s:f=>{afp295DrawGroundShadows=f}},af360DrawDeploymentBoundaries:{g:()=>typeof af360DrawDeploymentBoundaries==='function'?af360DrawDeploymentBoundaries:null,s:f=>{af360DrawDeploymentBoundaries=f}},drawFallenUnits:{g:()=>typeof drawFallenUnits==='function'?drawFallenUnits:null,s:f=>{drawFallenUnits=f}},af321DrawHeals:{g:()=>typeof af321DrawHeals==='function'?af321DrawHeals:null,s:f=>{af321DrawHeals=f}},'AFX.draw':{g:()=>AFX.draw,s:f=>{AFX.draw=f}}};
 try{for(const k of Object.keys(AF285_VFX))ACC['VFX.'+k]={g:()=>AF285_VFX[k],s:f=>{AF285_VFX[k]=f}};for(const k of Object.keys(AF285_CUE))ACC['CUE.'+k]={g:()=>AF285_CUE[k],s:f=>{AF285_CUE[k]=f}};}catch(_){}
 if(window.__afAblSys&&window.__afAblSys[0]==='ALL285')window.__afAblSys=['__none__',...Object.keys(ACC).filter(k=>k.startsWith('VFX.')||k.startsWith('CUE.')),'__none__'];
 const sys=(window.__afAblSys||['__none__',...Object.keys(ACC)]);ACC.__none__={g:()=>null,s:()=>{}};const _unused=['drawParticles','drawShots','drawCombatTexts','drawAmbientEffects','af222DrawProcs','af285Draw','af327DrawFx','af332DrawFxExtra','af332DrawZones','af321DrawTrails','af321DrawProjectiles','af328DrawTeamMarks','af310DrawShadowCaptions','AFX.draw','afp295DrawGroundShadows','af360DrawDeploymentBoundaries','drawFallenUnits'];
 const cv=ctx.canvas,W2=cv.width,H2=cv.height;
 const pn=performance.now.bind(performance),dn=Date.now,mr=Math.random;const T0=pn(),D0=dn();
 const grab=()=>{let x=12345;performance.now=()=>T0;Date.now=()=>D0;Math.random=()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296;};const sp=particles.map(p=>({...p}));try{draw();}finally{performance.now=pn;Date.now=dn;Math.random=mr;particles.length=0;particles.push(...sp);}return ctx.getImageData(0,0,W2,H2).data;};
 const sx=W2/cv.clientWidth;
 // body mask from units' last visual rects
 const mask=new Uint8Array(W2*H2);let maskN=0;
 for(const u of units){const v=u._vis;if(!v||u.hp<=0)continue;const x0=Math.max(0,Math.floor((v.x-v.px*.32)*sx)),x1=Math.min(W2,Math.ceil((v.x+v.px*.32)*sx)),y0=Math.max(0,Math.floor((v.y-v.top)*sx)),y1=Math.min(H2,Math.ceil(v.y*sx));for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const i=y*W2+x;if(!mask[i]){mask[i]=1;maskN++;}}}
 const gold=(d,i)=>d[i]>185&&d[i+1]>140&&d[i+2]<150&&d[i]-d[i+2]>70;
 const bright=(d,i)=>d[i]+d[i+1]+d[i+2];
 out_fx=(typeof af285Fx!=='undefined'?af285Fx:[]).map(f=>{const o={};for(const k in f){const v=f[k];if(typeof v==='number'||typeof v==='string'||typeof v==='boolean')o[k]=typeof v==='number'?+v.toFixed(3):v;else if(v&&v.uid)o[k]='uid'+v.uid+':'+(v.heroType||'');}return o;});
 grab();grab();const base=grab();const out={fx285:out_fx,maskN,units:units.filter(u=>u.hp>0).length,afx:null,procs:(typeof AF222_PROCS!=='undefined')?AF222_PROCS.length:null,particles:particles.length};
 const res=[];
 for(const name of sys){
   const orig=ACC[name].g();if(!orig&&name!=='__none__'){res.push({name,missing:true});continue;}
   if(orig)ACC[name].s(function(){});
   let d;try{d=grab();}finally{if(orig)ACC[name].s(orig);}
   let diffBody=0,goldBody=0,brightBody=0,diffAll=0;
   for(let p=0,i=0;p<W2*H2;p++,i+=4){const df=Math.abs(base[i]-d[i])+Math.abs(base[i+1]-d[i+1])+Math.abs(base[i+2]-d[i+2]);if(df>60){diffAll++;if(mask[p]){diffBody++;if(gold(base,i)&&!gold(d,i))goldBody++;if(bright(base,i)-bright(d,i)>120)brightBody++;}}}
   res.push({name,diffAll,diffBody,goldBody,brightBody});
   if(window.__afAblSave===name){const c2=document.createElement('canvas');c2.width=W2;c2.height=H2;const x2=c2.getContext('2d');const id=new ImageData(new Uint8ClampedArray(base),W2,H2);x2.putImageData(id,0,0);out.saveBase=c2.toDataURL('image/png');x2.putImageData(new ImageData(new Uint8ClampedArray(d),W2,H2),0,0);out.saveAbl=c2.toDataURL('image/png');}
 }
 out.res=res.sort((a,b)=>(b.goldBody||0)-(a.goldBody||0));return out;
};
