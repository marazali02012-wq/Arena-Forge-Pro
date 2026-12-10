'use strict';
// Source-only test of the exact presentation closure. Engine phases, legal snapshot timings,
// raster, Android WebView and live networking are NOT exercised by this fixture.
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const bytes=fs.readFileSync(process.argv[2]);const sha=crypto.createHash('sha256').update(bytes).digest('hex');
assert.equal(sha,process.argv[3]);
const src=bytes.toString(),prefix='/* G06: use the real Donduran Ok event and standard arrow render. No legacy lines. */',end='/* ===== v2.98 SPRITE YETENEK EFEKTLERİ =====';
assert.equal(src.split(prefix).length,2);
const section=src.slice(src.indexOf(prefix),src.indexOf(end,src.indexOf(prefix)));
const sectionSHA=crypto.createHash('sha256').update(section).digest('hex');
const reports=[];
for (const spec of [
 {label:'valid-pose/repeat',sender:true,vis:true,rig:true,authority:false},
 {label:'missing-sender-world-fallback',sender:false,vis:false,rig:false,authority:false},
 {label:'valid-UID-no-rig',sender:true,vis:true,rig:false,authority:false},
 {label:'valid-UID-not-drawn',sender:true,vis:false,rig:true,authority:false},
 {label:'valid-UID-rig-recovers',sender:true,vis:true,rig:false,authority:false,recover:true},
 {label:'authority-local-visible-no-rig',sender:true,vis:true,rig:false,authority:true},
]) {
 const draws=[],old=[];
 const pose={K:{rig:{wh:'L',hL:[2,3]}},M:{},V:{}};
 const u={uid:41,heroType:'af37_orman_okcu',lane:2,_vis:spec.vis?{x:236,y:207}:null,_af321:spec.rig?pose:null};
 const t={uid:42,heroType:'af37_kilicli_asker',lane:2,_vis:{x:303,y:213}};
 const net={active:true,authority:spec.authority};
 const fx={id:7,a:41,b:42,t0:2,card:u.heroType,lane:2,team:'ally',x0:.3,x1:.4};
 const localVisual=new WeakMap();if(spec.authority)localVisual.set(fx,{u,c:{t}});
 const cx=vm.createContext({
  AF285_VFX:{scout_arrow:(f,p)=>old.push([f.id,p])},
  afG06FrozenArrowVisual:localVisual,afG06MirroredArrows:new WeakMap(),
  window:{__AFPOnlineContext:net},AF321:{BONES:{WP:[1,2]},bonePoint:()=>[234,184]},
  af285At:(lane,x)=>({x:800*(.08+.84*x),y:216,px:42}),
  af285Unit:(id,team)=>id===41&&team==='ally'&&spec.sender?u:id===42&&team==='enemy'?t:null,
  af321DrawShot:(payload,x0,y0,x1,y1,p,scale)=>draws.push({payload,x0,y0,x1,y1,p,scale}),
  laneY:()=>216,af320ChestY:()=>23
 });
 vm.runInContext(section,cx);
 const phase=ctx=>cx.AF285_VFX.scout_arrow(fx,ctx);
 phase(.1);if(spec.recover)u._af321=pose;phase(.35);
 if(spec.label==='valid-pose/repeat'){assert.equal(draws.length,2);assert.equal(draws[0].x0,234);}
 if(spec.label==='missing-sender-world-fallback'){assert.equal(draws.length,2);assert.equal(draws[0].x0,800*(.08+.84*.3));}
 assert.equal(old.length,0);
 reports.push({label:spec.label,draws:draws.length,progress:draws.map(d=>d.p),origin:draws.map(d=>[d.x0,d.y0])});
}
console.log(JSON.stringify({sha,sectionSHA,reports,scope:'isolated exact visual closure; rendering engine not executed'},null,2));
