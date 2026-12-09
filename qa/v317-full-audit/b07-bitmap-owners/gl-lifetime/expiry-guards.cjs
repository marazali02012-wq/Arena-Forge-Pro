const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8');
const start=src.indexOf('function releaseIdleRigGpu(){'),end=src.indexOf('function glKind(K){',start);
const t1=src.indexOf('let afRigGpuIdleTimer=0;'),t2=src.indexOf('function af274ExitBattle(){',t1);
assert(start>0&&end>start&&t1>0&&t2>t1);
let seq=0,release=0;const jobs=new Map(),destroyed=[];
const gl={deleteTexture:x=>destroyed.push(['tex',x]),deleteBuffer:x=>destroyed.push(['buf',x])};
const kinds={a:{tex:'A',vbo:'vA',ibo:'iA',glGen:5},stale:{tex:'S',vbo:'vS',ibo:'iS',glGen:4},unloaded:{tex:null,vbo:null,ibo:null,glGen:-1}};
const g={gl,glGen:5,kinds,playing:true,AF321:{releaseIdleRigGpu(){release++;g.releaseIdleRigGpu();}},
 setTimeout(fn,delay){assert.equal(delay,12000);jobs.set(++seq,fn);return seq;},clearTimeout:id=>jobs.delete(id)};
vm.runInNewContext(src.slice(start,end)+src.slice(t1,t2),g);
const fire=()=>{const e=[...jobs.entries()];assert.equal(e.length,1);jobs.delete(e[0][0]);e[0][1]();};
g.afQueueRigGpuIdleRelease();fire();
assert.equal(release,0);assert.equal(kinds.a.tex,'A');
g.playing=false;g.afQueueRigGpuIdleRelease();g.afQueueRigGpuIdleRelease();assert.equal(jobs.size,1);fire();
assert.equal(release,1);assert.deepEqual(destroyed,[['tex','A'],['buf','vA'],['buf','iA']]);
for(const k of Object.values(kinds)){assert.equal(k.tex,null);assert.equal(k.vbo,null);assert.equal(k.ibo,null);assert.equal(k.glGen,-1);}
g.afQueueRigGpuIdleRelease();fire();assert.equal(destroyed.length,3);
console.log('PASS: active quick return; one timer; own GL generation; idempotent cleanup');
