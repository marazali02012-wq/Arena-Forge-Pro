'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const fixture=`
let elapsed=1,units=[],marks=[],W;
const ctx={globalAlpha:1,save(){},restore(){},beginPath(){},moveTo(...xy){marks.push(xy)},lineTo(){},closePath(){},fill(){}};
const AF264={assassin:'stealth',earth:'earth'},af264Type=u=>u.heroType,afp179IsBuried=u=>!!u.buried;
const playing=true;
const af285Lite=()=>false,af285Busy=()=>false,laneX=x=>W*x,laneY=l=>100+l*45,af320PxFor=()=>40;
const af285ValidTarget=(u,t,r)=>units.includes(t)&&u.team!==t.team&&t.lane===u.lane&&t.hp>0&&Math.abs(u.x-t.x)<=r;
const af285Pushable=u=>af264Targetable(u),af285Dmg=(u,t,n)=>{const before=t.hp;t.hp=Math.max(0,before-n);return before-t.hp;};
const afM58Hit=()=>{},afM58Hold=()=>{},af330Uid=u=>u.uid,af285Emit=()=>{},af285LibEmit=()=>{},afM58Kind='afn_gece_yirticisi';
function run(w,l,d,mode){
 W=w;elapsed=1;
 afM55Winds=new WeakMap();afM55Marks=new WeakMap();afM50Flights=new WeakMap();afM50Tempo=new WeakMap();afM50Slow=new WeakMap();
 const team=d===1?'ally':'enemy',victimTeam=team==='ally'?'enemy':'ally';
 const mk=(uid,t,x)=>({uid,team:t,lane:l,x,hp:100,maxHp:100,_vis:{x:laneX(x),y:laneY(l),px:40}});
 const caster=mk(1,team,.5), target=mk(2,victimTeam,.5+d*.075), friend=mk(3,team,.5+d*.03), alternate=mk(4,victimTeam,.5+d*.076);
 const eater={...mk(5,team,target.x-d*.035),heroType:afM58Kind,atk:50,maxHp:120};
 units=[alternate,caster,target,friend,eater];
 const f={team,lane:l,x0:target.x},bond={t:target,done:true};
 target.slowUntil=1.9;target.stunUntil=1.25;friend._af267Tempo=.78;friend._af267TempoUntil=2;
 afM55Mark(target,.9,true);afM50WaveMark(target,0,true);afM50WaveMark(friend,0,false);
 function snap(){
  marks=[];const m50=afM50Draw(),m50paint=marks.length;
  marks=[];const m55=afM55Draw(),m55paint=marks.length;
  return {m50,m50paint,m55,m55paint,glyph:afA09GlyphLive(f,bond),targetX:target.x,targetHP:target.hp,friendHP:friend.hp};
 }
 elapsed+=.06;const start=snap();
 if(mode==='captured'||mode==='release')af285Bite(eater,target);
 if(mode==='hidden'){target._af285AirUntil=3;friend._af285AirUntil=3;target._vis=friend._vis=null;}
 if(mode==='latch'){target._afp177CaptiveUntil=3;target._vis=null;}
 if(mode==='buried'){target.buried=true;target._vis=null;}
 if(mode==='removed')units=units.filter(v=>v!==target);
 elapsed+=.10;const mid=snap();
 if(mode==='release')afp177Release(eater);
 elapsed+=.10;const post=snap();
 elapsed=2.00001;const beyond=snap();
 return {w,l,d,mode,start,mid,post,beyond,alternateUnchanged:alternate.hp===100&&!alternate.slowUntil};
}
`;
const cs=process.argv.slice(2).map(p=>{const c=vm.createContext({console});vm.runInContext(fixture+fs.readFileSync(p,'utf8'),c);return c;});
const results=[];
for(const w of [740,800])for(const l of [0,1,2])for(const d of [-1,1])for(const mode of ['control','captured','release','hidden','latch','buried','removed']){
 const [stock,six,joined]=cs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${l},${d},'${mode}')`,c))));
 assert(stock.alternateUnchanged&&six.alternateUnchanged&&joined.alternateUnchanged);
 assert.deepEqual(stock.start,joined.start);
 const mark=(r,source)=>r[source].some(q=>q[1]===2), ally=(r)=>r.m50.some(q=>q[1]===3);
 if(mode==='captured'||mode==='release'){
  assert(stock.mid.glyph&&six.mid.glyph&&!joined.mid.glyph);
  assert(mark(stock.mid,'m55')&&!mark(six.mid,'m55')&&!mark(joined.mid,'m55'));
  assert(mark(stock.mid,'m50')&&mark(six.mid,'m50')&&!mark(joined.mid,'m50'));
  assert.equal(joined.mid.targetHP,69);assert.equal(joined.mid.friendHP,100);assert(ally(joined.mid));
  if(mode==='release'){assert(joined.post.glyph&&mark(joined.post,'m50')&&mark(joined.post,'m55'));assert.notEqual(joined.post.targetX,joined.mid.targetX);}
  else assert(!joined.post.glyph&&!mark(joined.post,'m50')&&!mark(joined.post,'m55'));
 }
 if(mode==='hidden'){
  assert.equal(mark(joined.mid,'m50'),d===-1);assert.equal(ally(joined.mid),d===1);
  assert.equal(joined.mid.glyph,six.mid.glyph);assert.equal(mark(joined.mid,'m55'),mark(six.mid,'m55'));
 }
 if(mode==='latch'||mode==='buried'){assert(!mark(joined.mid,'m50'));assert.equal(joined.mid.glyph,six.mid.glyph);}
 if(mode==='removed')assert(!joined.mid.glyph&&!mark(joined.mid,'m55')&&!mark(joined.mid,'m50'));
 if(mode==='control'||mode==='removed')assert.deepEqual(six,joined);
 for(const i of [stock,six,joined])assert(i.beyond.m50.length===0&&i.beyond.m55.length===0);
 results.push({stock,six,joined});
}
console.log(JSON.stringify(results));
