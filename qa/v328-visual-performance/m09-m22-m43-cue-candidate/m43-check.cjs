'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const b=fs.readFileSync(0),base=sha(b);a.equal(base,'9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6');
const start=b.indexOf('const AFX=(function(){'),end=b.indexOf('function burst(x,y,color,n=8)',start);
a(start>=0&&end>start);
const source=b.subarray(start,end).toString();
a(source.includes("af37_isik_sifacisi:['heal_glow','energy_orb_arcane']"));
a(b.includes("if(dealt>0){if(ambush)af273Signal(u,target);try{AFX.hit(u,target,ranged);}catch(_){}}"));
const old=" function start(p,s){\n   if(p.unitImpact&&units.length>=16){";
const n=" function start(p,s){\n   if(p.unitImpact&&p.m43Impact&&active.length>=(units.length>=16?(LOW_POWER_DEVICE?3:6):cap())){\n     for(let i=active.length-1;i>=0;i--)if((elapsed-active[i].start)/active[i].duration>=1)active.splice(i,1);\n   }\n   if(p.unitImpact&&units.length>=16){";
a.equal(source.split(old).length,2);a.equal(b.indexOf(old),b.lastIndexOf(old));
a(source.includes("const s=e.s,age=(elapsed-e.start)/e.duration;\n     if(age>=1)return false;"));
const markerOld="alpha:.42,duration:.15,unitImpact:true});";
const markerNew="alpha:.42,duration:.15,unitImpact:true,m43Impact:u.heroType==='af37_isik_sifacisi'&&key==='heal_glow'});";
a.equal(source.split(markerOld).length,2);a.equal(b.indexOf(markerOld),b.lastIndexOf(markerOld));
const changes=[{old,new:n},{old:markerOld,new:markerNew}];
const make=(buf,list)=>{let prior=0;const out=[];for(const q of list){const i=buf.indexOf(q.old);a(i>=prior);out.push(buf.subarray(prior,i),Buffer.from(q.new));prior=i+Buffer.byteLength(q.old);}out.push(buf.subarray(prior));return Buffer.concat(out);};
const patched=source.replace(old,n).replace(markerOld,markerNew);
const cb=make(b,changes);
a.equal(sha(make(cb,changes.map(q=>({old:q.new,new:q.old})))),base);
const modes=['last-frame-expired','exactly-expired','live-cap','render-first','free-slot','partly-expired','non-m43','fully-absorbed'];
function run(src,P){
 const {w,l,side,low,dense,mode}=P;
 const draw=[],sheets={};for(const key of ['heal_glow','arcane_burst','sparks_light'])sheets[key]={src:key,fw:8,fh:8,n:1,dur:.15,blend:'source-over'};
 const E={window:{},ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(img){draw.push(img.src);}},elapsed:0,playing:false,units:Array.from({length:dense?16:15}),LOW_POWER_DEVICE:low,af328FxScale:()=>.3,af323Style:u=>u.style,
  Image:class{constructor(){this.complete=true;this.naturalWidth=8;this.naturalHeight=8;}},
  document:{getElementById:()=>({textContent:JSON.stringify({sheets})})},
  laneX:x=>w*x,laneY:(l,x)=>120+40*l+x/64,SPELL_ARCHETYPE:{}};
 const A=vm.runInNewContext(src+'\nAFX',E),cap=dense?(low?3:6):(low?5:13);
 const mk=(x,heroType,style,team=side)=>({heroType,style,team,_vis:{x:w*x,y:120+40*l,top:20,px:40},x,lane:l,hp:100});
 const N=E.units.length,opp=side==='ally'?'enemy':'ally',X=x=>side==='ally'?x:1-x;
 const actorsA=Array.from({length:7},(_,i)=>mk(X(.36-i*.012),i===0?'af37_isik_sifacisi':'af37_orman_okcu',i===0?'cast':'bow'));
 const actorsB=Array.from({length:N-7},(_,i)=>mk(X(.46+i*.012),'af37_orman_okcu','bow',opp));
 E.units=[...actorsA,...actorsB]; const healer=actorsA[0],player=mode==='non-m43'?actorsA[1]:healer;
 const pairs=[...actorsA.slice(1).map((u,i)=>[u,actorsB[i]]),...actorsB.slice(0,7).map((u,i)=>[u,actorsA[i]])];
 const limit=mode==='free-slot'?cap-1:cap;
 for(let i=0;i<limit;i++){
   E.elapsed=mode==='partly-expired'&&i>0?.04:0;
   const [u,v]=pairs[i];a(u.team!==v.team);A.hit(u,v,true);
 }
 E.elapsed=.14;A.draw();a.equal(draw.filter(v=>v==='sparks_light').length,limit);
 E.elapsed={ 'exactly-expired':.15,'live-cap':.1499,'free-slot':.1499}[mode]??.151;
 if(mode==='render-first')A.draw();
 draw.length=0;
 // Post-damage callsite admits positive HP damage only (not a full shield absorb).
 const target=actorsB[0],dealt=mode==='fully-absorbed'?0:12;
 target.hp-=dealt;if(dealt>0)A.hit(player,target,true);
 A.draw();
 return {hp:target.hp,old:draw.filter(v=>v==='sparks_light').length,holy:draw.filter(v=>v==='heal_glow').length};
}
let checked=0,fixed=0,neg=0;
for(const w of [740,800])for(const l of [0,1,2])for(const side of ['ally','enemy'])for(const low of [false,true])for(const dense of [false,true])for(const mode of modes){
 const P={w,l,side,low,dense,mode},x=run(source,P),y=run(patched,P);
 a.equal(x.hp,y.hp);a.equal(x.old,y.old);
 if(['last-frame-expired','exactly-expired','partly-expired'].includes(mode)){a.equal(x.holy,0,JSON.stringify({P,x,y}));a.equal(y.holy,1);fixed++;}
 else {a.deepEqual(x,y);neg++;}
 checked++;
}
if(process.argv.includes('--recipe')) console.log(JSON.stringify({changes,base,sha:sha(cb)},null,2));
else console.log(JSON.stringify({base,candidate:sha(cb),rollback:base,delta:cb.length-b.length,checked,fixed,neg,scope:'Exact AFX source/expiry filter and valid positive-hit callsite assertion. Mock Canvas, ready atlas, scripted simulation-before-paint hit timings, no real phone or natural full match.'},null,2));
