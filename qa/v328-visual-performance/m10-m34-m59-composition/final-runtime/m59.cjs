const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(0),base=sha(raw);a.equal(base,'9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6');
const {old,new:next}=require('../v328-next-m59/edit.cjs');
a(raw.indexOf(next)>=0 && raw.indexOf(next)===raw.lastIndexOf(next));
const csha=base;
const str=raw.toString(),cut=(x,y)=>{const i=str.indexOf(x),j=str.indexOf(y,i+x.length);a(i>=0&&j>i,x+' | '+i+' | '+j);return str.slice(i,j)},line=(x)=>str.match(new RegExp(x+'(\\[\\[.*?\\]\\])'))[0]+';';
const draw=cut('function draw(u, ctx, now, x, y, px) {','\n\n function drawFallen');
const af=cut('function afA08Draw(u,ctx,','\n}')+'\n}';
const fl=cut('const afFL=','\n function draw(u, ctx, now, x, y, px)'),i=fl.indexOf('function afFLOffset(');
const common=[cut('const geometry=','\n const frames = 8;'),fl.slice(0,fl.indexOf('\n }',i)+3),'const '+line('afA08Boxes='),'const '+line('afA08Sockets='),af].join('\n');
const scripts=[new vm.Script(common+'\n'+draw.replace(next,old)),new vm.Script(common+'\n'+draw)];
function run(script,w,d,lane,mode,extra,off){
 let paint=[];const noop=()=>{},ctx={globalAlpha:1,save:noop,restore:noop,translate:(...x)=>paint.push(x),scale:(...x)=>paint.push(x),drawImage:(_,...x)=>paint.push(x)};
 const u={heroType:'afn_zincir_kiran',x:.49,lane,hp:100,team:d===1?'ally':'enemy',facingDir:d},window={__AF285Pose:u=>u._af285S?{state:'attack',frame:4}:null};
 const c={window,frames:8,motion:new WeakMap(),has:()=>true,preload:noop,afA08Preload:noop,afA08Image:{},ready:()=>true,afBulkDrawAtlas:()=>null,afBulkExtraPose:()=>null,drawFrame(){throw Error('fallback')}};
 vm.createContext(c);script.runInContext(c);
 const snap=(t,x=0,px=48,ww=w)=>{paint=[];const out=c.draw(u,ctx,t,u.x*ww+d*x,100+lane*60,px);return {out:JSON.parse(JSON.stringify(out)),paint};};
 snap(1);u.x+=d*.005;snap(1.016);u.x+=d*.008;
 if(mode==='special'||mode==='walkToSpecial'){u._af285S=2;u._af285A=1.02;u._af285B=1.4;u._af285C={done:true};}
 if(mode==='normal')u._afA08ContactAt=1.025;
 if(mode==='hurt')u.hp-=10;
 if(mode==='wind'){u._af290WindAt=1.025;u._af290WindEnd=1.3;}
 if(mode==='idle')u.x-=d*.008;
 const first=snap(1.032);
 if(extra==='same')a.deepEqual(snap(1.032),first);
 if(extra==='alt')snap(1.032,off,52,w===740?800:740);
 if(extra==='altThenSame'){snap(1.032,off,52,w===740?800:740);a.deepEqual(snap(1.032),first);}
 u.x+=d*.007; const after=snap(1.048);u.x+=d*.007;const later=snap(1.064);
 return {first,after,later,world:JSON.stringify(u)};
}
let cases=0,red=0,max=0;const per={};
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const mode of ['idle','walk','hurt','normal','wind','special','walkToSpecial'])for(const off of [-80,-10,0,10,80]){
 const o=run(scripts[0],w,d,l,mode,'none',off),r=run(scripts[0],w,d,l,mode,'alt',off);
 a.deepEqual(run(scripts[0],w,d,l,mode,'same',off),o);
 for(const op of ['none','same','alt','altThenSame'])a.deepEqual(run(scripts[1],w,d,l,mode,op,off),o,JSON.stringify({w,d,l,mode,off,op}));
 if(JSON.stringify(o)!==JSON.stringify(r)){red++;per[mode]=(per[mode]||0)+1;max=Math.max(max,Math.abs(o.after.out.muzzleX-r.after.out.muzzleX));}cases++;
}
a(red>0);
console.log(JSON.stringify({base,candidate:csha,rollback:base,delta:Buffer.byteLength(next)-Buffer.byteLength(old),cases,red,max,per,scope:'exact source body and atlas math, mock Canvas, transient alternate projection only'},null,2));
