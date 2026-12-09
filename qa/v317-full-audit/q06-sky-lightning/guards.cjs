const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs');
const b={_afpBossArtKey:'boss.storm_dragon'}, u={x:.58,lane:1};
const calls=[];
const ctx=vm.createContext({gameMode:'sky',playing:true,elapsed:30,H:360,units:[b],
 af264Hidden:u=>u.hidden,af264Buried:u=>u.buried,afp179IsBuried:u=>u.under,
 af320BodyPx:()=>40,af320Resolve:()=>null,laneX:x=>x*600,laneY:l=>90+l*45,
 af285FxFrame:(...a)=>calls.push(a)});
vm.runInContext(fs.readFileSync('lightning.js','utf8'),ctx);
const mark=(o,hp,boss=b)=>ctx.af317LightningMark(boss,o,hp);
const draw=(n)=>{calls.length=0;ctx.af317LightningDraw();assert.equal(calls.length,n);};
mark(u,0);mark({...u,hidden:true},12);mark({...u,buried:true},12);
mark({...u,under:true},12);mark({...u,_afp177CaptiveBy:b},12);
mark(u,12,{_afpBossArtKey:'afp263:boss_ucurum_ejderi'});draw(0);
ctx.gameMode='duel';mark(u,12);ctx.gameMode='sky';draw(0);
for(let i=0;i<7;i++)mark({...u,x:.58+i*.02},12);
draw(4);assert.equal(calls[0][1],2);assert.equal(calls[0][3],135);
ctx.units=[{...b}];draw(0); // another boss or new match may not inherit the mark
ctx.units=[b];ctx.elapsed+=.37;draw(0);
console.log('0 HP, hidden, buried, captive, wrong mode/boss, cap, replay, expiry: pass');
