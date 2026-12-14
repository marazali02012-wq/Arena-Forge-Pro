from pathlib import Path
s=Path('one-pass-probe.cjs').read_text()
fn=r'''// Offline direct inverse affine sampler: no native Canvas claim.
function affineWeapon(K,M,V){
 const q=Math.max(.32,Math.min(.82,Math.abs(V[3])*1.65)),D=K.mesh.data,o=D[4]*6;
 a(K.mesh.nv===4&&K.mesh.index.length===6&&K.mesh.bodyCount===0);
 const tex=A.af318SkinTexture(K),x=D[0],y=D[1],dx=D[13]-x,dy=D[3*13+1]-y;
 const pts=[];for(let i=0;i<4;i++){const k=i*13,X=D[k],Y=D[k+1];a(D[k+4]===D[4]&&D[k+8]===1&&D[k+12]===0);pts.push([Math.fround((M[o]*X+M[o+2]*Y+M[o+4])*q),Math.fround((M[o+1]*X+M[o+3]*Y+M[o+5])*q)]);}
 const x0=Math.floor(Math.min(...pts.map(p=>p[0])))-2,y0=Math.floor(Math.min(...pts.map(p=>p[1])))-2,w=Math.ceil(Math.max(...pts.map(p=>p[0])))-x0+2,h=Math.ceil(Math.max(...pts.map(p=>p[1])))-y0+2;
 const rgba=new Uint8ClampedArray(w*h*4),[p0,p1,,p3]=pts,ax=p1[0]-p0[0],ay=p1[1]-p0[1],bx=p3[0]-p0[0],by=p3[1]-p0[1],det=ax*by-ay*bx;
 if(!Number.isFinite(det)||Math.abs(det)<.00001)return null;
 const inv=1/det;
 for(let j=1;j<h-1;j++)for(let i=1;i<w-1;i++){
  const px=i+x0+.5-p0[0],py=j+y0+.5-p0[1],u=(px*by-py*bx)*inv,v=(ax*py-ay*px)*inv;
  if(u<-.00001||u>1.00001||v<-.00001||v>1.00001)continue;
  const sx=Math.max(0,Math.min(511,Math.round(x+256+u*dx)-1)),sy=Math.max(0,Math.min(255,Math.round(y+v*dy)-1)),src=(sy*512+sx)*4,alpha=tex[src+3];if(alpha<2)continue;
  const dst=(j*w+i)*4;rgba[dst]=tex[src];rgba[dst+1]=tex[src+1];rgba[dst+2]=tex[src+2];rgba[dst+3]=alpha;
 }
 return {canvas:{width:w,height:h,rgba},q,x0,y0};
}
const audit={samples:0,equal:0,changedPixels:0,maxChanged:0,oldNs:0,newNs:0,worse:0,better:0,equalError:0,contactGap:0,oldError:0,newError:0};
'''
s=s.replace('const W=256,H=256,O=48;',fn+'\nconst W=256,H=256,O=48;')
a='g.weaponBakeNs+=Number(process.hrtime.bigint()-t0);g.overlayCalls++;a(L);'
b='const t1=process.hrtime.bigint(),Q=affineWeapon(weapon,m,V),t2=process.hrtime.bigint();a(Q);audit.oldNs+=Number(t1-t0);audit.newNs+=Number(t2-t1);audit.samples++;const d=diff(combine(L),combine(Q));audit.equal+=+(d.sum===0);audit.changedPixels+=d.changed;audit.maxChanged=Math.max(audit.maxChanged,d.changed);g.weaponBakeNs+=Number(t1-t0);g.overlayCalls++;a(L);'
assert s.count(a)==1;s=s.replace(a,b)
a='g.oldErr+=old.sum;g.newErr+=now.sum;'
b='const fast=diff(combine(u.lastBody,Q),target);audit.oldError+=old.sum;audit.newError+=fast.sum;audit.worse+=+(fast.sum>old.sum+1);audit.better+=+(fast.sum<old.sum-1);audit.equalError+=+(Math.abs(fast.sum-old.sum)<=1);const cf=contact(u.lastBody,Q,u.lastHand,Q.q);audit.contactGap+=+(cf.near===null||cf.near>1.5);g.oldErr+=old.sum;g.newErr+=now.sum;'
assert s.count(a)==1;s=s.replace(a,b)
s=s.replace('JSON.stringify({report,scope:', 'JSON.stringify({report,audit,scope:')
Path('affine-probe.cjs').write_text(s)
