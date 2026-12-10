"""Local A09-only fixed-sprite target receipt. Applies strictly to exact dev pin."""
from hashlib import sha256
from pathlib import Path
import sys
r,w=map(Path,sys.argv[1:]); h=lambda x:sha256(x).hexdigest()
s=old=r.read_bytes()
assert h(s)=='556fbd30d24e5ad427c405631aba9fd501e20313dc3f6789dc5d3d63104ed269'
pairs=[
 (b'AF285_DEFS.afn_kirik_kuklaci={',b"""const afA09GlyphCasts=new WeakMap(),afA09GlyphFX=new WeakMap();
function afA09GlyphLive(f,b){
  const t=b.t;
  if(t.hp<=0||t.team===f.team||t.lane!==f.lane||!units.includes(t))return false;
  if(b.done)return true;
  const u=b.pull.u;
  return AF285_PULLS.includes(b.pull)&&units.includes(u)&&u.lane===f.lane&&af285Free(u)&&af285ValidTarget(u,t,.39)&&af285Pushable(t);
}
AF285_DEFS.afn_kirik_kuklaci={"""),
 (b"""    af285PullStart(u,t,.28,(a,b)=>{
      af285Delay(a,b,.32);
      af285Effect(a,'ability_burst',b.x,.32,5,.62);
    },t.x-dir*d);""",b"""    const bond={t,lane:u.lane,done:false,pull:null};
    if(af285PullStart(u,t,.28,(a,b)=>{
      af285Delay(a,b,.32);
      af285Effect(a,'ability_burst',b.x,.32,5,.62);
      bond.done=true;
    },t.x-dir*d)){
      const p=AF285_PULLS[AF285_PULLS.length-1];
      if(p&&p.u===u&&p.t===t){bond.pull=p;afA09GlyphCasts.set(c,bond);}
    }"""),
 (b"""    if(gateAtlas&&!gate)continue;
    afp298Img(e.s);""",b"""    if(gateAtlas&&!gate)continue;
    const puppetAtlas=u.heroType==='afn_kirik_kuklaci'&&e.s===28&&when==='impact';
    const puppet=puppetAtlas&&afA09GlyphCasts.get(c);
    if(puppetAtlas&&!puppet)continue;
    afp298Img(e.s);"""),
 (b"""    if(gate)x=gate.x;
    if(u.heroType==='af37_buz_elementali'""",b"""    if(gate)x=gate.x;
    if(puppet)x=puppet.t.x;
    if(u.heroType==='af37_buz_elementali'"""),
 (b"""    if(e.at==='body')AFP298_BODYFX.set(u,f);
  }
}
AF285_VFX.sheetfx""",b"""    if(e.at==='body')AFP298_BODYFX.set(u,f);
    if(puppet)afA09GlyphFX.set(f,puppet);
  }
}
AF285_VFX.sheetfx"""),
 (b"""  const at = af285At(f.lane, f.x0), px = at.px;
  const dir = e.an === 'line' ?""",b"""  const bond=f.card==='afn_kirik_kuklaci'&&e.s===28?afA09GlyphFX.get(f):null;
  if(bond&&!afA09GlyphLive(f,bond))return;
  const at = af285At(f.lane, bond ? bond.t.x : f.x0), px = at.px;
  const dir = e.an === 'line' ?"""),
 (b"""  return af285Fx.filter(f=>f.t0+f.life>elapsed).slice(-24).map(f=>({k:f.k,card:f.card,team:f.team,lane:f.lane,
    x0:f.x0,x1:Number.isFinite(f.x1)?f.x1:null,t0:f.t0,life:f.life,a:+f.a||0,b:+f.b||0,id:f.id}));""",b"""  return af285Fx.filter(f=>{
    const bond=afA09GlyphFX.get(f);
    return f.t0+f.life>elapsed&&(!bond||afA09GlyphLive(f,bond));
  }).slice(-24).map(f=>({k:f.k,card:f.card,team:f.team,lane:f.lane,
    x0:afA09GlyphFX.get(f)?.t.x??f.x0,x1:Number.isFinite(f.x1)?f.x1:null,t0:f.t0,life:f.life,a:+f.a||0,b:+f.b||0,id:f.id}));""")
]
for a,b in pairs:
    assert s.count(a)==1,a
    s=s.replace(a,b,1)
out=s
for a,b in reversed(pairs):
    assert s.count(b)==1,b
    s=s.replace(b,a,1)
assert s==old
with w.open('xb') as f:f.write(out)
print(h(out))
