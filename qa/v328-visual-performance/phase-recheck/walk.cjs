const vm=require('node:vm'), assert=require('node:assert/strict');
const f=require('./walk-fixture.json'),mode=process.argv[2],pair=f[mode]; assert(pair);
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
 test('duplicate holds exact walk frame/phase',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;const q=draw(u),s=a[prefix+'State'].get(u),g=s.gait;assert.equal(q.key,'walk');const r=draw(u);assert.equal(r.key,'walk');assert.equal(r.frame,q.frame);assert.equal(s.gait,g);a.elapsed+=.016;assert.equal(draw(u).key,'idle');});
 test('damage at same tick still hurt',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;draw(u);u.hp-=2;assert.equal(draw(u).key,'hurt');assert.equal(draw(u).key,'hurt');});
 test('moving damage preserves hurt priority',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;u.hp-=2;assert.equal(draw(u).key,'hurt');assert.equal(draw(u).key,'hurt');});
 test('same tick stun prevents stale walk',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;draw(u);u.stunUntil=a.elapsed+.3;assert.equal(draw(u).key,'idle');});
 test('lane/outlier invalidate reuse',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;draw(u);u.lane++;assert.equal(draw(u).key,'idle');u.x+=sign*.14;assert.equal(draw(u).key,'idle');assert.equal(draw(u).key,'idle');});
 test('screen outlier does not seed duplicate',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;assert.equal(draw(u,width*u.x+sign*100).key,'walk');assert.equal(draw(u).key,'idle');});
 test('normal wind and contact beat walking',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;u._af290WindAt=a.elapsed-.1;u._af290WindEnd=a.elapsed+.1;assert.equal(draw(u).key,'normal');u['_afA'+k+'ContactAt']=a.elapsed;assert.equal(draw(u).frame,k===13?10:9);});
 test('special priority remains per character',()=>{let u=spawn();draw(u);a.elapsed+=.016;u.x+=sign*.013;u.special={p:.7,s:1};assert.equal(draw(u).key,k===14?'guard':'walk');if(k===14){u.special={p:.8,s:2};assert.equal(draw(u).frame,13)}});
}
console.log({mode,pass,fail});process.exitCode=fail?1:0;
