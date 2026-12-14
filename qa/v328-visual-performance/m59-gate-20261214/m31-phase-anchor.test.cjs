const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const source=process.argv[2],hash='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
const raw=fs.readFileSync(source);a.equal(crypto.createHash('sha256').update(raw).digest('hex'),hash);
const s=raw.toString(),between=(start,end)=>{let p=s.indexOf(start),q=s.indexOf(end,p);a(p>=0&&q>p);return s.slice(p,q);};
const wk=between('const afWK=','function afA06Draw');
const native=between('const afA07Bounds=','window.__A07Audit?.set')+s.slice(s.indexOf('window.__A07Audit?.set'),s.indexOf('window.__A07Audit?.set')+s.slice(s.indexOf('window.__A07Audit?.set')).indexOf('\n}')+2);
const flush=between('function af316FlushLaneDepth(){','// Keep every stone');
const rows=[];
for(const mode of ['2d','gl'])for(const facing of [1,-1])for(const candidate of [false,true]){
 let queue=1,trace=[],audit=new WeakMap();
 const ctx={save(){trace.push('save');},restore(){trace.push('restore');},translate(){},scale(f){trace.push(f);},globalAlpha:1,drawImage(im,...args){trace.push([im.kind,args[0],args[1],args[4]]);}};
 const c={ctx,Image:class{constructor(){this.complete=true;this.naturalWidth=1056;this.kind='WK2';}},afA07Sprite:{complete:true,naturalWidth:1408,kind:'Legacy'},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>1,af321Mode:mode,AF321:{queueLength:()=>queue,begin(){trace.push('begin');}},af321Flush(){trace.push('flush');queue=0;},af321Band:[100,140],H:360,elapsed:0,af285PoseOf:()=>null,window:{__A07Audit:audit}};
 vm.createContext(c);
 const what=candidate?native.replace(" if(!(key==='walk'", " if(key!=='walk')st.wkX=x;\n if(!(key==='walk'"):native;
 a(!candidate||what!==native); vm.runInContext(wk+what+'\n'+flush+';globalThis.read=(u)=>afA07State.get(u);',c);
 const u={hp:100,x:.5,lane:1,team:facing===1?'ally':'enemy',heroType:'af37_buz_elementali'};
 function tick(t,dx,hp=u.hp){u.x+=facing*dx/800;u.hp=hp;c.elapsed=t;trace=[];queue=1; const handled=c.afA07Draw(u,{kind:'af37_buz_elementali'},{h:1},u.x*800,170,80,1);
   if(!handled){a.deepEqual(trace,[]);return null;}
   const draw=trace.find(Array.isArray);a(draw);a(trace.includes(facing));a.deepEqual(trace.slice(0,mode==='gl'?3:1),mode==='gl'?['flush','begin','save']:['save']);
   return {pose:audit.get(u).key,atlas:draw[0],frame:draw[1]/(draw[0]==='WK2'?264:352)+4*draw[2]/(draw[0]==='WK2'?264:352),phase:c.read(u).wk||0,x:draw[3]};}
 const idle=tick(.0,0),walk=tick(.05,4),hurt=tick(.10,6,90),hurt2=tick(.21,14),hurt3=tick(.33,14),resume=tick(.35,3),deceased=tick(.36,3,0);
 a.equal(idle.pose,'idle');a.equal(walk.atlas,'WK2');for(const h of [hurt,hurt2,hurt3]){a.equal(h.pose,'hurt');a.equal(h.atlas,'Legacy');} a.equal(resume.atlas,'WK2');a.equal(deceased,null);
 a.equal(resume.frame,candidate?0:2);rows.push({mode,facing,candidate,walk,hurtFrames:[hurt.frame,hurt2.frame,hurt3.frame],resume,deceased,paintOrder:mode==='gl'?'flush → begin → save → draw':'save → draw'});
}
console.log(JSON.stringify({sourceSHA256:hash,rows},null,2));
