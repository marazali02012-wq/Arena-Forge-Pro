#!/usr/bin/env python3
"""Shrink only the CPU body probe; the source image and right-hand weapon UVs stay whole."""
import hashlib,sys
from pathlib import Path
source,target=map(Path,sys.argv[1:3])
data=source.read_bytes()
assert hashlib.sha256(data).hexdigest()=='12507864a9495000efebb4b96c3924af2e36dc51fd62e0639a4dafb5f13927fc'
before=b"""  const R=K.rig,cv=document.createElement('canvas');cv.width=512;cv.height=256;
  const g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(K.img,0,0);
  const d=g.getImageData(0,0,512,256).data,aB=new Uint8Array(65536),aAll=new Uint8Array(65536);
  for(let y=0;y<256;y++)for(let x=0;x<256;x++){const b=d[(y*512+x)*4+3],it=d[(y*512+256+x)*4+3];aB[y*256+x]=b;aAll[y*256+x]=b>it?b:it;}
"""
after=b"""  const R=K.rig,cv=document.createElement('canvas');cv.width=256;cv.height=256;
  const g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(K.img,0,0);
  // Clip the readback to the left half, not the atlas used later by the renderer.
  const d=g.getImageData(0,0,256,256).data,aB=new Uint8Array(65536);
  for(let i=0;i<aB.length;i++)aB[i]=d[i*4+3];
"""
assert data.count(before)==1
new=data.replace(before,after)
target.write_bytes(new)
print(hashlib.sha256(new).hexdigest())
