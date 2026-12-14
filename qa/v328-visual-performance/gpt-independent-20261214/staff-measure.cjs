'use strict';
const fs=require('fs'),a=require('assert/strict');let pixels,clock=0;Object.defineProperty(global,'performance',{value:{now:()=>clock},configurable:true});global.window={};global.ImageData=class{constructor(data,width,height){Object.assign(this,{data,width,height})}};global.document={createElement:()=>{let c={width:0,height:0};c.getContext=()=>({drawImage(){},getImageData:()=>({data:new Uint8ClampedArray(pixels)}),putImageData(im){c.rgba=Buffer.from(im.data)}});return c;}};
const root=__dirname,results=[];
function seg(p,a,b){const dx=b[0]-a[0],dy=b[1]-a[1],t=Math.min(1,Math.max(0,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)));return Math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)}
for(const id of ['af37_ates_buyucusu','af37_isik_sifacisi'])for(const variant of ['before','after']){pixels=fs.readFileSync('/tmp/v328-playable/'+id+'.rgba');const A=require('./'+variant+'.cjs'),K={name:id,rig:A.RIGS[id],img:{complete:true}};A.build(K);a.equal(K.items.length,0);const R=K.rig;
for(const width of [740,800])for(const facing of [-1,1])for(const mode of ['normal','special']){
 const st=A.newState();st.stunPh=0;const u={heroType:id,hp:100,lane:1,_afHits:0,_af321:st};let paint;
 const ctx={globalAlpha:1,save(){},restore(){},translate(x,y){this.x=x;this.y=y},scale(x,y){this.sx=x;this.sy=y},drawImage(im,x,y){a(im.rgba);paint={rgba:Buffer.from(im.rgba),width:im.width,height:im.height,x0:x,y0:y,x:this.x,y:this.y,sx:this.sx,sy:this.sy}}};
 for(let i=0;i<36;i++){const t=i/60;clock=1000+t*1000;st.lastT=t;const pxCss=width===740?45:49,k=pxCss/K.Hs;
 const phase=i<4?0:i<14?1:i<24?2:i<34?3:0;const P=mode==='special'&&phase?{s:phase,p:((i-4)%10)/9}:null;
 if(mode==='normal'){u._af290WindAt=4/60;u._af290WindEnd=14/60;if(i>=14){u._afHits=1;u._afHitAt=14/60;}}
 const env={t,dt:i?1/60:0,X:width/2,facing,vCss:0,pxCss,k,eng:mode==='normal'&&i>=4&&i<30,cd:i<14?(14-i)/60:1,period:1,hits:u._afHits,hitAt:u._afHitAt??-9,flash:0,hp:100,stun:false,ranged:false,flight:0,dead:false,deathT:0,cls:'soldier',lunge:0,softMinionHurt:true,bulkGrip:A.bulkPose(u,P,t)};
 const M=A.pose(K,st,env),V=A.view(K,width/2,200,k,facing*R.f),point=(bone,x)=>A.bonePoint(K,M,bone,...x,V);a([...M].every(Number.isFinite));
 const hand=point(A.BONES.FA[1],R.hR),shaft=point(A.BONES.WP[1],R.hR),tip=point(A.BONES.WP[1],R.w[0].c),base=point(A.BONES.WP[1],R.w[0].p[0]),head=point(A.BONES.HEAD,R.hd);
 const error=Math.hypot(hand[0]-shaft[0],hand[1]-shaft[1]),clear=seg(head,tip,base)/k;const key={...u};A.af318SkinBegin([key]);a(A.skin2D(ctx,K,M,V,1,null,null,key,[st.P.cx,st.P.cy]));
 const file=[id,variant,width,facing,mode,i].join('_')+'.rgba';fs.writeFileSync(root+'/'+file,paint.rgba);const {rgba,...meta}=paint;results.push({id,variant,width,facing,mode,i,file,phase,gripError:error,headClearance:clear,...meta});
 }
}}
fs.writeFileSync(root+'/measure.json',JSON.stringify(results));for(const id of ['af37_ates_buyucusu','af37_isik_sifacisi'])for(const variant of ['before','after'])for(const mode of ['normal','special']){const rows=results.filter(x=>x.id===id&&x.variant===variant&&x.mode===mode);console.log(id,variant,mode,'frames',rows.length,'maxGrip',Math.max(...rows.map(x=>x.gripError)),'headProxy<26',rows.filter(x=>x.headClearance<26).length,'minHead',Math.min(...rows.map(x=>x.headClearance)));}
