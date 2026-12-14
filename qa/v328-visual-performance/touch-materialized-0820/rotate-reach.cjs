const fs=require('node:fs'),vm=require('node:vm'),a=require('node:assert/strict'),crypto=require('node:crypto');
const raw=fs.readFileSync(process.argv[2]),s=raw.toString(),h=x=>crypto.createHash('sha256').update(x).digest('hex');
a.equal(h(raw),'54ba781a9f15525d13366a3974449355369cfa19a7d33c75525ac1ce0d1410e8');
const m=JSON.parse(fs.readFileSync(process.argv[3])),j=JSON.parse(fs.readFileSync(process.argv[4])),d=JSON.parse(fs.readFileSync(process.argv[5]));
let final=s;
for(const [x,y] of [...m.changes.map(g=>[g.old,g.new]),d]){a.equal(final.split(x).length,2);final=final.replace(x,y);}
a.equal(h(final),j.candidate);a.equal(j.candidate,'aec19030ea041b4445eff65043f61fcb78749d9642c470e564efdfa42fca19cd');
function cut(x,y,last=false){const i=last?final.lastIndexOf(x):final.indexOf(x),j=final.indexOf(y,i+x.length);a(i>=0&&j>i,x);return final.slice(i,j);}
a(final.includes('#stage{position:fixed;inset:0;width:100vw;height:100vh;height:100dvh;overflow:hidden'));a(final.includes('#game{display:block;width:100%;height:100%;position:absolute;inset:0}'));
a(final.includes('viewport-fit=cover'));a(final.includes('user-scalable=no'));a(final.includes("stage=root.querySelector('.afqv-stage')"));
a(final.includes("@media(orientation:portrait){#rotatePrompt{display:grid;}}"));
const size=cut('function updateLaneMetrics(){',"window.addEventListener('resize',resize");
const lay=cut('const AF310_ARENA_ROWS=','/* Shared visual-mode bridge');
const lane=cut('function laneY(l,x){','function poly(');
const orientation=cut('var af327RotPaused=false;','try{const mq=window.matchMedia');
const results=[];
for(const dim of [740,800])for(const dpr of [1.5,2.25])for(const mode of ['arena','boss']){
 let stage={clientWidth:dim,clientHeight:360},cv={style:{}},pausedBox={hidden:true};
 const panel={getBoundingClientRect(){const H=stage.clientHeight;const strip=mode==='boss'?Math.max(86,Math.min(.24*H,98)):Math.max(74,Math.min(.19*H,150));return {top:H-strip,height:strip};}};
 cv.getBoundingClientRect=()=>({left:0,top:0,width:Number.parseFloat(cv.style.width),height:Number.parseFloat(cv.style.height)});
 const C={W:0,H:0,DPR:1,stage,canvas:cv,playing:true,battlePaused:false,cachedPanelTop:0,window:{__AFPBattleSceneFrameReady:true,__afpKbdHeld:()=>false},
  document:{querySelector:()=>panel,querySelectorAll:()=>[],getElementById:id=>id==='af274Pause'?pausedBox:{}},
  ctx:{setTransform(){}},AF321:{preferredDPR:()=>dpr},AF_LANE_CENTERS:[.35,.5,.65],af324UpdateMovePacing(){},drawBackground(){},draw(){},
  getComputedStyle:()=>({display:stage.clientHeight>stage.clientWidth?'grid':'none'}),af274Pause(show){C.battlePaused=true;pausedBox.hidden=!show;},console};
 vm.createContext(C);vm.runInContext(lay+lane+size+orientation,C);
 const dims=[];
 for(const [w,z] of [[dim,360],[360,dim],[dim,360],[dim===740?800:740,360]]){
  stage.clientWidth=w;stage.clientHeight=z;C.resize();C.af327OrientationGuard();
  const rect=cv.getBoundingClientRect(),P=panel.getBoundingClientRect();
  a.equal(C.W/rect.width,1);a.equal(C.H/rect.height,1);a.equal(cv.width,Math.floor(C.W*dpr));a.equal(cv.height,Math.floor(C.H*dpr));
  a.equal(P.top-rect.top,(P.top-rect.top)*C.H/rect.height);
  dims.push({logical:[C.W,C.H],css:[rect.width,rect.height],backing:[cv.width,cv.height],rawPanel:Math.round(P.top*100)/100,portrait:z>w,paused:C.battlePaused});
  if(z===360&&C.battlePaused){a(!pausedBox.hidden);C.battlePaused=false;}
 }
 results.push({dim,dpr,mode,dims});
}
console.log(JSON.stringify({base:h(raw),candidate:h(final),results,scope:'Exact resize/orientation guards with app CSS geometry modeled, not CSS cascade browser or native WebView delivery.'}));
