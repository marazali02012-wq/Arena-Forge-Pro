"""Small exact-anchor slices only; no game writes, reconstruction, or browser."""
import hashlib,json,mmap,sys
from pathlib import Path
base='/workspace/scratch/01a60b728740/afp-a09-verified-qa/qa-a09-3a0e1b15.html'
known={'3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c','bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9'}
slices={
'mage':(b'AF285_DEFS.mage={',b'\n\nfor(const [type,def] of Object.entries(AF285_DEFS))'),
'valid':(b'function af285ValidTarget(u,v,range){',b'\n\nfunction af285BoneWall'),
'incoming':(b'function af327Incoming(att,tgt,dmg,kind){',b'\nfunction af327DealDamage('),
'damage':(b'function af327DealDamage(tgt,amount,o){',b'\nfunction af264HealAmount'),
'dmg':(b'function af285Dmg(u,v,amount,phys,color){',b'\nfunction af285Stun'),
'seal':(b'AF285_VFX.arcane_seal=function(f,p){',b'\nAF285_DEFS.mage='),
'burst':(b'AF285_VFX.ability_burst=function(f,p){',b'\nfunction af285AreaHit'),
}
def trim(raw,a,b):
 i=raw.find(a);assert i!=-1 and raw.find(a,i+1)==-1,a
 j=raw.find(b,i+len(a));assert i<j<=i+5000,(a,b)
 return raw[i:j].decode()
def extract(raw):
 sha=hashlib.sha256(raw).hexdigest();assert sha in known
 d={k:trim(raw,*ab) for k,ab in slices.items()}
 k=b'if(AF285_VFX[k]){const draw=AF285_VFX[k];AF285_VFX[k]='
 i=raw.find(k);assert i!=-1 and raw.find(k,i+1)==-1
 a=raw.rfind(b'for(const k of [',i-1000,i);assert a!=-1
 j=raw.find(b'for(const k of ["steel_brace"',i);assert i<j<i+2500
 d['cleanup']=raw[a:j].decode().strip();assert all(x in d['cleanup'] for x in ['"arcane_seal"','"ability_burst"'])
 return {'input':sha,'blocks':d}
if __name__=='__main__':
 with open(sys.argv[1] if len(sys.argv)>1 else base,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as raw: print(json.dumps(extract(raw)))
