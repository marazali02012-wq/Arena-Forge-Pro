"""A05 isolated opt-in QA patch. Do not modify the production builder."""
from pathlib import Path
import hashlib, argparse
BASE='297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667'
A04='5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548'
RENDER='be65bfc1d56e1d39ce3cffda9e0e0924f3a517640dea833eb81a6c33e122a354'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def apply(raw, renderer):
    assert sha(raw) in (BASE,A04),'unverified source'
    assert sha(renderer)==RENDER,'unverified renderer'
    s=raw.decode();r=renderer.decode();anchor="   if (type === 'afn_kok_titani' && !u._afBattleGhost)"
    edits=[('let afA02Image;',r+'\nlet afA02Image;'),('   if(battle)afBulkAtlasGet(type);',"   if(battle&&type==='afn_sicrayan_kocbasi')afA05Preload();\n   if(battle)afBulkAtlasGet(type);"),(anchor,"   if(type==='afn_sicrayan_kocbasi'&&!u._afBattleGhost&&u.hp>0){const sp=afA05Draw(u,ctx,st,now,x,y,px,facing,alpha,moving,realWind,attackAge,recovery);if(sp)return sp;}\n"+anchor)]
    for a,amount in [("af264CombatEvent('damaged',target,u,dealt,'hit');",'dealt'),('try{af334NoteSiege(af327E,u.lane,beforeTower-enemyHP[u.lane]);','beforeTower-enemyHP[u.lane]'),('try{af334NoteSiege(af327S,u.lane,af327real);','af327real')]:edits.append((a,"if(u.heroType==='afn_sicrayan_kocbasi'&&(%s)>0)u._afA05ContactAt=elapsed;"%amount+a))
    for a,b in edits:
        assert s.count(a)==1, f'unexpected anchor: {a}'
        s=s.replace(a,b,1)
    rev=s
    for a,b in reversed(edits):
        assert rev.count(b)==1
        rev=rev.replace(b,a,1)
    assert rev.encode()==raw,'rollback mismatch'
    return s.encode()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('--renderer',type=Path,default=Path(__file__).with_name('renderer.js'));a=p.parse_args()
    assert not a.output.exists() and not a.output.is_symlink()
    raw=a.source.read_bytes();out=apply(raw,a.renderer.read_bytes())
    with a.output.open('xb') as f:f.write(out)
    print('source',sha(raw),'candidate',sha(out),'rollback exact')
