'use strict';
// QA-only adapter for the existing controlled m59-sweep. No native/visual acceptance is implied.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),a=require('node:assert/strict'),cp=require('node:child_process'),vm=require('node:vm');
const pins=Object.freeze({candidate:'e7621be790204766217100420deb7af8d6e320f15819b111ba6180aaaf87f6e6',r4:'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'});
const blobs=Object.freeze({'sweep.cjs':'686a88518ba2c0794455641ecbfaffeeee4609dc','probe.js':'39e451e99a6b5493da6ccdec675fad64399ed62a','order.txt':'787e02343b388c57a370d6687d1416845fc20aa7'});
const hash=(x,alg='sha256')=>crypto.createHash(alg).update(x).digest('hex');
const blob=b=>hash(Buffer.concat([Buffer.from('blob '+b.length+'\0'),b]),'sha1');
const jobs=()=>[740,800].flatMap(width=>[0,1,2].map(lane=>({width,lane,dir:`${width}-l${lane}`})));
function unique(s,old,next){a.equal(s.split(old).length,2,'missing or duplicated anchor: '+old.slice(0,70));return s.replace(old,()=>next);}
function adapt(sweep,probe){
 for(const [old,next] of [
  ["const raw=fs.readFileSync(process.argv[2],'utf8');","const rawBytes=fs.readFileSync(process.argv[2]);\nconst sourceSHA=require('node:crypto').createHash('sha256').update(rawBytes).digest('hex');\nif(sourceSHA!==process.env.AF_V328_SOURCE_SHA)throw Error('wrong private source in fixture');\nconst raw=rawBytes.toString('utf8');"],
  ["delete r.pics;r.n=n;r.errors=errs.splice(0);","r.sourceSHA=sourceSHA;\n   r.pictureSHA=Object.fromEntries(['ally','enemy','scene'].map(k=>[k,require('node:crypto').createHash('sha256').update(fs.readFileSync(out+'/'+n+'-'+k+'.png')).digest('hex')]));\n   delete r.pics;r.n=n;r.errors=errs.splice(0);"],
  ['const width=+(process.argv[5]||800);',"const width=+(process.argv[5]||800);\nconst lane=Number(process.env.AF_V328_TEST_LANE);\nif(![740,800].includes(width)||!['0','1','2'].includes(process.env.AF_V328_TEST_LANE))throw Error('invalid fixture width/lane');"],
  ["  await p.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});","  await p.addInitScript(l=>{window.__v328SweepLane=l;},lane);\n  await p.goto('http://127.0.0.1:'+server.address().port,{timeout:120000});"],
  ["if(ids.length!==59||ids.some(i=>!M.has(i)))throw Error('roster mismatch');","if(ids.length!==59||M.size!==59||new Set(ids).size!==59||ids.some(i=>!M.has(i)))throw Error('roster mismatch');"],
  ['if(!r||!r.pics){console.log("BAD",JSON.stringify(r).slice(0,500));continue;}','if(!r||!r.pics||r.lane!==lane||r.width!==width)throw Error("BAD fixture result "+n);']
 ])sweep=unique(sweep,old,next);
 for(const [old,next] of [
  ['return {team,lane:1,x,','return {team,lane:window.__v328SweepLane,x,'],
  ['yc=laneY(1,laneX(.5))*DPR;','yc=laneY(window.__v328SweepLane,laneX(.5))*DPR;'],
  ['return {id,flags,ev,rec,deathAt,pics,skin};','return {id,flags,ev,rec,deathAt,pics,skin,lane:window.__v328SweepLane,width:W};']
 ])probe=unique(probe,old,next);
 new vm.Script(sweep);new vm.Script(probe);return {sweep,probe};
}
function load(dir){const src={};for(const [name,pin] of Object.entries(blobs)){const b=fs.readFileSync(path.join(dir,name));a.equal(blob(b),pin,'unexpected upstream fixture '+name);src[name]=b.toString();}return src;}
function roster(s){const rows=s.trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/));a.equal(rows.length,59);a(rows.every(([n,id],i)=>n==='M'+String(i+1).padStart(2,'0')&&id));a.equal(new Set(rows.map(r=>r[1])).size,59);return rows;}
function verifySource(p,mode){a(Object.hasOwn(pins,mode),'unknown source mode');a.equal(hash(fs.readFileSync(p)),pins[mode],'wrong private source');return pins[mode];}
function checkReport(row,n,id,j){a.equal(row.n,n);a.equal(row.id,id);a.equal(row.lane,j.lane);a.equal(row.width,j.width);a(Array.isArray(row.errors)&&row.errors.length===0,'page errors');a(Array.isArray(row.flags));for(const t of ['ally','enemy']){a(Array.isArray(row.rec?.[t])&&row.rec[t].some(x=>Number.isFinite(x.n)&&x.n>0),'no visible sample '+t);a(!row.rec[t].some(x=>x.err),'draw error '+t);}}
function audit(out,rows,expected,read=(p)=>fs.readFileSync(p)){
 const flags=[],fail=[];let reports=0;
 try{const plan=JSON.parse(read(path.join(out,'plan.json')));a.deepEqual(plan,expected,'plan/source/fixture mismatch');}
 catch(e){return {reports,expectedReports:354,expectedTeamLaneWidthCells:708,complete:false,fail:['plan: '+e.message],flags,scope:'controlled forced-2D fixture; no acceptance'};}
 for(const j of jobs()){
  const d=path.join(out,j.dir);try{const ids=JSON.parse(read(path.join(d,'roster.json')));a(Array.isArray(ids)&&ids.length===59&&new Set(ids).size===59);a.deepEqual([...ids].sort(),rows.map(r=>r[1]).sort());}catch(e){fail.push(j.dir+': roster '+e.message);}
  for(const [n,id] of rows)try{const row=JSON.parse(read(path.join(d,n+'.json')));checkReport(row,n,id,j);a.equal(row.sourceSHA,expected.sourceSHA,'stale or unlabeled row source');for(const k of ['ally','enemy','scene']){const b=read(path.join(d,n+'-'+k+'.png'));a(Buffer.isBuffer(b)&&b.length>8&&(b.subarray(0,8).equals(Buffer.from('89504e470d0a1a0a','hex'))||b.subarray(0,3).equals(Buffer.from('ffd8ff','hex'))),'missing/invalid picture '+k);a.equal(hash(b),row.pictureSHA?.[k],'stale or unlabeled picture '+k);}reports++;if(row.flags.length)flags.push({width:j.width,lane:j.lane,n,flags:row.flags});}catch(e){fail.push(j.dir+' '+n+': '+e.message);}
 }
 return {reports,expectedReports:354,expectedTeamLaneWidthCells:708,complete:fail.length===0&&reports===354,fail,flags,scope:'controlled forced-2D fixture; flags require review; not real match, device or visual acceptance'};
}
function selftest(){
 const rows=roster(Array.from({length:59},(_,i)=>`M${String(i+1).padStart(2,'0')} t${i+1}`).join('\n'));const good={n:'M01',id:'t1',lane:0,width:740,errors:[],flags:[],rec:{ally:[{n:2}],enemy:[{n:3}]}};checkReport(good,'M01','t1',jobs()[0]);for(const bad of [{lane:1},{width:800},{errors:['x']},{rec:{ally:[{n:1}],enemy:[]}},{rec:{ally:[{n:1,err:'bad'}],enemy:[{n:1}]}},{id:'t2'}])a.throws(()=>checkReport({...good,...bad},'M01','t1',jobs()[0]));
 const expected={sourceSHA:pins.candidate,fixtureBlobs:blobs,jobs:jobs()};
 const png=Buffer.from('89504e470d0a1a0a00','hex'),data=new Map([['out/plan.json',JSON.stringify(expected)]]),pictureSHA=Object.fromEntries(['ally','enemy','scene'].map(k=>[k,hash(png)]));for(const j of jobs()){const d=path.join('out',j.dir);data.set(path.join(d,'roster.json'),JSON.stringify(rows.map(r=>r[1])));for(const [n,id] of rows){data.set(path.join(d,n+'.json'),JSON.stringify({...good,n,id,width:j.width,lane:j.lane,sourceSHA:pins.candidate,pictureSHA}));for(const k of ['ally','enemy','scene'])data.set(path.join(d,n+'-'+k+'.png'),png);}}
 const read=p=>{if(!data.has(p))throw Error('missing '+p);return data.get(p);};a.equal(audit('out',rows,expected,read).reports,354);a(audit('out',rows,expected,read).complete);const key=path.join('out','800-l2','M59.json');const saved=data.get(key);data.delete(key);a(!audit('out',rows,expected,read).complete);data.set(key,saved);data.set(key,JSON.stringify({...JSON.parse(saved),lane:1}));a(!audit('out',rows,expected,read).complete);data.set(key,saved);
 const planKey='out/plan.json',pinnedPlan=data.get(planKey),wrongPlan={...expected,sourceSHA:pins.r4};
 a.equal(audit('out',rows,wrongPlan,read).reports,0,'candidate plan cannot pass baseline audit');
 data.set(planKey,JSON.stringify(wrongPlan));a.equal(audit('out',rows,wrongPlan,read).reports,0,'relabeling plan must not accept candidate rows');
 data.set(planKey,pinnedPlan);
 data.set(key,JSON.stringify({...JSON.parse(saved),sourceSHA:pins.r4}));a.equal(audit('out',rows,expected,read).reports,353,'single stale row rejected');data.set(key,saved);
 const image=path.join('out','740-l0','M01-enemy.png');
 data.set(image,Buffer.from('89504e470d0a1a0a01','hex'));a.equal(audit('out',rows,expected,read).reports,353,'single stale image rejected');
 data.delete(image);a(!audit('out',rows,expected,read).complete);a.throws(()=>unique('aa','a','b'));a.throws(()=>unique('x','a','b'));console.log('PASS: 354 reports / 708 team cells; wrong-source/relabelled plan, stale row/image, wrong lane/width, missing report/image, page/draw error, missing sample, duplicate/missing anchor rejected');
}
if(require.main===module){const [cmd,srcDir,html,out,mode='candidate']=process.argv.slice(2);if(cmd==='selftest')selftest();else if(cmd==='prepare'||cmd==='run'||cmd==='audit'){
 const src=load(srcDir),rows=roster(src['order.txt']),sourceSHA=verifySource(html,mode);a(out,'new private output directory required');
 const adapted=adapt(src['sweep.cjs'],src['probe.js']);const metadata={sourceSHA,fixtureBlobs:blobs,preparedHashes:{sweep:hash(adapted.sweep),probe:hash(adapted.probe)},jobs:jobs(),scope:'forced-2D controlled fixture, not native acceptance'};
 if(cmd==='audit'){const report=audit(out,rows,metadata);console.log(JSON.stringify({sourceSHA,...report},null,2));if(!report.complete)process.exitCode=1;}
 else {a(cmd==='prepare'||mode==='candidate','baseline is preparation only');fs.mkdirSync(out,{mode:0o700});const work=fs.mkdtempSync(path.join(path.resolve(srcDir),'.v328-matrix-'));try{
 for(const [name,data] of [['sweep.cjs',adapted.sweep],['probe.js',adapted.probe],['order.txt',src['order.txt']]])fs.writeFileSync(path.join(work,name),data,{flag:'wx',mode:0o600});
 fs.writeFileSync(path.join(out,'plan.json'),JSON.stringify(metadata,null,2),{flag:'wx',mode:0o600});
 if(cmd==='run')for(const j of jobs()){const dir=path.resolve(out,j.dir);const p=cp.spawnSync(process.execPath,[path.join(work,'sweep.cjs'),path.resolve(html),dir,'all',String(j.width)],{env:{...process.env,AF_V328_TEST_LANE:String(j.lane),AF_V328_SOURCE_SHA:sourceSHA},stdio:'inherit'});if(p.status!==0)throw Error('fixture stopped: '+j.dir+' '+(p.error||p.signal||p.status));}
 if(cmd==='run'){const result=audit(out,rows,metadata);fs.writeFileSync(path.join(out,'audit.json'),JSON.stringify(result,null,2),{flag:'wx',mode:0o600});if(!result.complete)process.exitCode=1;}
 else console.log(JSON.stringify(metadata,null,2));
 }finally{fs.rmSync(work,{recursive:true,force:true});}}
 }else throw Error('usage: matrix.cjs selftest | prepare/run/audit QA_SWEEP_DIR PRIVATE_HTML PRIVATE_OUTPUT [candidate|r4]');}
module.exports={adapt,audit,checkReport,jobs,verifySource};
