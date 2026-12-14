'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path'),{createHash}=require('node:crypto');
let pixels,clock=0;Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});
global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};
global.document={createElement:()=>{const c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=path.resolve(process.argv[2]),A=['old','new'].map(v=>require(path.join(root,v+'.cjs'))),ids=['af37_kizil_duellocu','af37_dovus_ustasi'];const result=[];
const sha=b=>createHash('sha256').update(b).digest('hex');
for(const id of ids){pixels=fs.readFileSync(path.join(root,id+'.rgba'));const K=A.map(B=>{const k={name:id,rig:B.RIGS[id],img:{complete:true,naturalWidth:512,naturalHeight:256}};B.build(k);return k});assert.deepEqual(K[0].mesh.data,K[1].mesh.data);assert.deepEqual(K[0].mesh.index,K[1].mesh.index);
 for(const arena of [false,true]){window.__AFP_TROPHY_ARENA_VIBRANCE=arena;const mask=A[1].afMeleeAlphaMask(K[1],A[1].af318SkinTexture(K[1]));let cases=[];
 for(const width of [740,800])for(const facing of [-1,1]){const st=A[0].newState();st.stunPh=.5;const u={heroType:id,hp:100,lane:1,_afHits:0,_af321:st};for(let i=0;i<90;i++){const t=i/30,dt=i?1/30:0;let P=null;const phase=i<30?0:i<45?1:i<55?2:i<70?3:0; if(phase)P={s:phase,p:((i-30)%10)/10};u._af285S=phase;u._af285A=phase?.8:0;st.lastT=t;const pxCss=width===740?45:49,k=pxCss/K[0].Hs,X=width/2;
 const M=A[0].pose(K[0],st,{t,dt,X,facing,vCss:48,pxCss,k,eng:i>=30&&i<75,cd:Math.max(.03,1-(i%30)/30),period:1,hits:i>=60?1:0,hitAt:2,flash:i===75?.8:0,hp:100,stun:false,ranged:false,flight:0,dead:i>=82,deathT:Math.max(0,(i-82)/30),cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A[0].bulkPose(u,P,t)});const V=A[0].view(K[0],X,200,k,facing*K[0].rig.f);cases.push({M:Array.from(M),V,cl:[st.P.cx,st.P.cy]});}}
 let parity=0;for(const {M,V,cl} of cases){let a=A[0].af318SkinBake(K[0],M,V,cl,null),b=A[1].af318SkinBake(K[1],M,V,cl,null);assert(a&&b);for(const p of ['q','x0','y0'])assert.equal(a[p],b[p]);assert.equal(a.canvas.width,b.canvas.width);assert.equal(a.canvas.height,b.canvas.height);assert.equal(sha(a.canvas.rgba),sha(b.canvas.rgba));parity++;}
 const times=[[],[]];for(let rep=0;rep<6;rep++)for(const v of rep%2?[1,0]:[0,1]){let e=null;const t=process.hrtime.bigint();for(const {M,V,cl} of cases)e=A[v].af318SkinBake(K[v],M,V,cl,e);times[v].push(Number(process.hrtime.bigint()-t)/1e6);}
 const median=a=>a.slice().sort((a,b)=>a-b).slice(2,4).reduce((a,b)=>a+b)/2;
 result.push({id,arena,parity,skipped:mask.reduce((a,b)=>a+b,0),triangles:mask.length,oldMs:median(times[0]),newMs:median(times[1]),raw:times});}}
console.log(JSON.stringify({result,scope:'Node wall time, synthetic poses and mock Canvas; not Android FPS'},null,2));
