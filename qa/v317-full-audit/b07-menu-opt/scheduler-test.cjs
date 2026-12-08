const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const h=fs.readFileSync(process.argv[2],'utf8');
const start=h.indexOf('let queued=false,artPending=false;');
const end=h.indexOf('window.__AFPReferenceArtRefreshV37843=schedule;',start);
assert(start>0&&end>start);
const code=h.slice(start,end);
let battle=false,art=0;
const observers=[],queue=[];
const run=()=>{while(queue.length)queue.shift()();};
vm.runInNewContext(code,{applyArt(){art++},window:{__AF39:{playing:()=>battle}},
 document:{readyState:'complete',documentElement:{}},console,
 requestAnimationFrame(fn){queue.push(fn);},MutationObserver:class{constructor(fn){this.fn=fn;observers.push(this);}observe(){}}});
run();assert.equal(art,1,'boot paints');
observers[0].fn();battle=true;run();assert.equal(art,1,'queued repaint does not fire during transition');
for(let i=0;i<10;i++){observers[0].fn();observers[1].fn();run();}
assert.equal(art,1,'sweep deferred throughout fight');
battle=false;observers[1].fn();observers[0].fn();run();assert.equal(art,2,'one sweep on return');
observers[1].fn();run();assert.equal(art,2,'no unnecessary sweep after resumption');
console.log('5/5 PASS');
