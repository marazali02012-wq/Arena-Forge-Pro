'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const source=fs.readFileSync(process.env.AFP_CLIENT||__dirname+'/client.cjs','utf8');
const start=source.indexOf("      const managed=window.afpManagedMode?.()&&ctx?.matchId;");
const end=source.indexOf("}`);",start)+1;
assert.ok(start>=0&&end>start);
const code=source.slice(start,end);
function fixture({delta=25,after=125,withCup=true}={}){
 let complete,refresh=0,saves=0;
 const profile={trophies:100,afpModeRewards:{}};
 const ctx={matchId:'first'};
 const line={textContent:''};
 const window={__AFPOnlineContext:ctx,afpManagedMode:()=>true,afpReadMode:()=>new Promise(r=>complete=r),dispatchEvent(){},__AFPModeRewardPanelRefreshV37858(){refresh++}};
 const env={window,ctx,profile,playing:false,modeId:'arena',st:'rewarded',v:1,txt:'',opts:{},info:withCup?{trophy:{ok:true,authoritative:true,applied:true,duplicate:false,roomId:'first',delta,after}}:{},endGame(){},saveProfile(){saves++;return true},$:()=>line,Event:class{}};
 vm.runInNewContext(code,env);
 return {env,line,profile,finish:async ok=>{complete(ok);await new Promise(setImmediate)},get refresh(){return refresh},get saves(){return saves}};
}
for(const [delta,after] of [[25,125],[-20,80],[0,100]])test('current match result '+delta,async()=>{const f=fixture({delta,after});await f.finish(true);assert.equal(f.profile.trophies,after);assert.match(f.line.textContent,/sunucu kaydından alındı/);assert.equal(f.refresh,1);assert.ok(f.line.textContent.endsWith('toplam '+after+'.'))});
test('previous match receipt cannot repaint newer result',async()=>{const f=fixture();f.env.window.__AFPOnlineContext={matchId:'second'};f.line.textContent='Kupa +25, toplam 150.';f.profile.trophies=150;await f.finish(true);assert.equal(f.line.textContent,'Kupa +25, toplam 150.');assert.equal(f.profile.trophies,150);assert.equal(f.refresh,0)});
test('changed account or active game remains protected',async()=>{for(const mode of ['account','playing']){const f=fixture();if(mode==='account')f.env.profile={trophies:12};else f.env.playing=true;f.line.textContent='new screen';await f.finish(true);assert.equal(f.line.textContent,'new screen');assert.equal(f.refresh,0)}});
test('no trophy receipt does not invent award',async()=>{const f=fixture({withCup:false});await f.finish(false);assert.equal(f.profile.trophies,100);assert.equal(f.line.textContent,'Bulut kaydını kontrol et.');assert.equal(f.saves,0)});
