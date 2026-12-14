const fs=require('fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]==='-'?0:process.argv[2]),h=x=>crypto.createHash('sha256').update(x).digest('hex');
const s=raw.toString(),manual=JSON.parse(fs.readFileSync(process.argv[3]));
a.equal(h(raw),'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
a.equal(manual.base,h(raw));a.equal(s.split(manual.old).length,2);
function cut(x,y){const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j);}
const visibility=s.match(/^document.addEventListener\('visibilitychange',\(\)=>\{if\(document.hidden&&playing&&!battlePaused\)[^\n]+/m)[0];
const pause=cut('function af274Pause(showOverlay=true)','function af274TutorialStart(');
const bindings=cut("$('af274PauseBtn')?.addEventListener('click'","$('af274Sound').addEventListener");
const exit=s.match(/^\$\('exitBattle'\).addEventListener\('click',[^\n]+/m)[0];
const back=cut(' function systemBack(){',' window.addEventListener(\'popstate\'');
const flush=s.match(/^window.addEventListener\('pagehide',\(\)=>\{if\(playing\)\{battlePaused=true;[^\n]+/m)[0];
const panelOrder=['af274Exit','af274Pause'].map(id=>s.indexOf("id='"+id+"';"));
a(panelOrder[0]>=0&&panelOrder[1]>panelOrder[0]);
a(/\.af274-overlay\{position:fixed;inset:0;z-index:99999;display:flex/.test(s));
a(!/#af274(?:Exit|Pause)[^{}]{0,60}\{[^{}]{0,160}(?:z-index|pointer-events):/.test(s));
const old="if(playing&&battlePaused)$('af274Pause').hidden=false",patch="if(playing&&battlePaused&&(window.__AFPDisguisedMatchActive||window.__AFPUseModeNetworkV1&&window.__AFPOnlineContext&&window.__AFPOnlineContext.active||($('af274Exit')?.hidden!==false&&$('af274Settings')?.hidden!==false)))$('af274Pause').hidden=false";
const corrected=visibility.replace(old,patch);a.notEqual(corrected,visibility);a.equal(s.split(visibility).length,2);
const cand=s.replace(visibility,corrected);a.equal(cand.replace(corrected,visibility),s);
const solo=h(cand), manualHash=h(s.replace(manual.old,manual.new));

a.equal(manualHash,manual.candidate);
const combinedHash=h(cand.replace(manual.old,manual.new));
a.equal(combinedHash,h(s.replace(manual.old,manual.new).replace(visibility,corrected)));
a.equal(cand.replace(manual.old,manual.new).replace(manual.new,manual.old).replace(corrected,visibility),s);
const cases=[];
for(const withManual of [false,true])for(const fixed of [false,true])for(const mode of ['plain-home','exit-home-resume','exit-home-back','exit-cancel-direct','settings-home','settings-home-back','online-home-back','online-pagehide-exit','disguised-pagehide-exit','echo-wait']){
 const nodes=new Map(),listeners=new Map();let nsave=0,forfeits=0,aborts=0,timers=0;
 const get=id=>{if(!nodes.has(id))nodes.set(id,{id,hidden:true,click(){this.cb?.()},addEventListener(n,cb){this.cb=cb},classList:{contains:()=>true}});return nodes.get(id);};
 const c={elapsed:12,afBattleDragAbort(){aborts++;},setTimeout(){timers++;},playing:true,battlePaused:false,pauseBeforeHide:false,gameMode:mode==='echo-wait'?'echo':'arena',af203Run:{waiting:mode==='echo-wait'},af274Settings:{sound:false,music:false},performance:{now:()=>55},window:{addEventListener(n,fn){listeners.set(n,fn)},__AFPUseModeNetworkV1:mode.startsWith('online-'),__AFPOnlineContext:{active:mode.startsWith('online-')},__AFPDisguisedMatchActive:mode.startsWith('disguised-')},document:{hidden:false,getElementById:get,addEventListener(n,fn){listeners.set(n,fn)}},location:{hostname:'appassets.androidplatform.net'},$:get,af328Tip:()=>'',saveProfile(){nsave++;},af274ExitBattle(){forfeits++;},af274Toast(){},closeRoadDialogOnBack:()=>false,current:()=> 'battle-live',console};
 vm.createContext(c);vm.runInContext((fixed?corrected:visibility)+flush+(withManual?pause.replace(manual.old,manual.new):pause)+bindings+exit+back,c);
 const navigation=c.window.AFPAndroidNavigation;
 const top=()=>!get('af274Settings').hidden?'settings':!get('af274Pause').hidden?'pause':!get('af274Exit').hidden?'exit':null;
 const snap=()=>({pause:!get('af274Pause').hidden,exit:!get('af274Exit').hidden,settings:!get('af274Settings').hidden,paused:c.battlePaused,top:top()});
 if(mode.startsWith('exit-')){a(navigation.back());a(navigation.back());a.equal(top(),'exit');}
 if(mode.startsWith('settings-home')){navigation.back();get('af274OpenSettings').click();a.equal(top(),'settings');}
 if(mode.endsWith('pagehide-exit')){navigation.back();a.equal(top(),'exit');listeners.get('pagehide')();}
 if(mode!=='exit-cancel-direct'){c.document.hidden=true;listeners.get('visibilitychange')();c.document.hidden=false;listeners.get('visibilitychange')();}
 const after=snap();
 if(mode.startsWith('exit-home')){a(after.exit&&after.paused);a.equal(after.pause,!fixed);a.equal(after.top,fixed?'exit':'pause');}
 if(mode==='plain-home'||mode==='echo-wait')a.equal(after.top,'pause');
 if(mode.startsWith('settings-home')){a(after.settings);a.equal(after.pause,!fixed);}
 if(mode==='settings-home-back'){navigation.back();a.equal(top(),'pause');get('af274Resume').click();a.equal(top(),null);}
 if(mode==='exit-cancel-direct'){get('af274ExitNo').click();a.equal(top(),null);a.equal(c.battlePaused,false);}
 if(mode==='online-home-back'){a.equal(after.top,null);a.equal(after.paused,false);navigation.back();a.equal(top(),'exit');navigation.back();a.equal(top(),null);}
 if(mode==='exit-home-resume'){
  // Action exposed by the topmost body sibling: on stock user sees Resume, not ExitNo.
  get(top()==='pause'?'af274Resume':'af274ExitNo').click();
  a.equal(c.battlePaused,false);a.equal(get('af274Exit').hidden,fixed);
 }
 if(mode==='exit-home-back'){navigation.back();a.equal(top(),'pause');a(get('af274Exit').hidden);get('af274Resume').click();a.equal(top(),null);}
 if(mode.endsWith('pagehide-exit')){a(after.pause&&after.exit&&after.paused);navigation.back();a(get('af274Exit').hidden);a.equal(top(),null);a.equal(c.battlePaused,false);}
 if(mode==='echo-wait'){get('af274Resume').click();a(c.battlePaused);a.equal(top(),null);}
 a.equal(forfeits,0);
 a.equal(timers,0);a.equal(c.elapsed,12);
 cases.push({withManual,fixed,mode,after,end:snap(),nsave,forfeits,timers,aborts,elapsed:c.elapsed});
}
for(const r of cases.filter(x=>x.fixed)){
 const before=cases.find(x=>x.withManual===r.withManual&&x.mode===r.mode&&!x.fixed);
 for(const k of ['nsave','forfeits','timers','aborts','elapsed'])a.equal(r[k],before[k],r.mode+':'+k);
 if(r.mode.startsWith('online-')||r.mode.startsWith('disguised-'))for(const k of ['after','end'])a.deepEqual(r[k],before[k]);
}
console.log(JSON.stringify({base:h(s),candidate:solo,manual:manualHash,combined:combinedHash,cases,scope:'Synthetic exact HTML handler + CSS source stacking, no native Android confirmation.'}));

