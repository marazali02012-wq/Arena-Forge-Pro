'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{test}=require('node:test');
const s=fs.readFileSync(process.env.AFP_HTML,'utf8');
const a=s.indexOf("$('wave').textContent=",s.indexOf('function updateHUD(){'));
const first=s.indexOf("{const c=window.__AFPOnlineContext,s=window.__AFPColossusState,cap=",s.indexOf('function updateHUD(){'));
const start=first>=0&&first<a?first:a,end=s.indexOf(' /* v3.60.263 AH */',start);assert(start>=0&&end>start);
function fixture(){const nodes={wave:{textContent:''},afpObjectiveCaption:{textContent:'RAKİP PORTALI · CAN '}};const c={window:{__AFPOnlineContext:{active:true,modeId:'colossus'},__AFPColossusState:{score:{ally:32.3,enemy:12.6}}},playing:true,gameMode:'duel',enemySharedHP:200,TOWER_MAX_HP:400,$:id=>nodes[id]};vm.createContext(c);return {c,nodes,update:()=>vm.runInContext(s.slice(start,end),c)};}
test('Kolosus shows control score instead of unrelated portal HP',()=>{const f=fixture();f.update();assert.equal(f.nodes.afpObjectiveCaption.textContent,'KOLOSUS · KONTROL ');assert.equal(f.nodes.wave.textContent,'32 : 13 / 100');});
test('normal Arena and stale Kolosus context restore original portal text',()=>{const f=fixture();f.update();f.c.window.__AFPOnlineContext.modeId='arena';f.update();assert.equal(f.nodes.afpObjectiveCaption.textContent,'RAKİP PORTALI · CAN ');assert.equal(f.nodes.wave.textContent,'50%');f.c.window.__AFPOnlineContext.modeId='colossus';f.c.playing=false;f.update();assert.equal(f.nodes.wave.textContent,'50%');f.c.playing=true;f.c.gameMode='boss';f.update();assert.equal(f.nodes.wave.textContent,'50%');});
test('Kolosus ground marker is flattened, not a vertical floating disk',()=>{const a=s.indexOf(' const drawWithColossus=draw;'),b=s.indexOf(' const timeoutWithColossus=',a);assert(a>=0&&b>a);assert.match(s.slice(a,b),/ctx\.ellipse\(x,y,Math\.max\(16,H\*\.038\),Math\.max\(4,H\*\.013\),0,0,Math\.PI\*2\)/);});
