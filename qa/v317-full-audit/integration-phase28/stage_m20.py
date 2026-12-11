#!/usr/bin/env python3
"""Stage agent M20 only; exact standalone and rollback gate. BASE9 BASE20 OUTPUT."""
from pathlib import Path
import hashlib,sys,re,subprocess,json
H=lambda b:hashlib.sha256(b).hexdigest()
BASE9='79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73'
BASE20='3dec8bf7846d4bc12e13eeffdadb88d64d12eb437898920fb58e78b61dcb64a0'
M20='329acc7d9a16d6ae092bc137f042072ac7272ad810b26758e4dcd08897fc9771'
OLD=b"const pos=f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram'?c:(t?af285Pos(t):c);"
NEW=b"""const ground=(f.card==='afn_sicrayan_kocbasi'&&name==='fx_302_ram')||(f.card==='af37_alev_muhafizi'&&name==='fx_fire_shield');
  const pos=ground?c:(t?af285Pos(t):c);"""
def apply(s,a,b):
 assert s.count(a)==1 and s.count(b)==0
 return s.replace(a,b,1)
def main():
 nine,base=map(lambda p:Path(p).read_bytes(),sys.argv[1:3]);assert H(nine)==BASE9 and H(base)==BASE20
 one=apply(nine,OLD,NEW);assert H(one)==M20 and apply(one,NEW,OLD)==nine
 out=apply(base,OLD,NEW);assert apply(out,NEW,OLD)==base
 pat=rb'<script\b([^>]*)>(.*?)</script\s*>';a,b=re.findall(pat,base,re.S|re.I),re.findall(pat,out,re.S|re.I);assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];assert changed==[33]
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 with Path(sys.argv[3]).open('xb') as f:f.write(out)
 print(json.dumps({'base':H(base),'candidate':H(out),'bytes':len(out),'standalone':M20,'changed_scripts':changed,'rollback_exact':True,'syntax':'PASS','status':'STAGED_NOT_ACCEPTED'},indent=2))
if __name__=='__main__':main()
