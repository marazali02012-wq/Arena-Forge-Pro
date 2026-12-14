const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),{createHash}=require('crypto');
const s=require('./source.json'),id='af37_orman_okcu',rgba=fs.readFileSync('atlas.rgba'),hash=x=>createHash('sha256').update(x).digest('hex');
let now=0;
const document={createElement(){const c={};c.getContext=()=>({drawImage(){},getImageData(){return {data:new Uint8ClampedArray(rgba)}},putImageData(im){c.bytes=Buffer.from(im.data)}});return c;}};
class Image { complete=true;naturalWidth=512;naturalHeight=256 }
class ImageData {constructor(data,width,height){Object.assign(this,{data,width,height});}}
function envRun(patch=false){
 const rig=JSON.parse(JSON.stringify(s.rig));
 const pre=`let elapsed=0;const laneX=x=>x,AF285_DEFS={},AF285_WIND=1,AF285_CAST=2;
 const af285Ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;`;
 const source=patch?require('./m03-patch.cjs').apply(s.test):s.test;
 const sandbox={document,Image,ImageData,performance:{now:()=>now},window:{},AF321_RIGS:{[id]:rig},console};
 const E=vm.runInNewContext(pre+s.definition+s.pos+source+`
 ({AF321,apply(u,env){elapsed=env.t;af285PoseEnv(u,env);env.bulkGrip=AF321.bulkPose(u,af285PoseOf(u),elapsed);}})`,sandbox);
 const A=E.AF321; A.register(id,'isolated exact M03 decoded image'); const K=A.get(id);a(K?.mesh);a(K.Hs>0);
 console.log({rig:K.rig.w,hand:K.rig.hR,items:K.items.length,bones:A.BONES.WP,opaque:K.mesh.nv});
 for(const d of [1,-1]) for(const q of [-1,-.8,-.45,-.03,0,.05,.35,.75,1]){
  const st=A.newState(),t=1.4,env={t,dt:.016,X:370,facing:d,vCss:0,pxCss:45,k:.42,eng:true,cd:1,period:1,hits:1,hitAt:t-.01,hp:100,flash:0,lunge:0,m03Phase:q};
  const M=A.pose(K,st,env),V=A.view(K,370,200,.42,d);
  const wp=A.bonePoint(K,M,A.BONES.WP[1],...K.rig.hR,V);
  const muzzle=A.muzzlePoint(K,M,V);
  console.log(d,q,!!st.P.m03Grip,wp.map((v,i)=>+(v-muzzle[i]).toFixed(6)));
 }
 for(const d of [1,-1])for(const saturate of [false,true]){
   const u={heroType:id,hp:100,lane:1,_afHits:1,_af321:A.newState()};
   let bakedM;
   function frame(ms,q,budget=0){
     now=ms;A.begin([u]);
     const t=ms/1000,st=u._af321;
     const M=A.pose(K,st,{t,dt:.016,X:370,facing:d,vCss:0,pxCss:45,k:.42,eng:true,cd:1,period:1,hits:1,hitAt:-9,hp:100,flash:0,lunge:0,m03Phase:q});
     const V=A.view(K,370,200,.42,d);
     const ctx={globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(){}};
     for(let j=0;j<budget;j++){const c={...u};a(A.skin2D(ctx,K,M,V,1,null,null,c,[0,0]));}
     const before=A.diag.cpuSkinBakes||0,ok=A.skin2D(ctx,K,M,V,1,null,null,u,[0,0]),fresh=(A.diag.cpuSkinBakes||0)>before;
     if(fresh||!ok)bakedM=[...M];
     const pos=A.muzzlePoint(K,M,V), paint=A.bonePoint(K,bakedM,A.BONES.WP[1],...K.rig.hR,V);
     return {ok,fresh,error:Math.hypot(pos[0]-paint[0],pos[1]-paint[1])};
   }
   a(frame(100,-.80).fresh);
   for(const [t,q,n] of [[116,-.45,saturate?4:0],[132,-.02,0],[148,0,4],[164,.08,0],[180,.15,0]]){const r=frame(t,q,n); console.log('bake-seam',d,t,q,n,r); a(r.error<2.001);}
 }

}
envRun(process.argv.includes('--candidate'));
