const vm=require('node:vm'),fs=require('node:fs'),a=require('node:assert/strict');
const f=JSON.parse(fs.readFileSync(0,'utf8')); const key='af37_lav_golemi';
let red=0,retained=0,controls=0,counts=0;
function run(code,team,lane,w,mode){
 const out=[],img=[],effect=[],n=mode==='cap'?8:0, enemy=team==='ally'?'enemy':'ally';
 const u={heroType:key,team,lane,x:.50,atk:80},target={lane,x:.59,hp:120,team:enemy};
 const c={lane,t:target,x:target.x};
 if(mode==='escape')target.x=.8; if(mode==='dead')target.hp=0;
 if(mode==='lane')target.lane=(lane+1)%3;
 const pools=Array.from({length:n},()=>({unrelated:true}));if(mode==='clone')pools.push({source:u,lane,x:target.x,atk:u.atk,next:4.2,end:7});
 const C={AF285_DEFS:{},AF285_POOLS:pools,W:w,elapsed:4,AFP298_MAP:{[key]:[{s:24,at:'tgt',when:'impact',an:'ground',life:3},{s:2,at:'body',when:'cast',an:'ground',life:.3}],other:[{s:24,at:'tgt',when:'impact',an:'ground',life:3}]},
  af285ValidTarget:(q,t,r)=>t&&t.hp>0&&t.team!==q.team&&t.lane===q.lane&&Math.abs(t.x-q.x)<=r,afp298Img:x=>img.push(x),af285Effect:(...x)=>effect.push(x.slice(1)),af285Emit:(k,u,v)=>{out.push([k,u.heroType,v]);return v;},AFP298_BODYFX:new WeakMap()};
 vm.createContext(C);vm.runInContext(code,C);
 if(!['clone','other','cast'].includes(mode))C.AF285_DEFS[key].impact(u,c);
 if(mode==='other')u.heroType='other';
 C.afp298Emit(u,c,mode==='cast'?'cast':'impact');
 return JSON.parse(JSON.stringify({pools,effect,img,out}));
}
for(const w of [740,800])for(const team of ['ally','enemy'])for(let l=0;l<3;l++)for(const mode of ['valid','escape','dead','lane','cap','clone','other','cast']){
 const x=run(f.before,team,l,w,mode),y=run(f.after,team,l,w,mode);counts++;
 a.deepEqual(x.pools,y.pools);a.deepEqual(x.effect,y.effect);
 if(['escape','dead','lane','cap','clone'].includes(mode)){a.equal(x.out.length,1);a.equal(y.out.length,0);a.equal(y.img.length,0);red++;} 
 else {a.deepEqual(x.out,y.out);a.deepEqual(x.img,y.img);if(mode==='valid')retained++;else controls++;}
}
console.log(JSON.stringify({paired:counts,removedFalse: red,validRetained:retained,untouchedControls:controls,scope:'Executed actual source slices with modelled runtime collaborators; no Canvas/Chromium/native match.'}));
