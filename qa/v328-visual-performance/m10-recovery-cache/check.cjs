const fs=require('fs'),a=require('node:assert/strict'),crypto=require('crypto');
const raw=fs.readFileSync(0),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
const current=sha(raw),allSpans=[];
a.equal(current,'af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8');
const fs2=require('fs'),vm=require('vm'),id='af37_kizil_duellocu',m10=require('../v328-m10.ui0YMl/source.json'),rgba=fs2.readFileSync('v328-m10.ui0YMl/atlas.rgba');
const fingerprints={};
function cut(x,y){const i=raw.indexOf(x),j=raw.indexOf(y,i+Buffer.byteLength(x));a(i>=0&&j>i,x);const b=raw.subarray(i,j);for(const [p,o] of allSpans)a(p+o.length<=i||p>=j,x);fingerprints[x]=sha(b);return b.toString();}
let closure=cut('const AF321=(()=>{','</script>');
const old1=' const due=changed||age>48||(walking&&simAge>=30&&phase!==e.phase);';
const new1=" const m10Rec=key.heroType==='af37_kizil_duellocu'&&K.name===key.heroType&&key._af285S===3&&!!st?.P?.bulkGrip;\n const m10Released=e?.m10Rec&&!key._af285S&&!st?.P?.bulkGrip&&st?.tau==null;\n const due=changed||m10Released||age>48||(walking&&simAge>=30&&phase!==e.phase);";
const old2='     e.phase=phase;e.side=side;e.planted=!!walking;';
const new2=old2+' e.m10Rec=m10Rec;';
if(process.argv[2]==='recipe'){console.log(JSON.stringify({base:current,changes:[{old:old1,new:new1},{old:old2,new:new2}]},null,2));process.exit(0);}
if(process.argv.includes('green'))for (const [old,next] of [[old1,new1],[old2,new2]]) {a(closure.includes(old));closure=closure.replace(old,next);}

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
const def=cut('AF285_DEFS.af37_kizil_duellocu={','\n};')+'\n};';
const mark=cut('function af321MarkHit','// visual shot request')+cut('function af290BasicReady','function af290Matchup');
const E=vm.runInNewContext(`
 let elapsed=0;const AF285_DEFS={},AF285_WIND=1,AF285_CAST=2,AF285_REC=3,laneX=x=>x,af290Unit=()=>({wind:.12}),af285Ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
 `+def+pos+core+mark+`
 ({A:AF321,when(t){elapsed=t},mark:af321MarkHit,ready:af290BasicReady,configure(u,env){af285PoseEnv(u,env);env.bulkGrip=AF321.bulkPose(u,af285PoseOf(u),elapsed)}})
 `,{document,Image,ImageData,performance:{now:()=>now},window:{},AF321_RIGS:{[id]:m10.rig},console});
const A=E.A;A.register(id,'exact m10 source');const K=A.get(id);
const ctx={globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(c){this.paint=sha(c.bytes);}};
const out=[];
for(const width of [740,800])for(const d of [-1,1]){
 const u={heroType:id,team:d===1?'ally':'enemy',hp:100,attackPeriod:1.23,lane:1,_afHits:0,_af321:A.newState(),x:.5};
 const victim={hp:100,x:.56};const P=[];
 let x=width/2,t=11;
 function paint(label,eng=true,dx=0,cd=1,dt=.016){
  t+=dt;x+=dx;now=t*1000;E.when(t);A.begin([u]);u.x=x;
  const st=u._af321,env={t,dt,X:x,facing:d,vCss:49,pxCss:57,k:.42,eng,cd,period:1.23,hits:u._afHits,hitAt:u._afHitAt??-9,hp:100,flash:0,lunge:0};
  E.configure(u,env);const M=A.pose(K,st,env),V=A.view(K,x,180,.42,d);
  if(label==='afterSpecial0'){const block=Number(process.argv.find(x=>x.startsWith('block='))?.split('=')[1]||0);A.budget(block);}
  const b=A.diag.cpuSkinBakes||0;ctx.paint=null;
  a(A.skin2D(ctx,K,M,V,1,null,null,u,[st.P.cx,st.P.cy]));a(ctx.paint);
  const paintHash=ctx.paint,fresh=A.af318SkinBake(K,M,V,[st.P.cx,st.P.cy],null),freshHash=sha(fresh.canvas.bytes);
  const row={label,t,x,tau:st.tau,walk:st.wW,attackWeight:st.wA,bulk:!!st.P.bulkGrip,baked:(A.diag.cpuSkinBakes||0)>b,paintHash,freshHash};
  P.push(row);return row;
 }
 paint('idle',false,0);u.cd=0;a(!E.ready(u,victim));paint('wind1',true,0,.08,.06);
 E.when(u._af290WindEnd+.00001);u.cd=0;a(E.ready(u,victim));E.mark(u,victim);
 const h1=paint('contact1',true,0,1,u._afHitAt-t);a.equal(h1.tau,0);a(h1.bulk);
 for(let i=0;i<70;i++)paint('move'+i,false,d*.78);
 a(P.at(-1).walk>.9);a.equal(P.at(-1).tau,null);a(P.at(-1).attackWeight<.1);
 u.cd=0;a(!E.ready(u,victim));paint('wind2',true,0,.08,.06);
 E.when(u._af290WindEnd+.00001);u.cd=0;a(E.ready(u,victim));E.mark(u,victim);
 const h2=paint('contact2',true,0,1,u._afHitAt-t);a.equal(h2.tau,0);a(h2.bulk);a.equal(u._afHits,2);
 for(let i=0;i<26;i++)paint('beforeSpecial'+i,false,d*.78);
 u._af285S=1;u._af285A=t+.016;u._af285B=u._af285A+.28;paint('specialWind0',false,0);
 for(let i=1;i<=8;i++)paint('specialWind'+i,false,0);
 u._af285S=2;u._af285A=t+.016;u._af285B=u._af285A+.16;
 for(let i=0;i<9;i++)paint('specialCast'+i,false,0);
 u._af285S=3;u._af285A=t+.016;u._af285B=u._af285A+.24;
 for(let i=0;i<15;i++)paint('specialRec'+i,false,0);
 u._af285S=0;
 for(let i=0;i<8;i++)paint('afterSpecial'+i,false,d*.78);
 a(P.filter(r=>r.label.startsWith('special')).some(r=>r.bulk));a.equal(u._afHits,2);
 const stale=P.flatMap((r,i)=>i>0&&r.paintHash!==r.freshHash&&r.paintHash===P[i-1].paintHash?[r.label]:[]);
 out.push({width,d,hitCount:u._afHits,stale,rows:P.filter(r=>r.label.startsWith('afterSpecial')),bakes:P.filter(r=>r.baked).length});
}
console.log(JSON.stringify({current,fingerprints,out},null,2));
