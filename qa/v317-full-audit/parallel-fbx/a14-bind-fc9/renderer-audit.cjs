/* Read-only exact stock renderer extraction with Canvas readback stub, not browser/visually tested. */
const fs=require('node:fs'), crypto=require('node:crypto'), assert=require('node:assert/strict');
const [input,rgbaFile,archive]=process.argv.slice(2);
const b=fs.readFileSync(input), src=b.toString('utf8'), sha=x=>crypto.createHash('sha256').update(x).digest('hex');
assert.equal(sha(b),'fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb');
const read=(name,stop)=>src.slice(src.indexOf(name),src.indexOf(stop,src.indexOf(name)+name.length));
const getFn=(name,from=0)=>{const p=src.indexOf('function '+name+'(',from);assert(p>=0);return src.slice(p,src.indexOf('\n}',p)+2);};
const decode=(start)=>{const p=src.indexOf(start)+start.length,end=src.indexOf(';',p);assert(p>=start.length&&end>p);return JSON.parse(src.slice(p,end));};
const afBulkRig=decode('const afBulkRig='),id='af37_iskelet_kalkanli';
const marker='"'+id+'":{"f":1,"atk":"bash","wh":"L"',i=src.indexOf(marker);
assert(i>=0&&src.indexOf(marker,i+1)<0);
const edge=src.indexOf('},"af37_ork_savasci":',i)+1;assert(edge>i);
const R=JSON.parse(src.slice(i+id.length+3,edge)), def=afBulkRig[id], ar=fs.readFileSync(archive), keys=JSON.parse(ar);
assert.equal(sha(ar),'093d4349ce86b818daac81977727cb5e92598a9db57e0ed5ed48aeb1962e8c10');
assert.equal(def.model,'arms');assert.equal(R.wh,'L');assert.equal(R.shd.h,'R');assert.equal(R.w.length,1);
assert.deepEqual(def.normal,keys.normal);assert.deepEqual(def.special.keys,keys.ward);
const rgba=fs.readFileSync(rgbaFile);assert.equal(rgba.length,512*256*4);
const document={createElement:()=>({getContext:()=>({drawImage(){},getImageData(){return {data:rgba}}})})};
const diag={verts:0};
const NB=15,ROOT=0,CHEST=1,HEAD=2,UA=[3,5],FA=[4,6],TH=[7,9],SH=[8,10],WP=[11,12],WG=[13,14],D2R=Math.PI/180;
const clamp=(v,a,b)=>v<a?a:v>b?b:v, lerp=(a,b,t)=>a+(b-a)*t, sstep=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t);};
const a0=src.indexOf('function mulRot(o,'), a1=src.indexOf('/* ---------------- kind registry',a0);
const m0=src.indexOf('function measure(a){',a0),m1=src.indexOf('/* ---------------- pose solve',m0);
const mod=eval('(()=>{'+src.slice(a0,a1)+'\n'+src.slice(m0,m1)+'\n'+getFn('armIK',m1)+'\n'+getFn('afBulkHands',m1)+'\nreturn {build,weightsAt,mulRot,apply,afBulkHands,segD};})()');
const K={name:id,rig:R,img:{complete:true,naturalWidth:512, naturalHeight:256}};mod.build(K);
assert.equal(K.items.length,0);assert.equal(K.mesh.count,K.mesh.bodyCount);
const digit=(x)=>+x.toFixed(6);
const sourceWeight=(x,y,k)=>{const a=mod.weightsAt(R,x,y);let acc=0;for(let i=0;i<4;i++)if(a[i]===k)acc+=a[4+i];return digit(acc);};
const piv=[];
for(const [label,ks] of Object.entries(keys))for(const [i,r] of ks.entries()){
 const matrices=new Float64Array(90); for(let i=0;i<NB;i++)matrices[i*6]=matrices[i*6+3]=1;
 for(let i=0;i<2;i++){
  const hand=R['h'+(i?'R':'L')];mod.afBulkHands(K,matrices,i,r);
  for(const theta of [r[3]*D2R,0,Math.PI/3]){
   mod.mulRot(matrices,WP[i]*6,matrices,FA[i]*6,hand[0],hand[1],theta);
   const g=mod.apply(matrices,FA[i]*6,...hand),h=mod.apply(matrices,WP[i]*6,...hand);
   const diff=Math.hypot(g[0]-h[0],g[1]-h[1]);
   assert(diff<1e-10);
   piv.push(diff);
  }
 }
 const first=new Float64Array(90),second=new Float64Array(90);for(let j=0;j<NB;j++)first[j*6]=first[j*6+3]=second[j*6]=second[j*6+3]=1;
 const altered=r.slice();for(const col of [3,6,7,9])altered[col]+=100;
 for(let j=0;j<2;j++){mod.afBulkHands(K,first,j,r);mod.afBulkHands(K,second,j,altered);}
 assert.deepEqual(first,second);
}
const group={blade:[],shield:[]};
for(let x=100;x<=139;x++){
 const lo=Math.round(178.5+(x-100)*.55),hi=Math.round(188.4+(x-100)*.51);
 for(let y=lo;y<=hi;y++)if(rgba[(y*512+x)*4+3]>2)group.blade.push(sourceWeight(x,y,WP[0]));
}
for(let y=128;y<=213;y++){
 const x0=y<142?Math.round(148+(142-y)*1.58):y<=178?149:y<=194?149+Math.round((y-178)*.31):153+Math.round((y-194)*.42);
 for(let x=x0;x<=184;x++)if(rgba[(y*512+x)*4+3]>2)group.shield.push(sourceWeight(x,y,WP[1]));
}
assert(group.blade.length>0&&group.shield.length>0);
const summarize=arr=>({alpha_points:arr.length,fully_targeted:arr.filter(x=>x>=.999999).length,partially_targeted:arr.filter(x=>x>0&&x<.999999).length,not_targeted:arr.filter(x=>x===0).length,mean:digit(arr.reduce((a,b)=>a+b,0)/arr.length)});
const shieldOffset=Math.hypot(R.shd.c[0]-R.hR[0],R.shd.c[1]-R.hR[1]);
const bladeGripPolylineDistance=Math.min(...R.w[0].p.slice(1).map((p,i)=>mod.segD(...R.hL,R.w[0].p[i],p)[0]));
console.log(JSON.stringify({engine_sha:sha(b),archived_keys_sha:sha(ar),normal:def.normal.length,ward:def.special.keys.length,
 runtime:'generic weighted 2.5D arms, not archived rigid M17 item separation',
 blade:{hand:R.wh,anchor:R.hL,bone:WP[0],restPolylineDistance:digit(bladeGripPolylineDistance),region_weight_proxy:summarize(group.blade)},
 shield:{hand:R.shd.h,anchor:R.hR,bone:WP[1],art_center:R.shd.c,centerOffsetRaw:digit(shieldOffset),region_weight_proxy:summarize(group.shield)},
 rigid_items:K.items.length,mesh_vertices:K.mesh.nv,body_tris:K.mesh.bodyCount/3,
 pivot_samples:piv.length,calculated_pivot_gap_source_px_max:Math.max(...piv),arm_solver_unused_row_columns:[3,6,7,9],
 bounds:K.meta, scope:'mathematical pivot and alpha region masks are source-level probes, not full weapon rigidity, rendered hilt or physical device acceptance'},null,2));
