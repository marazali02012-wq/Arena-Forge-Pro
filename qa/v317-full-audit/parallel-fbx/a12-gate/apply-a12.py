import hashlib,sys
from pathlib import Path
def sha(x): return hashlib.sha256(x).hexdigest()
p=Path(sys.argv[1]); dst=Path(sys.argv[2])
base=p.read_bytes()
if sha(base)!='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777': raise ValueError('Unexpected A12 V320 base')
patches=[
("function afM52Reset(){afM52Portals=[null,null];afM52Walls=new WeakMap();}", "const afM52Sheet=new WeakMap(); // A12: only real changes get the atlas accent\nfunction afM52Reset(){afM52Portals=[null,null];afM52Walls=new WeakMap();}"),
(" if(t.absorb>before||t.absorbUntil>prior)afM52Walls.set(t,{until:t.absorbUntil,at:elapsed,from:before,amount:t.absorb});",
 " if(t.absorb>before||t.absorbUntil>prior){afM52Walls.set(t,{until:t.absorbUntil,at:elapsed,from:before,amount:t.absorb});return true;}\n return false;"),
("    if(c.data.portal&&afM52PortalRepair(u,c)){\n      af291Effect", "    if(c.data.portal&&afM52PortalRepair(u,c)){\n      afM52Sheet.set(c,{x:c.x,lane:c.lane});\n      af291Effect"),
("    afM52Wall(t,Math.ceil(t.maxHp*.17),3);", "    if(afM52Wall(t,Math.ceil(t.maxHp*.17),3))afM52Sheet.set(c,{x:t.x,lane:c.lane});"),
("    afp298Img(e.s);\n    const dir = u.team", "    const gateAtlas=u.heroType==='afn_kapi_ustasi'&&e.s===2&&when==='impact';\n    const gate=gateAtlas&&afM52Sheet.get(c);\n    if(gateAtlas&&!gate)continue;\n    afp298Img(e.s);\n    const dir = u.team"),
("    else if (e.at === 'front') x = u.x + dir * .06;", "    else if (e.at === 'front') x = u.x + dir * .06;\n    if(gate)x=gate.x;"),
("    const f = af285Emit('sheetfx', u, {lane: beat ? c.lane : u.lane,", "    const f = af285Emit('sheetfx', u, {lane: gate ? gate.lane : beat ? c.lane : u.lane,")
]
doc=base
for a,b in patches:
 a,b=a.encode(),b.encode()
 if doc.count(a)!=1: raise ValueError(a)
 doc=doc.replace(a,b)
if p.resolve()==dst.resolve(): raise ValueError('A12 candidate must be separate from stock')
dst.write_bytes(doc)
print('A12 candidate',sha(doc))
