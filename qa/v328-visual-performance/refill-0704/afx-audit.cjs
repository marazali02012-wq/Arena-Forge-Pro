'use strict';
const fs=require('node:fs'),a=require('node:assert/strict'),vm=require('node:vm'),crypto=require('node:crypto');
const {patch}=require('../afx-alias-cache.cjs');
const raw=fs.readFileSync(process.argv[2]);
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
const src=raw.toString('utf8');const assets=src.match(/<script\b[^>]*id="afxAssets"[^>]*>([\s\S]+?)<\/script>/)[1];
const pack=JSON.parse(assets).sheets;
const spells=Object.keys(pack).filter(k=>k.startsWith('afnew_'));a.equal(spells.length,25);
const alias=Object.entries(pack).filter(([,d])=>d.src.startsWith('@')).map(([id,d])=>[id,d.src.slice(1)]);
a.equal(alias.length,4);
for(const [one,two] of alias){for(const k of ['fw','fh','n'])a.equal(pack[one][k],pack[two][k]);a.notEqual(pack[one].dur,pack[two].dur);}
function fragment(s){const i=s.indexOf('const AFX=(function(){'),j=s.indexOf('\n})();',i);return s.slice(i,j+6);}
function guard(s) {
 const before=fragment(s);
 const after=before.replace('   pending=pending.filter(p=>{','   if(pending.length)pending=pending.filter(p=>{').replace('   active=active.filter(e=>{','   if(active.length)active=active.filter(e=>{');
 a.notEqual(after,before);a.equal(after.replaceAll('if(pending.length)pending=','pending=').replaceAll('if(active.length)active=','active='),before);
 return s.replace(before,()=>after);
}
function create(s){
 const images=[],draw=[];let time=0;
 class Image{
  constructor(){images.push(this);this.naturalWidth=0;this.naturalHeight=0;this.complete=false;}
  load(){this.complete=true;this.naturalWidth=768;this.naturalHeight=96;this.onload?.();}
  fail(){this.complete=true;this.onerror?.();}
 }
 const ctx={globalAlpha:1,globalCompositeOperation:'source-over',
 save(){this.prev=[this.globalAlpha,this.globalCompositeOperation];}, restore(){[this.globalAlpha,this.globalCompositeOperation]=this.prev;},
 translate(x,y){draw.push(['translate',x,y]);},scale(...v){draw.push(['scale',...v]);},
 drawImage(im,...coords){draw.push(['image',sha(im.src),this.globalAlpha,this.globalCompositeOperation,...coords]);}};
 const params={Image,window:{},document:{getElementById:()=>({textContent:assets})},elapsed:0,playing:false,ctx,LOW_POWER_DEVICE:false,af328FxScale:()=>1,laneX:x=>x*800,laneY:(l,x)=>l*60+x/100,afV310ChainVisible:u=>u.visible,units:[]};
 const injected=fragment(s).replace('return {warmCore:', 'return {sheet,emit,peek:()=>({active:active.map(e=>e.key),pending:pending.map(p=>p.key)}),warmCore:');
 const sandbox=vm.createContext(params);vm.runInContext("let filters=0;const f=Array.prototype.filter;Array.prototype.filter=function(cb){filters++;return f.call(this,cb);};",sandbox);
 const api=vm.runInContext(injected.replace('const AFX=',''),sandbox);
 return {api,images,draw,filterCount:()=>vm.runInContext('filters',sandbox),time:t=>{params.elapsed=t;}};
}
const cache=patch(raw).toString('utf8'),race=[];
for(const pair of alias)for(const order of [pair,[...pair].reverse()])for(const outcome of ['fail-then-later-request','fail-while-both-wait']){
 function run(s){const e=create(s),x=e.api.sheet(order[0]);
 const y=outcome==='fail-while-both-wait'?e.api.sheet(order[1]):null;e.images[0].fail();
 const other=y||e.api.sheet(order[1]);if(e.images[1])e.images[1].load();
 return {first:[x.ok,x.bad],other:[other.ok,other.bad],images:e.images.length,otherPreview:e.api.ready(order[1].slice(6))};}
 const stock=run(src),candidate=run(cache);
 a.deepEqual(stock.other,[true,false]);a.deepEqual(candidate.other,[false,true]);race.push({order,outcome,stock,candidate});
}
function exercise(s,n, keys=spells){
 const e=create(s),states=[];
 const sample=t=>{e.time(t);e.api.draw();states.push(JSON.stringify(e.api.peek()));};
 for(let i=0;i<10;i++)sample(0);
 for(let i=0;i<keys.length;i++){
   const k=keys[i];e.api.emit(k,10.125+i,20+i,47.5,{duration:.2+i*.02,anchorY:.76,alpha:.71,flip:i%2===0,sweep:i%4===0?.5:null,lane:i%3,lift:14,chainOwner:i%7===0?{visible:true}:null});
 }
 for(let i=0;i<e.images.length;i++)if(i%3===n%3)e.images[i].load();else if(i%3===(n+1)%3)e.images[i].fail();
 sample(.03);sample(.12);for(const im of e.images)if(!im.complete)im.load();sample(.19);sample(.25);sample(.32);sample(.55);sample(.78);sample(1.3);
 e.time(1.35);e.api.clear();sample(1.35);
 return {states,draw:e.draw,filters:e.filterCount()};
}
const candidate=guard(src);
const cases=[];
for(let i=0;i<3;i++)for(const order of [spells,[...spells].reverse(),alias.flat()]){
 const stock=exercise(src,i,order),p=exercise(candidate,i,order);
 a.deepEqual(p.states,stock.states);a.deepEqual(p.draw,stock.draw);a(p.filters<stock.filters);
 cases.push({effects:order.length,paintCommands:stock.draw.length,stockFilterCalls:stock.filters,guardFilterCalls:p.filters});
}
if(process.argv.includes('--write-candidate'))fs.writeFileSync('private-r4-afx-empty-guard.html',candidate,{flag:'wx',mode:0o600});
console.log(JSON.stringify({source:sha(raw),literalAliasPairs:alias,activeSpells:spells,raceCases:race,emptyGuard:{cases,outputSha:sha(candidate),scope:'Exact AFX closure; injected enqueue fixture, mock Image/Canvas command stream. No browser rendering, perf or memory measurement.'}},null,2));
