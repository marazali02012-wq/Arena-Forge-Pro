"""Exact reversible Arena Phase28 eight-fix composition (source-only proof)."""
from hashlib import sha256
from pathlib import Path
import sys
BASE='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
CANDIDATE='fb829b080e9890a0f80ca47aad75a26b7c1fb155200e5c90ad2102178d72af39'
HUNKS=[(60686537,
  b'const afM59FlightOwners=new WeakMap();',
  b'const afM59FlightOwners=new WeakMap();\nconst afM59LastDrawnSocket=new WeakMap(),afM59Ree'
  b'lSocket=new WeakMap();\nfunction afM59RememberSocket(k,a,d,A,lane){\n if(a.px>0)afM59L'
  b'astDrawnSocket.set(k,{t:elapsed,lane,d,x:(A[0]-a.x)*d/a.px,y:(A[1]-a.y)/a.px});\n}\nfu'
  b'nction afM59ReelAnchor(k,u,a,d,dx,dy){\n const s=a.px,A=afM59RasterSocket(u,a,d,dx,dy'
  b');\n if(!(s>0))return A;\n const x=(A[0]-a.x)*d/s,y=(A[1]-a.y)/s;\n let r=afM59ReelSock'
  b'et.get(k);\n if(!r||r.d!==d){\n  const c=u._af285C,h=c?.data?.hook;\n  const f=c?.done&'
  b'&c.data.contact===k.t&&c.lane===k.fx.lane&&h?.visual.b===1?afM59LastDrawnSocket.get(h):n'
  b'ull;\n  const ok=f&&f.lane===k.fx.lane&&f.d===d&&f.t<=k.start&&k.start-f.t<=.12;\n  r='
  b'{d,t:elapsed,x:ok?f.x:x,y:ok?f.y:y};\n  afM59ReelSocket.set(k,r);\n }else if(elapsed>r'
  b'.t){\n  const n=Math.hypot(x-r.x,y-r.y)*s;\n  const m=n>0?Math.min(1,Math.min(1.5,42*('
  b'elapsed-r.t))/n):1;\n  r.x+=(x-r.x)*m;r.y+=(y-r.y)*m;r.t=elapsed;\n }\n return [a.x+d*s'
  b'*r.x,a.y+s*r.y];\n}'),
 (60687716,
  b"if(n)out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k.end]);",
  b"if(n){afM59RememberSocket(k,a,d,A,c.lane);out.push(['flight',u.uid,c.lane,k.x,i,n,k.at,k"
  b'.end]);}'),
 (60688091,
  b'const A=[a.x+d*s*(.16+dx*.24),a.y-s*(.47+dy*.18)],B=[b.x,b.y-b.px*.48];',
  b'const A=afM59ReelAnchor(k,u,a,d,dx,dy),B=[b.x,b.y-b.px*.48];'),
 (63025587,
  b"  const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);",
  b"  const ayaz=f.card==='afn_ayaz_kalkanlisi'&&name==='fx_ice_slash'?afM22BreakOwners.get("
  b'f):null;\n  if(ayaz&&ayaz.u.hp>0&&ayaz.u.lane===f.lane&&units.includes(ayaz.u)&&Number.is'
  b'Finite(ayaz.u._vis?.x))ayaz.last=af285Pos(ayaz.u);\n  if(ayaz&&!ayaz.last)return;\n  c'
  b"onst ground=(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram')||(f.card==='af37_alev"
  b"_muhafizi'&&name==='fx_fire_shield')||(f.card==='afn_kutup_kiricisi'&&name==='fx_302_ice"
  b"');\n  const pos=ayaz?ayaz.last:ground?c:(t?af285Pos(t):c);"),
 (63221425,
  b'c.t.team!==u.team&&c.t.lane===u.lane?c.t:af285Front(u,unitAttackRange(u)+.03)[0];',
  b'c.t.team!==u.team&&c.t.lane===u.lane&&dir*(c.t.x-u.x)>=-.006?c.t:af285Front(u,unitAttack'
  b'Range(u)+.03)[0];'),
 (63248024,
  b'const afA07IceContact=new WeakMap(); // visual confirmation associated with this cast on'
  b"ly\nAF285_DEFS.af37_buz_elementali={\n  group:2,role:'kontrol',status:'d\xc3\xb6"
  b"n\xc3\xbc\xc5\x9ft\xc3\xbcr\xc3\xbcld\xc3\xbc',name:'K\xc4\xb1r\xc4\xb1lgan Buz',icon:"
  b"'\xe2\x9d\x84\xef\xb8\x8f',\n  cd:8,first:2,wind:.45,cast:.32,hit:.5,rec:.3,sfx:['spell"
  b"','ice'],\n  desc:'Yumruklar\xc4\xb1nda buz kristali toplar ve \xc3\xb6n\xc3\xbcne buz "
  b'dalgas\xc4\xb1 g\xc3\xb6nderir: en \xc3\xa7ok 3 d\xc3\xbc\xc5\x9fmana %40 b\xc3\xbcy'
  b'\xc3\xbc hasar\xc4\xb1 verir ve 1,6 sn yava\xc5\x9flat\xc4\xb1r. Sonraki yak\xc4\xb1n '
  b'ya da menzilli normal darbe, k\xc4\xb1r\xc4\xb1lgan d\xc3\xbc\xc5\x9fmana %16 daha g'
  b'\xc3\xbc\xc3\xa7l\xc3\xbc vurur. Zaten yava\xc5\x9flam\xc4\xb1\xc5\x9f ya da k\xc3\xb6'
  b'k\xc3\xbc tutulmu\xc5\x9f en \xc3\xa7ok 2 d\xc3\xbc\xc5\x9fman\xc4\xb1 buz k\xc4\xb1ra'
  b"r: %60 hasar al\xc4\xb1r ve 0,7 sn yerinde kal\xc4\xb1r.',\n  keep:'Eski \xe2\x80\x9cy"
  b'ava\xc5\x9flam\xc4\xb1\xc5\x9f hedefi k\xc3\xb6kle\xe2\x80\x9d kural\xc4\xb1 korundu; a'
  b'rt\xc4\xb1k \xc3\xb6nce buz dalgas\xc4\xb1 yava\xc5\x9flat\xc4\xb1r, ikinci kullan'
  b"\xc4\xb1mda k\xc4\xb1rar.',\n  strong:'Ba\xc5\x9fka buz/yava\xc5\x9flatma birlikleriyle b"
  b"irlikte; yava\xc5\x9f \xc3\xb6n saf\xc4\xb1 durdurmada.',\n  weak:'Yaln\xc4\xb1z "
  b'\xc3\xb6n\xc3\xbcndeki d\xc3\xbc\xc5\x9fmanlar\xc4\xb1 etkiler; ba\xc4\x9f\xc4\xb1'
  b'\xc5\x9f\xc4\xb1kl\xc4\xb1k ve k\xc3\xb6klenme aral\xc4\xb1\xc4\x9f\xc4\xb1 (2,5 sn) a'
  b"rt arda kilitlemeyi engeller.',\n  plan(u){\n    const f=af285Front(u,.11);if(!f.lengt"
  b'h)return null;\n    f.sort((a,b)=>((b.slowUntil>elapsed)-(a.slowUntil>elapsed))||Math.abs'
  b'(a.x-u.x)-Math.abs(b.x-u.x));\n    return {t:f[0],x:f[0].x};\n  },\n  check(u){return a'
  b"f285Front(u,.12).length>0;},\n  onCast(u){af285Emit('frost_wave',u,{x1:u.x+af285Dir(u)*.1"
  b'15,life:this.cast+.2});},\n  impact(u,c){\n    const dir=af285Dir(u);\n    const victim'
  b's=units.filter(v=>v.team!==u.team&&v.lane===u.lane&&af285Hittable(v)&&dir*(v.x-u.x)>=-.0'
  b'1&&dir*(v.x-u.x)<=.115)\n      .sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x)).slice(0,'
  b'3);\n    if(c&&victims.length){\n      const visualTarget=victims.includes(c.t)?c.t:vi'
  b'ctims[0];\n      afA07IceContact.set(c,visualTarget.x);\n    }\n    let shattered=0;\n  '
  b'  for(const v of victims){\n      const brittle=(v.slowUntil||0)>elapsed||af264Rooted(v);'
  b'\n      if(brittle&&shattered<2&&!v.isBarrier){\n        shattered++;\n        af285Dmg'
  b"(u,v,u.atk*.6,false,'#cdefff');\n        if(af264Root(v,.7)){af285Emit('ice_shatter',u,{x"
  b"0:v.x,life:.7});}\n      }else af285Dmg(u,v,u.atk*.4,false,'#cdefff');\n      af264Slo"
  b'w(v,1.6,2.5);\n      if(v.hp>0&&!v.isBarrier&&(v.immuneUntil||0)<=elapsed){\n        v'
  b"._af285BrittleUntil=elapsed+2;\n        af285Emit('ice_shatter',u,{x0:v.x,life:.32});"
  b'\n      }\n    }\n  },\n  pose(s,p){\n    if(s===AF285_WIND)return {dy:.03*af285Ease(p),t'
  b'au:-1+.85*p};\n    if(s===AF285_CAST)return {dy:.03,dx:.025*p,tau:p*.45};\n    return '
  b"{dy:.03*(1-p),dx:.025*(1-p),tau:.45+.55*p};\n  },\n  vis:{wind:'frost_gather',cast:nul"
  b'l,rec:null}\n};\n',
  b'const afA07IceContact=new WeakMap(); // visual confirmation associated with this cast on'
  b"ly\nAF285_DEFS.af37_buz_elementali={\n  group:2,role:'kontrol',status:'d\xc3\xb6"
  b"n\xc3\xbc\xc5\x9ft\xc3\xbcr\xc3\xbcld\xc3\xbc',name:'K\xc4\xb1r\xc4\xb1lgan Buz',icon:"
  b"'\xe2\x9d\x84\xef\xb8\x8f',\n  cd:8,first:2,wind:.45,cast:.32,hit:.5,rec:.3,sfx:['spell"
  b"','ice'],\n  desc:'Yumruklar\xc4\xb1nda buz kristali toplar ve \xc3\xb6n\xc3\xbcne buz "
  b'dalgas\xc4\xb1 g\xc3\xb6nderir: en \xc3\xa7ok 3 d\xc3\xbc\xc5\x9fmana %40 b\xc3\xbcy'
  b'\xc3\xbc hasar\xc4\xb1 verir ve 1,6 sn yava\xc5\x9flat\xc4\xb1r. Sonraki yak\xc4\xb1n '
  b'ya da menzilli normal darbe, k\xc4\xb1r\xc4\xb1lgan d\xc3\xbc\xc5\x9fmana %16 daha g'
  b'\xc3\xbc\xc3\xa7l\xc3\xbc vurur. Zaten yava\xc5\x9flam\xc4\xb1\xc5\x9f ya da k\xc3\xb6'
  b'k\xc3\xbc tutulmu\xc5\x9f en \xc3\xa7ok 2 d\xc3\xbc\xc5\x9fman\xc4\xb1 buz k\xc4\xb1ra'
  b"r: %60 hasar al\xc4\xb1r ve 0,7 sn yerinde kal\xc4\xb1r.',\n  keep:'Eski \xe2\x80\x9cy"
  b'ava\xc5\x9flam\xc4\xb1\xc5\x9f hedefi k\xc3\xb6kle\xe2\x80\x9d kural\xc4\xb1 korundu; a'
  b'rt\xc4\xb1k \xc3\xb6nce buz dalgas\xc4\xb1 yava\xc5\x9flat\xc4\xb1r, ikinci kullan'
  b"\xc4\xb1mda k\xc4\xb1rar.',\n  strong:'Ba\xc5\x9fka buz/yava\xc5\x9flatma birlikleriyle b"
  b"irlikte; yava\xc5\x9f \xc3\xb6n saf\xc4\xb1 durdurmada.',\n  weak:'Yaln\xc4\xb1z "
  b'\xc3\xb6n\xc3\xbcndeki d\xc3\xbc\xc5\x9fmanlar\xc4\xb1 etkiler; ba\xc4\x9f\xc4\xb1'
  b'\xc5\x9f\xc4\xb1kl\xc4\xb1k ve k\xc3\xb6klenme aral\xc4\xb1\xc4\x9f\xc4\xb1 (2,5 sn) a'
  b"rt arda kilitlemeyi engeller.',\n  plan(u){\n    const f=af285Front(u,.11);if(!f.lengt"
  b'h)return null;\n    f.sort((a,b)=>((b.slowUntil>elapsed)-(a.slowUntil>elapsed))||Math.abs'
  b'(a.x-u.x)-Math.abs(b.x-u.x));\n    return {t:f[0],x:f[0].x};\n  },\n  check(u){return a'
  b"f285Front(u,.12).length>0;},\n  onCast(u){af285Emit('frost_wave',u,{x1:u.x+af285Dir(u)*.1"
  b'15,life:this.cast+.2});},\n  impact(u,c){\n    const dir=af285Dir(u);\n    const victim'
  b's=units.filter(v=>v.team!==u.team&&v.lane===u.lane&&af285Hittable(v)&&dir*(v.x-u.x)>=-.0'
  b'1&&dir*(v.x-u.x)<=.115)\n      .sort((a,b)=>Math.abs(a.x-u.x)-Math.abs(b.x-u.x)).slice(0,'
  b'3);\n    let shattered=0, visualTarget=null;\n    for(const v of victims){\n      const'
  b' shield=v.absorbUntil>elapsed?v.absorb||0:0, ice=v._af264IceUntil>elapsed?v._af264Ice||0'
  b':0;\n      const oldSlow=v.slowUntil,oldRoot=v._af264RootUntil,oldBrittle=v._af285Brittle'
  b'Until;\n      let dealt;\n      const brittle=(v.slowUntil||0)>elapsed||af264Rooted(v)'
  b';\n      if(brittle&&shattered<2&&!v.isBarrier){\n        shattered++;\n        dealt=a'
  b"f285Dmg(u,v,u.atk*.6,false,'#cdefff');\n        if(af264Root(v,.7)){af285Emit('ice_shatte"
  b"r',u,{x0:v.x,life:.7});}\n      }else dealt=af285Dmg(u,v,u.atk*.4,false,'#cdefff');\n "
  b'     af264Slow(v,1.6,2.5);\n      if(v.hp>0&&!v.isBarrier&&(v.immuneUntil||0)<=elapse'
  b"d){\n        v._af285BrittleUntil=elapsed+2;\n        af285Emit('ice_shatter',u,{x0:v."
  b'x,life:.32});\n      }\n      const contact=dealt>0||v.absorbUntil>elapsed&&(v.absorb|'
  b'|0)<shield||\n        v._af264IceUntil>elapsed&&(v._af264Ice||0)<ice||\n        v.slow'
  b'Until>elapsed&&v.slowUntil!==oldSlow||v._af264RootUntil>elapsed&&v._af264RootUntil!==old'
  b'Root||\n        v._af285BrittleUntil>elapsed&&v._af285BrittleUntil!==oldBrittle;\n    '
  b'  if(contact&&(!visualTarget||v===c?.t))visualTarget=v;\n    }\n    if(c&&visualTarget'
  b')afA07IceContact.set(c,visualTarget.x);\n  },\n  pose(s,p){\n    if(s===AF285_WIND)retu'
  b'rn {dy:.03*af285Ease(p),tau:-1+.85*p};\n    if(s===AF285_CAST)return {dy:.03,dx:.025*p,ta'
  b"u:p*.45};\n    return {dy:.03*(1-p),dx:.025*(1-p),tau:.45+.55*p};\n  },\n  vis:{wind:'f"
  b"rost_gather',cast:null,rec:null}\n};\n"),
 (63267653,
  b'af285Front(u,unitAttackRange(u)+.03)[0];if(!t)return;',
  b'af285Front(u,unitAttackRange(u)+.03).find(v=>!af323IsShooter(v));if(!t)return;'),
 (63294960,
  b'AF285_DEFS.af37_lav_golemi={',
  b'const afM28PoolByCast=new WeakMap();\nAF285_DEFS.af37_lav_golemi={'),
 (63295488,
  b'    AF285_POOLS.push({source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3});',
  b'    const pool={source:u,lane:u.lane,x,atk:u.atk,next:elapsed+.2,end:elapsed+3};\n    AF2'
  b'85_POOLS.push(pool);afM28PoolByCast.set(c,pool);'),
 (63306517,
  b'AF285_DEFS.afn_ayaz_kalkanlisi={',
  b'const afM22BreakOwners=new WeakMap();\nAF285_DEFS.afn_ayaz_kalkanlisi={'),
 (63307384,
  b"    af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);",
  b"    const f=af285LibEmit(u,'fx_ice_slash',u.x,u.lane,.53,3,11,1.3);\n    if(f)afM22BreakO"
  b'wners.set(f,{u,last:Number.isFinite(u._vis?.x)?af285Pos(u):null});'),
 (71224389,
  b"    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!afA10ClockFie"
  b'ldReceipt.has(c))continue;',
  b"    if(u.heroType==='af37_lav_golemi'&&e.s===24&&when==='impact'&&!afM28PoolByCast.has(c"
  b"))continue;\n    if(u.heroType==='afn_kirik_saat_efendisi'&&e.s===18&&when==='impact'&&!a"
  b'fA10ClockFieldReceipt.has(c))continue;')]

def apply(data, reverse=False):
    expected, target = (CANDIDATE, BASE) if reverse else (BASE, CANDIDATE)
    if sha256(data).hexdigest() != expected: raise ValueError("Wrong input SHA256")
    selected = HUNKS
    if reverse:
        shift=0
        selected=[]
        for i,a,b in HUNKS:
            selected.append((i+shift,b,a))
            shift+=len(b)-len(a)
    for i,a,b in reversed(selected):
        if data[i:i+len(a)]!=a:
            raise ValueError("Wrong or nonunique hunk at "+str(i))
        data=data[:i]+b+data[i+len(a):]
    if sha256(data).hexdigest()!=target: raise ValueError("Wrong output SHA256")
    return data

if __name__=="__main__":
    args=sys.argv[1:]
    if len(args) not in (1,2) or (len(args)==2 and args[1]!='--reverse'):
        raise SystemExit("INPUT [--reverse]; writes only to stdout")
    sys.stdout.buffer.write(apply(Path(args[0]).read_bytes(),len(args)==2))
