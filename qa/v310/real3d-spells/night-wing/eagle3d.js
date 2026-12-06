const afV310Eagles=[], afV310EagleMeshes=new WeakMap();
function afV310EagleStart(ev){
 if(ev.sp?.id!=='al_blades')return;
 afV310Eagles.push({ev,hit:null});
 if(afV310Eagles.length>16)afV310Eagles.shift();
}
function afV310EagleHit(ev,x,zone){
 const a=afV310Eagles.find(r=>r.ev===ev);
 if(a&&Number.isFinite(x))a.hit={x,t:elapsed,zone:!!zone};
}
function afV310EagleMesh(s){
 let m=afV310EagleMeshes.get(s);if(m)return m;
 const pts=[],lo=LOW_POWER_DEVICE;
 function tri(a,b,c,k){
  const q=b.map((v,i)=>v-a[i]),r=c.map((v,i)=>v-a[i]),n=[q[1]*r[2]-q[2]*r[1],q[2]*r[0]-q[0]*r[2],q[0]*r[1]-q[1]*r[0]],d=Math.hypot(...n);
  if(d>1e-8)for(const p of [a,b,c])pts.push(...p,...n.map(x=>x/d),k);
 }
 function prism(t,n,e,r,side,k){
  const a=[t,n,e],b=a.map(p=>[p[0]-.032,p[1],p[2]-r]);
  tri(...a,k);tri(b[2],b[1],b[0],k-.14);
  for(let i=0;i<3;i++){const j=(i+1)%3;tri(a[i],b[i],a[j],side);tri(a[j],b[i],b[j],side);}
 }
 const sections=[];
 const begin=()=>pts.length/7,end=(a)=>sections.push([a,pts.length/7-a]);
 let a=begin();
 for(const d of [-1,1]){
  const p=(x,y,z)=>[x,d*y,z];
  prism(p(.34,.13,.08),p(.14,.69,.14),p(-.51,.38,.08),.085,-54.35,-54.15);
  prism(p(.14,.69,.14),p(-.07,1.32,.13),p(-.47,.73,.07),.070,-54.48,-54.26);
  const n=lo?5:8;
  for(let i=0;i<n;i++){
   const t=i/(n-1),y=.32+.83*t,x=.14-.17*t,extend=.54+.19*t;
   const z=.10+.09*Math.sin(t*2.7);
   prism(p(x+.025,y-.10,z),p(x-.13,y+.08,z+.03),p(x-extend,y+.23+.14*t,z-.055),.043,i%3===0?-55.46:-54.75,i%3===0?-55.26:-54.55);
  }
  prism(p(-.38,.045,.02),p(-.44,.15,.02),p(-.96,.25,-.02),.044,-55.20,-54.74);
 }
 const ring=[[.08,-.22,.055],[.08,0,-.16],[.08,.22,.055],[.08,0,.22]];
 for(let i=0;i<4;i++){
  tri([-.58,0,.025],ring[i],ring[(i+1)%4],-54.38);
  tri([.59,0,.077],ring[(i+1)%4],ring[i],-54.32);
 }
 const a0=[.44,-.105,.23],a1=[.44,.105,.23],a2=[.57,0,.38],beak=[.90,0,.195],jaw=[.54,0,.105];
 tri(a0,a2,beak,-55.79);tri(a1,beak,a2,-55.79);tri(a0,beak,jaw,-55.55);tri(a1,jaw,beak,-55.55);end(a);
 a=begin();
 const n=lo?6:11;
 for(let i=0;i<n;i++){
  const t=i*6.2831853/n,p=(q,r,z)=>[Math.cos(q)*r,Math.sin(q)*r,z];
  const b=t+.26,left=p(t,.38,.03),right=p(b,.48,.05),tip=p(b,1.03,.66+.20*Math.sin(i*2.9));
  prism(left,right,tip,.11,-56.61,i%2?-56.32:-57.40);
 }
 end(a);a=begin();
 for(let i=0;i<n;i++){
  const t=i*6.2831853/n,p=(q,r,z)=>[Math.cos(q)*r,Math.sin(q)*r*.71,z];
  tri(p(t,1.03,.045),p(t+.32,1.03,.045),p(t+.35,.81,.14),-57.65);
  tri(p(t,1.03,.045),p(t+.35,.81,.14),p(t,.84,.13),-57.35);
 }
 end(a);
 const gl=s.gl,buffer=gl.createBuffer();if(!buffer)throw Error('Eagle mesh');
 gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(pts),gl.STATIC_DRAW);
 m={buffer,sections};afV310EagleMeshes.set(s,m);return m;
}
function afV310EagleDraw(now){
 for(let i=afV310Eagles.length-1;i>=0;i--){
  const {ev,hit}=afV310Eagles[i];
  if(hit?now>=hit.t+(hit.zone?4:.66):now>ev.t1+.04)afV310Eagles.splice(i,1);
 }
 if(!afV310Eagles.length)return;
 try{
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {gl,u,canvas}=s,m=afV310EagleMesh(s);
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const put=(j,e,wx,t,alpha)=>{
   if(alpha<=0)return;
   const d=e.side.team==='ally'?1:-1,x=laneX(wx),y=laneY(e.lane,x);
   const roll=j===0?d*(.41+.07*Math.sin(t*12)):0;
   gl.uniform2f(u.Center,x,y-(j===0?13+21*Math.sin(Math.PI*t):2));
   gl.uniform1f(u.Dir,d);gl.uniform2f(u.Turn,Math.cos(roll),Math.sin(roll));
   gl.uniform3f(u.Scale,j===0?31+e.lane*2:j===2?W*.84*.09:33+e.lane*3,j===0?19:j===2?17:15,j===0?23:31);
   gl.uniform3f(u.Eagle,t,j,d);gl.uniform1f(u.Opacity,alpha);
   try{s.bind(m.buffer);gl.drawArrays(gl.TRIANGLES,...m.sections[j]);}finally{s.bind(s.windBuffer);}
  };
  for(const {ev,hit} of afV310Eagles.slice(LOW_POWER_DEVICE?-2:-4)){
   if(hit){
    const age=now-hit.t;
    if(age<.66)put(1,ev,hit.x,age/.66,Math.min(.94,.68+age*7,(.66-age)*3));
    if(hit.zone)put(2,ev,hit.x,age,Math.min(.54,.30+age*2,(4-age)*.9));
   }else if(!ev.done && now<=ev.t1){
    const d=ev.side.team==='ally'?1:-1,t=Math.max(0,Math.min(1,(now-ev.t0)/(ev.t1-ev.t0))),start=ev.sx;
    let nx=d>0?.74:.26,found=false;
    for(const e of units)if(e.hp>0&&e.team!==ev.side.team&&e.lane===ev.lane&&(!found||d*(e.x-nx)<0)){nx=e.x;found=true;}
    const q=t*(.64+.36*t);
    put(0,ev,start+(nx-start)*q,t,Math.min(.94,.30+t*4,found?1:(1-t)*5));
   }
  }
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
