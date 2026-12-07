import hashlib
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='283cd7a6f78086f35f90f91b1a658ed34ae29789a4039ff1db6ebb86e5198adc'
def rep(a,b):
    global s
    a,b=a.encode(),b.encode()
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("function push(K,M,V,alpha,flash,cl,outline,stride=0){const m=new Float32Array(M);queue.push({K,M:m,V,alpha,flash:flash||null,cl:cl||null,outline:outline||null,stride});}",
    "function push(K,M,V,alpha,flash,cl,outline,stride=0,act=0){const m=new Float32Array(M);queue.push({K,M:m,V,alpha,flash:flash||null,cl:cl||null,outline:outline||null,stride,act});}")
rep("function draw2D(ctx,K,M,V,alpha,flash,outline,stride=0){","""// Use the same rig weights as the WebGL mesh, but cache a small set of 2D parts.
const afFallbackParts=new Map(),afFallbackEmpty=new WeakSet();
let afFallbackBuildBudget=1;
function afFallbackSkin(K){
  if(afFallbackParts.has(K)){
    const cached=afFallbackParts.get(K);afFallbackParts.delete(K);afFallbackParts.set(K,cached);return cached;
  }
  if(!afFallbackBuildBudget||afFallbackEmpty.has(K)||K.img.naturalWidth!==512||K.img.naturalHeight!==256||K.rig.quad)return null;
  const R=K.rig;
  if(!['sL','eL','hL','sR','eR','hR'].every(k=>R[k]&&R[k].slice(0,2).every(Number.isFinite)))return null;
  afFallbackBuildBudget--;
  const make=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c;};
  const body=make(256,256),g=body.getContext('2d',{willReadFrequently:true});
  g.drawImage(K.img,0,0,256,256,0,0,256,256);
  const pixels=g.getImageData(0,0,256,256),p=pixels.data;
  const bones=[UA[0],FA[0],UA[1],FA[1]],byBone=[[],[],[],[]],low=K.meta.b;
  const bound=Math.min(256,low.y+low.h+2),right=Math.min(256,low.x+low.w+2);
  // 2px label grid, restricted to nonempty sprite cells. No per-frame pixel scan.
  for(let y=low.y;y<bound;y+=2)for(let x=low.x;x<right;x+=2){
    if(!p[(y*256+x)*4+3]&&!p[(Math.min(255,y+1)*256+Math.min(255,x+1))*4+3]&&!p[(y*256+Math.min(255,x+1))*4+3]&&!p[(Math.min(255,y+1)*256+x)*4+3])continue;
    const fx=(x+1)*.25,fy=(y+1)*.25,i0=Math.floor(fx),j0=Math.floor(fy),sx=fx-i0,sy=fy-j0;
    const p0=(j0*65+i0)*4,g=K._afFallbackGrid;
    let slot=-1,best=138;
    for(let i=0;i<4;i++){
      const a=p0+i,w0=g[a]*(1-sx)+g[a+4]*sx,w1=g[a+260]*(1-sx)+g[a+264]*sx,v=w0*(1-sy)+w1*sy;
      if(v>best){slot=i;best=v;}
    }
    if(slot>=0)byBone[slot].push(x,y);
  }
  const images=[];
  for(let i=0;i<bones.length;i++){
    const cells=byBone[i];if(cells.length<12)continue;
    let l=256,t=256,r=0,b=0;
    for(let j=0;j<cells.length;j+=2){const x=cells[j],y=cells[j+1];l=Math.min(l,x);t=Math.min(t,y);r=Math.max(r,x+2);b=Math.max(b,y+2);}
    r=Math.min(256,r);b=Math.min(256,b);
    const w=r-l,h=b-t,c=make(w,h),gc=c.getContext('2d'),part=gc.createImageData(w,h),d=part.data;
    for(let j=0;j<cells.length;j+=2)for(let oy=0;oy<2;oy++)for(let ox=0;ox<2;ox++){
      const x=cells[j]+ox,y=cells[j+1]+oy;if(x>=r||y>=b)continue;
      const a=(y*256+x)*4,idx=((y-t)*w+x-l)*4;
      d[idx]=p[a];d[idx+1]=p[a+1];d[idx+2]=p[a+2];d[idx+3]=p[a+3];p[a+3]=0;
    }
    gc.putImageData(part,0,0);images.push({bone:bones[i],img:c,x:l,y:t});
  }
  if(!images.length){afFallbackEmpty.add(K);return null;}
  g.putImageData(pixels,0,0);
  const result={body,images};afFallbackParts.set(K,result);
  if(afFallbackParts.size>24)afFallbackParts.delete(afFallbackParts.keys().next().value);
  return result;
}
function draw2D(ctx,K,M,V,alpha,flash,outline,stride=0,act=0){""")
# Reuse the existing 4px mesh weights; never solve a second skeleton on the first attack frame.
rep("  for(let i=0;i<nvs;i++)W8[i]=weightsAt(R,verts[i*2],verts[i*2+1]);", """  const fallbackGrid=new Uint8Array(65*65*4);
  for(let i=0;i<nvs;i++){
    const x=verts[i*2],y=verts[i*2+1],wt=W8[i]=weightsAt(R,x,y),j0=((y>>2)*65+(x>>2))*4;
    for(let k=0;k<4;k++){
      const b=wt[k],slot=b===UA[0]?0:(b===FA[0]||b===WP[0])?1:b===UA[1]?2:(b===FA[1]||b===WP[1])?3:-1;
      if(slot>=0)fallbackGrid[j0+slot]=Math.min(255,fallbackGrid[j0+slot]+Math.round(255*wt[4+k]));
    }
  }
  K._afFallbackGrid=fallbackGrid;""")
rep("function begin(){queue.length=0;}","function begin(){queue.length=0;afFallbackBuildBudget=1;}")
rep("  const spear2D=afMizrakLayers(K),body=spear2D?spear2D.body:K.img;",
    """  const spear2D=afMizrakLayers(K);
  const arm2D=(!spear2D&&act>.08)?afFallbackSkin(K):null;
  const body=spear2D?spear2D.body:(arm2D?.body||K.img);""")
rep("  if(spear2D){\n    const rad=", """  if(arm2D){
    const a=Math.min(.84,.25+act*.59);
    for(const part of arm2D.images){
      const bt=T(part.bone).map((v,i)=>t[i]+(v-t[i])*a);
      ctx.transform(...bt);ctx.drawImage(part.img,part.x,part.y);ctx.setTransform(tr);
    }
  }
  if(spear2D){
    const rad=""")
rep("draw2D(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,q.stride);","draw2D(ctx,q.K,q.M,q.V,q.alpha,q.flash,q.outline,q.stride,q.act);")
rep("  if(AF321.hasGL()&&af321Mode==='gl')AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline,fallbackStride);\n  else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,fallbackStride);","""  const fallbackAttack=(!u._afBattleGhost&&!stun&&st.tau!==null)?st.wA:0;
  if(AF321.hasGL()&&af321Mode==='gl')AF321.push(K,M,V,afGhostAlpha,flash,[st.P.cx,st.P.cy],outline,fallbackStride,fallbackAttack);
  else AF321.draw2D(ctx,K,M,V,afGhostAlpha,flash,outline,fallbackStride,fallbackAttack);""")
Path(sys.argv[2]).write_bytes(s)
