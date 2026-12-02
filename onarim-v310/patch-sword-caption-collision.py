#!/usr/bin/env python3
"""Isolated M01 caption-only candidate; never re-enable rejected gold FX."""
import argparse, hashlib
from pathlib import Path
BASE = '002e531126df429802973a55219ca53ba7d12a1709b6edd9b8cd038f65668112'
OLD = '  const x=Math.max(half,Math.min(W-half,pos.x));'
NEW = """  let labelX=pos.x;
  if(f.card==='af37_kilicli_asker'){
    const dir=f.team==='ally'?1:-1, offset=Math.max(half+12,pos.px*.95);
    const clamp=v=>Math.max(half,Math.min(W-half,v));
    const preferred=clamp(pos.x-dir*offset);
    labelX=preferred;
    // Reserve the existing damage text rectangles; never alter the damage text itself.
    ctx.save();
    ctx.font='1000 '+Math.round(Math.max(11,Math.min(14,H*.019))*af328TextScale())+'px system-ui';
    const blocks=combatTexts.filter(t=>t.life>0&&t.y>=y-size-10&&t.y<=y+26).map(t=>({x:t.x,half:ctx.measureText(t.text).width*.5+7}));
    ctx.restore();
    const clear=x=>blocks.every(t=>Math.abs(x-t.x)>=half+t.half+3);
    if(!clear(preferred)){
      const candidates=[clamp(pos.x+dir*offset),...blocks.flatMap(t=>[clamp(t.x-t.half-half-3),clamp(t.x+t.half+half+3)])];
      const safe=candidates.filter(x=>Math.abs(x-pos.x)<=Math.max(100,offset*2)&&clear(x)).sort((a,b)=>Math.abs(a-preferred)-Math.abs(b-preferred));
      if(safe.length)labelX=safe[0];
    }
  }
  const x=Math.max(half,Math.min(W-half,labelX));"""
def patch(raw):
    if hashlib.sha256(raw).hexdigest()!=BASE: raise ValueError('expected exact accepted Alize + original sword baseline')
    s=raw.decode('utf-8')
    a=s.index('AF285_VFX.label=function(f,p){')
    b=s.index('\n};',a)
    label=s[a:b]
    if label.count(OLD)!=1: raise ValueError('unexpected label renderer')
    out=s[:a]+label.replace(OLD,NEW,1)+s[b:]
    assert out.replace(NEW,OLD,1)==s
    return out.encode('utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    if a.source.resolve()==a.output.resolve():p.error('separate output required')
    a.output.write_bytes(patch(a.source.read_bytes()))
