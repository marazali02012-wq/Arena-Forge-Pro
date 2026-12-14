'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const data=fs.readFileSync('atlas.rgba'),srcs=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p)));
a.deepEqual(srcs.map(s=>s.sha),['8aebbf54fcb4c9e02d9d7ea8cfa05b1a3de7b2997a4c4b5ad87f266ecb862250','582a746f8705155797b2fd751e90f28b22d86dd528ae20eb339c23eb8a8037ef']);
a.equal(data.length,512*256*4);a.deepEqual(srcs[0].rig,srcs[1].rig);
const id='af37_orman_okcu';
function run(src,w,d,l,low,arena,k,mode){
 let now=0,draws=[],route='';const noop=()=>{};
 const document={createElement(){const c={width:0,height:0};c.getContext=()=>({filter:'none',drawImage(){},getImageData(x,y,w,h){const v=new Uint8ClampedArray(w*h*4);for(let j=0;j<h;j++)v.set(data.subarray(((y+j)*512+x)*4,((y+j)*512+x+w)*4),j*w*4);return {data:v};},createImageData(w,h){return {data:new Uint8ClampedArray(w*h*4)}},putImageData(im){c.bytes=Buffer.from(im.data)}});return c;}};
 class Image{complete=true;naturalWidth=512;naturalHeight=256}class ImageData{constructor(data,width,height){Object.assign(this,{data,width,height});}}
 const box={document,Image,ImageData,performance:{now:()=>now},window:{__AFP_TROPHY_ARENA_VIBRANCE:arena},AF321_RIGS:{[id]:JSON.parse(JSON.stringify(src.rig))},console};
 const code=src.test.replace('return {RIGS,STYLE,register,','return {_cold(K){afBulkCanvasBudget=0;af317BowParts.delete(K);}, _stamp(u){return af318SkinCache.get(u);},RIGS,STYLE,register,');
 const A=vm.runInNewContext(code+';AF321',box);A.register(id,'private decoded atlas');const K=A.get(id);a(K.mesh);a(!K.items.length);
 const ctx={filter:'none',globalAlpha:1,getTransform(){return {}},setTransform(){},transform(...t){this.t=t},translate:noop,scale:noop,save:noop,restore:noop,drawImage(c,...args){draws.push({c,args,t:this.t})}};
 const A2={...A,skin2D(...q){const z=A.skin2D(...q);if(z)route='bake';return z},bowCanvas(...q){const z=A.bowCanvas(...q);if(z)route='bow';return z},draw2D(...q){route='legacy';return A.draw2D(...q)}};
 const dispatch=new Function('AF321','u','st','K','M','V','ctx','LOW_POWER_DEVICE','x','y','env','AF59_ACTIVE_SET',`const af321Mode='canvas',flash=null,outline=null;const noop=()=>false,afM01DrawBakedAttack=noop,afTank2DDrawBakedAttack=noop,afBatchDraw2D=noop;`+src.dispatch);
 const u={heroType:id,hp:100,lane:l,_afHits:1,_af321:A.newState()};const x=w/2,y=100+l*60;
 function step(ms,q,cap=0,warm=false,cold=false){now=ms;A.begin([u]);const st=u._af321,t=ms/1000,env={t,dt:.016,X:x,facing:d,vCss:0,pxCss:45,k,eng:true,cd:1,period:1,hits:1,hitAt:-9,hp:100,flash:0,lunge:0,m03Phase:q};const M=A.pose(K,st,env),V=A.view(K,x,y,k,d);if(warm)a(A.bowCanvas(ctx,K,M,V,1,null,null,low));if(cold)A._cold(K);const n=A.diag.cpuSkinBakes||0;
 for(let i=0;i<cap;i++)a(A.skin2D(ctx,K,M,V,1,null,null,{...u},[0,0],low));a.equal((A.diag.cpuSkinBakes||0)-n,cap);draws=[];route='';dispatch(A2,u,st,K,M,V,ctx,low,x,y,env,new Set([id]));const made=(A.diag.cpuSkinBakes||0)-n-cap;const stamp=A._stamp(u);const target=A.muzzlePoint(K,M,[V[0],0,0,V[3],0,0]);return {route,made,delta:stamp?.bow?Math.hypot(target[0]-stamp.bow[0],target[1]-stamp.bow[1]):null,paint:draws.length,rgba:stamp?.canvas?.bytes?sha(stamp.canvas.bytes):null,anchor:target,grip:!!st.P.m03Grip};}
 const first=step(100,-.8,0,true);a.equal(first.made,1);const seam=step(116,-.45,mode==='free'?0:4,false,mode==='cold');const rebound=step(132,-.02);const stable=step(133,-.02);return {first,seam,rebound,stable};
}
let cases=0,oldWarm=0,newWarm=0,freeRefresh=0,coldKept=0;const rows=[];
for(const [w,d,l,low,arena,k] of [[740,1,0,false,false,.42],[800,-1,2,true,true,.42],[740,-1,1,true,false,.21],[800,1,1,false,true,.21]])for(const mode of ['warm','cold','free']){
 const [o,n]=srcs.map(s=>run(s,w,d,l,low,arena,k,mode));a.equal(o.first.rgba,n.first.rgba);a.equal(o.first.route,n.first.route);a.equal(n.first.grip,true);a.equal(n.seam.grip,true);a(n.seam.made<=1);a(n.rebound.made<=1);a.equal(n.stable.made,0);a(n.seam.paint>0);if(mode==='warm'){a.equal(n.seam.made,0);if(n.seam.route==='bow'){newWarm++;if(o.seam.route==='bake')oldWarm++;}else a(n.seam.delta<=2);}if(mode==='cold'){a.equal(n.seam.route,'bake');a.equal(n.seam.made,0);a.equal(n.seam.rgba,n.first.rgba);coldKept++;}if(mode==='free'&&n.seam.made>o.seam.made)freeRefresh++;
 cases++;if(rows.length<3)rows.push({w,d,l,low,arena,k,mode,old:o.seam,new:n.seam});
}
console.log(JSON.stringify({cases,oldWarm,newWarm,freeRefresh,coldKept,rows,scope:'actual AF321 CPU mesh/pose/raster + private decoded atlas, mock Canvas / deterministic scheduler, no phone FPS'},null,2));
