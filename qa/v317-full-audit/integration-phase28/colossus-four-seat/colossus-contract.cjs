// Exact P0 client protocol probe: no network, synthetic token only.
const fs=require('node:fs'), crypto=require('node:crypto'), vm=require('node:vm'), assert=require('node:assert/strict');
const b=fs.readFileSync(process.argv[2]);
const sha=crypto.createHash('sha256').update(b).digest('hex');
assert.equal(sha,'af196cb3808279c67ee2fc7ecacfeb3ed66e47580180dd2af197fa2dcd234832');
const s=b.toString('utf8'), start=s.indexOf('<script id="AFP_MULTIMODE_ONLINE_FOUNDATION_V1">'), end=s.indexOf('</script>',start);
assert(start>=0&&end>start);const code=s.slice(start,end);
function cut(a,z){const i=code.indexOf(a),j=code.indexOf(z,i+a.length);assert(i>=0&&j>i,a);return code.slice(i,j);}
const src=cut('  const MODES=Object.freeze({','  const TRUSTED_WS_URL=')+cut('  function getMode(modeId)','  function jwtExp(t)')+cut('  function createHandshake(modeId,options={}){','  function parseFrame(raw,modeId)');
const c=vm.createContext({getSessionToken:()=> 'synthetic-local-test',PROTOCOL_VERSION:1,BUILD_ID:'fixture',clientVersionCode:1,SAVE_KEY:'fixture'});new vm.Script(src).runInContext(c);
const results=[];
for(const mode of ['arena','flag','colossus'])for(const size of [2,4]){
 let out,err;try{out=c.createHandshake(mode,{partySize:size})}catch(e){err=e}
 if(size===2){assert(!err);assert.equal(out.partySize,2);assert.equal(out.engineMode,mode==='colossus'?'duel':mode);results.push({mode,size,accepted:true,engineMode:out.engineMode})}
 else {assert(err);assert.match(err.message,/iki oyunculudur/);results.push({mode,size,accepted:false})}
}
assert.equal((s.match(/API\.connect\(id,\{partySize:2/g)||[]).length,2);
console.log(JSON.stringify({sha,results,hardcodedQueueCalls:2,releaseGate:'BLOCKED',scope:'actual extracted mode table and handshake; synthetic token, no socket or server execution'},null,2));
