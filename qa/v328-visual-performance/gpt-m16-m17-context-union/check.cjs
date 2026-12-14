'use strict';
const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),sha=b=>require('node:crypto').createHash('sha256').update(b).digest('hex');
const files=process.argv.slice(2),raw=files.map(p=>fs.readFileSync(p));
a.deepEqual(raw.map(sha),['4f9539d01daa7c4677de4b3acbdd00076fd63fffda1a4effef8790027052d7f6','8aebbf54fcb4c9e02d9d7ea8cfa05b1a3de7b2997a4c4b5ad87f266ecb862250']);
function extract(b,k){const s=b.toString();const cut=(x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)};const fn=n=>cut('function '+n+'(','\n}')+'\n}';const fl=cut('const afFL3E=','/* CLAUDE-WK2:');const event=cut('let battlefieldCacheCanvas=null','/* v3.19 FULL VISUAL REBUILD');return new vm.Script([fl,event,fn('resize'),fn('afA'+k+'Draw')].join('\n'));}
const compiled=raw.map(b=>[13,14].map(k=>extract(b,k)));
function fixture(script,k,w,l,d){let paints=[],info,transforms=[],calls=0,events={},xoff=0,yoff=0,px=48,throwNext=false;const u={x:.45,lane:l,hp:100,facingDir:d,team:d===1?'ally':'enemy'};const noop=()=>{};
const c={window:{__AFPBattleSceneFrameReady:true,['__A'+k+'Audit']:{set:(u,r)=>info=r}},ctx:{globalAlpha:1,save:noop,restore:noop,translate(...q){paints.push(['translate',...q])},scale(...q){paints.push(['scale',...q])},drawImage(im,...q){paints.push(['image',...q])},setTransform(...q){transforms.push(q)}},canvas:{width:w,height:360,style:{},addEventListener(n,f){events[n]=f}},stage:{clientWidth:w,clientHeight:360},W:w,H:360,DPR:1,elapsed:1,playing:true,battlePaused:false,AF321:{preferredDPR:()=>1,queueLength:()=>0},af324UpdateMovePacing:noop,updateLaneMetrics:noop,af321Ready:()=>({meta:{base:263,b:{y:0}}}),af321Scale:()=>.25,af321Mode:'2d',af285PoseOf:u=>u.pose,AF285_WIND:1,AF285_CAST:2,af321Heals:[],['afA'+k+'Sprite']:{complete:true,naturalWidth:1536},['afA'+k+'State']:new WeakMap(),['afA'+k+'Bounds']:Array.from({length:32},()=>[0,20,180,230])};
const snap=()=>({key:info?.key,frame:info?.frame,paint:paints.slice(),gait:c['afA'+k+'State'].get(u)?.gait});
function render(){paints=[];info=null;if(throwNext){throwNext=false;throw Error('fixture');}if(u.hp>0)c['afA'+k+'Draw'](u,{kind:'fixture',cls:'fixture'},{},u.x*c.W+xoff,100+u.lane*50+yoff,px,0);return snap()}
c.draw=dt=>{a.equal(dt,0);calls++;return render()};vm.createContext(c);script.runInContext(c);
return {u,c,events,render,snap,draw(t,dx=0){c.elapsed=t;u.x+=d*dx/c.W;return render()},offset(x,y,p){xoff=x;yoff=y;px=p},fail(){throwNext=true},restore(){events.contextrestored();return snap()},resize(n){c.stage.clientWidth=n;c.resize();return snap()},get calls(){return calls}};}
let cases=0,fix=0,controls=0,failed=[];const modes=['restore','restore-twice','stun','hurt','normal','guard','turn','lane','dead','shift-x','shift-y','shift-scale','ordinary-same','ordinary-alt','resize','exception','paused','stopped','not-ready','normal-cancel','guard-cancel'];
for(const k of [13,14])for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])for(const mode of modes){
 if(k===13&&['guard','guard-cancel'].includes(mode))continue;
 const results=compiled.map(s=>{const f=fixture(s[k-13],k,w,l,d);f.draw(1);const first=f.draw(1.05,4);a.equal(first.key,'walk');let curr;
 switch(mode){case 'stun':f.u.stunUntil=1.3;break;case 'hurt':f.u.hp=80;break;case 'normal':f.u['_afA'+k+'ContactAt']=1.05;break;case 'guard':f.u.pose={s:2,p:.6};break;case 'turn':f.u.facingDir=-d;break;case 'lane':f.u.lane=(l+1)%3;break;case 'dead':f.u.hp=0;break;case 'shift-x':f.offset(3,0,48);break;case 'shift-y':f.offset(0,4,48);break;case 'shift-scale':f.offset(0,0,60);break;case 'ordinary-alt':f.offset(3,0,48);break;case 'not-ready':f.c.window.__AFPBattleSceneFrameReady=false;break;case 'paused':f.c.battlePaused=true;break;case 'stopped':f.c.playing=false;break;case 'normal-cancel':f.u['_afA'+k+'ContactAt']=1.05;a.equal(f.render().key,'normal');delete f.u['_afA'+k+'ContactAt'];break;case 'guard-cancel':f.u.pose={s:2,p:.6};a.equal(f.render().key,'guard');delete f.u.pose;break;}
 if(mode==='exception'){f.fail();a.throws(()=>f.restore(),/fixture/);a.equal(vm.runInContext('typeof afA1314ContextRepaint===\"undefined\"||!afA1314ContextRepaint',f.c),true);curr=f.render();}
 else if(mode==='resize')curr=f.resize(w===740?800:740);
 else if(mode.startsWith('ordinary'))curr=f.render();
 else {curr=f.restore();if(mode==='restore-twice')a.deepEqual(f.restore(),curr)}
 const calls=f.calls;
 let returned=null;
 if(['shift-x','shift-y','shift-scale'].includes(mode)){f.offset(0,0,48);returned=f.restore();}
if(['not-ready','stopped'].includes(mode))a.equal(calls,0);
 f.offset(0,0,48);const after=f.draw(1.1,3);return {first,curr,after,calls,returned};});
 const [o,n]=results; a.deepEqual(n.first,o.first);a.equal(n.calls,o.calls);
 if(['stun','shift-x','shift-y','shift-scale','normal-cancel','guard-cancel'].includes(mode)){
  a.equal(n.curr.key,'idle',JSON.stringify({mode,k,w,l,d}));if(o.curr.key!==n.curr.key)fix++;
  // After a projection-only restore, next canonical gait must not change relative to stock.
  if(mode.startsWith('shift-')){a.deepEqual(n.returned,n.first,'canonical restore after temporary projection');if(JSON.stringify(n.after)!==JSON.stringify(o.after))failed.push({mode,k,w,l,d,old:o.after,new:n.after});}
 }else {a.deepEqual(n,o,JSON.stringify({mode,k,w,l,d}));controls++;}
 cases++;
}
console.log(JSON.stringify({cases,fix,controls,projectionFailures:failed.length,samples:failed.slice(0,2)}));if(failed.length)process.exitCode=2;
