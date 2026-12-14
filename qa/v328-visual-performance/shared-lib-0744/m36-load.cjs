const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict'),crypto=require('crypto');
const raw=fs.readFileSync(process.argv[2]);
assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const html=raw.toString(),{skin}=require(process.argv[3]);
const cut=(x,y)=>{const i=html.indexOf(x),j=html.indexOf(y,i);assert(i>=0&&j>i);return html.slice(i,j);};
const baseline=cut('let afSkinScratch=','/* Emergency 2D fallback');
const tex=new Uint8ClampedArray(512*256*4);
for(let y=128;y<=132;y++)for(let x=212;x<=216;x++){let i=(y*512+x)*4;tex[i]=255;tex[i+3]=255;}
const data=new Float32Array(52);
[[207,123],[221,123],[221,137],[207,137]].forEach(([x,y],i)=>data.set([x,y,(x+1)/512,(y+1)/256,12,0,0,0,1,0,0,0,0],i*13));
const rows=[];
for(const size of [10,20,30,50])for(const allM36 of [false,true]){
 const summary=[];
 for(const candidate of [false,true]){
  let rasters=0,positions=0,draws=0,metadata=0,fallback=0,maxBake=0,maxMetadata=0,overBudget=0;
  const c={document:{createElement(){return {getContext(){return {putImageData(){rasters++;}};}};}},ImageData:class{constructor(data,width,height){Object.assign(this,{data,width,height});}},performance:{now:()=>c.now},now:0,af318SkinTexture:()=>tex,af318SkinCache:new WeakMap(),afSkinTurn:null,afSkinWait:0,af318SkinMade:0,af318SkinBudgetStart:0,diag:{}};
  vm.createContext(c);
  vm.runInContext((candidate?skin(baseline):baseline)+cut('function apply(m,i,x,y)','\n')+cut('function view(K,ux','/* ---------------- WebGL renderer')+
   'const FA=[4,6],WP=[11,12];globalThis.mp=muzzlePoint;muzzlePoint=(...args)=>{globalThis.originCalls=(globalThis.originCalls||0)+1;return mp(...args);};',c);
  const users=Array.from({length:size},(_,i)=>({unit:{heroType:allM36||i===0?'af37_alev_silahcisi':'peer',lane:i%3,_af285S:2,_af321:{}},M:new Float64Array(90)}));
  for(const p of users){p.K={name:p.unit.heroType,rig:{wh:'R',atk:'cast',w:[{h:'R',c:[214,130]}]},mesh:{data,index:[0,1,2,0,2,3],nv:4,bodyCount:6},img:{complete:true}};for(let i=0;i<15;i++)p.M[6*i]=p.M[6*i+3]=1;}
  const out={save(){},restore(){},translate(){},scale(){},drawImage(){draws++;}};
  const fingerprints=[];
  for(let f=0;f<80;f++){
   c.now=f*16.667;c.af318SkinBudgetStart=c.now;c.af318SkinMade=0; c.afSkinTurn=c.afSkinNext||null;c.afSkinWait=0;c.afSkinNext=null;
   const afterResize=f>=40, beforeM=c.originCalls||0, flags=[];
   for(let i=0;i<size;i++){
    if(f===60&&i===4){c.now+=8;overBudget++;}
    const {unit,M,K}=users[i]; const flip=((i+(f>=70?1:0))%2)?-1:1;
    unit._af321.lastT=f/60;M[76]=5*Math.sin(f*.25+i);
    if(f%17===0)unit._afHits=f;
    unit._af321.m36VisibleMuzzle=null;
    const sc=afterResize?.55:.5;
    const drew=c.af318SkinDraw(out,K,M,[flip*sc,0,0,sc,320+i,100+i],1,null,null,unit,[0,0]);
    flags.push(drew?1:0);
    if(drew&&unit._af321.m36VisibleMuzzle)metadata++;
    if(!drew){assert.equal(unit._af321.m36VisibleMuzzle,null);fallback++;}
   }
   const newMeta=(c.originCalls||0)-beforeM;
   assert(newMeta<=c.af318SkinMade&&c.af318SkinMade<=4);
   maxBake=Math.max(maxBake,c.af318SkinMade);maxMetadata=Math.max(maxMetadata,newMeta);
   fingerprints.push(flags.join('')+':'+c.af318SkinMade);
  }
  positions=c.originCalls||0;
  summary.push({candidate,rasters,positions,draws,metadata,fallback,maxBake,maxMetadata,overBudget,finger:crypto.createHash('sha256').update(fingerprints.join('\n')).digest('hex')});
 }
 const [b,c]=summary;for(const x of ['rasters','draws','fallback','maxBake','overBudget','finger'])assert.equal(b[x],c[x],x);
 assert(c.positions<=c.rasters&&c.maxMetadata<=(allM36?4:1));
 rows.push({size,allM36,summary});
}
console.log(JSON.stringify(rows,null,2));
