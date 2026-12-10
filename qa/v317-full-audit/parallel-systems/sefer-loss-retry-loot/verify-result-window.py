"""Exercise exact AFQV watch + compute functions through two independent results."""
from pathlib import Path
import sys, subprocess
s=Path(sys.argv[1]).read_text()
watch=s[s.index("let start=null,wasPlaying=false,live=false,af263RaidKind='';"):s.index('/* ---- maç başı / sonu farkı ---- */')]
compute=s[s.index('function sumObj(o){let s=0;'):s.index('let root=null,stage=null,lastInfo=null,timers=[];')]
js=r"""
const assert=require('node:assert/strict');
let isPlaying=false, observer=null, calls=0;
const classes=new Set(['hide']);
const hud={classList:{contains:x=>classes.has(x)}};
const $=id=>id==='hud'?hud:null;
const window={}, ART={};
const playing=()=>isPlaying;
const hide=()=>{};
const num=v=>Math.max(0,+v||0);
let profile={credits:250,xp:0,level:1,seasonPass:{xp:0}};
const readProfile=()=>{calls++;return structuredClone(profile);};
class MutationObserver { constructor(f){observer=f;} observe(){} }
const setInterval=()=>{};
"""+watch+compute+r"""
const gain=(key,x)=>x.tiles.find(t=>t[1]===key)?.[2]||0;
const set=(adding,removing,p)=>{for(const k of adding)classes.add(k);for(const k of removing)classes.delete(k);isPlaying=p;observer();poll();};
bindHud();
set(['battle-live'],['hide'],true);
profile={...profile,credits:290,xp:35,seasonPass:{xp:45}};
set(['battle-ended'],[],false);
let loss=compute({v:'loss',gain:{credits:40,tp:35}});
assert.deepEqual([gain('Kredi',loss),loss.tp,loss.season],[40,35,45]);
set([],['battle-ended'],true);
profile={...profile,credits:572,xp:35,level:2,seasonPass:{xp:165}};
set(['battle-ended'],[],false);
let win=compute({v:'win',gain:{credits:282,tp:100}});
console.log(JSON.stringify({loss:[gain('Kredi',loss),loss.tp,loss.season],win:[gain('Kredi',win),win.tp,win.season],calls,profile}));
assert.deepEqual([gain('Kredi',win),win.tp,win.season],[282,100,120],"result must exclude the prior match's receipts on direct replay");
set(['hide'],['battle-live','battle-ended'],false);
set(['battle-live'],['hide'],true);
profile={...profile,credits:632,xp:45,seasonPass:{xp:178}};
set(['battle-ended'],[],false);
let fromMenu=compute({v:'loss',gain:{credits:60,tp:10}});
assert.deepEqual([gain('Kredi',fromMenu),fromMenu.tp,fromMenu.season],[60,10,13]);
assert.deepEqual(profile,{credits:632,xp:45,level:2,seasonPass:{xp:178}});
// Fresh lobby then an AFK loss still renders zero and preserves the next win.
set(['hide'],['battle-live','battle-ended'],false);
set(['battle-live'],['hide'],true);
set(['battle-ended'],[],false);
let idle=compute({v:'loss',gain:{credits:0,tp:0}});
assert.deepEqual([gain('Kredi',idle),idle.tp,idle.season],[0,0,0]);
set([],['battle-ended'],true);
profile={...profile,credits:732,xp:65,seasonPass:{xp:208}};
set(['battle-ended'],[],false);
let afterIdle=compute({v:'win',gain:{credits:100,tp:20}});
assert.deepEqual([gain('Kredi',afterIdle),afterIdle.tp,afterIdle.season],[100,20,30]);
assert.deepEqual(profile,{credits:732,xp:65,level:2,seasonPass:{xp:208}});
console.log('PASS: old menu entry, AFK 0, and good result after AFK');
"""
raise SystemExit(subprocess.run(['node','-e',js]).returncode)
