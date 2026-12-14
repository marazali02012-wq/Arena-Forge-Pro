'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const pins=['a1f859a00693697463e48dfec002fa7b6a09c864d8a190cbbd4c886d035d7bdf','64fbc0db644eefba2d8f538859310cb736f4418ae49be5058a89a80f9726e59d'];
function load(p,i){const raw=fs.readFileSync(p);a.equal(sha(raw),pins[i]);const s=raw.toString(),cut=(x,y)=>{const i=s.indexOf(x),j=s.indexOf(y,i+x.length);a(i>=0&&j>i,x);return s.slice(i,j)},line=x=>s.match(new RegExp(x+'(\\[\\[.*?\\]\\])'))[0]+';';
 const fl=cut('const afFL=','\n function draw(u, ctx, now, x, y, px)'),j=fl.indexOf('\n }',fl.indexOf('function afFLOffset('))+3;
 return new vm.Script([cut('const geometry=','\n const frames = 8;'),fl.slice(0,j),'const '+line('afA08Boxes='),'const '+line('afA08Sockets='),cut('function afA08Draw(u,ctx,','\n}')+'\n}',cut('function draw(u, ctx, now, x, y, px) {','\n\n function drawFallen'),cut('function laneX(t){','\n')].join('\n'));}
const scripts=pins.map((_,i)=>load(process.argv[i+2],i));
function run(script,width,dir,lane,start,off,mode,oracle=false){let paint=[];const noop=()=>{},ctx={globalAlpha:1,save:noop,restore:noop,translate:(...x)=>paint.push(x),scale:(...x)=>paint.push(x),drawImage:(_,...x)=>paint.push(x)};
 const u={heroType:'afn_zincir_kiran',x:start,lane,hp:100,team:dir===1?'ally':'enemy',facingDir:dir,_afCrowdWantsMove:true};
 const E={W:width,window:{__AF285Pose:u=>u._af285S?{state:'attack',frame:4}:null},frames:8,motion:new WeakMap(),has:()=>true,preload:noop,afA08Preload:noop,afA08Image:{},ready:()=>true,afBulkDrawAtlas:()=>null,afBulkExtraPose:()=>null,drawFrame(){throw Error('fallback')}};script.runInNewContext(E);
 const snap=(t,px=48,offset=off)=>{paint=[];const out=E.draw(u,ctx,t,E.laneX(u.x)+offset,100+u.lane*60,px);const st=E.motion.get(u);return JSON.parse(JSON.stringify({out,paint,walk:st.walk,flX:st.flX,world:[u.x,u.lane,u.hp,u.facingDir]}))};
 snap(1);u.x+=dir*.004;snap(1.016);u.x+=dir*.004;const before=snap(1.032);
 const resized=mode.startsWith('width'),turn=mode.includes('turn'),nextW=width===740?800:740;
 if(mode==='transient'){E.W=nextW;snap(1.032,52,off+9);E.W=width;const again=snap(1.032);a.deepEqual(again,before);}
 const st=E.motion.get(u),prior=E.laneX(st.x);if(resized)E.W=nextW;if(mode==='width-lane')u.lane=(lane+1)%3;
 // Independent oracle: adjust *only* prior stored screen X by the difference of projections of the same world point.
 if(oracle&&resized&&mode!=='width-lane')st.flX+=E.laneX(st.x)-prior;
 if(turn)u.facingDir=-dir;
 if(mode==='width-special'){u._af285S=2;u._af285A=1.04;u._af285B=1.4;u._af285C={done:true};}
 if(mode==='width-hurt')u.hp-=10;
 if(mode!=='width-idle')u.x+=u.facingDir*.007;
 const after=snap(1.048);u.x+=u.facingDir*.007;const later=snap(1.064);
 return {before,after,later};}
let cases=0,red=0,controls=0,regression=0;const by={};
for(const w of [740,800])for(const d of [-1,1])for(const lane of [0,1,2])for(const x of [.30,.50,.70])for(const off of [-8,0,8])for(const mode of ['width-walk','width-turn','width-special','width-hurt','width-idle','width-lane','steady','steady-turn','transient']){
 const old=run(scripts[0],w,d,lane,x,off,mode),neo=run(scripts[1],w,d,lane,x,off,mode),expect=run(scripts[0],w,d,lane,x,off,mode,true);a.deepEqual(neo,expect,JSON.stringify({w,d,lane,x,off,mode}));
 const changed=JSON.stringify(old)!==JSON.stringify(neo);if(changed){a(mode.startsWith('width')&&mode!=='width-lane');red++;by[mode]=(by[mode]||0)+1;}else controls++;
 if(!mode.startsWith('width')||mode==='width-lane'){a.deepEqual(neo,old);regression++;}cases++;
}
a(red>0);console.log(JSON.stringify({cases,red,controls,regression,by,scope:'actual M59 A08 and common atlas/foot-lock math; width model, mock Canvas, not physical resize or match'}));
