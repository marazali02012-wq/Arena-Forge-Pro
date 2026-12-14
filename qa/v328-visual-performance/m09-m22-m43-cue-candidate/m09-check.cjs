const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),h=x=>require('crypto').createHash('sha256').update(x).digest('hex'),raw=fs.readFileSync(0);
const base=h(raw);a.equal(base,'9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6');
const cut=(s,e)=>{const i=raw.indexOf(s),j=raw.indexOf(e,i+s.length);a(i>=0&&j>i);return raw.subarray(i,j+e.length).toString()};
function fun(n){const s='function '+n+'(';let i=raw.indexOf(s),e=raw.indexOf('\n',i),l=raw.subarray(i,e).toString();return l.split('{').length===l.split('}').length?l:cut(s,'\n}');}
const old="if(!(u._af285Dizzy>elapsed)||!((u.stunUntil||0)>elapsed))return;";
const next=old.replace('if(','if(u._afp177CaptiveBy||');
const j=raw.indexOf(old);a(j>=0&&j===raw.lastIndexOf(old));
const sha=require('crypto').createHash('sha256').update(raw.subarray(0,j)).update(next).update(raw.subarray(j+old.length)).digest('hex');
const src=[...['af285Dir','af285Pos','af285Hittable','af285Pushable','af285Bite','afp177Release'].map(fun),cut('AF285_DEFS.af37_cuce_savasci={','\n};'),cut('AF285_CUE.dizzy=function(u){','\n};')].join('\n');
const fixture=`
let elapsed=1,W,units=[],paints=0,events=[];
const AF285_CUE={},AF285_DEFS={},afM09HammerContact=new WeakMap(),AF285_WIND=1,AF285_CAST=2;
const af285Emit=(...args)=>events.push(args[0]),af285LibEmit=()=>{},afM58Hit=()=>{},afM58Hold=()=>{},afM58Kind='afn_gece_yirticisi',af330Uid=u=>u.uid,
 af285At=(l,x)=>({x:laneX(x),y:laneY(l),px:50}),laneX=x=>W*x,laneY=l=>110+l*45,af320PxFor=()=>50,
 af264Targetable=u=>u.hp>0&&!u._afp177CaptiveBy,af264Hidden=()=>false,af264Buried=()=>false,afp179IsBuried=()=>false,
 unitAttackRange=()=>.075,af285ValidTarget=(u,v,r)=>v&&v.hp>0&&u.lane===v.lane&&Math.abs(v.x-u.x)<=r,
 af285Front=()=>[],af285Dmg=(u,t,d)=>{t.hp-=d;return d;},af285Stun=(u,t,d)=>{t.stunUntil=elapsed+d;return true;};
const ctx={beginPath(){},moveTo(){},lineTo(){},closePath(){},fill(){paints++;},stroke(){}};
function run(w,d,l,kind){
 W=w;elapsed=1;events=[];const team=d===1?'ally':'enemy',opp=d===1?'enemy':'ally';const u={uid:7,team,lane:l,x:.5,hp:100,atk:20,heroType:'af37_cuce_savasci'};
 const t={uid:11,team:opp,lane:l,x:.5+d*.05,hp:120,maxHp:120},b={uid:9,team,lane:l,x:t.x-d*.04,hp:100,atk:40,heroType:afM58Kind};
 units=[u,t,b];const c={t};AF285_DEFS[u.heroType].impact(u,c);
 if(!afM09HammerContact.has(c))throw Error('missing impact');
 const sample=()=>{t._vis=t._afp177CaptiveBy?null:{x:laneX(t.x),y:laneY(t.lane),px:50};paints=0;AF285_CUE.dizzy(t);return {stars:paints,hp:t.hp,stun:t.stunUntil,held:!!t._afp177CaptiveBy}};
 const pre=sample();elapsed=1.1;
 if(kind!=='never')af285Bite(b,t);
 const mid=sample();
 elapsed=kind==='late'?1.61:1.21;
 if(kind!=='never')afp177Release(b);
 return {pre,mid,post:sample(),events};
}`;
const C=[src,src.replace(old,next)].map(s=>{const c=vm.createContext({});vm.runInContext(fixture+s,c);return c});
let rows=[];
for(const w of [740,800])for(const d of [-1,1])for(const l of [0,1,2])for(const k of ['never','early','late']){
 const [red,green]=C.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`run(${w},${d},${l},'${k}')`,c))));
 a.equal(red.pre.stars,3);a.deepEqual(red.pre,green.pre);a.equal(red.mid.held,k!=='never');a.equal(red.mid.stars,3);a.equal(green.mid.stars,k==='never'?3:0);a.deepEqual(red.mid,{...green.mid,stars:3});
 a.deepEqual(red.post,green.post);a.equal(red.post.stars,k==='late'?0:3);a.deepEqual(red.events,green.events);
 rows.push({w,d,l,k,red,green});
}
console.log(JSON.stringify({base,sha,old,new:next,cases:rows.length,red:rows.filter(r=>r.red.mid.stars!==r.green.mid.stars).length,rows},null,2));
