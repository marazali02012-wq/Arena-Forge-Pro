#!/usr/bin/env python3
"""Pause a menu-only reference art observer during a live match."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]);base=src.read_bytes()
assert hashlib.sha256(base).hexdigest()=='0dde31cb378ed2854b4117b7c0f2b1490bbdc8c30cfd96a86f2b07e25b8d2bce'
a=b"""let queued=false;
function schedule(){if(queued)return;queued=true;requestAnimationFrame(()=>{queued=false;try{applyArt();}catch(e){console.warn('[AFP v3.78.43 art]',e);}});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',schedule,{once:true});else schedule();
const mo=new MutationObserver(schedule);
mo.observe(document.documentElement,{childList:true,subtree:true});"""
b=b"""let queued=false,artPending=false;
function artBattleActive(){return Boolean(window.__AF39?.playing?.());}
function schedule(){
 artPending=true;
 if(queued||artBattleActive())return;
 queued=true;requestAnimationFrame(()=>{
  queued=false;if(artBattleActive())return;
  artPending=false;try{applyArt();}catch(e){console.warn('[AFP v3.78.43 art]',e);}
 });
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',schedule,{once:true});else schedule();
const mo=new MutationObserver(schedule);
mo.observe(document.documentElement,{childList:true,subtree:true});
new MutationObserver(()=>{if(artPending&&!artBattleActive())schedule();}).observe(document.documentElement,{attributes:true,attributeFilter:['class']});"""
assert base.count(a)==1
revised=base.replace(a,b,1)
assert revised.count(b)==1 and revised.replace(b,a,1)==base
with dst.open('xb') as f:f.write(revised)
print(hashlib.sha256(revised).hexdigest())
