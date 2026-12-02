import gzip, hashlib, struct, sys, zipfile
from pathlib import Path
BASE='ddb99cee5ffecf2f055e905355726407b238847750194fa1f926265b7a686fd3'
DELTA='27a2d553b0d46536fb16b1441a331532f978fb0f1f034fa5fd891351724c4050'
TARGET='e36a3a2f0f3ef1cd61ee77fb4e55a0458fdb5247f5bc44881b366cec51a03be2'
def verify(data,digest,label):
    if hashlib.sha256(data).hexdigest()!=digest: raise ValueError(label+' SHA256 mismatch')
if len(sys.argv)!=3: raise SystemExit('Usage: python v310-restore.py A09.zip output.html')
p=Path(sys.argv[1]); output=Path(sys.argv[2])
if output.exists(): raise FileExistsError(output)
if zipfile.is_zipfile(p):
    with zipfile.ZipFile(p) as z:
        if z.testzip() is not None: raise ValueError('ZIP CRC mismatch')
        a=z.read('index.html')
else: a=p.read_bytes()
verify(a,BASE,'base')
c=Path(__file__).with_name('v310-recovery-delta.gz').read_bytes();verify(c,DELTA,'delta')
d=gzip.decompress(c)
if not d.startswith(b'V310D1\n'): raise ValueError('delta format')
pos=7; last=0; parts=[]; count=0
while pos<len(d):
    x,y,z=struct.unpack_from('>III',d,pos);pos+=12
    if x<last or x+y>len(a) or pos+z>len(d): raise ValueError('invalid splice')
    parts.extend((a[last:x],d[pos:pos+z]));pos+=z;last=x+y;count+=1
parts.append(a[last:]);b=b''.join(parts);verify(b,TARGET,'output')
output.write_bytes(b);print('PASS',count,'splices',TARGET)
