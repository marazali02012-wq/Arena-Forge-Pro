"""Construct a conservative test candidate before the experimental character layers."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
base=Path(sys.argv[1]).resolve()
assert hashlib.sha256(base.read_bytes()).hexdigest()=='0b60e2b63dbcc4a20df49a461c2c8c3936ce7c026856249c8e6d0aae94b68adf'
fair, nine=map(Path,sys.argv[3:5])
assert hashlib.sha256(fair.read_bytes()).hexdigest()=='17ae907218c93b12fb1c41a9c21a9bddc49d833f88c6525cb1eb38fe7c833dcf'
assert hashlib.sha256(nine.read_bytes()).hexdigest()=='de5c3092a1362dba913154b3e63b367b8dbc2da6a2e73f83676a7b7299b982b3'
def replace(s,a,b):
    if s.count(a)!=1:raise ValueError(f'anchor error {a[:70]!r}: {s.count(a)}')
    return s.replace(a,b)
def adapt(path,expected,infile,outfile,tmp):
    # Pinned pipeline source; keep the patch logic identical but bind it to this known input.
    s=path.read_bytes()
    s=replace(s,expected.encode(),hashlib.sha256(infile.read_bytes()).hexdigest().encode())
    tmp.write_bytes(s)
    subprocess.run([sys.executable,str(tmp),str(infile),str(outfile)],check=True)
with tempfile.TemporaryDirectory() as d:
    d=Path(d)
    adapt(fair,'4bfdb27aaf2c4daf420a9ccfdca078368d1282ceea5f438ca4cbb463b3b588cd',base,d/'fair.html',d/'run.py')
    adapt(nine,'5f11ee98d4519d43a46b8df90bee6265b993506f764ac3de39b0986e0d9ada23',d/'fair.html',d/'nine.html',d/'run.py')
    s=(d/'nine.html').read_bytes()
s=replace(s,b" if(!fair&&elapsed<4)return;",b" if(elapsed<4)return;")
s=replace(s,b" if(gap<(fair?.85:minDeployGap))return;",b" if(gap<minDeployGap)return;")
s=replace(s,b" // Brief counter-response when a visible push threatens a portal; otherwise hold and regroup.\n if(fair&&gap<(cmd.mode==='defend'?1.15:2.35))return;\n",b"")
s=replace(s,b"think:afHeroicFairBot()?.66+rng()*.24:1.2,lockT:0,lastDeployAt:-99,plan:",b"think:1.2,lockT:0,lastDeployAt:-99,plan:")
s=replace(s,":' SAHADA! Bossu yenmeden bu karşılaşmayı tamamlayamazsın.'));".encode(),":gameMode==='campaign'?' SAHADA! Bossu yen veya rakip portalını yık.':' SAHADA! Bossu yenmeden bu karşılaşmayı tamamlayamazsın.'));".encode())
Path(sys.argv[2]).write_bytes(s)
