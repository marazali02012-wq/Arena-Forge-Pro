// Separate spell-only WebGL surface. It never owns a unit, clock, input or combat state.
const afV310RealSpellReceipts = new WeakMap();
let afV310RealSpellSurface, afV310RealSpellFrame = false;
function afV310RealWindRecord(ev, unit, from) {
 const to=unit.x;
 if (Math.abs(to-from)<1e-6) return;
 let r=afV310RealSpellReceipts.get(ev);
 if (!r) {r={born:elapsed,paths:[]};afV310RealSpellReceipts.set(ev,r);}
 r.paths.push({lane:unit.lane,from,to});
}
function afV310RealSpellInit(){
 const canvas=document.createElement('canvas');
 const gl=canvas.getContext('webgl',{alpha:true,antialias:!LOW_POWER_DEVICE,premultipliedAlpha:true,depth:false,stencil:false});
 if(!gl)return null;
 let lost=false;
 canvas.addEventListener('webglcontextlost',e=>{lost=true;e.preventDefault();});
 canvas.addEventListener('webglcontextrestored',()=>{afV310RealSpellSurface=undefined;});
 const vertex=`
 attribute vec3 aPosition,aNormal;
 attribute float aKind;
 uniform vec2 uViewport,uCenter;
 uniform vec3 uScale;
 uniform vec2 uTurn;
 uniform float uDir;
 varying mediump vec3 vNormal;
 varying mediump float vKind;
 varying mediump vec3 vLocal;
 void main(){
  float c=uTurn.x,s=uTurn.y;
  vec3 p=vec3(aPosition.x*uDir,aPosition.y*c-aPosition.z*s,aPosition.y*s+aPosition.z*c);
  vNormal=normalize(vec3(aNormal.x*uDir,aNormal.y*c-aNormal.z*s,aNormal.y*s+aNormal.z*c));
  vKind=aKind;vLocal=p;
  vec2 q=uCenter+vec2(p.x*uScale.x+p.y*uScale.y*.25, p.y*uScale.y*.59-p.z*uScale.z);
  gl_Position=vec4(q.x/uViewport.x*2.0-1.0,1.0-q.y/uViewport.y*2.0,clamp(p.y*.09-p.z*.03,-.99,.99),1.0);
 }`;
 const fragment=`
 precision mediump float;
 varying vec3 vNormal;
 varying float vKind;
 varying vec3 vLocal;
 uniform float uOpacity;
 void main(){
  vec3 n=normalize(vNormal);
  float key=max(0.0,dot(n,normalize(vec3(-.38,-.46,.79))));
  float rim=pow(max(0.0,1.0-abs(dot(n,normalize(vec3(0.0,-.54,.84))))),2.0);
  float spec=pow(max(0.0,dot(n,normalize(vec3(-.24,-.49,.84)))),13.0);
  vec3 base=mix(vec3(.23,.57,.78),vec3(.74,.93,1.0),key);
  base=mix(base,vec3(1.0,.89,.65),clamp(vKind*.50+spec*.49,0.0,1.0));
  float a=(.17+key*.25+rim*.26+vKind*.23)*(1.0-clamp(max(0.0,abs(vLocal.x)-.74)*.36,0.0,.5));
  if(vKind>1.5){base=mix(base,vec3(.93,.95,.84),.65);a=.73;}
  gl_FragColor=vec4(base,clamp(a*uOpacity,0.0,1.0));
 }`;
 function shader(type,source){const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);
  if(!gl.getShaderParameter(s,gl.COMPILE_STATUS)){gl.deleteShader(s);return null;} return s;}
 const v=shader(gl.VERTEX_SHADER,vertex),f=shader(gl.FRAGMENT_SHADER,fragment);if(!v||!f)return null;
 const program=gl.createProgram();gl.attachShader(program,v);gl.attachShader(program,f);gl.linkProgram(program);gl.deleteShader(v);gl.deleteShader(f);
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))return null;
 gl.useProgram(program);
 const data=[];
 function sub(a,b){return a.map((x,i)=>x-b[i]);}
 function cross(a,b){return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];}
 function tri(a,b,c,k){const n=cross(sub(b,a),sub(c,a)),l=Math.hypot(...n)||1;for(const p of [a,b,c])data.push(...p,...n.map(x=>x/l),k);}
 function foil(ring,part,i,j,N){
  const t=i/N,a=-1.7+t*5.75+ring*1.56,lat=(j/5-.5);
  const tail=Math.pow(Math.sin(t*Math.PI),.63);
  const rad=(.21+t*.52)*(1-ring*.084)+lat*(.008+.145*tail);
  return [t*1.45-.86-ring*.16+lat*.095*tail,
    rad*Math.cos(a),rad*Math.sin(a)*.88+.22+lat*.063*tail];
 }
 // Folded, curved ribbons: indexed samples split into triangles with face normals.
 const segments=LOW_POWER_DEVICE?18:27,rings=LOW_POWER_DEVICE?3:4;
 for(let r=0;r<rings;r++)for(let i=0;i<segments;i++)for(let j=0;j<5;j++){
  const a=foil(r,0,i,j,segments),b=foil(r,0,i+1,j,segments),c=foil(r,0,i+1,j+1,segments),d=foil(r,0,i,j+1,segments);
  const k=j===2?.99:.09+r*.07;tri(a,b,c,k);tri(a,c,d,k);
 }
 // Six/fifteen independently shaded turbulent particles, deterministic (no game RNG).
 for(let i=0;i<(LOW_POWER_DEVICE?6:15);i++){
  const a=i*2.39996,x=(i%7)*.24-.78,y=Math.cos(a)*(.34+i%3*.17),z=Math.sin(a)*.43+.27,s=.025+(i%4)*.007;
  const p=[x,y,z+s],q=[x,y,z-s],a0=[x+s*1.8,y,z],b0=[x,y+s,z],c0=[x-s*1.8,y,z],d0=[x,y-s,z];
  tri(p,a0,b0,2);tri(p,b0,c0,2);tri(p,c0,d0,2);tri(p,d0,a0,2);
  tri(q,b0,a0,2);tri(q,c0,b0,2);tri(q,d0,c0,2);tri(q,a0,d0,2);
 }
 const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);
 for(const [name,n,offset] of [['aPosition',3,0],['aNormal',3,12],['aKind',1,24]]){
  const p=gl.getAttribLocation(program,name);if(p<0)return null;
  gl.enableVertexAttribArray(p);gl.vertexAttribPointer(p,n,gl.FLOAT,false,28,offset);
 }
 const u={};for(const name of ['Viewport','Center','Scale','Turn','Dir','Opacity'])u[name]=gl.getUniformLocation(program,'u'+name);
 gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
 gl.clearColor(0,0,0,0);
 return {canvas,gl,u,vertices:data.length/7,lost:()=>lost||gl.isContextLost()};
}
function afV310RealSpellsBegin(){afV310RealSpellFrame=false;}
function afV310RealWindDraw(ev,now){
 const r=afV310RealSpellReceipts.get(ev);
 if(!r||!r.paths.length)return;
 const age=now-r.born;
 if(age<0||age>=.49)return;
 try {
  if(afV310RealSpellSurface===undefined)afV310RealSpellSurface=afV310RealSpellInit();
  const s=afV310RealSpellSurface;if(!s||s.lost())return;
  const {canvas,gl,u,vertices}=s;
  if(!afV310RealSpellFrame){
   const ratio=LOW_POWER_DEVICE?.60:.90,w=Math.max(1,Math.round(W*ratio)),h=Math.max(1,Math.round(H*ratio));
   if(canvas.width!==w)canvas.width=w;if(canvas.height!==h)canvas.height=h;
   gl.viewport(0,0,w,h);gl.uniform2f(u.Viewport,W,H);gl.clear(gl.COLOR_BUFFER_BIT);afV310RealSpellFrame=true;
  }
  const p=age/.49,f=1-(1-p)*(1-p),paths=r.paths;
  // The wave travels from the first displaced unit to the last released unit, not a cosmetic fixed range.
  const dir=paths[0].to>paths[0].from?1:-1,lane=paths[0].lane;
  const from=dir===1?Math.min(...paths.map(q=>q.from)):Math.max(...paths.map(q=>q.from));
  const to=dir===1?Math.max(...paths.map(q=>q.to)):Math.min(...paths.map(q=>q.to));
  const wx=from+(to-from)*f,x=laneX(wx),y=laneY(lane,x)-5;
  const extent=Math.abs(laneX(to)-laneX(from)),scale=Math.min(111,32+extent*.30);
  const turn=-.95+p*3.1;
  gl.uniform2f(u.Center,x,y);
  gl.uniform3f(u.Scale,scale*(.62+.55*Math.sin(p*2.2)),32+28*p,34+16*Math.sin(p*2.5));
  gl.uniform2f(u.Turn,Math.cos(turn),Math.sin(turn));gl.uniform1f(u.Dir,dir);
  gl.uniform1f(u.Opacity,Math.min(1,(.49-age)/.155)*(.75+.25*Math.sin(p*Math.PI)));
  gl.drawArrays(gl.TRIANGLES,0,vertices);
 }catch(_){afV310RealSpellSurface=null;afV310RealSpellFrame=false;}
}
function afV310RealSpellsComposite(){
 const s=afV310RealSpellSurface;if(!afV310RealSpellFrame||!s||s.lost())return;
 ctx.save();
 try{ctx.globalAlpha=1;ctx.drawImage(s.canvas,0,0,W,H);}catch(_){afV310RealSpellSurface=null;}
 finally{ctx.restore();}
}
