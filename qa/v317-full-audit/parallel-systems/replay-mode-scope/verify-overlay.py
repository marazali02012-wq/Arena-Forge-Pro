"""Execute exact game replay/result control functions with a synthetic DOM and queue."""
from pathlib import Path
import subprocess,sys
for n,f in enumerate(sys.argv[1:3]):
 s=Path(f).read_text()
 method=s[s.index(' canReplay:()=>{if(playing)'):s.index('\n deck:()=>',s.index(' canReplay:()=>{if(playing)'))]
 overlay=s[s.index('const canReplay=()=>{try{return !!(window.__AF39'):s.index('\nfunction fit(){if(!root||root.hidden||!stage)')]
 js="""
const assert=require('node:assert/strict');
const starts=[], $=(id)=>({classList:{add(){},remove(){}},style:{},remove(){}});
let playing=false,gameMode='duel',af35MatchKind='secret',af36Run={lastMode:'flag'},window={};
const startGame=m=>starts.push(m),af36Start=m=>starts.push(m),af36IsCustom=m=>['sky','flag'].includes(m);
const noop=()=>{};
const elm=()=>({dataset:{},style:{},setAttribute:noop,appendChild:noop,getAttribute:()=>'',get textContent(){return (this.innerHTML||'').trim();}});
const el=new Map(),root=Object.assign(elm(),{querySelector(k){if(!el.has(k))el.set(k,elm());return el.get(k)}});
const ART={},ICON={again:'',home:''},document={createElement:elm,querySelector:()=>null};
window.__AF39={"""+method+"""};
"""+overlay+"""
const fixed="""+str(n==1).lower()+""";
const read=()=>[root.querySelector('.afqv-go'),root.querySelector('.afqv-again')].filter(x=>!x.hidden).map(x=>x.dataset.afqvAct);
for(const m of ['secret','dark']){
 setKind('loss',m);
 assert.deepEqual(read(),fixed?['go']:['again','go']);
}
gameMode='sky';af35MatchKind='';setKind('win','sky');assert.deepEqual(read(),fixed?['go']:['go','again']);
af36Run.lastMode='sky';setKind('win','sky');assert.deepEqual(read(),['go','again']);
gameMode='flag';playing=true;setKind('win','flag');assert.deepEqual(read(),['go']);
playing=false;window.__AFPMatchOpponent='online';window.__AFPLastOnlineMode='flag';let q=[];
window.AFPModeQueueV2={startModeQueue:(...a)=>q.push(a)};
setKind('loss','flag');assert.deepEqual(read(),['again','go']);
assert.equal(window.__AF39.replay(),true);assert.deepEqual(q,[['flag','flag']]);assert.equal(starts.length,0);
console.log(JSON.stringify({fixed,status:'all 9 overlay/queue assertions passed'}));
"""
 subprocess.run(['node','-e',js],check=True)
