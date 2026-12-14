const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),hash=require('crypto').createHash;
const raw=fs.readFileSync(process.argv[2]),s=raw.toString();a.equal(hash('sha256').update(raw).digest('hex'),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const cut=(x,y)=>{const p=s.indexOf(x),q=s.indexOf(y,p);a(p>=0&&q>p);return s.slice(p,q);};
const selected=JSON.parse(cut('const AF59_SELECTED_IDS=Object.freeze(',');').split('Object.freeze(')[1]);a(selected.includes('af37_alev_silahcisi'));
const order=s.split('\n').find(l=>l.includes('af320BodyOrder.forEach'));a(order.indexOf('drawHero(u)')<order.indexOf('af285Draw()')&&order.indexOf('af285Draw()')>0);
const {skin,publish}=require('./cached-patch.cjs');
const src=skin(cut('let afSkinScratch=','/* Emergency 2D fallback'));
const pub=publish(cut('  const afGhostAlpha=u._afBattleGhost?(u._afBattleGhostValid?.58:.34):1;\n  if(af321Mode','function af323Reach(K)')+'function af323Reach');
const pubBody=pub.slice(pub.indexOf('  u._vis={x,y,top'),pub.indexOf('\n}\nfunction af323Reach'));
const muzzle=cut('function apply(m,i,x,y)','\n')+cut('function view(K,ux','/* ---------------- WebGL renderer');
const rows=[];
for(const flip of [1,-1]){
 const tex=new Uint8ClampedArray(512*256*4);
 for(let y=128;y<=132;y++)for(let x=212;x<=216;x++){let i=(y*512+x)*4;tex[i]=255;tex[i+3]=255;}
 const verts=[[207,123],[221,123],[221,137],[207,137]], data=new Float32Array(52);
 verts.forEach(([x,y],i)=>data.set([x,y,(x+1)/512,(y+1)/256,12,0,0,0,1,0,0,0,0],i*13));
 const K={name:'af37_alev_silahcisi',rig:{wh:'R',atk:'cast',w:[{h:'R',c:[214,130]}]},mesh:{data,index:[0,1,2,0,2,3],nv:4,bodyCount:6},img:{complete:true}},u={heroType:K.name,_af285S:2,lane:1,_af321:{lastT:0}};
 let paint,calls=[],trans,zoom;
 const ctx={document:{createElement:()=>({getContext(){return {putImageData(im){this.im=im;paint={...im,data:Uint8ClampedArray.from(im.data)}}};}})},ImageData:class{constructor(data,width,height){Object.assign(this,{data,width,height});}},performance:{now:()=>ctx.now},now:0,af318SkinTexture:()=>tex,af318SkinCache:new WeakMap(),afSkinTurn:null,afSkinWait:0,af318SkinMade:0,af318SkinBudgetStart:0,diag:{}};
 vm.createContext(ctx);vm.runInContext(src+muzzle+";const FA=[4,6],WP=[11,12],AF285_WIND=1,AF285_CAST=2; function transfer(u){ const st=u._af321,x=400,y=170,top=70,px=80,R={cls:'hero'},C={},k2=1,blue=true;"+pubBody+";return u._vis;}",ctx);
 const out={save(){},restore(){},translate(...x){trans=x;},scale(...x){zoom=x;},drawImage(c,x0,y0){let x=0,y=0,n=0;for(let j=0;j<paint.height;j++)for(let i=0;i<paint.width;i++)if(paint.data[(j*paint.width+i)*4+3]){x+=i+.5;y+=j+.5;n++;}a(n>0);calls.push([trans[0]+zoom[0]*(x/n+x0),trans[1]+zoom[1]*(y/n+y0)]);}};
 const M=new Float64Array(90);for(let i=0;i<15;i++){M[i*6]=M[i*6+3]=1;}const V=[flip*.5,0,0,.5,360,130];
 const paintFrame=(time,tx,v,budget)=>{M[76]=tx;ctx.now=time*1000;u._af321.lastT=time;ctx.af318SkinMade=budget;ctx.af318SkinBudgetStart=ctx.now;u._af321.m36VisibleMuzzle=null;
 a(ctx.af318SkinDraw(out,K,M,v,1,null,null,u,[0,0]));
 const published=ctx.transfer(u), attached=[published.muzzleX,published.muzzleY];
 const visible=calls.at(-1),candidate=[v[4]+v[0]*(214+tx),v[5]+v[3]*130],err=Math.hypot(visible[0]-candidate[0],visible[1]-candidate[1]);a(Math.hypot(visible[0]-attached[0],visible[1]-attached[1])<1);return {visible,attached,candidate,err,bakes:ctx.diag.cpuSkinBakes};};
 const cold=paintFrame(0,0,V,0),hold=paintFrame(.02,60,V,0),shift=paintFrame(.03,60,[...V.slice(0,4),380,140],0),blocked=paintFrame(.06,60,V,4),fresh=paintFrame(.07,60,V,0);
 a(cold.err<1&&fresh.err<1);a(hold.err>29&&shift.err>29&&blocked.err>29);
 a.equal(cold.bakes,hold.bakes);a.equal(cold.bakes,blocked.bakes);a.equal(fresh.bakes,2);
 const resize=paintFrame(.08,60,[flip*.7,0,0,.7,375,149],0); a.equal(resize.bakes,3);
 u._af321.m36VisibleMuzzle=null; a.equal(ctx.transfer(u).muzzleX,undefined); // GL/fallback publish no CPU value
 u._afBattleGhost=true;ctx.af318SkinDraw(out,K,M,V,1,null,null,u,[0,0]);a.equal(ctx.transfer(u).muzzleX,undefined);
 rows.push({flip,cold,hold,shift,blocked,fresh,resize});
}
console.log(JSON.stringify(rows,null,2));
