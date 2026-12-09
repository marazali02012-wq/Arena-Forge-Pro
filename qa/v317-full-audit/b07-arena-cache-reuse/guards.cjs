const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const src=fs.readFileSync(process.argv[2],'utf8');
const start=src.indexOf('function drawBackground(){');
const stop=src.indexOf("/* v3.21: the v2.21",start);
assert(start>=0&&stop>start);
const counter={width:0,height:0,newCanvas:0,clear:0,copy:0,direct:0};
const panel={classList:{contains:()=>false,remove(){}}};
const t={counter, W:800,H:360,DPR:1,gameMode:'arena', playing:true, $:()=>panel,stage:panel,
  AF310_ARENA_ROWS:{},ctx:{drawImage(){counter.direct++},clearRect(){}},canvas:{width:800,height:360},
  arenaKey:'aftower0',af349ArenaKeyForCurrentMode:()=>t.arenaKey,syncArenaToTrophies(){},
  profile:{arena:'main',worldLevel:1},ARENA_DATA:{},af310DragonLayout:null,
  battlefieldCacheCanvas:null,battlefieldCacheKey:'',battlefieldBackgroundRenders:0,
  enemyHP:[20,20,20],allyTowerHP:[20,20,20],cachedPanelTop:240,selectedBattleSlot:-1,
  laneChosen:false,selectedLane:0,AF345_PORTAL_USE_INTEGRATED_EXITS:false,
  art:true,drawAFRebuiltArena:()=>t.art,drawAFPortalBattlefield(){},
  document:{createElement(tag){
    assert.equal(tag,'canvas');counter.newCanvas++;
    let w=300,h=150;
    const painter={drawImage(){counter.copy++},clearRect(x,y,a,b){assert.deepEqual([x,y,a,b],[0,0,w,h]);counter.clear++}};
    return {get width(){return w}, set width(n){w=n;counter.width++},
      get height(){return h},set height(n){h=n;counter.height++},
      getContext(type,{alpha}){assert.equal(type,'2d');assert.equal(alpha,false); return painter}};
  }}};
t.window=t;
vm.createContext(t);vm.runInContext(src.slice(start,stop),t);
t.drawBackground();assert.equal(counter.newCanvas,1);
assert.equal(counter.copy,1);const cache=t.battlefieldCacheCanvas;
t.drawBackground();assert.equal(counter.direct,1);assert.equal(counter.copy,1);
t.selectedBattleSlot=0;t.laneChosen=true;
for(let i=0;i<30;i++){t.selectedLane=i%3;t.drawBackground()}
assert.equal(t.battlefieldCacheCanvas,cache);assert.equal(counter.copy,31);
assert.deepEqual([counter.width,counter.height],[1,1],'same-size repaint must not repeatedly reset bitmap backing');
assert.equal(counter.clear,30);
t.W=740;t.canvas.width=740;t.drawBackground();
assert.deepEqual([counter.width,counter.height],[2,1]);
assert.equal(t.battlefieldCacheCanvas.width,740);
t.art=false;t.arenaKey='aftower2';t.drawBackground();assert.equal(t.battlefieldCacheCanvas,null);
t.art=true;t.drawBackground();assert.equal(counter.newCanvas,2);
assert.equal(counter.copy,33);assert.equal(t.battlefieldCacheCanvas.width,740);
console.log('PASS: resize once, 30 same-size repaints retain allocation; real resize, fallback reset, recovery and cache hit kept');
