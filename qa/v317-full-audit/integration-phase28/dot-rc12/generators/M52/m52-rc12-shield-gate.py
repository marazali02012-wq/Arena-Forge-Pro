"""Exact RC1.2 private input; scoped Node VM cast-impact comparison and reversible fragment recipe."""
import argparse,hashlib,json,mmap,re,subprocess
from pathlib import Path
PIN='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
sha=lambda b:hashlib.sha256(b).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('input');args=ap.parse_args()
l={}
with open(args.input,'rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as raw:
 assert len(raw)==92541377 and sha(raw)==PIN
 names=['function af327Shield(','function af285BoneWall(','function afV310ArmorReceipt(','function af285DomeOn(','function afM52Wall(','function af285Allies(','AF285_DEFS.afn_kapi_ustasi={']
 for i,n in enumerate(names):
  a=raw.find(n.encode());assert a>=0 and raw.find(n.encode(),a+1)<0
  b=raw.find(b'\n};',a)+3 if i==6 else raw.find(b'\n}',a)+2
  if i==0:b=raw.find(b'\n',a)
  l[n]=raw[a:b].decode()
 a=raw.find(b' af285BoneWall(t,n,d);\n',raw.find(b'function afM52Wall('))
 assert a>=0 and raw.find(b' af285BoneWall(t,n,d);\n',a+1)<0
 z=a+len(b' af285BoneWall(t,n,d);\n')
 edits=[(a,b' const previousDomeColor=t._af285DomeC;\n'),(z,b' if(before>0&&prior>elapsed&&!(t.absorb>before))t._af285DomeC=previousDomeColor;\n')]
 candidate=l[names[4]].replace(' af285BoneWall(t,n,d);\n',edits[0][1].decode()+' af285BoneWall(t,n,d);\n'+edits[1][1].decode())
 assert candidate!=l[names[4]] and candidate.replace(edits[0][1].decode(),'').replace(edits[1][1].decode(),'')==l[names[4]]
 h=hashlib.sha256();prev=0;v=memoryview(raw)
 for o,b in edits:h.update(v[prev:o]);h.update(b);prev=o
 h.update(v[prev:]);del v
 recipe={'base':PIN,'output':h.hexdigest(),'delta':sum(len(x[1]) for x in edits),'edits':[{'offset':o,'before48':sha(raw[o-48:o]),'after48':sha(raw[o:o+48]),'insert':b.decode()} for o,b in edits]}
driver=Path(__file__).with_suffix('.cjs')
r=subprocess.run(['node',str(driver)],input=json.dumps({'stock':list(l.values()),'candidate':candidate,'recipe':recipe}),text=True,check=True,capture_output=True)
print(r.stdout,end='')
