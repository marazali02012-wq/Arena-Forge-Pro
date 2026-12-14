const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict');
const r=require('./source.json'),src=fs.readFileSync(process.argv[2],'utf8'),id='af37_orman_okcu',data=fs.readFileSync('atlas.rgba');
let now=0;
const canvas={createElement(){
 const c={width:0,height:0};
 c.getContext=()=>({
  filter:'none',drawImage(){},
  getImageData(x,y,w,h){
    const d=new Uint8ClampedArray(w*h*4);
    for(let j=0;j<h;j++)d.set(data.subarray(((y+j)*512+x)*4,((y+j)*512+x+w)*4),j*w*4);
    return {data:d};
  },
  createImageData(w,h){return {data:new Uint8ClampedArray(w*h*4)};},
  putImageData(im){c.bytes=Buffer.from(im.data);}
 });return c;
}};
class Image{complete=true;naturalWidth=512;naturalHeight=256}
class ImageData{constructor(data,width,height){Object.assign(this,{data,width,height});}}
const i=src.indexOf('  const afGhostAlpha=u._afBattleGhost?',src.indexOf('function drawHero(')),j=src.indexOf('  if(u._afHealAt',i);
const mode=process.argv.includes('--unguarded');const guard=require('./guard.cjs');const dispatch=mode?src.slice(i,j):guard.apply(src.slice(i,j),'dispatch');a(dispatch.includes('st.P.m03Grip'));a(dispatch.includes('AF321.skin2D('));
let code=mode?require('../refill-0704/m03-patch.cjs').apply(r.test):guard.apply(r.test,'closure');
const sandbox={document:canvas,Image,ImageData,performance:{now:()=>now},window:{},AF321_RIGS:{[id]:r.rig},console};
const exported=code.replace('return {RIGS,STYLE,register,','return {_clearBowBudget(){afBulkCanvasBudget=0;}, _clearParts(k){af317BowParts.delete(k);}, _clearStamp(u){delete af318SkinCache.get(u).bow;},RIGS,STYLE,register,');
const A=vm.runInNewContext(exported+';AF321',sandbox);
A.register(id,'offline exact decoded atlas');
const K=A.get(id),B=A.BONES;a(K.mesh);a(!K.items.length);
let route,draws;
const ctx={filter:'none',globalAlpha:1,getTransform(){return {};},setTransform(){},transform(...t){this.t=t;},translate(){},scale(){},save(){},restore(){},drawImage(c,...args){draws.push({c,args,t:this.t});}};
const A2={...A,skin2D(...x){const z=A.skin2D(...x);if(z)route='bake';return z;},bowCanvas(...x){const z=A.bowCanvas(...x);if(z)route='liveBow';return z;},draw2D(...x){route='liveLegacy';return A.draw2D(...x);}};
const call=new Function('AF321','u','st','K','M','V','ctx','LOW_POWER_DEVICE','x','y','env','AF59_ACTIVE_SET',`
 const af321Mode='canvas',flash=null,outline=null;
 const noop=()=>false,afM01DrawBakedAttack=noop,afTank2DDrawBakedAttack=noop,afBatchDraw2D=noop;
 `+dispatch);
function step(u,ms,q,k,d,LOW,cap=0) {
 now=ms;A.begin([u]);route='';draws=[];
 const st=u._af321,t=ms/1000,env={t,dt:.016,X:370,facing:d,vCss:0,pxCss:45,k,eng:true,cd:1,period:1,hits:1,hitAt:-9,hp:100,flash:0,lunge:0,m03Phase:q};
 const M=A.pose(K,st,env),V=A.view(K,370,200,k,d);
 if(u._closeBowBudget){A._clearParts(K);A._clearBowBudget();}
 if(u._warm) {a(A.bowCanvas(ctx,K,M,V,1,null,null,LOW));u._warm=false;}
 const start=A.diag.cpuSkinBakes||0;
 for(let n=0;n<cap;n++){const c={...u};a(A.skin2D(ctx,K,M,V,1,null,null,c,[0,0]));}
 a.equal((A.diag.cpuSkinBakes||0)-start,cap);
 draws=[];call(A2,u,st,K,M,V,ctx,LOW,370,200,env,new Set([id]));
 const n=(A.diag.cpuSkinBakes||0)-start-cap;
 return {route,draws,n,M,V,active:!!st.P.m03Grip};
}
const out=[];
for(const arena of [false,true])for(const d of [1,-1])for(const LOW of [false,true])for(const k of [.42,.21]){
  sandbox.window.__AFP_TROPHY_ARENA_VIBRANCE=arena;const u={heroType:id,hp:100,lane:1,_afHits:1,_af321:A.newState()};
 u._warm=true;let start=step(u,100,-.8,k,d,LOW);a.equal(start.n,1);
 const seam=step(u,116,-.45,k,d,LOW,4);a.equal(seam.route,'liveBow');a(!seam.n);
 const sourceAt=(x,y)=>data[(y*512+x)*4+3];
 const visible=seam.draws.filter(({c})=>c.bytes?.some((v,i)=>i%4===3&&v>=128));
 a(visible.length>=3);
 const candidates=[];
 for(const {c,args,t} of visible) {
  if(args.length!==2)continue;
  const [x,y]=args;
  const [gx,gy]=K.rig.hR;
  for(let yy=gy-4;yy<=gy+4;yy++)for(let xx=gx-4;xx<=gx+4;xx++){
   if(xx<x||yy<y||xx>=x+c.width||yy>=y+c.height||sourceAt(xx,yy)<128)continue;
   if(c.bytes[((yy-y)*c.width+xx-x)*4+3]<128)continue;
   const [aa,bb,cc,dd,ee,ff]=t;
   const p=[aa*(xx+.5)+cc*(yy+.5)+ee,bb*(xx+.5)+dd*(yy+.5)+ff];
   const anchor=A.muzzlePoint(K,seam.M,seam.V);
   candidates.push({dist:Math.hypot(p[0]-anchor[0],p[1]-anchor[1]),at:[xx,yy]});
  }
 }
 a(candidates.length);const close=candidates.sort((l,r)=>l.dist-r.dist)[0];
 a(close.dist<2);
 const rebound=step(u,132,-.02,k,d,LOW);a.equal(rebound.route,'bake');a.equal(rebound.n,1);
 const steady=[];for(const ms of [133,134,135,136,137])steady.push(step(u,ms,-.02,k,d,LOW).n);
 a.deepEqual(steady,[0,0,0,0,0]);
 out.push({arena,d,LOW,k,opaqueLayers:visible.length,nearAnchor:close,steadyBakes:steady});
}
console.log(JSON.stringify(out,null,2));

const missing={heroType:id,hp:100,lane:1,_afHits:1,_af321:A.newState()};
a.equal(step(missing,210,-.80,.42,1,false).n,1);
A._clearStamp(missing);
const repaired=step(missing,212,-.80,.42,1,false);a.equal(repaired.route,'bake');a.equal(repaired.n,1);
a.equal(step(missing,213,-.80,.42,1,false).n,0);
for(const arena of [false,true])for(const LOW of [false,true]){
sandbox.window.__AFP_TROPHY_ARENA_VIBRANCE=arena;
const cold={heroType:id,hp:100,lane:1,_afHits:1,_af321:A.newState()};
a.equal(step(cold,310,-.80,.42,1,LOW).n,1);
cold._closeBowBudget=true;
const exhausted=step(cold,326,-.45,.42,1,LOW,4);
a.equal(exhausted.route,'bake');a.equal(exhausted.n,0);
a.equal(step(cold,343,-.02,.42,1,LOW).n,1);
console.log(JSON.stringify({arena,LOW,missingStampRefreshOnce:true,coldPartsExhausted:'stockBake',nextFrameRefresh:true}));

}
