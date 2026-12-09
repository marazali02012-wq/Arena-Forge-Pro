#!/usr/bin/env python3
"""Limit the boss normalization CPU sample to its first frame; don't change the render atlas."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='78d8cf28007a33f536d733b094d6303f95ebdf803160624c2692886fc0b7fbd7'
before=b"""   const cv=document.createElement('canvas');cv.width=im.naturalWidth;cv.height=im.naturalHeight;const g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);
   const data=g.getImageData(0,0,cv.width,cv.height).data;
   const bb=afp286AlphaBox(data,cv.width,0,0,cw,ch,40);if(!bb)throw new Error('"""
after=b"""   // Measure only the top-left frame. Keep the complete image for animation and the shared idle cache.
   const cv=document.createElement('canvas');cv.width=cw;cv.height=ch;const g=cv.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);
   const data=g.getImageData(0,0,cw,ch).data;
   const bb=afp286AlphaBox(data,cw,0,0,cw,ch,40);if(!bb)throw new Error('"""
assert raw.count(before)==1
new=raw.replace(before,after)
dst.write_bytes(new)
print(hashlib.sha256(new).hexdigest())
