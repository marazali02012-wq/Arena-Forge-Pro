'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const pair=process.argv[2];
const raw=fs.readFileSync(pair),sha=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(sha(raw),'a9e6c065469e238e35904b0bcff50727b94e78cf9bf7dd4eb3923e36e94f9bd8');
function cut(x,y){const i=raw.indexOf(x),j=raw.indexOf(y,i+x.length);a(i>=0&&j>i,x);return raw.subarray(i,j).toString('utf8');}
const vars=cut('const AFP298_IMG = [];','function afp298Img(');
const setup=cut('const AFP298_META =','const AFP298_IMG');
const sheetFx=cut('function afp298Emit(u, c, when) {','/* Lav Golemi:');
const emitter=cut('function af285Emit(k,u,o){','/* ---- yetenek akışı');
const dispatch=cut('  for(const f of af285Fx){\n    const p=(elapsed-f.t0)/f.life;','  for(const render of afBulkFx4Draws)');
const edits=[
 ['const AFP298_BODYFX = new WeakMap();','const AFP298_BODYFX = new WeakMap(), afM57SheetOwner = new WeakMap();'],
 ["    if(e.at==='body')AFP298_BODYFX.set(u,f);","    if(e.at==='body'){AFP298_BODYFX.set(u,f);if(u.heroType==='afn_sedef_pervane'&&e.s===31)afM57SheetOwner.set(f,u);}"],
 ["  const im = afp298Img(e.s); if (!im) return;",`  if(f.card==='afn_sedef_pervane'&&e.s===31){
    const u=afM57SheetOwner.get(f);
    if(u&&(AFP298_BODYFX.get(u)!==f||!units.includes(u)||u.hp<=0||u._afBattleGhost||u._afp177CaptiveBy||
       afp179IsBuried(u)||af264Buried(u)||af264Hidden(u)||u.lane!==f.lane||u.team!==f.team))return;
  }
  const im = afp298Img(e.s); if (!im) return;`]
];
const existing=vars+setup+sheetFx;
let trio=existing;
for(const [x,y] of edits){
 a.equal(existing.split(x).length,2);a.equal(raw.indexOf(x,raw.indexOf(x)+1),-1);
 trio=trio.replace(x,()=>y);
}
let reverse=trio;for(const [x,y] of edits.slice().reverse())reverse=reverse.replace(y,()=>x);
a.equal(reverse,existing);
const master=fs.readFileSync(process.argv[3]);
a.equal(sha(master),'f9304ffda349797e7e4f3d14b6b972f0ec4e399e1de7431eb626af7f4cd6ca05');
function fromMaster(x,y){const i=master.indexOf(x),j=master.indexOf(y,i+x.length);a(i>=0&&j>i);return master.subarray(i,j).toString();}
const actual=fromMaster('const AFP298_IMG = [];','function afp298Img(')+fromMaster('const AFP298_META =','const AFP298_IMG')+fromMaster('function afp298Emit(u, c, when) {','/* Lav Golemi:');
a.equal(trio,actual);
trio=actual;
const P41="if(u.heroType==='af37_ates_buyucusu'&&e.s===4&&when==='impact'){const ring=afM41RingByCast.get(c);if(ring)afM41RingBySheet.set(f,ring);}";
const P56="if(u.heroType==='afn_mantar_davulcusu'&&e.s===34&&when==='impact'&&!afM56TempoReceipt.has(c))continue;";
a.equal(existing.split(P41).length,2);a.equal(existing.split(P56).length,2);
a(existing.indexOf(P56)<existing.indexOf('    afp298Img(e.s);'));a(existing.indexOf(P41)<existing.indexOf(edits[1][0]));
function run(source,O){
 const {side,lane,width,state,pass}=O,foe=side==='ally'?'enemy':'ally';
 const mk=(id,uid,team=side)=>({heroType:id,uid,team,lane:(lane+1)%3,x:.7,hp:100});
 const m41=mk('af37_ates_buyucusu',1),m56=mk('afn_mantar_davulcusu',2),m57=mk('afn_sedef_pervane',3);
 const target=mk('target',4,foe);const units=[m41,m56,m57,target];
 const casts=[{x:.42,lane,t:target,data:{}},{x:.45,lane,data:{launchX:.27}},{x:.74,lane:(lane+1)%3,data:{}}];
 const sheets=new Map([4,31,34].map(i=>[i,{i,naturalWidth:256,naturalHeight:256}]));
 const draws=[],requests=[];
 const ctx={save(){},restore(){},translate(...x){draws.push(['translate',...x]);},scale(...x){draws.push(['scale',...x]);},drawImage(im,...x){draws.push(['image',im.i,...x]);}};
 const E={ctx,units,elapsed:1,AF285_VFX:{},AF285_DEFS:{af37_ates_buyucusu:{},afn_mantar_davulcusu:{},afn_sedef_pervane:{}},
 af285Fx:[],af285FxSeq:0,LOW_POWER_DEVICE:false,
 afM41RingByCast:new WeakMap([[casts[0],{x:.41,lane}]]),afM41RingBySheet:new WeakMap(),afM56TempoReceipt:new WeakSet(pass?[casts[1]]:[]),
 afA09GlyphFX:new WeakMap(),af285At:(l,x)=>({x:x*width,y:120+50*l+x*.4,px:30+5*l}),
 afp298Img:i=>{requests.push(i);return sheets.get(i)||null;},
 af264Buried:u=>!!u.buried,afp179IsBuried:u=>!!u.lavaBuried,af264Hidden:u=>!!u.hidden};
 const api=vm.runInNewContext(emitter+'\n'+source+`\n({afp298Emit,af285NetFx,af285ApplyNetFx, draw(){${dispatch}}})`,E);
 api.afp298Emit(m41,casts[0],'impact');api.afp298Emit(m56,casts[1],'impact');api.afp298Emit(m57,casts[2],'cast');
 a.deepEqual(requests,pass?[4,34,31]:[4,31]);
 const wireBefore=JSON.stringify(api.af285NetFx());
 const oldBody=E.af285Fx.find(f=>f.a===31);
 a(oldBody);a.equal(E.af285Fx.some(f=>f.a===34),pass);
 const ring=E.af285Fx.find(f=>f.a===4);a.equal(ring.lane,m41.lane);a.equal(ring.x0,target.x); // local draw, not wire, relocated
 const tempo=E.af285Fx.find(f=>f.a===34);
 if(pass){a.equal(tempo.lane,lane);a.equal(tempo.x0,.27);}
 if(state==='dead')m57.hp=0;
 if(state==='lane')m57.lane=lane;
 if(state==='team')m57.team=foe;
 if(state==='ghost')m57._afBattleGhost=true;
 if(state==='captive')m57._afp177CaptiveBy=target;
 if(state==='buried')m57.buried=true;
 if(state==='hidden')m57.hidden=true;
 if(state==='removed')units.splice(units.indexOf(m57),1);
 if(state==='superseded'){E.elapsed=1.01;api.afp298Emit(m57,casts[2],'cast');a.equal(E.af285Fx.filter(f=>f.a===31).length,2);}
 if(state==='detached'){E.elapsed=1.02;api.af285ApplyNetFx(JSON.parse(wireBefore));}
 E.elapsed=1.12;draws.length=0;requests.length=0;api.draw();
 const ordinary={commands:draws.map(v=>[...v]),requested:[...requests],wireBefore,net:JSON.stringify(api.af285NetFx())};
 if(state!=='detached'){
  a.equal(draws[0][0],'translate');a.equal(draws[0][1],.41*width);
  const row=draws.find(f=>f[0]==='image'&&f[1]===4),w=(30+5*lane)*2;
  const meta=JSON.parse(setup.slice(setup.indexOf('['),setup.indexOf('];')+1))[4];
  a.equal(row[8],w);a(Math.abs(row[7]-(120+50*lane+.41*.4+(30+5*lane)*.06-meta.bot*w))<1e-10);
  if(pass){const t=draws.findIndex(f=>f[0]==='image'&&f[1]===34);a(t>=1);a.equal(draws[t-1][1],.27*width);}
 }
 E.elapsed=3;draws.length=0;requests.length=0;api.draw();a.equal(draws.length,0);a.equal(requests.length,0);
 return ordinary;
}
function group(items){const out=[];let q=[];for(const row of items){q.push(row);if(row[0]==='image'){out.push(q);q=[];}}a.equal(q.length,0);return out;}
let cases=0,unchanged=0,removed=0;
for(const side of ['ally','enemy'])for(const lane of [0,1,2])for(const width of [740,800])for(const pass of [false,true])for(const state of ['valid','detached','dead','lane','team','ghost','captive','buried','hidden','removed','superseded']){
 const o={side,lane,width,pass,state},x=run(existing,o),y=run(trio,o);
 a.equal(x.wireBefore,y.wireBefore);a.equal(x.net,y.net);
 const X=group(x.commands),Y=group(y.commands);
 if(['valid','detached'].includes(state)){a.deepEqual(X,Y);a.deepEqual(x.requested,y.requested);unchanged++;}
 else {
  const drop=X.findIndex(rows=>rows.at(-1)[1]===31);a(drop>=0);
  X.splice(drop,1);const requests=x.requested.slice();requests.splice(requests.indexOf(31),1);
  a.deepEqual(X,Y);a.deepEqual(requests,y.requested);removed++;
 }
 cases++;
}
const digest=crypto.createHash('sha256');let cursor=0,delta=0;
const locations=edits.map(([x,y])=>({pos:raw.indexOf(x),x:Buffer.from(x),y:Buffer.from(y)})).sort((a,b)=>a.pos-b.pos);
for(const {pos,x,y} of locations){a(pos>=cursor);digest.update(raw.subarray(cursor,pos));digest.update(y);cursor=pos+x.length;delta+=y.length-x.length;}
digest.update(raw.subarray(cursor));const expectedFullTrio=digest.digest('hex');
console.log(JSON.stringify({cases,unchanged,removedOnlyInvalidM57:removed,pair:sha(raw),expectedFullTrio,expectedFullSize:raw.length+delta,privateExtract:sha(existing),trioExtract:sha(trio),reversedExtract:sha(reverse),
scope:'Existing private pair read only; replacement composition and reverse only on AFP298 extract, actual emitter+dispatcher with synthetic receipts, Image/Canvas/clock fixtures; no full copy, rerender, game, network or remote changes.'},null,2));
