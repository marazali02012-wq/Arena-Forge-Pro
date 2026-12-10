// Exact Phase28 A01 isolated renderer-to-HUD test. No browser or natural match.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const BASE='c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c', CAND='b2dc8dad33ad775d33ee13e49c63562cf14dc1cfccdc580df23497278fd1fde5';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');const raw=fs.readFileSync(process.argv[2]);assert.equal(sha(raw),BASE);const s=raw.toString('utf8');
const old='return {top: y - y0 - top * scale, muzzleX:',fix='return {top: y - y0 - (pawWalk ? 67/3 : top) * scale, muzzleX:';assert.equal(s.split(old).length,2);const c=s.replace(old,fix);assert.equal(sha(c),CAND);assert.equal(c.replace(fix,old),s);
function cut(src,a,b){const i=src.indexOf(a),j=src.indexOf(b,i+a.length);assert(i>=0&&j>i);return src.slice(i,j);}
const geometry=JSON.parse(cut(s,'const geometry=',';\n').slice('const geometry='.length));
const type='afn_gece_yirticisi',name=' function drawFrame(ctx, type, state, frame';
const shared=[cut(s,'function afpDrawAtlasUnit(','\nfunction '),cut(s,'function af320PrepareHudOffsets(','\n/* v263 HUD:'),cut(s,'function af320DrawHud(','\n// v3.20:'),cut(s,'function afp297ShowHealth(','\n// Only tuck')].join('\n');
function sequence(src,{W,lane,team,px,fallback,healthy,prepared}){
 const draws=[],fills=[],ctx={globalAlpha:1};for(const k of ['save','restore','translate','scale','transform','drawImage','beginPath','ellipse','fill'])ctx[k]=(...a)=>{if(k==='drawImage')draws.push(a.slice(1));};ctx.fillRect=(...a)=>fills.push(a);
 let t=0,frame=0,paw=0;const u={heroType:type,team,lane,hp:healthy?100:60,maxHp:100,isRoster:true};const R={cls:'hero',blue:team==='ally'},C={hpW:44,hpH:7,gap:4};const x=W/2,y=190+lane*42;
 const box={geometry,ctx,W,H:360,elapsed:0,playing:true,performance:{now:()=>t},window:{AFNewMinions:{draw:(...a)=>box.drawFrame(ctx,type,'walk',frame,x,y,px,team,1,false,0,null,null,paw,0)}},get:()=>({naturalWidth:fallback?960:1920,naturalHeight:fallback?480:960}),ready:()=>true,hdUse:()=>null,scaleFor:(m,px)=>px*Math.min(1/m.height,1.65/m.width),af317ModeCaptionCover:()=>{},af320HudOffsets:new WeakMap(),af378HudNoText:new WeakSet(),af382HudHidden:new WeakSet(),af382HudDense:false,af303HudState:new WeakMap(),af303HudX:new WeakMap(),af303HudBarY:new WeakMap(),af303HudSeq:0,af303HudLastT:0,af321Heals:[],af323Shots:[],af321Flashes:[],afV320HealthRects:[],af310ShadowCaptions:[],af317QuietMinion:()=>true,af382BarGrad:()=>null};vm.createContext(box);vm.runInContext(cut(src,name,'\n// A02 sprite-only route.')+'\n'+shared,box);
 const trace=[];for(let i=0;i<32;i++){frame=i%8;paw=i;t=i*100;box.elapsed=t/1000;draws.length=0;fills.length=0;box.afV320HealthRects.length=0;
 assert(box.afpDrawAtlasUnit(u,R,C,x,y,px,1));if(prepared)box.af320PrepareHudOffsets([u]);box.af320DrawHud(u);assert.equal(u.hp,healthy?100:60);trace.push(JSON.parse(JSON.stringify({top:u._vis.top,muzzle:[u._vis.muzzleX,u._vis.muzzleY],draws,rects:box.afV320HealthRects,fills})));}
 return trace;
}
let sequences=0,frames=0,fixed=0,equal=0,maxOld=0,maxNew=0,oldRange=0,newRange=0;
for(const W of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const px of [40,55,80])for(const fallback of [false,true])for(const healthy of [false,true])for(const prepared of [false,true]){
 const p={W,lane,team,px,fallback,healthy,prepared},a=sequence(s,p),b=sequence(c,p);sequences++;
 const expected=(183-67)/3*px/41;
 for(let i=0;i<32;i++){frames++;assert.deepEqual(a[i].draws,b[i].draws);assert.deepEqual(a[i].muzzle,b[i].muzzle);if(fallback){assert.deepEqual(a[i],b[i]);equal++;continue;}
 assert(Math.abs(b[i].top-expected)<1e-9);maxOld=Math.max(maxOld,Math.abs(a[i].top-expected));maxNew=Math.max(maxNew,Math.abs(b[i].top-expected));fixed++;
 if(healthy){assert.equal(a[i].rects.length,0);assert.equal(b[i].rects.length,0);}else{assert.equal(b[i].rects.length,1);assert.equal(a[i].rects.length,1);assert.equal(a[i].rects[0].r,b[i].rects[0].r);assert.equal(a[i].rects[0].l,b[i].rects[0].l);assert.equal(a[i].rects[0].b-a[i].rects[0].t,7);assert.equal(b[i].rects[0].b-b[i].rects[0].t,7);assert(Math.abs(b[i].rects[0].t-(190+lane*42-expected-7-4))<1e-9);}}
 if(!fallback&&!healthy){const range=z=>Math.max(...z.map(r=>r.rects[0].t))-Math.min(...z.map(r=>r.rects[0].t));oldRange=Math.max(oldRange,range(a));newRange=Math.max(newRange,range(b));}
}
assert(oldRange>0&&newRange<1e-9);const scripts=[...c.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script\s*>/gi)].filter(m=>m[1].includes(fix));assert.equal(scripts.length,1);new vm.Script(scripts[0][1]);
if(process.argv[3])fs.writeFileSync(process.argv[3],c,{flag:'wx'});
console.log(JSON.stringify({sequences,frames,fixed,equal,maxOld,maxNew,oldRange,newRange,candidateSHA:CAND,scope:'actual drawFrame, afpDrawAtlasUnit, af320PrepareHudOffsets, af320DrawHud; fixed fixture coordinates/Canvas spy; no raster or natural match'}));
