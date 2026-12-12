"""
M53 root-receipt ring attachment. Uses an exact private input; no game assets included.

Apply: python3 m53-receipt-patch.py exact-f37c.html m53-candidate.html
Undo:  python3 m53-receipt-patch.py --revert m53-candidate.html recovered-f37c.html
Both commands verify exact source/output hashes and refuse to overwrite a file.

Historical compact f37c only; not the common build and not a promotion.
Native root success binds only its own rendered ring to its target and expiry;
other cards and effects received without this local binding keep the stock path.

Validation: 60 paired source fixtures plus native transparent 2D Canvas
24/24 rows and 12/12 exact cross comparisons at 740/800, two teams, three lanes.
Canvas result SHA-256 36fced4f535633bb2bb2e06d748ce767f134a7b05d7facdbb631c63ca30984ea.
Inverse exact. The preceding whole-scene comparator failed and remains failed.
No natural match with this patched candidate, WebGL, Android, or release claim.
"""
import argparse, hashlib
from pathlib import Path
RECIPE = {'base_sha256': 'f37c504f4733d335ab184c1e402f270c23a20219838debbd1017c8d340ec3d09', 'base_bytes': 110614080, 'candidate_sha256': '3fb292d12c35dad5669cad38383775c4812d04f6dee671a0f31d31a8c8dcd4ad', 'candidate_bytes': 110614533, 'context_bytes': 48, 'edits': [{'offset': 86110798, 'before_context_sha256': '2dacaa24722c840e75b18b687ceb001b362a5bc32a4a3db9104cf4a286339433', 'after_context_sha256': 'd2574b8fad24221bb87aab41daae553006e6c997895fb8de30cded48f662f198', 'insert': 'const afM53PostImpactOwners=new WeakMap();\n'}, {'offset': 86111289, 'before_context_sha256': '32cd0039c4ea45e1bdc4abd84b35b871c4433d5bbfaae001f8c07093a9025438', 'after_context_sha256': 'e7eca4bbd7b4b6ea1908ddceee53dcbd31839556b14237fd69664a42a410496e', 'insert': "  const m53Owner=f.card==='afn_kiragi_dokuyucusu'&&name==='fx_storm_bind'?afM53PostImpactOwners.get(f):null;\n  if(m53Owner&&(!units.includes(m53Owner.target)||m53Owner.target.hp<=0||m53Owner.target.lane!==f.lane||m53Owner.target._af264RootUntil!==m53Owner.until||m53Owner.until<=elapsed))return;\n"}, {'offset': 86111299, 'before_context_sha256': '836b81ebd45e2ec8a5079bdf837922277ec447414c1bbb601450888e758d190f', 'after_context_sha256': 'fb99d7e3919ce2607147669ed478285e2f9ba303490938a3c989a8443b05934d', 'insert': 'm53Owner?m53Owner.target:'}, {'offset': 86408380, 'before_context_sha256': '655565e8a7a989ef19f92e07f9a093a69c2a91f331e9572d833068c388310e21', 'after_context_sha256': 'ae7101d517cdaf4698044459235ab914f3bbb523aa362927dad2fe007de235ea', 'insert': 'const m53Fx='}, {'offset': 86408437, 'before_context_sha256': '8fa8f9f2dbd468156a73acf7486eb6ca4af537ce22e28426f985ad78a9635b29', 'after_context_sha256': 'c9af9c5788d61036dcb0142173e7f04c0af78df4ef63e68fd38a3cd8d15448f5', 'insert': 'if(m53Fx)afM53PostImpactOwners.set(m53Fx,{target:t,until:t._af264RootUntil});'}]}

def sha(value):return hashlib.sha256(value).hexdigest()
def patch(raw, recipe, revert=False):
    p,q=('candidate','base') if revert else ('base','candidate')
    if len(raw)!=recipe[p+'_bytes'] or sha(raw)!=recipe[p+'_sha256']:
        raise ValueError('Wrong input length or SHA-256; refusing to patch')
    shift=0
    n=recipe['context_bytes']
    for item in recipe['edits']:
        j=item['offset']+(shift if revert else 0)
        b=item['insert'].encode('ascii')
        end=j+(len(b) if revert else 0)
        if revert and raw[j:end]!=b:
            raise ValueError('Rollback insert bytes differ')
        if not revert and (sha(raw[j-n:j])!=item['before_context_sha256'] or sha(raw[j:j+n])!=item['after_context_sha256']):
            raise ValueError('Edit context failed verification')
        shift+=len(b)
    out=bytearray(raw)
    d=shift if revert else 0
    for item in reversed(recipe['edits']):
        j=item['offset'];b=item['insert'].encode('ascii')
        if revert:
            d-=len(b);del out[j+d:j+d+len(b)]
        else:
            out[j:j]=b
    if len(out)!=recipe[q+'_bytes'] or sha(out)!=recipe[q+'_sha256']:
        raise ValueError('Output SHA-256 mismatch')
    return out
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('input',type=Path);ap.add_argument('output',type=Path);ap.add_argument('--revert',action='store_true');a=ap.parse_args()
    raw=a.input.read_bytes()
    output=patch(raw,RECIPE,a.revert)
    with a.output.open('xb') as f:f.write(output)
    print(sha(output))
if __name__=='__main__':main()
