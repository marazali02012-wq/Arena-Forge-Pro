'use strict';
const fs=require('fs'),vm=require('vm'),a=require('assert/strict'),sha=b=>require('crypto').createHash('sha256').update(b).digest('hex');
const raw=fs.readFileSync(process.argv[2]);a.equal(sha(raw),'624ddc1c74dd329de7a141b3751f13695c379890f11088ef769660b14255a6bf');const s=raw.toString();
const cut=(x,y)=>{const p=s.indexOf(x),q=s.indexOf(y,p+x.length);a(p>=0&&q>p);return s.slice(p,q)};
const geom=cut('const geometry=','\n const frames = 8;'),helpers=cut('const afFL=','\n function draw(u, ctx, now, x, y, px)');
// Limit extraction to the actual FL helpers (some later declarations contain unrelated assets).
const last=helpers.indexOf('function afFLOffset('),end=helpers.indexOf('\n }',last)+3;const fl=helpers.slice(0,end);
const draw=cut('function draw(u, ctx, now, x, y, px) {','\n }')+'\n }';
const marker='   const distance = (u.x - st.x) * moveDir;';
const rep=`   // Projection-only redraws must not advance or replace canonical animation anchors.
   // Use a temporary state for a second paint at a different screen position/scale.
   if(st.paintAt===now&&st.x===u.x&&st.lane===u.lane&&st.hp===u.hp&&st.hits===hits&&
      st.hitFlash===(u.hitFlash||0)&&st.paintFacing===facing&&st.paintGhost===!!u._afBattleGhost&&
      (st.paintX!==x||st.paintPx!==px)){
     st={...st,flX:x,pawX:x,a02X:x};
   }
   st.paintAt=now;st.paintX=x;st.paintPx=px;st.paintFacing=facing;st.paintGhost=!!u._afBattleGhost;
`+marker;
a.equal(draw.split(marker).length,2);const candidate=draw.replace(marker,rep);a.equal(candidate.replace(rep,marker),draw);
const ids=JSON.parse(cut('const manifest=',';').slice('const manifest='.length));let cases=0,red=0,unaffected=0;const records=[];
// Execute actual common atlas draw and FL helpers; specialized draw hooks intentionally return null.
function run(code,id,w,dir,lane,shift,resize,repeat){let paint;const c={window:{},motion:new WeakMap(),frames:8,has:()=>true,preload(){},afBulkDrawAtlas:()=>null,afBulkExtraPose:()=>null,drawFrame(_ctx,t,state,frame,x,y,px,team,alpha,invalid,facing,_bulk,_extra,pawFrame,bridge){paint={state,frame,x,y,px,pawFrame,bridge};return paint;}};for(const n of ['afA04Draw','afA05Draw','afA08Draw','afA09Draw','afA10SpriteDraw','afA11Draw','afA12Draw','afA02Draw'])c[n]=()=>null;vm.createContext(c);vm.runInContext(geom+'\n'+fl+'\n'+code,c);const u={heroType:id,x:.5,lane,hp:100,team:dir===1?'ally':'enemy',facingDir:dir};const p=(t,dx=0,off=0,px=48)=>{u.x+=dx*dir/w;const x=u.x*w+dir*off;c.draw(u,{},t,x,180,px);const st=c.motion.get(u);return {paint:JSON.parse(JSON.stringify(paint)),walk:st.walk,flX:st.flX,pawX:st.pawX,pawPhase:st.pawPhase};};p(1);const first=p(1.05,4);if(repeat)p(1.05,0,shift,resize?60:48);const after=p(1.1,3);return {first,after};}
for(const id of Object.keys(ids))for(const w of [740,800])for(const dir of [-1,1])for(const lane of [0,1,2])for(const [shift,resize] of [[-10,false],[10,false],[-80,false],[80,false],[0,true],[10,true]]){
 const old=run(draw,id,w,dir,lane,shift,resize,false),oldReplay=run(draw,id,w,dir,lane,shift,resize,true),n=run(candidate,id,w,dir,lane,shift,resize,false),nReplay=run(candidate,id,w,dir,lane,shift,resize,true);
 a.deepEqual(n,old);a.deepEqual(nReplay.after,n.after,id+' '+shift+' '+resize);if(JSON.stringify(oldReplay.after)!==JSON.stringify(old.after)){red++;records.push(id)}else unaffected++;cases++;
}
console.log(JSON.stringify({cases,red,unaffected,affected:[...new Set(records)],scope:'actual AFNewMinions common draw/FL state and mock drawFrame; specialized atlas hooks stubbed; not native'}));
if(process.argv[3]){const out=s.replace(draw,()=>candidate);a.equal(out.replace(candidate,()=>draw),s);fs.writeFileSync(process.argv[3],out,{flag:'wx',mode:0o600});console.log(sha(out),Buffer.byteLength(out));}
