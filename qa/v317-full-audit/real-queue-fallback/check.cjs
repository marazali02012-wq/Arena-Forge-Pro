'use strict';
// Execute the actual queue deadline function from the pinned game source.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const mode=src.match(/const AUTO_MODES=\{arena:1,flag:1\},SEARCH_MS=(\d+),AUTO_SEARCH_MS=SEARCH_MS;/);assert(mode);
const a=src.indexOf(' function autoOpponent(){'),z=src.indexOf(' function rewardContext(){',a);assert(a>=0&&z>a);
let failures=0;
for(const id of ['arena','flag']){
 const labels=[],calls=[],timers=[],b={},clk={};let paired=0;const q={id,engine:id,found:false,peerMatchSeen:false};
 const ctx={session:q,overlay:{querySelector:s=>s==='#afpMOQCancel'?b:clk},window:{},queueGen:0,terminal:false,clearRoomArt(){},netHint:t=>labels.push(t),clearActive(){},setStatus:(...x)=>labels.push(x.slice(0,2).join(' ')),rnd:(a,b)=>a,Date:{now:()=>1000},setInterval:f=>{timers.push(f);return 1;},setTimeout:f=>{timers.push(f);return 2;},endSession(){},disguiseName:()=> 'Komutan TEST',runLocalBotFallback:(...x)=>calls.push(x),dismissOverlay(){},pairedButFailed:()=>paired++};
 vm.createContext(ctx);vm.runInContext(src.slice(a,z),ctx);ctx.autoOpponent();timers[1]();
 for(const [name,ok] of Object.entries({deadline:Number(mode[1])===60000,explicit_bot:labels.some(t=>t.includes('BOT MAÇI'))&&!labels.some(t=>t.includes('Rakip bulundu.')),correct_mode:calls.length===1&&calls[0][0]===id&&calls[0][1]===id,already_paired:(q.found=false,q.peerMatchSeen=true,ctx.autoOpponent(),paired===1&&calls.length===1)})){console.log(id,name,ok?'PASS':'FAIL');if(!ok)failures++;}
}
process.exitCode=failures?1:0;
