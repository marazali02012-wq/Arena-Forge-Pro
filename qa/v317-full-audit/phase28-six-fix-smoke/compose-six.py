"""Arena Forge Pro Phase 28: six scoped fixes, isolated Canvas smoke only."""
import hashlib
from pathlib import Path
import sys

STOCK="79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73"
CANDIDATE="5f2ccbf1b7932b82801551bd65bcd93db050b159d13a72fe13b226279ffe8d81"
HUNKS=[
    (60686537, b'const afM59FlightOwners=new WeakMap();', b'const afM59FlightOwners=new WeakMap();\nconst afM59LastDrawnSocket=new WeakMap(),afM59ReelSocket=new WeakMap();\nfunction afM59RememberSocket(k,a,d,A,lane){\n if(a.px>0)afM59LastDrawnSocket.set(k,{t:elapsed,lane,d,x:(A[0]-a.x)*d/a.px,y:(A[1]-a.y)/a.px});\n}\nfunction afM59ReelAnchor(k,u,a,d,dx,dy){\n const s=a.px,A=afM59RasterSocket(u,a,d,dx,dy);\n if(!(s>0))return A;\n const x=(A[0]-a.x)*d/s,y=(A[1]-a.y)/s;\n let r=afM59ReelSocket.get(k);\n if(!r||r.d!==d){\n  const c=u._af285C,h=c?.data?.hook;\n  const f=c?.done&&c.data.contact===k.t&&c.lane===k.fx.lane&&h?.visual.b===1?afM59LastDrawnSocket.get(h):null;\n  const ok=f&&f.lane===k.fx.lane&&f.d===d&&f.t<=k.start&&k.start-f.t<=.12;\n  r={d,t:elapsed,x:ok?f.x:x,y:ok?f.y:y};\n  afM59ReelSocket.set(k,r);\n }else if(elapsed>r.t){\n  const n=Math.hypot(x-r.x,y-r.y)*s;\n  const m=n>0?Math.min(1,Math.min(1.5,42*(elapsed-r.t))/n):1;\n  r.x+=(x-r.x)*m;r.y+=(y-r.y)*m;r.t=elapsed;\n }\n return [a.x+d*s*r.x,a.y+s*r.y];\n}'),
    (60687716, b"if(n)out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);", b"if(n){afM59RememberSocket(k,a,d,A,c.lane);out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);}"),
    (60688091, b'const A=[a.x+d*s*(.16+dx*.24),a.y-s*(.47+dy*.18)],B=[b.x,b.y-b.px*.48];', b'const A=afM59ReelAnchor(k,u,a,d,dx,dy),B=[b.x,b.y-b.px*.48];'),
    (63025587, b"  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);", b"  const ayaz=f.card==='afn_ayaz_kalkanlisi'&&name==='fx_ice_slash'?afM22BreakOwners.get(f):null;\n  if(ayaz&&ayaz.u.hp>0&&ayaz.u.lane===f.lane&&units.includes(ayaz.u)&&Number.isFinite(ayaz.u._vis?.x))ayaz.last=af285Pos(ayaz.u);\n  if(ayaz&&!ayaz.last)return;\n  const ground=(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram')||(f.card==='af37_alev_muhafizi'&&name==='fx_fire_shield')||(f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice');\n  const pos=ayaz?ayaz.last:ground?c:(t?af285Pos(t):c);"),
    (63221425, b'c.t.team!==u.team&&c.t.lane===u.lane?c.t:af285Front(u,unitAttackRange(u)+.03)[0];', b'c.t.team!==u.team&&c.t.lane===u.lane&&dir*(c.t.x-u.x)>=-.006?c.t:af285Front(u,unitAttackRange(u)+.03)[0];'),
    (63267653, b'af285Front(u,unitAttackRange(u)+.03)[0];if(!t)return;', b'af285Front(u,unitAttackRange(u)+.03).find(v=>!af323IsShooter(v));if(!t)return;'),
    (63306517, b'AF285_DEFS.afn_ayaz_kalkanlisi={', b'const afM22BreakOwners=new WeakMap();\nAF285_DEFS.afn_ayaz_kalkanlisi={'),
    (63307384, b"    af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);", b"    const f=af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);\n    if(f)afM22BreakOwners.set(f,{u,last:Number.isFinite(u._vis?.x)?af285Pos(u):null});"),
]

def apply(data, reverse=False):
    assert hashlib.sha256(data).hexdigest()==(CANDIDATE if reverse else STOCK)
    hunks=HUNKS
    if reverse:
        shift=0
        inverse=[]
        for index, old, new in hunks:
            inverse.append((index+shift, new, old))
            shift+=len(new)-len(old)
        hunks=inverse
    for index, old, new in reversed(hunks):
        assert data[index:index+len(old)]==old
        data=data[:index]+new+data[index+len(old):]
    assert hashlib.sha256(data).hexdigest()==(STOCK if reverse else CANDIDATE)
    return data

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path, nargs="?")
    parser.add_argument("--reverse", action="store_true")
    args=parser.parse_args()
    result=apply(args.source.read_bytes(), args.reverse)
    if args.destination:
        with args.destination.open("xb") as out: out.write(result)
    print(hashlib.sha256(result).hexdigest())
