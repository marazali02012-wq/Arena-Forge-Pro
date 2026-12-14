'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const pins=['a4d3fb835237d311c18c8217315b94c4d9094bcd0feb4baf375b230c0972ee1c','a1f859a00693697463e48dfec002fa7b6a09c864d8a190cbbd4c886d035d7bdf'];
function load(p,i){const b=fs.readFileSync(p);a.equal(sha(b),pins[i]);const s=b.toString();const cut=(x,y,tail=0)=>{let i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j+tail)};
 const receive='function receive(snapshot,sequence){'+cut('applyOnlineSnapshot:function(snapshot,sequence){','    af317PresentMinionDamage(ctx,').slice('applyOnlineSnapshot:function(snapshot,sequence){'.length)+'\n ctx.lastAppliedSnapshot=seq;return true;}';
 const bounds=s.match(/const afA13Bounds=(\[.*?\]),afA13State/)[1];
 const fl=s.match(/const afFL3E=\{[^}]+\};/)[0]+cut('function afFL3(','\n');
 return new vm.Script('const afA13Bounds='+bounds+';const afA13State=new WeakMap(),afA13ReleaseGait=new WeakMap(),afM06PeerLand=new WeakMap();\n'+fl+'\n'+cut('function afA13Draw(','\n}',2)+'\n'+receive+'\n({draw:afA13Draw,receive,st:afA13State,receipt:afA13ReleaseGait})');}
const scripts=pins.map((_,i)=>load(process.argv[i+2],i));
const ID='af37_iskelet_savasci', plain=x=>JSON.parse(JSON.stringify(x));
function run(script,w,lane,team,mode){const dir=team==='ally'?1:-1;let last,paint;const context={active:true,authority:false,matchId:'QA',lastAppliedSnapshot:0};const E={units:[],elapsed:1,window:{__AFPOnlineContext:context,__A13Audit:{set:(u,v)=>last=plain(v)}},AF264:{poison:'poison'},afA1314ContextRepaint:false,afA13Sprite:{complete:true,naturalWidth:1024},af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Mode:'2d',af321Scale:()=>1,af285PoseOf:()=>null,laneX:x=>w*x,ctx:{globalAlpha:1,save(){},restore(){},translate(){},scale(){},drawImage(im,...args){paint=args}}};const api=script.runInNewContext(E);
 const u={uid:1,heroType:ID,team,lane,x:.5-dir*.05,hp:100,maxHp:100,facingDir:dir,attackPeriod:1},v={uid:2,heroType:'captor',team:team==='ally'?'enemy':'ally',lane,x:.5,hp:100,maxHp:100,facingDir:-dir};E.units=[u,v];
 const draw=(actor=u,x=actor.x*w)=>{last=null;paint=null;api.draw(actor,{kind:ID},{},x,100+lane*20,80,1);return {key:last?.key,frame:last?.frame,paint,gait:api.st.get(actor)?.gait??null}};
 draw(); E.elapsed=1.05;u.x+=dir*4/w;const walk=draw();a.equal(walk.key,'walk');
 if(mode!=='uncaptured'){u._afp177CaptiveBy=v;if(mode!=='nonreciprocal')v._afp177Held=u;u._afp177CaptiveUntil=3;u.af291Captor=2;}
 const wire=(actor,over={})=>({uid:actor.uid,type:actor.heroType,team:actor.team==='ally'?'enemy':'ally',lane:actor.lane,x:1-actor.x,hp:actor.hp,maxHp:actor.maxHp,speed:.1,facingDir:-actor.facingDir,af291Captor:0,_afp177CaptiveUntil:0,...over});
 let up=wire(u,{x:1-(u.x+dir*.025)}),vp=wire(v);if(mode==='ongoing'){up.af291Captor=2;up._afp177CaptiveUntil=3}if(mode==='dead')up.hp=0;if(mode==='identity')up.type='other';if(mode==='lane')up.lane=(lane+1)%3;if(mode==='reverse-order'){}if(mode==='stale')context.lastAppliedSnapshot=1;if(mode==='authority')context.authority=true;
 E.elapsed=1.1;const snapshot={matchId:'QA',snapshotSeq:1,elapsed:1.1,units:mode==='reverse-order'?[vp,up]:[up,vp]};
 const accepted=api.receive(snapshot,1);if(mode==='stale'||mode==='authority'){a.equal(accepted,false);return {accepted,receipt:!!api.receipt.get(u),before:walk};}a.equal(accepted,true);
 let actor=E.units.find(x=>x.uid===1);const receipt=!!api.receipt.get(actor);const mechanics=E.units.map(x=>[x.uid,x.heroType,x.team,x.lane,x.x,x.hp,x._afp177CaptiveBy?.uid??0,x._afp177Held?.uid??0]);
 if(mode==='ongoing'||mode==='dead'||mode==='identity')return {accepted,receipt,mechanics};
 if(mode==='delayed-motion'){E.elapsed=1.15;actor.x+=dir*4/w;}
 if(mode==='hurt')actor.hp=80;
 if(mode==='attack')actor._afA13ContactAt=E.elapsed;
 const first=draw(actor),second=draw(actor),consumed=!api.receipt.get(actor);E.elapsed+=.05;actor.x+=dir*4/w;const next=draw(actor);
 return {accepted,receipt,mechanics,first,second,next,consumed};}
let cases=0,correct=0,controls=0;const modes=['release','reverse-order','delayed-motion','hurt','attack','ongoing','dead','identity','lane','uncaptured','nonreciprocal','stale','authority'];
for(const w of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const mode of modes){const [old,n]=scripts.map(s=>run(s,w,lane,team,mode));a.equal(n.accepted,old.accepted);a.deepEqual(n.mechanics&&plain(n.mechanics),old.mechanics&&plain(old.mechanics));a.equal(old.receipt,false);
 const yes=['release','reverse-order','delayed-motion','hurt','attack','lane'].includes(mode);a.equal(n.receipt,yes,mode);
 if(yes){a(n.consumed);if(['release','reverse-order'].includes(mode)){a.equal(old.first.key,'walk');a.equal(n.first.key,'idle');a.deepEqual(n.first,n.second);correct++;}else if(mode==='delayed-motion'){a.equal(n.first.key,'walk');a.equal(n.next.key,'walk');controls++;}else {a.equal(n.first.key,mode==='hurt'?'hurt':mode==='attack'?'normal':'idle');controls++;}}
 else{a.deepEqual(plain(n),plain(old));controls++;}cases++;}
console.log(JSON.stringify({cases,correct,controls,scope:'actual snapshot unit reconciliation and A13 renderer + FL3, mock Canvas draw commands, no natural match or real network'}));
