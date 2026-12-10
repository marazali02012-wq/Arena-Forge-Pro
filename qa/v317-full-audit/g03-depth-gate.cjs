const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm'),assert=require('node:assert/strict');
const raw=fs.readFileSync(process.argv[2]);assert.equal(crypto.createHash('sha256').update(raw).digest('hex'),'c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c');
const s=raw.toString('utf8'), a=s.indexOf('function af316DepthOrdinary('), b=s.indexOf('// WebGL bodies are composited',a);assert(a>=0&&b>a);const code=s.slice(a,b);
function run({mode,lane,team,gp,px,dx,dy,kind},mutant=false){
 const g={isRoster:true,hp:100,heroType:'legacy',lane,team,x:200,px:gp,y:100}; const u={isRoster:true,hp:100,heroType:'atlas',lane:lane+1,team,x:200+dx,px,y:100+dy};
 if(kind==='dead')u.hp=0;if(kind==='boss')u.isBoss=true;if(kind==='buried')u.buried=true;if(kind==='legacy')u.heroType='legacy';
 const context={af321Mode:mode,window:{AFNewMinions:new Set(['atlas'])},elapsed:0,H:360,af264Hidden:()=>false,af264Buried:u=>!!u.buried,afp179IsBuried:()=>false,af320Resolve:u=>u,af320BodyPx:u=>u.px,laneX:x=>x,laneY:l=>l===lane?g.y:u.y,order:[g,u]};
 vm.createContext(context);vm.runInContext((mutant?code.replace("if(gp<H*.19)continue;",''):code)+'\nresult=af316DepthCuts(order);',context);return context.result;
}
let cases=0,positive=0,mutantsRejected=0;for(const mode of ['gl','2d'])for(const lane of [0,1])for(const team of ['ally','enemy'])for(const gp of [60,80,120])for(const px of [30,75,125])for(const dx of [0,20,200])for(const dy of [20,200])for(const kind of ['normal','dead','boss','buried','legacy']){
 const p={mode,lane,team,gp,px,dx,dy,kind};const expected=mode==='gl'&&gp>=68.4&&px<gp*.96&&dx<=(gp+px)*.27&&dy-px<gp*.12&&kind==='normal'?1<<(lane+1):0;
 assert.equal(run(p),expected,JSON.stringify(p));cases++;if(expected)positive++;if(run(p,true)!==expected)mutantsRejected++;
}assert(positive>0&&mutantsRejected>0);console.log(JSON.stringify({cases,positive,mutantsRejected,scope:'actual depth decision with stub coordinates/size; no raster, real GPU or natural match'}));
