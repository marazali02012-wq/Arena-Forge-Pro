const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');let s=raw.toString();
function cut(start,end){const p=s.indexOf(start),q=s.indexOf(end,p+1);a(p!==-1&&q>p);return s.slice(p,q)}
function fn(n){let p=s.indexOf('function '+n+'('),line=s.slice(p,s.indexOf('\n',p));a(p>=0);return line.endsWith('}')?line:cut('function '+n+'(','\n}')+'\n}'}


const card='afn_ocak_dovucusu', defCode=cut('AF285_DEFS.afn_ocak_dovucusu=','function af285Deflect');
const registry=s.match(/^  afn_ocak_dovucusu: (\[.*?\]),$/m);a(registry);
const renderer=cut('AF285_VFX.lib=function','/* ---- Buz şifası');
const merged=fs.readFileSync(process.argv[3],'utf8');
a.equal(sha(merged),'f9304ffda349797e7e4f3d14b6b972f0ec4e399e1de7431eb626af7f4cd6ca05');
const rb=merged.indexOf('AF285_VFX.lib=function'),re=merged.indexOf('/* ---- Buz şifası',rb);
a(rb>=0&&re>rb);
const candidateRenderer=merged.slice(rb,re);
const before="const ground=(f.card==='afn_sicrayan_kocbasi'";
const after="const ground=(f.card==='afn_ocak_dovucusu'&&name==='fx_302_forge'&&from===0&&to===15)||(f.card==='afn_sicrayan_kocbasi'";
a.equal(s.split(before).length,2);const patch=s.replace(before,after);a(Buffer.from(patch.replace(after,before)).equals(raw));
const code=cut('const AF290_ROLES=','function af290Unit')+['af290Unit','af285Dir','af285Hittable','af285Foes','af285Front','af285Allies','af285Emit','af285NetFx','af285ApplyNetFx','af285Begin','af285Retarget','af285BeginCast','af285Impact','af285ValidTarget','af285Burn','af285At','af285Pos','laneX','laneY','af285LibEmit'].map(fn).join('\n')+defCode;
function test(W,lane,team,mode,fix){
 const dir=team==='ally'?1:-1, opp=dir===1?'enemy':'ally',x=.5-dir*.1;
 const u={heroType:card,team,lane,x,hp:100,atk:100},t={uid:1,team:opp,lane,x:x+dir*.07,hp:100},next={uid:2,team:opp,lane,x:x+dir*.10,hp:100};
 const allies=Array.from({length:5},(_,i)=>({uid:10+i,team,lane,x:x-dir*(.01+i*.02),hp:100}));
 const decoy={team,lane,x:x-dir*.004,hp:100,_vis:{x:W*.08+W*.84*x+26,y:130,px:44}};
 const out=[],hits=[],burns=[],buffs=[],e={W,H:360,AF_LANE_CENTERS:[.38,.53,.68],af310DragonLayout:null,AF285_DEFS:{},AF285_VFX:{},af285Fx:[],af285FxSeq:0,afA09GlyphFX:new WeakMap(),af310RamLabelOwners:new WeakMap(),AF285_WIND:1,AF285_CAST:2,elapsed:1.15,LOW_POWER_DEVICE:false,AF285_LIBKEYS:['fx_302_forge'],HERO_INFO:{},af214MemberCount:()=>1,af285Phase:(z,p)=>z._af285S=p,af285Stat(){},af291Observe:(z,f)=>f(),af222Ok:()=>false,af264Targetable:()=>true,af264Buried:()=>false,af264Hidden:()=>false,afp179IsBuried:()=>false,af320PxFor:()=>60,
 af327Timed:(v,k,tk,n,d)=>buffs.push([v.uid,n,d]),af285Dmg:(z,v,d)=>{hits.push([v.uid,d]);v.hp-=d;},af327AddDot:(v,d,q,k,team,card,z)=>burns.push([v.uid,d,q,k]),
 af285FxFrame:(name,frame,x,y,h,al,flip)=>out.push({name,frame,x,y,flip})};
 e.units=[decoy,u,t,next,...allies];vm.createContext(e);vm.runInContext(code+(fix?candidateRenderer:renderer),e);
 a.equal(e.af290Unit(u).role,'fighter');
 const def=e.AF285_DEFS[card],plan=def.plan(u);a.equal(plan.t,t);e.af285Begin(u,def,plan);
 e.elapsed=1.55;e.af285BeginCast(u,def);const c=u._af285C;a.equal(c.t,t);
 if(mode==='dead')t.hp=0;if(mode==='lane')t.lane=(lane+1)%3;if(mode==='range')t.x=x+dir*.2;
 e.elapsed=c.hitAt;e.af285Impact(u,def,c);e.af285Impact(u,def,c);
 a.equal(buffs.length,4);a.equal(hits.length,mode==='hit'?1:0);a.equal(burns.length,hits.length);
 if(mode==='hit'){a.equal(hits[0][0],1);a.equal(Math.round(hits[0][1]),56);a.deepEqual(burns[0],[1,17,2.25,'burn']);}
 const f=e.af285Fx.find(v=>v.k==='lib');a(f);a.equal(e.af285Fx.filter(v=>v.k==='lib').length,1);a.equal(f.x0,u.x);
 e.AF285_VFX.lib(f,0);const local=out.pop();a.equal(local.x-e.laneX(u.x),fix?0:26);a.equal(local.flip,team==='enemy');
 // The same queued receipt can jump if the unrelated earlier unit moves.
 decoy._vis.x+=13;e.AF285_VFX.lib(f,.25);const second=out.pop();a.equal(second.x-local.x,fix?0:13);
 e.af285ApplyNetFx(e.af285NetFx());const mirror=e.af285Fx.find(v=>v.k==='lib');a(mirror);const fake={team:opp,lane,x:mirror.x0,hp:100,_vis:{x:e.laneX(mirror.x0)-25,y:180,px:60}};
 e.units=[fake];e.AF285_VFX.lib(mirror,.25);const m=out.pop();a.equal(m.x-e.laneX(1-u.x),fix?0:-25);a.equal(m.flip,team==='ally');
 return {W,lane,team,mode,local,second,mirror:m,hits,burns,buffs};
}
const rows=[];for(const W of [740,800])for(const l of [0,1,2])for(const t of ['ally','enemy'])for(const m of ['hit','dead','lane','range']){
 const stock=test(W,l,t,m,false),candidate=test(W,l,t,m,true); for(const p of ['hits','burns','buffs'])a.deepEqual(stock[p],candidate[p]);rows.push({stock,candidate});
}
console.log(JSON.stringify({base:sha(raw),candidate:sha(patch),reverse:true,rows},null,2));
