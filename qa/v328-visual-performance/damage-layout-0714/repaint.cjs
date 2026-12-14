const vm=require('node:vm'), assert=require('node:assert/strict');
const f=require('./repaint-fixture.json'),mode=process.argv[2],pair=f[mode]; assert(pair);
let pass=0,fail=0;
for(const [j,src] of pair.entries())for(const sign of [-1,1])for(const width of [740,800]){
 const k=j+13, prefix='afA'+k;
 const ctx={save(){},restore(){},translate(){},scale(a){assert.equal(a,sign)},drawImage(){},globalAlpha:1};
 const a={elapsed:1,ctx,AF321:{queueLength:()=>0},window:{},af321Mode:'2d',af321Ready:()=>({meta:{base:100,b:{y:0}}}),af321Scale:()=>1,af285PoseOf:u=>u.special,AF285_WIND:1,AF285_CAST:2,[prefix+'Sprite']:{complete:true,naturalWidth:256},[prefix+'State']:new WeakMap,[prefix+'Bounds']:Array(32).fill([0,30,256,230])};
 const audit=a.window['__A'+k+'Audit']=new WeakMap;
 vm.createContext(a);vm.runInContext(f.fl3+'\n'+src,a);
 const spawn=()=>({x:.45,lane:1,hp:100,team:sign===1?'ally':'enemy',facingDir:sign});
 const draw=(u,screen)=>{a[prefix+'Draw'](u,{},null,screen??width*u.x,200,48,1);return audit.get(u)};
 const test=(name,fn)=>{try{fn();pass++;}catch(e){console.log(k,sign,width,name,e.message);fail++;}};
 const draw2=(u,screen,px=48)=>{const drew=a[prefix+'Draw'](u,{},null,screen,200,px,1);return drew?audit.get(u):null;};
 const prime=()=>{ctx.scale=a=>assert.equal(a,sign);let u=spawn();draw2(u,200);a.elapsed+=.016;u.x+=sign*.013;assert.equal(draw2(u,200+sign*9).key,'walk');return u;};
 const state=u=>a[prefix+'State'].get(u);
 test('real resize repaint refreshes FL3 origin without advancing or replaying stale walk',()=>{let u=prime(),g=state(u).gait;const v=200+sign*39;assert.equal(draw2(u,v,60).key,'idle');assert.equal(draw2(u,v,60).key,'idle');assert.equal(state(u).fl3X,v);assert.equal(state(u).gait,g);a.elapsed+=.016;u.x+=sign*.013;const q=draw2(u,v+sign*6,60);assert.equal(q.key,'walk');assert(Math.abs(state(u).gait-((g+6/((k===13?.67:.85)*60))%1))<1e-8);});
 test('px-only repaint cannot reuse stale frame',()=>{let u=prime(),x=200+sign*9;assert.equal(draw2(u,x,51).key,'idle');});
 test('off-axis screen offset cannot replay stale frame',()=>{let u=prime(),x=200+sign*9;assert.equal(draw2(u,x+sign*2).key,'idle');assert.equal(state(u).fl3X,x+sign*2);});
 test('not-ready atlas and rig fall back without touching phase/anchor',()=>{let u=prime(),before={...state(u)},x=200+sign*39;a[prefix+'Sprite'].complete=false;assert.equal(draw2(u,x),null);assert.deepEqual({...state(u)},before);a[prefix+'Sprite'].complete=true;const prev=a.af321Ready;a.af321Ready=()=>null;assert.equal(draw2(u,x),null);assert.deepEqual({...state(u)},before);a.af321Ready=prev;assert.equal(draw2(u,x,60).key,'idle');assert.equal(state(u).fl3X,x);assert.equal(state(u).gait,before.gait);});
 test('same-tick reverse does not reuse frame and anchors next advance',()=>{let u=prime(),g=state(u).gait;ctx.scale=(a)=>assert.equal(a,-sign);u.facingDir=-sign;const x=200+sign*39;assert.equal(draw2(u,x,60).key,'idle');assert.equal(draw2(u,x,60).key,'idle');assert.equal(state(u).fl3X,x);a.elapsed+=.016;u.x-=sign*.013;assert.equal(draw2(u,x-sign*6,60).key,'walk');assert(Math.abs(state(u).gait-((g+6/((k===13?.67:.85)*60))%1))<1e-8);});
 test('same-view same-tick draw holds phase and frame',()=>{let u=prime(),x=200+sign*9,q=draw2(u,x),g=state(u).gait;assert.equal(q.key,'walk');assert.equal(draw2(u,x).frame,q.frame);assert.equal(state(u).gait,g);});
}
console.log({mode,pass,fail});process.exitCode=fail?1:0;
