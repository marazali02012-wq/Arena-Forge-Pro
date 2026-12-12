#!/usr/bin/env python3
"""Prepare exactly two guide-renderer edits without copying the HTML to disk."""
import hashlib,mmap
from pathlib import Path
BASE='d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b'
MARKS=(
 ("""if(id==='sky'){const k=s36.sky||{};const lv=Math.max(1,+k.level||1);o.rewards='Zaferde +'+fmt(60+lv*5)+' kredi (60 + ada×5); muhafız adalarında +6 yadigâr tozu ve kahraman parçası. Kupa değişmez.';o.startLabel='ADA '+fmt(lv)+' — DEVAM ET';}""",
  """if(id==='sky'){const k=s36.sky||{};const lv=Math.max(1,+k.level||1),bonus=fmt(60+lv*5);o.rewards='Zaferde +'+bonus+' kredi (60 + ada×5); muhafız adalarında +6 yadigâr tozu ve kahraman parçası. Kupa değişmez.';o.guideRewards=()=>{const r=window.__AFPModeRewardSystemV37858?.defs?.()?.sky;const crystal=r&&r.win>0?' Galibiyette +'+fmt(r.win)+' Gök Kristali'+(r.stageEvery&&r.bonus?' (her '+fmt(r.stageEvery)+'. adada +'+fmt(r.bonus)+' ek)':'')+'.':'';return 'Genel maç ödülüne ek ada bonusu: +'+bonus+' kredi.'+crystal+' Muhafız adalarında +6 yadigâr tozu ve kahraman parçası. Kupa değişmez.';};o.startLabel='ADA '+fmt(lv)+' — DEVAM ET';}"""),
 ("""(o.rewards?'<section><h3>Ödül</h3><p>'+esc(o.rewards)+'</p></section>':'')""",
  """(o.rewards?'<section><h3>Ödül</h3><p>'+esc(typeof o.guideRewards==='function'?o.guideRewards():o.rewards)+'</p></section>':'')"""),
)
def replacements(source:Path):
 with source.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as z:
  assert hashlib.sha256(z).hexdigest()==BASE
  out=[]
  for a,b in MARKS:
   x,y=a.encode(),b.encode();i=z.find(x)
   assert i>=0 and z.find(x,i+1)<0
   out.append((i,i+len(x),y))
 return sorted(out)
def chunks(source:Path, edits):
 def take(f,n):
  while n:
   b=f.read(min(n,262144));assert b
   yield b;n-=len(b)
 with source.open('rb') as f:
  pos=0
  for a,b,new in edits:
   yield from take(f,a-pos)
   yield new
   f.seek(b);pos=b
  yield from take(f,source.stat().st_size-pos)
def sha_size(source:Path, edits):
 h=hashlib.sha256();size=0
 for b in chunks(source,edits): h.update(b);size+=len(b)
 return h.hexdigest(),size
