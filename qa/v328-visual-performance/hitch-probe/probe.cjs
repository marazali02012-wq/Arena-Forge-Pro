'use strict';
// Test-only recorder. RAF stamps and draw bounds must be in the same performance time domain.
function createProbe({Observer=globalThis.PerformanceObserver,threshold=40,hitchCap=16,taskCap=4096}={}){
  if(!(threshold>0&&Number.isInteger(hitchCap)&&hitchCap>0&&Number.isInteger(taskCap)&&taskCap>0))throw Error('invalid probe limits');
  let prev=null,done=false,obs=null,observerAvailable=false,taskTraceTruncated=false,hitchCount=0;
  const hitches=[],tasks=new Map();
  function collect(entries){
    for(const e of entries){
      const x=e.startTime,y=x+e.duration;
      if(!Number.isFinite(x)||!Number.isFinite(y)||y<=x)continue;
      const key=x+':'+y;
      if(tasks.has(key))continue;
      if(tasks.size>=taskCap){taskTraceTruncated=true;continue;}
      tasks.set(key,[x,y]);
    }
  }
  try{if(typeof Observer==='function'){
    obs=new Observer(list=>collect(list.getEntries()));
    obs.observe({type:'longtask'});observerAvailable=true;
  }}catch{obs?.disconnect();obs=null;}
  return {
    frame(t,drawStart,drawEnd){
      if(done)throw Error('probe finished');
      if(![t,drawStart,drawEnd].every(Number.isFinite)||drawEnd<drawStart||(prev&&t<prev.t))throw Error('invalid frame times');
      const draw=drawEnd-drawStart;
      if(prev&&t-prev.t>=threshold){
        hitchCount++;
        hitches.push({from:prev.t,to:t,gap:t-prev.t,previousDraw:prev.draw,currentDraw:draw});
        hitches.sort((a,b)=>b.gap-a.gap||a.from-b.from);
        if(hitches.length>hitchCap)hitches.pop();
      }
      prev={t,draw};
    },
    finish(){
      if(done)throw Error('probe finished');
      done=true;
      try{if(obs)collect(obs.takeRecords());}
      catch{taskTraceTruncated=true;}
      finally{obs?.disconnect();}
      return {observerAvailable,taskTraceTruncated,hitchCount,hitches:hitches.map(row=>{
        if(!observerAvailable||taskTraceTruncated)return {...row,mainThreadTaskOverlap:null,taskCount:null};
        const x=[...tasks.values()].map(([a,b])=>[Math.max(row.from,a),Math.min(row.to,b)]).filter(([a,b])=>a<b).sort((a,b)=>a[0]-b[0]);
        let span=0,last=row.from;
        for(const [a,b] of x)if(b>last){span+=b-Math.max(a,last);last=b;}
        return {...row,mainThreadTaskOverlap:span,taskCount:x.length};
      })};
    }
  };
}
if(typeof module==='object'&&module.exports)module.exports={createProbe};
