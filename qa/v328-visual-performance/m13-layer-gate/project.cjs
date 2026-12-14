const fs=require('fs'),a=require('node:assert/strict'),crypto=require('crypto');
const raw=fs.readFileSync(0),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const current=sha(raw),allSpans=[];
a.equal(current,'93470ce581ebbd1d78420dcb3594f9d2d5d5b83040805cab0d59e3d4e97ea115');
const fs2=require('fs'),vm=require('vm'),id='af37_elit_kadin_savasci',m10=require('../v328-next-m13/source.json'),rgba=fs2.readFileSync('v328-next-m13/atlas.rgba');
const fingerprints={};
function cut(x,y){const i=raw.indexOf(x),j=raw.indexOf(y,i+Buffer.byteLength(x));a(i>=0&&j>i,x);const b=raw.subarray(i,j);for(const [p,o] of allSpans)a(p+o.length<=i||p>=j,x);fingerprints[x]=sha(b);return b.toString();}
let closure=cut('const AF321=(()=>{','</script>');
const dispatch=cut('  const afGhostAlpha=u._afBattleGhost?', '  if(u._afHealAt');
a(dispatch.includes('AF59_ACTIVE_SET.has(u.heroType)&&AF321.skin2D'));
const active=cut('const AF59_SELECTED_IDS','const AF59_REPLACEMENT_MAP');a(active.includes(id));
const k='unit.atlas.'+id+'":"data:image/webp;base64,',offset=raw.indexOf(k)+k.length;
a.equal(sha(Buffer.from(raw.subarray(offset,raw.indexOf('"',offset)).toString(),'base64')),m10.sha);
let now=0;
const document={createElement(){const c={};c.getContext=()=>({drawImage(){},getImageData(){return {data:new Uint8ClampedArray(rgba)}},putImageData(im){c.bytes=Buffer.from(im.data)}});return c;}};
class Image{complete=true;naturalWidth=512;naturalHeight=256}
class ImageData{constructor(data,width,height){Object.assign(this,{data,width,height});}}
const core=closure.replace('return {RIGS,STYLE,register,','return {af318SkinBake,budget(mode){if(mode===1)af318SkinMade=4;if(mode===2){af318SkinMade=1;af318SkinBudgetStart=-Infinity;}if(mode===3)afSkinTurn={};},RIGS,STYLE,register,');
const pos=cut('function af285PoseOf(u)','window.__AF285Pose=');
const def=cut('AF285_DEFS.af37_elit_kadin_savasci={','\n};')+'\n};';
const mark=cut('function af321MarkHit','// visual shot request')+cut('function af290BasicReady','function af290Matchup');
const E=vm.runInNewContext(`
 let elapsed=0;const AF285_DEFS={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3,laneX=x=>x,af290Unit=()=>({wind:.12}),af285Ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
 `+def+pos+core+mark+`
 ({A:AF321,when(t){elapsed=t},mark:af321MarkHit,ready:af290BasicReady,configure(u,env){af285PoseEnv(u,env);env.bulkGrip=AF321.bulkPose(u,af285PoseOf(u),elapsed)}})
 `,{document,Image,ImageData,performance:{now:()=>now},window:{},AF321_RIGS:{[id]:m10.rig},console});
const A=E.A;A.register(id,'exact m13 source');const K=A.get(id);

const R=K.rig;
const w=R.w[0];
const rows=[];
for(const W of [740,800])for(const d of [1,-1])for(const lane of [0,1,2]){
 const u={heroType:id,team:d===1?'ally':'enemy',hp:151,attackPeriod:1.03,lane,_afHits:0,_af321:A.newState(),x:.5};
 let t=11;
 for(const [phase,life] of [[0,.12],[1,.38],[2,.16],[3,.28]]) {
  u._af285S=phase;u._af285A=t;u._af285B=t+life;
  for(let i=0;i<=10;i++){
   now=t*1000;E.when(t);A.begin([u]);
   const env={t,dt:.016,X:W/2,facing:d,vCss:0,pxCss:57,k:.42,eng:true,cd:1,period:1.03,hits:u._afHits,hitAt:-9,hp:151,flash:0,lunge:0};
   E.configure(u,env);const st=u._af321,M=A.pose(K,st,env),V=A.view(K,W/2,180,.42,d);
   const point=(b,p)=>A.bonePoint(K,M,b,p[0],p[1],V);
   const shoulder=point(A.BONES.CHEST,R.sL),shoulderR=point(A.BONES.CHEST,R.sR);
   const left=point(A.BONES.FA[0],R.hL),right=point(A.BONES.FA[1],R.hR);
   // Authored rig's short haft axis; not an inferred second grasp.
   const p0=point(A.BONES.WP[1],w.p[0]),p1=point(A.BONES.WP[1],w.p[1]);
   const ab=[p1[0]-p0[0],p1[1]-p0[1]],v=[left[0]-p0[0],left[1]-p0[1]];
   const u0=(v[0]*ab[0]+v[1]*ab[1])/(ab[0]*ab[0]+ab[1]*ab[1]),u1=Math.max(0,Math.min(1,u0));
   if([0,5,10].includes(i)&&lane===1)rows.push({width:W,height:360,facing:d,phase,i,scale:Math.abs(V[0]),shoulder,shoulderR,left,right,shaft:[p0,p1]});
   t=u._af285A+life*(i+1)/10;
  }
 }
}
console.log(JSON.stringify({source:current,rig:Object.fromEntries(['sL','eL','hL','sR','eR','hR','w'].map(k=>[k,R[k]])),rows},null,2));
