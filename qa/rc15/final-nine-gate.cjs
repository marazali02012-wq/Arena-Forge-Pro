'use strict';
// Fail closed on final 327-M + Doruk R4 evidence. Reuse nine.cjs; do not accept its exit code alone.
// Usage: B=/usr/bin/chromium node qa/rc15/final-nine-gate.cjs FINAL.html NEW_EVIDENCE_DIR
const PIN='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';
const MODES=['arena','flag','boss','echo','tower','campaign','sky','dark','secret'];
const SEED=51150;
function validate(d,mode,width){
 const fail=reason=>{throw Error(mode+' '+width+': '+reason)};
 if(!d||d.sha!==PIN||d.mode!==mode||d.width!==width||d.seed!==SEED)fail('wrong evidence identity');
 if(d.error||!Array.isArray(d.errors)||d.errors.length||!Array.isArray(d.outgoing)||d.outgoing.length)fail('page/network error or missing evidence');
 if(!d.summary||d.summary.playing!==false||d.summary.errors!==0)fail('nonterminal or tick error');
 if(!Array.isArray(d.tally)||d.tally.length!==1||d.tally[0].result!==true)fail('expected exactly one natural victory');
 if(!Array.isArray(d.moves)||!d.moves.some(m=>m.type))fail('no real card commands');
 if(!d.video||!d.video.opening?.length||!d.video.combat?.length||!d.video.ending)fail('missing frame evidence');
 return true;
}
function main(){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),{spawnSync}=require('node:child_process');
 const [input,out]=process.argv.slice(2);
 if(!input||!out||!process.env.B)throw Error('FINAL.html, NEW_EVIDENCE_DIR and B (Chromium) required');
 const html=path.resolve(input),root=path.resolve(out);
 if(crypto.createHash('sha256').update(fs.readFileSync(html)).digest('hex')!==PIN)throw Error('wrong exact final HTML');
 fs.mkdirSync(root,{mode:0o700}); // refuse pre-existing directory / stale reports
 for(const width of [740,800]){
  const dir=path.join(root,String(width)),env={...process.env,WIDTH:String(width),CAPTURE:'1',LOW:'0',LEVEL:'20'};
  delete env.MAXCARDS;delete env.FAILSAVE;
  const run=spawnSync(process.execPath,[path.join(__dirname,'nine.cjs'),html,dir,...MODES.map(m=>m+':'+SEED)],{env,stdio:'inherit'});
  if(run.error||run.status!==0)throw run.error||Error('nine.cjs failed: '+run.status);
  for(const mode of MODES){
   const base=path.join(dir,String(SEED));
   const d=JSON.parse(fs.readFileSync(path.join(base,mode+'.json'),'utf8'));
   validate(d,mode,width);
   for(const kind of ['open','combat','end']){
    const frames=path.join(base,mode,kind);
    if(!fs.readdirSync(frames).some(n=>n.endsWith('.jpg')&&fs.statSync(path.join(frames,n)).size>0))throw Error(mode+': missing '+kind+' screenshot');
   }
  }
 }
 console.log('PASS 18/18 exact HTML offline engine victories; screenshots captured, human visual review and online/device/DB acceptance remain separate.');
}
module.exports={validate,PIN,MODES,SEED};
if(require.main===module)main();
