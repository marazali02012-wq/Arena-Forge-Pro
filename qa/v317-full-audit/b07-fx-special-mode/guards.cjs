const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const s=fs.readFileSync(process.argv[2],'utf8');
function slice(a,b){const i=s.indexOf(a),j=s.indexOf(b,i+1);assert(i>=0&&j>i);return s.slice(i,j);}
const fn=slice('let afRigGpuIdleTimer=0;', 'function af274ExitBattle()')
  +slice('const AFP298_IMG = [];','function afp298Emit(');
let n=0, nRig=0, made=0;
const timers=new Map(),menu={classList:{contains:k=>k==='hide'&&!t.menu}},end={classList:{contains:k=>k==='hide'&&!t.result}};
const t={playing:false,menu:true,result:false,vs:false,AFP298_SHEETS:['fixture-a','fixture-b'],AFP298_MAP:{example:[{s:0}]},
  $:x=>x==='af332Vs'&&t.vs?{}:({menu,end}[x]),AF321:{releaseIdleRigGpu(){nRig++;}},
  setTimeout(f,d){assert.equal(d,12000);timers.set(++n,f);return n;},
  clearTimeout(i){timers.delete(i);},
  Image:class{constructor(){made++;this.complete=true;this.naturalWidth=800;}removeAttribute(k){assert.equal(k,'src');this.src='';this.naturalWidth=0;}}
};
vm.createContext(t);vm.runInContext(fn+'\nthis.read=()=>AFP298_IMG.slice();',t);
function tick(){const [i,f]=[...timers].at(0);timers.delete(i);f();}
const a=t.afp298Img(0),b=t.afp298Img(1);
t.afQueueRigGpuIdleRelease();t.afQueueRigGpuIdleRelease();assert.equal(timers.size,1);
assert.equal(t.read().length,2);
t.playing=true;tick();assert.equal(t.read()[0],a);assert.equal(nRig,0);
t.playing=false;t.menu=false;t.result=true;t.afQueueRigGpuIdleRelease();tick();assert.equal(t.read()[0],a);
t.menu=true;t.result=false;t.vs=true;t.afQueueRigGpuIdleRelease();tick();assert.equal(t.read()[0],a);
t.vs=false;t.afQueueRigGpuIdleRelease();tick();
assert.equal(t.read().length,0,'idle main menu still retains decoded ability images');
assert.equal(a.src,'');assert.equal(b.src,'');
t.afp298Preload('example');const newA=t.afp298Img(0);
assert.notEqual(newA,a);assert.equal(newA.src,'fixture-a');assert.equal(made,3);
t.afQueueRigGpuIdleRelease();tick();t.afQueueRigGpuIdleRelease();tick();assert.equal(t.read().length,0);
const special=t.afp298Img(0);
t.menu=false;t.result=false;t.afQueueRigGpuIdleRelease();tick();
assert.equal(t.read()[0],special,'unrelated hidden screen without an explicit return must not clear');
t.afQueueRigGpuIdleRelease(true);tick();
assert.equal(t.read().length,0,'explicit mode return leaves ability art held behind hidden main menu');
t.afp298Preload('example');t.afQueueRigGpuIdleRelease(true);t.playing=true;tick();
assert(t.read()[0],'rapid special mode re-entry must be retained');
console.log('PASS: dedup timer, safe active/result/VS guards, cold same-source reload, idempotence');
