#!/usr/bin/env python3
"""Safely retire HD render strips only when leaving battle for the menu."""
import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
doc=src.read_bytes()
assert hashlib.sha256(doc).hexdigest()=='7c745e69a7650d01670fe2d558de4fe95a6875a4afdf36e101227e2b539d1b89'
def put(a,b,n=1):
 global doc
 assert doc.count(a)==n,(a[:100],doc.count(a))
 doc=doc.replace(a,b)
put(b' const hdImgsLive = new Set();',b' const hdJobs = new WeakMap();\n const hdImgsLive = new Set();')
put(b""" function hdBake(img, c) {
   if (img._afBaking === c || typeof createImageBitmap !== 'function') return;
   img._afBaking = c;
   createImageBitmap(img, {resizeWidth: c * 4, resizeHeight: c * 2, resizeQuality: 'high'}).then(bm => {
     if (img._afBaking !== c) { try { bm.close(); } catch (_) {} return; }
     bm._afSrc = img.src; const old = img._afBm; img._afBm = bm; img._afBmCell = c;
     if (old && old !== bm) try { old.close(); } catch (_) {}
   }).catch(() => { img._afBaking = 0; });
 }
""",b""" function hdDrop(img) {
   hdJobs.delete(img);
   img._afBaking = 0; img._afUsed = 0; img._afBmCell = 0;
   const bm=img._afBm; img._afBm=null;
   if(bm)try{bm.close();}catch(_){}
 }
 function hdRelease() {
   for (const img of hdImgsLive) hdDrop(img);
   hdImgsLive.clear(); hdTypes.clear(); hdCell=0; hdCheckAt=0;
   window.__AFP301HD={types:0,cell:0};
 }
 function hdBake(img, c) {
   if (img._afBaking === c || typeof createImageBitmap !== 'function') return;
   const token={}; hdJobs.set(img,token); img._afBaking = c;
   createImageBitmap(img, {resizeWidth: c * 4, resizeHeight: c * 2, resizeQuality: 'high'}).then(bm => {
     if (hdJobs.get(img)!==token) { try { bm.close(); } catch (_) {} return; }
     hdJobs.delete(img);
     bm._afSrc = img.src; const old = img._afBm; img._afBm = bm; img._afBmCell = c;
     if (old && old !== bm) try { old.close(); } catch (_) {}
   }).catch(() => { if(hdJobs.get(img)===token){hdJobs.delete(img);img._afBaking=0;} });
 }
""")
put(b"""       hdImgsLive.delete(im); im._afBaking = 0;
       if (im._afBm) { try { im._afBm.close(); } catch (_) {} im._afBm = null; }
""",b"""       hdImgsLive.delete(im); hdDrop(im);
""")
put(b'window.AFNewMinions = Object.freeze({has, draw, drawFallen, preload, manifest,',b'window.AFNewMinions = Object.freeze({has, draw, drawFallen, preload, manifest, releaseHD:hdRelease,')
for anchor in (b"afBatchBitmapPool?.releaseReady();$('af274Exit').hidden",b"afBatchBitmapPool?.releaseReady();$('end').classList.add"):
 put(anchor,anchor.replace(b"releaseReady();",b"releaseReady();window.AFNewMinions?.releaseHD?.();"))
dst.write_bytes(doc)
print(hashlib.sha256(doc).hexdigest())
