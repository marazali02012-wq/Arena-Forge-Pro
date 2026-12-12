const A=require('node:assert/strict');
function probe(patched){
 let elapsed=10, units=[], ar=[], counts={m30:0,m37:0,flight:0};
 const AF285_VFX={}, AF285_CUE={}, AF222_DRAW={}, window={}, ctx={beginPath(){},arc(...r){ar.push(r)},stroke(){}};
 function af285Unit(uid,team){return units.find(v=>v.uid===uid&&v.team===team)||null}
 const af285Pos=t=>({x:t.x,y:t.y,px:20});
 AF285_VFX.scout_arrow=()=>counts.flight++;
 AF285_VFX.flame_wall=()=>{throw new Error('legacy flame route unexpectedly open')};
 AF285_VFX.ability_burst=()=>counts.m37++;
 function afM30GroundTravel(){counts.m30++}
 /* PAINTER */
 if(patched){ /* AFTER */ }else{ /* BEFORE */ }
 const f={a:11,card:'af37_kesifci',team:'ally',t0:9,life:3};
 const ally={heroType:'af37_kesifci',team:'ally'};
 const pos={uid:11,team:'enemy',hp:9,_af285MarkUntil:12,_af285MarkBy:ally,x:24,y:50};
 const neg=[
   ['wrong-uid',[{...pos,uid:12}],{}],['wrong-team',[{...pos,team:'ally'}],{}],
   ['dead',[{...pos,hp:0}],{}],['no-mark',[{...pos,_af285MarkUntil:0}],{}],
   ['expiry',[pos],{}],['replace-same-target',[{...pos,_af285MarkUntil:13}],{}],
   ['wrong-owner',[{...pos,_af285MarkBy:{...ally,heroType:'other'}}],{}],
   ['wrong-card',[pos],{card:'other'}],['out-of-life',[pos],{},1],
 ];
 units=[pos,{...pos,uid:12,x:42}];
 AF285_VFX.scout_mark(f,.5);
 const positive=ar.splice(0);
 units=[{...pos,team:'ally',_af285MarkBy:{...ally,team:'enemy'},x:63}];
 AF285_VFX.scout_mark({...f,team:'enemy'},.5);
 const enemy=ar.splice(0);
 const negatives=neg.map(([name,us,args,p])=>{elapsed=name==='expiry'?12:10;units=us;AF285_VFX.scout_mark({...f,...args},p??.5);return [name,ar.splice(0).length]});
 AF285_VFX.flame_wall({card:'af37_ates_elementali'},.5);
 AF285_VFX.ability_burst({card:'afn_el_arabali_topcu'},.5);
 AF285_VFX.ability_burst({card:'other'},.5);
 AF285_VFX.scout_arrow(f,.5);
 return {positive,enemy,negatives,counts};
}
const r=probe(false),p=probe(true);
A.equal(r.positive.length,0);A.equal(r.enemy.length,0);
A.deepEqual(p.positive,[[24,36,2.4,0,2*Math.PI]]);
A.deepEqual(p.enemy,[[63,36,2.4,0,2*Math.PI]]);
A.deepEqual(r.negatives,p.negatives);A.ok(p.negatives.every(n=>n[1]===0));
A.deepEqual(r.counts,p.counts);A.deepEqual(p.counts,{m30:1,m37:1,flight:0});
console.log(JSON.stringify({teams:2,negativeCases:p.negatives.map(n=>n[0]),preserved:p.counts,stockRings:0,candidateRings:2}));
