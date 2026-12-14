const fs=require('node:fs'),a=require('node:assert/strict'),crypto=require('node:crypto');
const old=`   { const ab = (!u._afBattleGhost && typeof window.__AF285Pose === 'function') ? window.__AF285Pose(u) : null;`;
const after=`   // Match the bulk atlas guard: invalid Alize dash REC must not paint a skill strike.
   const alizeRecWithoutLanding = type==='afn_alize_bicakli' && (u._af285S|0)===3 && !(u._af290RearUntil>now);
   { const ab = (!u._afBattleGhost && !alizeRecWithoutLanding && typeof window.__AF285Pose === 'function') ? window.__AF285Pose(u) : null;`;
const old2=`const useSpecial = type === 'afn_alize_bicakli' && state === 'attack' && !u._afBattleGhost && (u._af285S | 0) > 0;`;
const after2=old2.slice(0,-1)+' && !alizeRecWithoutLanding;';
const [input,out]=process.argv.slice(2),s=fs.readFileSync(input,'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
function patch(s,rev=false){
 for(const [o,n] of [[old,after],[old2,after2]]){
   const [a0,b0]=rev?[n,o]:[o,n];
   a(s.includes(a0)&&s.indexOf(a0)===s.lastIndexOf(a0));s=s.replace(a0,b0);
 }
 return s;
}
if(out&&!out.startsWith('--')){
 const rev=process.argv.includes('--reverse');
 const r=patch(s,rev);
 a.equal(sha(rev?r:s),'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743');
 a.equal(patch(r,!rev),s);
 fs.writeFileSync(out,r,{flag:'wx'});console.log(sha(r));
}else{
 const grab=(lo,hi)=>s.slice(lo,s.indexOf(hi,lo));
 const stop=' /* v2.97 G07 */';
 const hi=s.indexOf(stop,s.indexOf('const useSpecial = type ==='));
 const begin=s.includes(after)?s.indexOf('   // Match the bulk atlas guard:'):s.indexOf(old);
 const fn=new Function('type','u','now','state','frame','window','geometry',s.slice(begin,hi)+'\nreturn {state:useSpecial?"skill":state,frame};');
 const pose=grab(s.indexOf('window.__AF285Pose='),'/* ---- çizim ---- */');
 const make=new Function('P','AF285_WIND','AF285_CAST','window','af285PoseOf',pose+';return window;');
 let count=0,err=[];
 for(const team of ['ally','enemy'])for(const landed of [false,true])for(const state of ['idle','attack','walk'])for(const phase of [1,2,3]){
   const wet=landed?11:9;
   const wins=make({s:phase,p:.75,pose:{}},1,2,{},()=>({s:phase,p:.75,pose:{}}));
   const got=fn('afn_alize_bicakli',{team,hp:100,_af285S:phase,_af290RearUntil:wet},10,state,0,wins,{'afn_alize_bicakli':{attack:[]}});
   const expected=phase===3&&!landed?{state,frame:0}:{state:'skill',frame:phase===1?2:phase===2?5:7};
   if(JSON.stringify(got)!==JSON.stringify(expected))err.push({team,landed,state,phase,got,expected});
   count++;
 }
 console.log(JSON.stringify({count,fail:err.length,first:err[0]}));a.equal(err.length,0);
}
