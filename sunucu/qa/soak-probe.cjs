'use strict';
// Preloaded only by qa/soak.test.cjs (node --expose-gc -r). SIGUSR2: two full GCs, then one line with heap numbers.
// No inspector: an attached inspector keeps console messages, and through them whole referee VM contexts.
process.on('SIGUSR2',()=>{
 global.gc();global.gc();
 const m=process.memoryUsage();
 process.stdout.write('[probe]'+JSON.stringify({heapMiB:+(m.heapUsed/1048576).toFixed(1),extMiB:+((m.external+m.arrayBuffers)/1048576).toFixed(1),rssMiB:+(m.rss/1048576).toFixed(1)})+'\n');
 if(process.env.AFP_SOAK_SNAPSHOT)require('node:v8').writeHeapSnapshot(process.env.AFP_SOAK_SNAPSHOT);
});
