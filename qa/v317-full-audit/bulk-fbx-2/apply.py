from pathlib import Path
import hashlib,json,sys
D=Path(__file__).parent
s=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(s).hexdigest()=='d5e826e145796714862e0394daa26ca689d5ac7ef312982ac590869685f4be52'
s=s.decode()
a=json.loads((D/'pack.json').read_text())
def e(a,b):
 global s
 assert s.count(a)==1,(s.count(a),a[:120])
 s=s.replace(a,b,1)
old=' function drawFrame(ctx, type, state, frame, x, y, px, team, alpha, invalid = false, facing = 0, candidateAtlas=null) {'
e(old,(D/'layers.js').read_text().replace('__EXTRA_TABLE__',json.dumps(a,separators=(',',':')))+old.replace('candidateAtlas=null','candidateAtlas=null, extraPose=null'))
old='   if(candidateAtlas){'
e(old,'''   let archMuzzle=0;
   if(extraPose&&!extraPose.split){
     const base=feet*scale;
     ctx.translate(0,base);ctx.transform(1,0,extraPose.x,1-extraPose.y,0,0);ctx.translate(0,-base);
     archMuzzle=-direction*extraPose.x*(muzzleY-feet)*scale;
   }
   if(extraPose&&extraPose.split){
     const src=bm||img,sc=bm?img._afBmCell:meta.cell,cut=Math.round(sc*extraPose.split),up=size*cut/sc,ox=col*sc,oy=row*sc;
     ctx.save();ctx.transform(1,0,extraPose.x,1,-extraPose.x*up,0);
     ctx.drawImage(src,ox,oy,sc,cut,-size*.5,0,size,up);ctx.restore();
     ctx.drawImage(src,ox,oy+cut,sc,sc-cut,-size*.5,up,size,size-up);
     archMuzzle=-direction*extraPose.x*Math.min(0,muzzleY*scale-up);
   }
   else if(candidateAtlas){''')
old='     muzzleY: y0 + muzzleY * scale, frame, state};'
e(old,'     muzzleY: y0 + (muzzleY-(extraPose&&!extraPose.split?extraPose.y*(muzzleY-feet):0))*scale, frame, state};')
old='muzzleX: x + direction * (meta.cell * .5 - front) * scale,'
e(old,'muzzleX: x + direction * (meta.cell * .5 - front) * scale+archMuzzle,')
old='   const candidateAtlas=afBulkDrawAtlas(u,now,attackAge,recovery,realWind);'
e(old,old+'\n   const extraPose=afBulkExtraPose(u,now,attackAge,recovery,realWind,state,hurtRecent);')
e("u.facingDir,state==='attack'?candidateAtlas:null);","u.facingDir,state==='attack'?candidateAtlas:null,extraPose);")
z=s.encode()
Path(sys.argv[2]).write_bytes(z);print(hashlib.sha256(z).hexdigest())
