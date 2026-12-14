'use strict';
// QA source recipe + controlled test. Does not emit game bytes or change default tick scheduling.
// No FPS option, APK, playtest approval, or release integration.
const fs=require('fs'),a=require('assert/strict'),crypto=require('crypto'),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
if(process.argv.length!==3){console.error('Usage: node fallen-lifecycle-recipe.cjs EXACT_V328_HTML');process.exit(2);}
const raw=fs.readFileSync(process.argv[2]);const pin='64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d';a.equal(hash(raw),pin);a.equal(raw.length,121637962);
function read(s,e){const p=raw.indexOf(s),q=raw.indexOf(e,p+Buffer.byteLength(s));a(p>=0&&q>p);a.equal(raw.lastIndexOf(s),p);return raw.subarray(p,q).toString();}
const orig=read('function drawFallenUnits(', '\n}')+'\n}';
const wire=read('graves:fallenUnits.filter(', ',...(flags?').slice(7);
function fixture(src,seed,policy={}){
 const exe=new Function('seed','policy',`
 let fallenUnits=seed.map(o=>({...o})),LOW_POWER_DEVICE=!!policy.low,playing=true,
 window={__AFPOnlineContext:{active:!!policy.online}},units=Array(policy.n||0),HERO_INFO={M:{}};
 let seen=[];const laneX=x=>x*740,laneY=()=>150;
 function afp177DrawDeath(f){seen.push([f.af310DeathId,f.life]);if(policy.boom===f.af310DeathId)throw Error('paint boom');return true;}
 `+src+`;return {paint:drawFallenUnits,age:typeof af328AgeFallenOnly==='function'?af328AgeFallenOnly:null,read:()=>fallenUnits.map(f=>[f.af310DeathId,f.life]),readWire:()=>`+wire+`,seen:()=>seen.slice()};`);
 return exe(seed,policy);
}
const record=(id,grave,life)=>({grave,af310DeathId:id,life,max:1,heroType:'M',team:'ally',lane:1,x:.5});
function run(src){
 const probe=fixture(src,[record(7,true,.025)]);
 a.equal(typeof probe.age,'function','age-only path must exist without Canvas');
 let cases=0;
 const seed=[record(7,true,.025),record(20,true,.075),...Array.from({length:18},(_,i)=>record(i+101,false,.025+.01*i))];
 for(const policy of [{},{low:true,online:true,n:16},{low:true,online:true,n:15},{low:true,online:false,n:18},{low:false,online:true,n:25}]){
  const st=fixture(orig,seed,policy),normal=fixture(src,seed,policy),skip=fixture(src,seed,policy);
  for(const dt of [0,1/60,1/60,.1]){
   st.paint(dt);normal.paint(dt);skip.age(dt);
   a.deepEqual(normal.read(),st.read());a.deepEqual(normal.readWire(),st.readWire());a.deepEqual(normal.seen(),st.seen());
   a.deepEqual(skip.read(),st.read());a.deepEqual(skip.readWire(),st.readWire());a.deepEqual(skip.seen(),[]);
   cases++;
  }
 }
 const st=fixture(orig,seed,{boom:102}),normal=fixture(src,seed,{boom:102});
 for(const p of [st,normal])a.throws(()=>p.paint(1/60),/paint boom/);
 a.deepEqual(normal.read(),st.read());a.deepEqual(normal.readWire(),st.readWire());a.deepEqual(normal.seen(),st.seen());cases++;
 console.log(JSON.stringify({pin,cases,scope:'drawFallenUnits age/pruning and true host graves selector, mock ordinary corpse painter; no game runtime'}));
}

function swap(src,old,next){a.equal(src.split(old).length,2);return src.replace(old,()=>next);}
const first='function drawFallenUnits(dt){\n';
const opening='  for(const f of fallenUnits){f.life-=dt;const ';
const body=swap(swap(orig,first,'function af328StepFallen(dt,paint){\n'),opening,'  for(const f of fallenUnits){f.life-=dt;if(!paint)continue;const ');
const next=body+'\nfunction drawFallenUnits(dt){af328StepFallen(dt,true);}\nfunction af328AgeFallenOnly(dt){af328StepFallen(dt,false);}';
run(next);
const i=raw.indexOf(orig);a(i>=0&&raw.lastIndexOf(orig)===i);
const old=Buffer.from(orig),patch=Buffer.from(next),pre=raw.subarray(0,i),suffix=raw.subarray(i+old.length);
const fold=(...x)=>{const h=crypto.createHash('sha256');for(const b of x)h.update(b);return h.digest('hex');};
a.equal(fold(pre,old,suffix),pin);
const candidate=fold(pre,patch,suffix);a.equal(candidate,'9f56954a41a5bbbd2b4194df3781d2dfea5d02cb429b69323834ad67513100ae');a.equal(raw.length+patch.length-old.length,121638103);const start=raw.lastIndexOf('<script',i),open=raw.indexOf('>',start)+1,close=raw.indexOf('</script',i);
a(open<=i&&close>i+old.length);
const check=require('child_process').spawnSync(process.execPath,['--check'],{input:Buffer.concat([raw.subarray(open,i),patch,raw.subarray(i+old.length,close)]),encoding:'utf8'});a.equal(check.status,0,check.stderr);
console.log(JSON.stringify({candidate,bytes:raw.length+patch.length-old.length,completeScriptSyntax:true,reverse:pin,scope:'candidate bytes hashed by slices; not emitted'}));

