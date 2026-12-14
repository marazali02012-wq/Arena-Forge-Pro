const fs=require('fs'),vm=require('vm'),a=require('node:assert/strict'),sha=x=>require('crypto').createHash('sha256').update(x).digest('hex');
const raw=fs.readFileSync(process.argv[2]||'master.html');a.equal(sha(raw),'f9304ffda349797e7e4f3d14b6b972f0ec4e399e1de7431eb626af7f4cd6ca05');let s=raw.toString();
function cut(start,end){const p=s.indexOf(start),q=s.indexOf(end,p+1);a(p!==-1&&q>p);return s.slice(p,q)}
function fn(n){let p=s.indexOf('function '+n+'('),line=s.slice(p,s.indexOf('\n',p));a(p>=0);return line.endsWith('}')?line:cut('function '+n+'(','\n}')+'\n}'}

const card='afn_kehribar_sovalye';
const defmark='AF285_DEFS.afn_kehribar_sovalye={',gr='    t._af285CoverBy=u;t._af285CoverUntil=elapsed+2.8;',gate="    const gateAtlas=u.heroType==='afn_kapi_ustasi'";
const add="    if(u.heroType==='afn_kehribar_sovalye'&&e.s===6&&when==='impact'&&!afM23CoverReceipt.has(c))continue;\n";
const edits=[[defmark,'const afM23CoverReceipt=new WeakSet();\n'+defmark],[gr,gr+'afM23CoverReceipt.add(c);'],[gate,add+gate]];
const detailed=edits.map(([p,q])=>{const offset=raw.indexOf(p);a(offset>=0&&offset===raw.lastIndexOf(p));return {offset,old:p,next:q};}).sort((a,b)=>a.offset-b.offset);
const h=require('crypto').createHash('sha256'),r=require('crypto').createHash('sha256');
let cursor=0,delta=0;
for(const e of detailed){
 const old=Buffer.from(e.old), next=Buffer.from(e.next);a(e.offset>=cursor);a(raw.subarray(e.offset,e.offset+old.length).equals(old));
 h.update(raw.subarray(cursor,e.offset)).update(next);r.update(raw.subarray(cursor,e.offset)).update(old);
 e.reverseOffset=e.offset+delta; delta+=next.length-old.length;cursor=e.offset+old.length;
}
h.update(raw.subarray(cursor));r.update(raw.subarray(cursor));const candidate=h.digest('hex');a.equal(r.digest('hex'),sha(raw));
const recipe={baseline:sha(raw),candidate,baseBytes:raw.length,candidateBytes:raw.length+delta,encoding:'utf-8',coordinates:'base offset, then candidate offset for reverse. Apply offsets in descending order; verify exact expected string and entire SHA-256 before and after.',edits:detailed};
const fxcore=cut('const AFP298_IMG = [];','(function(){const P=afp296Preload'), map=s.match(/^  afn_kehribar_sovalye:\s*\[\{s:6.*$/m)[0];
const code=cut('const AF290_ROLES=','function af290Unit')+['af290Unit','af285Dir','af285Hittable','af285Foes','af285Front','af285Allies','af285Emit','af285NetFx','af285ApplyNetFx','af285Begin','af285Retarget','af285BeginCast','af285Impact','af285At','laneX','laneY','af285Effect'].map(fn).join('\n')+'\n'+cut(defmark,'AF285_DEFS.afn_kiragi_dokuyucusu=')+'\nconst AFP298_MAP={'+map+'};\n'+fxcore;
function run(W,lane,team,mode,fix,queueLimit=0){
 const dir=team==='ally'?1:-1,opp=dir===1?'enemy':'ally',x=.5-dir*.1;
 const u={heroType:card,team,lane,x,hp:100,maxHp:100},t={team,lane,x:x-dir*.03,hp:40,maxHp:100},enemy={team:opp,lane,x:x+dir*.1,hp:100,maxHp:100};
 const out=[], tr=[];
 const ctx={save(){},restore(){},translate(x){tr.push(x)},scale(){},drawImage(im,...args){out.push({center:tr.pop(),crop:args})}};
 const e={W,H:360,AF_LANE_CENTERS:[.38,.53,.68],af310DragonLayout:null,ctx,AF285_DEFS:{},AF285_VFX:{},af285Fx:[],af285FxSeq:0,af310RamLabelOwners:new WeakMap(),afA09GlyphFX:new WeakMap(),AF285_WIND:1,AF285_CAST:2,AF285_IDLE:0,elapsed:1.1,LOW_POWER_DEVICE:false,AFP298_META:{6:{}},AFP298_SHEETS:Array(7),Image:class{complete=true;naturalWidth=256;naturalHeight=256},HERO_INFO:{},af214MemberCount:()=>1,af285Phase:(z,p)=>z._af285S=p,af285Stat(){},af291Observe:(z,f)=>f(),af222Ok:()=>false,af264Targetable:()=>true,af264Buried:()=>false,af264Hidden:()=>false,afp179IsBuried:()=>false,af320PxFor:()=>60,af285Cancel(z){z._af285S=0;z._af285C=null}};
 e.units=[u,t,enemy];vm.createContext(e);const actual=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));let csrc=fix?code.replace(cut(defmark,'AF285_DEFS.afn_kiragi_dokuyucusu='),actual.def).replace(fxcore,actual.effect):code;vm.runInContext(csrc,e);
 a.equal(e.af290Unit(u).role,'tank');a.equal(e.af290Unit(u).delivery,'melee');
 const def=e.AF285_DEFS[card],p=def.plan(u);a.equal(p.t,t);e.af285Begin(u,def,p);
 if(mode==='pre-dead')t.hp=0;e.elapsed=1.44;e.af285BeginCast(u,def);
 if(mode==='pre-dead'){a(!u._af285C);a(!e.af285Fx.some(f=>f.k==='sheetfx'));return {mode,W,lane,team};}
 const c=u._af285C;a.equal(c.t,t);
 if(mode==='dead')t.hp=0;if(mode==='lane')t.lane=(lane+1)%3;if(mode==='escaped')t.x=x+dir*.18;
 e.elapsed=c.hitAt;
 if(queueLimit){e.LOW_POWER_DEVICE=queueLimit===20;e.af285Fx=[]; for(let i=0;i<queueLimit;i++)e.af285Emit('sentinel',u,{life:2.5,a:i});}
 const queueBefore=e.af285Fx.slice(),byteBefore=JSON.stringify(queueBefore);
 e.af285Impact(u,def,c);e.af285Impact(u,def,c);
 if(queueLimit){a.equal(e.af285Fx.length,queueLimit);if(fix){a.deepEqual(e.af285Fx.slice(),queueBefore);a.equal(JSON.stringify(e.af285Fx),byteBefore);}else{a.equal(e.af285Fx.includes(queueBefore[0]),false);a.equal(e.af285Fx.at(-1).a,6);}}
 const shield=mode==='valid';a.equal(t._af285CoverBy===u,shield);
 a.equal(e.af285Fx.filter(f=>f.k==='ability_burst').length,shield?1:0);
 const sheet=e.af285Fx.filter(f=>f.k==='sheetfx');a.equal(sheet.length,!fix||shield?1:0);
 if(sheet.length){const f=sheet[0];a.equal(f.a,6);a.equal(f.life,1.2);a.equal(f.x0,u.x);e.AF285_VFX.sheetfx(f,0);a.equal(out[0].center,e.laneX(u.x));e.elapsed=f.t0+f.life-.001;e.AF285_VFX.sheetfx(f,.999);a.equal(out.length,2);a(e.af285NetFx().some(v=>v.id===f.id));e.elapsed=f.t0+f.life+.001;a(!e.af285NetFx().some(v=>v.id===f.id));}
 return {mode,W,lane,team,shield,until:t._af285CoverUntil||null,x:u.x,sheet:sheet.length,out};
}
const rows=[];for(const W of [740,800])for(const lane of [0,1,2])for(const team of ['ally','enemy'])for(const m of ['valid','dead','lane','escaped','pre-dead']){
 const stock=run(W,lane,team,m,false),candidate=run(W,lane,team,m,true);for(const k of ['shield','until','x'])a.equal(stock[k],candidate[k]);if(m==='valid')a.deepEqual(stock,candidate);rows.push({stock,candidate});
}
for(const q of [20,40])for(const team of ['ally','enemy'])for(const fix of [false,true])run(800,1,team,'dead',fix,q);
const trio=['afM41RingByCast.get(c)','!afM56TempoReceipt.has(c)','afM57SheetOwner.set(f,u)','AFP298_BODYFX.get(u)!==f'];
let fx=fxcore;for(const [old,next] of edits)if(fx.includes(old))fx=fx.replace(old,()=>next);
for(const marker of trio){a.equal(fxcore.split(marker).length,2);a.equal(fx.split(marker).length,2);}
const gateEdit=edits.at(-1);a.equal(fx.replace(gateEdit[1],()=>gateEdit[0]),fxcore);

console.log(JSON.stringify({recipe,reverse:true,paired:rows.length,queueRuns:8,emitDrawTrioExactlyUnchangedOutsideNewGuard:true,rows},null,2));
