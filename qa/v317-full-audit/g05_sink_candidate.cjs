// G05: exact Phase28 A03 clipping metadata; no game/visual approval.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const baseHash='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');const raw=fs.readFileSync(process.argv[2]);assert.equal(hash(raw),baseHash);const s=raw.toString('utf8');
const old='return {top:lift*px+(candidateAtlas.anchor-b[1])*cs,muzzleX:mx,', fix='return {top:lift*px+(candidateAtlas.anchor-b[1])*cs*(1-candidateAtlas.sink),muzzleX:mx,';
assert.equal(s.split(old).length,2);const candidate=s.replace(old,fix);assert.equal(candidate.replace(fix,old),s);
const obj=k=>JSON.parse(s.slice(s.indexOf(k)+k.length,s.indexOf(k==='const afBulkAtlases='?',afBulkAtlasImages=':';\n',s.indexOf(k)+k.length))); 
const geometry=obj('const geometry='),atlases=obj('const afBulkAtlases='),bounds=obj('const afV318AtlasBounds=');
const cut=(src,a,b)=>{const i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert(i>=0&&j>i);return src.slice(i,j);};
const selector=cut(s,'function afBulkDrawAtlas(','\n function preload(');
const getImg=type=>({naturalWidth:geometry[type].cell*4,naturalHeight:geometry[type].cell*2});
const bulkImg=type=>({naturalWidth:atlases[type].cell*8,naturalHeight:Math.ceil(bounds[type].bounds.length/8)*atlases[type].cell});
function renderer(src){const ctx={globalAlpha:1};let calls=[];for(const k of ['save','restore','translate','scale','transform','drawImage','beginPath','ellipse','fill'])ctx[k]=(...a)=>calls.push([k,...a]);
 const z={geometry,ctx,afBulkAtlases:atlases,afV318AtlasBounds:bounds,afBulkAtlasGet:bulkImg,get:getImg,ready:()=>true,hdUse:()=>null,scaleFor:(m,px)=>px*Math.min(1/m.height,1.65/m.width),window:{__AFPA03Arrived:()=>true}};vm.createContext(z);vm.runInContext(selector+'\n'+cut(src,' function drawFrame(ctx, type, state, frame','\n// A02 sprite-only route.'),z);
 return {select:(...a)=>JSON.parse(JSON.stringify(z.afBulkDrawAtlas(...a))),render(type,atlas,px,team){calls=[];const out=z.drawFrame(ctx,type,'attack',0,400,200,px,team,1,false,0,atlas,null,0,0);return JSON.parse(JSON.stringify({out,calls}));},fallback(type,frame,px,team){calls=[];const out=z.drawFrame(ctx,type,'attack',frame,400,200,px,team,1);return JSON.parse(JSON.stringify({out,calls}));}};}
const a=renderer(s),b=renderer(candidate);let unchanged=0,changed=0,selected=0,maxError=0,maxNewError=0,complete=0,previousMax=0;
// All five atlas bounds, including art-only frames; do not treat these as reachable game states.
for(const [type,def] of Object.entries(atlases))for(let i=0;i<bounds[type].bounds.length;i++)for(const px of [40,55,80])for(const team of ['ally','enemy']){
 const meta=bounds[type],atlas={img:bulkImg(type),frame:i,cell:def.cell,anchor:meta.base,referenceHeight:meta.height,box:meta.bounds[i],sink:0};
 assert.deepEqual(a.render(type,atlas,px,team),b.render(type,atlas,px,team));unchanged++;
}
// Actual selector, A03 preparation clock from 0 to 1 in steps of .01.
for(const px of [40,55,80])for(const team of ['ally','enemy'])for(let i=0;i<=100;i++){
 const now=i/100,u={heroType:'afn_toprak_yarici',hp:100,_af285S:1,_af285A:0,_af285B:1};const aa=a.select(u,now,-1,.3,false),bb=b.select(u,now,-1,.3,false);assert.deepEqual(aa,bb);assert(aa);selected++;
 const x=a.render(u.heroType,aa,px,team),y=b.render(u.heroType,bb,px,team);assert.deepEqual(x.calls,y.calls);assert.deepEqual({...x.out,top:y.out.top},y.out);
 // Recover projected silhouette top from actual Canvas command coordinates plus source bounding box.
 const tr=x.calls.find(v=>v[0]==='translate'),dr=x.calls.find(v=>v[0]==='drawImage');assert(tr&&dr);const cell=aa.cell;const sy=dr[7],scale=dr[8]/cell; // drawImage(img,sx,sy,sw,sh,dx,dy,dw,dh)
 const expected=200-(tr[2]+sy+aa.box[1]*scale);
 assert(Math.abs(y.out.top-expected)<1e-9);maxError=Math.max(maxError,Math.abs(x.out.top-expected));maxNewError=Math.max(maxNewError,Math.abs(y.out.top-expected));
 if(aa.sink>0){assert(y.out.top<=x.out.top);changed++;if(aa.sink===1){assert(Math.abs(y.out.top)<1e-9);complete++;}}else assert.deepEqual(x,y);
}
// Normal/skill cases across actual selector range, including missing range and interrupted states.
let selectionParity=0;for(const type of Object.keys(atlases))for(const phase of [0,1,2,3])for(const now of [0,.25,.5,.75,1,1.04])for(const interrupted of [false,true]){const u={heroType:type,hp:100,_af285S:phase,_af285A:0,_af285B:1,_af290WindAt:0,_af290WindEnd:1,stunUntil:interrupted?2:0};assert.deepEqual(a.select(u,now,.1,.3,true),b.select(u,now,.1,.3,true));selectionParity++;}
let fallback=0;for(const type of Object.keys(atlases))for(let frame=0;frame<8;frame++)for(const px of [40,55,80])for(const team of ['ally','enemy']){assert.deepEqual(a.fallback(type,frame,px,team),b.fallback(type,frame,px,team));fallback++;}
assert(maxError>0&&maxNewError<1e-9&&complete>0);
const scripts=[...candidate.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script\s*>/gi)].filter(m=>m[1].includes(fix));assert.equal(scripts.length,1);new vm.Script(scripts[0][1]);
if(process.argv[3])fs.writeFileSync(process.argv[3],candidate,{flag:'wx'});
console.log(JSON.stringify({baseHash,candidateHash:hash(candidate),unchanged,selected,changed,complete,selectionParity,fallback,maxError,maxNewError,scope:'actual selector and drawFrame, Canvas commands, recorded atlas bounds, not pixel output or real match'}));
