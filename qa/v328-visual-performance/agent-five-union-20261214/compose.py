from pathlib import Path
import hashlib,re,sys,subprocess,os
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='f8c8090fb095bdf5798cac86e72c74fe41c791f20c1c96b94afe2d812d3e793c'
E=[
# 7598110 M35
(b'function weightsAt(R,x,y){\n',b'function weightsAt(R,x,y){\n  // V328 M35: painted cannon and the fist holding it move as one rigid piece (opt-in boxes per rig).\n  if(R.afRigidBox)for(const b of R.afRigidBox)if(x>=b[0]&&y>=b[1]&&x<=b[2]&&y<=b[3])return [b[4]==="c"?CHEST:WP[1],0,0,0,1,0,0,0];\n'),
(b'"af37_savas_muhendisi":{"f":1,',b'"af37_savas_muhendisi":{"afRigidBox":[[148,86,236,138,"c"],[148,136,178,166,"c"]],"f":1,'),
# 360d0a7 M40: original agent rule, verify non-target weight parity before adoption.
(b'if(lg<R.lr*.9||Math.hypot(x-R.hd[0],y-R.hd[1])<R.hr||segD(x,y,R.nk,R.pv)[0]<R.ar*1.1)continue;',b'if(lg<R.lr*.9||Math.hypot(x-R.hd[0],y-R.hd[1])<R.hr||(R.hat&&x>=R.hat[0]&&x<=R.hat[2]&&y>=R.hat[1]&&y<=R.hat[3])||segD(x,y,R.nk,R.pv)[0]<R.ar*1.1)continue;'),
(b'"t":"staff","p":[[155,225],[172,147],[185,85]],"r":5,"c":[186,74],"cr":20}]',b'"t":"staff","p":[[155,225],[172,147],[185,85]],"r":5,"c":[186,74],"cr":35}]'),
# ae4ee10 M28
(b'ad[i]=Math.min(dU,dF,dH);}',b'ad[i]=Math.min(dU,dF,dH);\n    /* V328 M28: painted fist disc follows the forearm (opt-in per rig) */\n    if(R.afFist){const c=R.afFist[i],dC=Math.hypot(x-c[0],y-c[1]),bc=band(dC,c[2],3);if(bc>0&&Math.min(segD(x,y,R.iL,R.kL)[0],segD(x,y,R.kL,R.fL)[0],segD(x,y,R.iR,R.kR)[0],segD(x,y,R.kR,R.fR)[0])>=R.lr*.8){arm[i]=Math.max(arm[i],bc);fore[i]=Math.max(fore[i],bc);ad[i]=Math.min(ad[i],Math.max(0,dC-c[2]));}const k=R.afArmCut;if(k&&y>=k[2]&&(i?x<k[1]:x>k[0]))arm[i]=0;}}'),
(b'  // keep the four strongest influences\n',b'  /* V328 M28: no vertex blends an arm with a leg or the two legs; the dominant side keeps it (opt-in per rig) */\n  if(R.afFist){let a=0,l=0;const AB=[UA[0],FA[0],UA[1],FA[1]],LB=[TH[0],SH[0],TH[1],SH[1]];for(const b of AB)a+=w[b];for(const b of LB)l+=w[b];if(a>0&&l>0)for(const b of (a>=l?LB:AB))w[b]=0;const L0=[TH[0],SH[0]],L1=[TH[1],SH[1]];let p=0,q=0;for(const b of L0)p+=w[b];for(const b of L1)q+=w[b];if(p>0&&q>0)for(const b of (p>=q?L1:L0))w[b]=0;}\n  // keep the four strongest influences\n'),
(b'if(!((arms&&legs)||both))continue;',b'if(!((arms&&legs)||both||(R.afFist&&((gs.includes(3)&&gs.includes(4))||(arms&&gs.some(g=>g!==1&&g!==2)&&verts[cs[0]*2+1]>=R.pv[1])))))continue;'),
(b'let o;if(s<.05){o=wc;}',b'let o;if(R.afFist){o=[wc[0],0,0,0,1,0,0,0];}else if(s<.05){o=wc;}'),
(b'"af37_lav_golemi":{"f":1,',b'"af37_lav_golemi":{"afFist":[[72,178,24],[190,178,24]],"afArmCut":[99,176,150],"f":1,'),
# 6a2442b M23
(b'  ctx.drawImage(image, frame % cols * w, Math.floor(frame / cols) * h, w, h,\n    -w * scale / 2, -sole * scale, w * scale, h * scale);\n  if (phase) {',b'  /* V328 M23: crouched attack sheet drawn at the standing body size (pixels only; top, muzzle, HUD unchanged) */\n  const ds = scale * (state === \'attack\' ? .87 : 1);\n  ctx.drawImage(image, frame % cols * w, Math.floor(frame / cols) * h, w, h,\n    -w * ds / 2, -sole * ds, w * ds, h * ds);\n  if (phase) {')]
def apply(s,edits):
 for a,b in edits:
  assert s.count(a)==1,a[:100]
  s=s.replace(a,b,1)
 return s
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE
 out=apply(raw,E);assert apply(out,[(b,a) for a,b in reversed(E)])==raw
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in (raw,out)];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]]
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with os.fdopen(os.open(sys.argv[2],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 print(sha(out),len(out),changed,'exact reverse')
