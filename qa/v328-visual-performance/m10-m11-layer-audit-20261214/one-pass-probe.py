from pathlib import Path
s=Path('old.cjs').read_text()
def edit(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
edit('function af318SkinBake(K,M,V,cl,old){','let afM10TestMask=null;\nfunction af318SkinBake(K,M,V,cl,old){')
edit('const im=new ImageData(out,w,h),tex=af318SkinTexture(K);','const im=new ImageData(out,w,h),tex=af318SkinTexture(K);\n const body=afM10TestMask&&K.name===\'af37_kizil_duellocu\'&&!K.mesh.testWeapon?new Uint8ClampedArray(length):null;')
edit('if(i<mesh.bodyCount){if(alpha<da)continue;', 'if(i<mesh.bodyCount){if(body&&!afM10TestMask[src/4]&&alpha>=body[dst+3]){body[dst]=tex[src];body[dst+1]=tex[src+1];body[dst+2]=tex[src+2];body[dst+3]=alpha;}if(alpha<da)continue;')
edit('g.putImageData(im,0,0);return {canvas:c,pos,q,x0,y0,K,time:performance.now()};','g.putImageData(im,0,0);if(body)c.testBody={canvas:{width:w,height:h,rgba:body},q,x0,y0};return {canvas:c,pos,q,x0,y0,K,time:performance.now()};')
edit('return {af318SkinBake,af318SkinTexture,build,af318SkinBegin,','return {setTestMask:(v)=>{afM10TestMask=v;},af318SkinBake,af318SkinTexture,build,af318SkinBegin,')
Path('one-pass-module.cjs').write_text(s)
s=Path('crowd-overlay-audit.cjs').read_text()
s=s.replace("path.join(root,'old.cjs')","path.join(root,'one-pass-module.cjs')")
s=s.replace('for(const n of [10,20,30,50])','const mask=new Uint8Array(512*256),split=fs.readFileSync(path.join(root,ids[0]+\'.split.rgba\'));for(let y=0;y<256;y++)for(let x=0;x<256;x++)mask[y*512+x]=+(split[(y*512+256+x)*4+3]>0);A.setTestMask(mask);\nfor(const n of [10,20,30,50])')
s=s.replace('let draw=null;','let draw=null;')
a='u.lastBake=f;u.lastHand=hand;pixels=split;const t0=process.hrtime.bigint();u.lastBody=A.af318SkinBake(body,M,V,cl,u.lastBody);g.bodyBakeNs+=Number(process.hrtime.bigint()-t0);a(u.lastBody);'
b='u.lastBake=f;u.lastHand=hand;u.lastBody=draw?.canvas.testBody||null;'
assert s.count(a)==1;s=s.replace(a,b)
s=s.replace('a(draw&&u.lastBody&&u.lastBake>=0);','a(draw&&u.lastBake>=0);')
s=s.replace('g.stale++;g.maxLag=Math.max(g.maxLag,f-u.lastBake);','g.stale++;g.maxLag=Math.max(g.maxLag,f-u.lastBake);if(i%2!==0||phase===2||Math.hypot(hand[0]-u.lastHand[0],hand[1]-u.lastHand[1])*Math.abs(V[3])<2)continue;a(u.lastBody);')
# Reference full raster still rendered offline for comparison. Do not count as production work.
s=s.replace('const m=Float32Array.from(M),o=', 'weapon.mesh.testWeapon=true;const m=Float32Array.from(M),o=')
Path('one-pass-probe.cjs').write_text(s)
