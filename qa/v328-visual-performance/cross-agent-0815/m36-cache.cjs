'use strict';
// Adapted from Dot contact-muzzle-0739/cached-regression.cjs: use materialized parents, never patch a test copy.
const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),sha=s=>require('crypto').createHash('sha256').update(s).digest('hex');
const input=process.argv.slice(2).map(p=>fs.readFileSync(p));a.deepEqual(input.map(sha),['54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8','3da12a83440011eedcba421002d7517423d69f3a9f79bd569cfcb7cd4eb954de']);
const rows=[];
function fixture(s,flip){
 const cut=(x,y)=>{const p=s.indexOf(x),q=s.indexOf(y,p);a(p>=0&&q>p,x);return s.slice(p,q);};
 const src=cut('let afSkinScratch=','/* Emergency 2D fallback');
 const pub=cut('  const afGhostAlpha=u._afBattleGhost?(u._afBattleGhostValid?.58:.34):1;\n','function af323Reach(K)')+'function af323Reach';
 const pubBody=pub.slice(pub.indexOf('  u._vis={x,y,top'),pub.indexOf('\n}\nfunction af323Reach'));
 const muzzle=cut('function apply(m,i,x,y)','\n')+cut('function view(K,ux','/* ---------------- WebGL renderer');
 const tex=new Uint8ClampedArray(512*256*4);
 for(let y=128;y<=132;y++)for(let x=212;x<=216;x++){let i=(y*512+x)*4;tex[i]=255;tex[i+3]=255;}
 const verts=[[207,123],[221,123],[221,137],[207,137]],data=new Float32Array(52);
 verts.forEach(([x,y],i)=>data.set([x,y,(x+1)/512,(y+1)/256,12,0,0,0,1,0,0,0,0],i*13));
 const K={name:'af37_alev_silahcisi',rig:{wh:'R',atk:'cast',w:[{h:'R',c:[214,130]}]},mesh:{data,index:[0,1,2,0,2,3],nv:4,bodyCount:6},img:{complete:true}},u={heroType:K.name,_af285S:2,lane:1,_af321:{lastT:0,tau:null,P:{}}};
 let paint,calls=[],trans,zoom;
 const ctx={document:{createElement:()=>({getContext(){return {putImageData(im){this.im=im;paint={...im,data:Uint8ClampedArray.from(im.data)}}};}})},ImageData:class{constructor(data,width,height){Object.assign(this,{data,width,height});}},performance:{now:()=>ctx.now},now:0,af318SkinTexture:()=>tex,af318SkinCache:new WeakMap(),afSkinTurn:null,afSkinWait:0,af318SkinMade:0,af318SkinBudgetStart:0,diag:{}};
 vm.createContext(ctx);vm.runInContext(src+muzzle+';const FA=[4,6],WP=[11,12],AF285_WIND=1,AF285_CAST=2; function transfer(u){ const st=u._af321,x=400,y=170,top=70,px=80,R={cls:"hero"},C={},k2=1,blue=true;'+pubBody+';return u._vis;}',ctx);
 const out={save(){},restore(){},translate(...x){trans=x;},scale(...x){zoom=x;},drawImage(c,x0,y0){let x=0,y=0,n=0;for(let j=0;j<paint.height;j++)for(let i=0;i<paint.width;i++)if(paint.data[(j*paint.width+i)*4+3]){x+=i+.5;y+=j+.5;n++;}a(n>0);calls.push([trans[0]+zoom[0]*(x/n+x0),trans[1]+zoom[1]*(y/n+y0)]);}};
 const M=new Float64Array(90);for(let i=0;i<15;i++){M[i*6]=M[i*6+3]=1;}const V=[flip*.5,0,0,.5,360,130];
 function draw(time,tx,v=V,budget=0){M[76]=tx;ctx.now=time*1000;u._af321.lastT=time;ctx.af318SkinMade=budget;ctx.af318SkinBudgetStart=ctx.now;u._af321.m36VisibleMuzzle=null;a(ctx.af318SkinDraw(out,K,M,v,1,null,null,u,[0,0]));const p=ctx.transfer(u),attached=[p.muzzleX,p.muzzleY],visible=calls.at(-1),candidate=[v[4]+v[0]*(214+tx),v[5]+v[3]*130],err=Math.hypot(visible[0]-candidate[0],visible[1]-candidate[1]);if(!u._afBattleGhost)a(Math.hypot(visible[0]-attached[0],visible[1]-attached[1])<1);return {visible,attached,candidate,err,bakes:ctx.diag.cpuSkinBakes};}
 return {u,V,draw,ctx,clear(){u._af321.m36VisibleMuzzle=null;return ctx.transfer(u).muzzleX}};
}
for(const flip of [1,-1]){
 const [d,g]=input.map(s=>fixture(s.toString(),flip));
 function normal(f){const V=f.V;const results=[f.draw(0,0),f.draw(.02,60),f.draw(.03,60,[...V.slice(0,4),380,140]),f.draw(.06,60,V,4),f.draw(.07,60),f.draw(.08,60,[flip*.7,0,0,.7,375,149])];a.equal(f.clear(),undefined);f.u._afBattleGhost=true;const ghost=f.draw(.09,60);a.equal(ghost.attached[0],undefined);return results;}
 const [x,y]=[d,g].map(normal);a.deepEqual(x,y);a(x[0].err<1&&x[4].err<1);a(x[1].err>29&&x[2].err>29&&x[3].err>29);a.equal(x[4].bakes,2);a.equal(x[5].bakes,3);
 for(const phase of ['normal','special','full-budget']){
  const [d,g]=input.map(s=>fixture(s.toString(),flip));for(const f of [d,g]){f.draw(0,0);if(phase==='normal')f.u._af321.tau=-.3;else {f.u._af285S=1;f.u._af285A=.017;}}
  const x=d.draw(.017,60,d.V,phase==='full-budget'?4:0),y=g.draw(.017,60,g.V,phase==='full-budget'?4:0);
  a(x.err>29);if(phase==='full-budget'){a.deepEqual(x,y);a.equal(y.bakes,1);const next=g.draw(.033,60);a(next.err<1);a.equal(next.bakes,2);}else {a(y.err<1);a.equal(y.bakes,2);}
  rows.push({flip,phase,dot:x,combined:y});
 }
 rows.push({flip,phase:'six unchanged cache hold/resize cases',results:y});
}
console.log(JSON.stringify({cases:18,rows,scope:'exact materialized M36 CPU raster attachment and cache transition fixture, not full match'},null,2));
