'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const base=process.argv[2],raw=fs.readFileSync(base),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const S=raw.toString('utf8');
function cut(x,y){const i=S.indexOf(x),j=S.indexOf(y,i+x.length);a(i>=0&&j>i,x);return S.slice(i,j);}
const path=cut('AF285_VFX.chain_hop=function(f,p){','\n};')+'\n};';
const old='  const A=af285At(f.lane,f.x0),B=af285At(f.lane,f.x1),M=AF285_CHAIN_META;';
const edit=`  const w=f.card===afM49Kind?afM49FX.get(f):null;
  const A=af285At(f.lane,f.x0),B=af285At(f.lane,w?.confirmed?(w.x??f.x1):f.x1),M=AF285_CHAIN_META;`;
a.equal(path.split(old).length,2);const patch=path.replace(old,edit);
a.equal(sha(patch),'6c3043f9969b2d1b0b4cd4c076e48e056fee39df6bc649178eda4b5d11d18927');
const at=raw.indexOf(Buffer.from(path));a(at>=0);a.equal(raw.indexOf(Buffer.from(path),at+1),-1);
const out=Buffer.concat([raw.subarray(0,at),Buffer.from(patch),raw.subarray(at+Buffer.byteLength(path))]);
const back=Buffer.concat([out.subarray(0,at),Buffer.from(path),out.subarray(at+Buffer.byteLength(patch))]);
a(raw.equals(back));a.equal(out.indexOf(Buffer.from(patch)),at);
const bundle=[
 ['function af285Emit(k','/* ---- yetenek akışı'],
 ['function af285Pos(u){','function af285Unit(uid'],
 ['const afM49Kind=','// V310 M50 sample']
].map(z=>cut(...z)).join('\n');
const dispatch=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
function game(newPath,{loaded,team,lane,width}){
 const ctx={globalAlpha:1,save(){log.push(['save']);},restore(){log.push(['restore']);},translate(...x){log.push(['translate',...x]);},scale(...x){log.push(['scale',...x]);},drawImage(im,...x){log.push(['atlas',...x]);},
 beginPath(){},moveTo(){},lineTo(){},closePath(){},fill(){log.push(['polygon']);}};
 const log=[], env={ctx,elapsed:1,af285Fx:[],af285FxSeq:0,afA09GlyphFX:new WeakMap(),AF285_DEFS:{afn_firtina_baglayici:{},other:{}},
 AF285_VFX:{},LOW_POWER_DEVICE:false,laneX:x=>x*width,laneY:(l,t)=>125+l*50+t/41,af320PxFor:()=>40,H:360,
 af285ChainImg:()=>loaded?{}:null,AF285_CHAIN_META:{fw:160,fh:160,left:.12,right:.91,ground:.73},
 af327Zig:(...x)=>log.push(['zig',...x]),af285Lite:()=>false};
 const api=vm.runInNewContext(bundle+'\n'+(newPath?patch:path)+`\n({afM49Cue,afM49Confirm,af285NetFx,af285ApplyNetFx,afM49FX,render(){${dispatch}}})`,env);
 const u={uid:1,heroType:'afn_firtina_baglayici',team,lane,x:.3},v={uid:2,x:.52};
 const paint=()=>{log.length=0;api.render();return log.map(x=>x.slice());};
 const sameCount=x=>x.filter(q=>q[0]==='atlas'||q[0]==='zig').length;
 const shape=x=>x.map(q=>q[0]);
 const result={};
 const old=api.afM49Cue(u,{},.3,.45,lane,0);
 api.afM49Confirm(old,v,20,true);
 env.af285FxSeq=0;const current=api.afM49Cue(u,{},.32,.50,lane,1);
 a.equal(old.f.id,current.f.id);a.notEqual(old.f,current.f);
 a.equal(api.afM49FX.get(old.f),old);a.equal(api.afM49FX.get(current.f),current);
 env.elapsed=1.05;env.af285Fx=[current.f];
 result.preview=paint();a.deepEqual(shape(result.preview),['save','zig','restore']);
 // Confirm different hop, same final target and same event ID. Receipt object belongs only to current.
 api.afM49Confirm(current,v,12,false);result.current=paint();a.equal(sameCount(result.current),1);
 env.af285Fx=[old.f,current.f];result.colliding=paint();a.equal(sameCount(result.colliding),2);
 env.af285Fx=[current.f];result.netPayload=JSON.stringify(api.af285NetFx());
 const packets=JSON.parse(result.netPayload);const originalId=packets[0].id;
 a.equal(packets[0].x1,.50);
 api.af285ApplyNetFx(packets);
 const mirrored=env.af285Fx[0];a.equal(mirrored.id,originalId);a.equal(mirrored.x1,.5);a.equal(api.afM49FX.get(mirrored),undefined);a.notEqual(mirrored,current.f);
 result.mirrored=paint();a.equal(sameCount(result.mirrored),1);
 // Wrong card and stale queue references cannot borrow a valid receipt. Nothing draws when not queued.
 env.af285Fx=[];result.missing=paint();a.equal(result.missing.length,0);
 env.af285Fx=[{...current.f,card:'other'}];result.other=paint();a.equal(sameCount(result.other),1);
 env.af285Fx=[current.f];env.elapsed=1.42;result.edge=paint();env.elapsed=1.4201;result.expired=paint();a.equal(result.expired.length,0);
 const spanJet=x=>x.find(v=>v[0]===(loaded?'translate':'zig'));
 const confirm=spanJet(result.current);a(confirm);
 const endpoint=newPath?v.x:.5;
 if(loaded){const mid=(env.laneY(lane,.32*width)+env.laneY(lane,endpoint*width))/2+2;a.equal(confirm[2],mid);}
 else a.equal(confirm[3],endpoint*width);
 return result;
}
let cases=0,noExtra=0,netNeutral=0;
for(const loaded of [false,true])for(const team of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800]){
 const o={loaded,team,lane,width},x=game(false,o),y=game(true,o);
 for(const k of ['preview','mirrored','missing','other','expired','netPayload'])a.deepEqual(x[k],y[k]);
 for(const k of ['current','colliding','edge'])a.deepEqual(x[k].map(q=>q[0]),y[k].map(q=>q[0]));
 noExtra++;netNeutral++;cases++;
}
if(process.argv.includes('--write')){
 for(const [name,bytes] of [['R4-M49-chain-endpoint.html',out],['R4-M49-chain-endpoint.original.js',Buffer.from(path)],['R4-M49-chain-endpoint.candidate.js',Buffer.from(patch)]])
  fs.writeFileSync(name,bytes,{mode:0o600,flag:'wx'});
}
console.log(JSON.stringify({cases,noExtra,netNeutral,replaceOffset:at,baseSize:raw.length,candidateSize:out.length,
 base:sha(raw),candidate:sha(out),rollback:sha(back),stockRenderer:sha(path),candidateRenderer:sha(patch),
 scope:'actual FX queue dispatcher and local in-memory mirrored serialization/parse, mock Canvas commands; zero network/browser I/O.'},null,2));
