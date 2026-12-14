'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const b=fs.readFileSync(process.argv[2],'utf8');
const rel=b.slice(b.indexOf('function afp177Release('),b.indexOf('\n}',b.indexOf('function afp177Release('))+2);
const vis=b.match(/^function af264Hidden\([^\n]+/m)[0];
const fixture=fs.readFileSync(process.argv[3],'utf8').split('const fixture=`')[1].split('\n`;')[0]
.replace('af264Buried=()=>false,af264Hidden=()=>false,afp179IsBuried=()=>false','af264Buried=v=>!!v.tunnel,afp179IsBuried=v=>!!v.buried');
const extra=`
const af264Type=u=>u.heroType;
const burst=()=>{};
function probe(w,l,team,m){
 W=w;elapsed=1;af285Fx=[];labels=[];matchStats={allyHealed:0,enemyHealed:0};afM51Glow=new WeakMap();af378InLoop=false;af378Heals=[];
 const u={uid:4,team,lane:l,x:.46,hp:140,heroType:afM51Kind};
 const t={uid:10,team,lane:l,x:.56,hp:20,maxHp:100};
 const stranger={uid:30,team:team==='ally'?'enemy':'ally',lane:l,x:.56,hp:100,_vis:{x:w*.56+30,y:laneY(l),px:100}};
 units=[stranger,t,u];
 const d=AF285_DEFS[afM51Kind], p=d.plan(u);af285Begin(u,d,p);elapsed=u._af285B;af285BeginCast(u,d);const c=u._af285C;
 elapsed=c.hitAt;af285Impact(u,d,c);
 const f=af285Fx.find(q=>q.k==='lib'&&q.b===515);
 t._vis={x:w*t.x+7,y:laneY(l),px:36};
 if(m==='hidden'||m==='hidden-stale'){t._af285AirUntil=elapsed+1;if(team==='enemy'&&m!=='hidden-stale')t._vis=null;}
 if(m==='buried'||m==='buried-stale'){t.tunnel=true;if(m!=='buried-stale')t._vis=null;}
 if(m==='held-latch'){t._afp177CaptiveUntil=elapsed+1;t._vis=null;}
 const eater={x:.65,uid:12,team:stranger.team,lane:l,hp:100,_afp177Held:t};
 if(m==='captured'||m==='release'){t._afp177CaptiveBy=eater;t._afp177CaptiveUntil=elapsed+1;t._vis=null;}
 if(m==='release'){afp177Release(eater);}
 function sample(q){draws=[];AF285_VFX.lib(q,.15);return draws[0]??null;}
 const local=sample(f), wire=af285NetFx().find(q=>q.id===f.id);
 af285ApplyNetFx(JSON.parse(JSON.stringify([wire])));const ff=af285Fx[0];
 const hostile={...stranger,lane:l,x:ff.x0,_vis:{x:w*ff.x0+31,y:laneY(l),px:91},_af285AirUntil:elapsed+1};
 units=[hostile];
 return {w,l,team,m,local,remote:sample(ff),x:t.x,world:laneX(t.x),anchor:laneX(f.x0),packet:wire,mirror:laneX(ff.x0),vis:t._vis};
}
`;
const cur=fs.readFileSync(process.argv[4],'utf8');
const old=cur.match(/if\(healOwner&&\([^\n]+return;/)[0];
const broad=old.replace('afp179IsBuried(healOwner)))','afp179IsBuried(healOwner)||af264Buried(healOwner)||(healOwner._afp177CaptiveUntil||0)>elapsed||(playing&&healOwner.team===\'enemy\'&&af264Hidden(healOwner))))');
assert.notEqual(old,broad);
const scripts=[cur,cur.replace(old,broad)];
const vmcs=scripts.map(s=>{const c=vm.createContext({console});vm.runInContext(fixture+rel+'\n'+vis+'\n'+extra+s,c);return c;});
const rows=[];
for(const w of [740,800])for(const l of [0,1,2])for(const team of ['ally','enemy'])for(const m of ['visible','hidden','hidden-stale','buried','buried-stale','held-latch','captured','release']){
 const [a,b]=vmcs.map(c=>JSON.parse(JSON.stringify(vm.runInContext(`probe(${w},${l},'${team}','${m}')`,c))));
 assert(a.remote&&b.remote);assert.equal(a.remote[2],a.mirror);assert.deepEqual(a.remote,b.remote);assert.deepEqual(a.packet,b.packet);
 if(m==='captured'){ assert.equal(a.local,null);assert.equal(b.local,null);}
 else if(m==='hidden'&&team==='enemy'||m==='hidden-stale'&&team==='enemy'||m.startsWith('buried')||m==='held-latch'){
  assert(a.local);assert.equal(b.local,null);
 }
 else {
  assert(a.local);assert.deepEqual(a.local,b.local);
  if(m==='release'){assert.equal(a.vis,null);assert.equal(a.local[2],a.world);assert.notEqual(a.world,a.anchor);}
  else assert.equal(a.local[2],a.vis.x);
 }
 rows.push({a,b});
}
console.log(JSON.stringify(rows));
