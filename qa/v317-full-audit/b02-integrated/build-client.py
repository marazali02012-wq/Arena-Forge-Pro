# Rebuild the tested B02 candidate from exact V316 HTML. Never overwrite production.
from pathlib import Path
import hashlib, subprocess, sys, tempfile
root=Path(__file__).resolve().parent.parent
src,dst=map(lambda p: Path(p).resolve(),sys.argv[1:3])
assert src!=dst and not dst.exists(), 'Refusing overwrite'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(src)=='28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687'
steps=[
 ('b02-result-timer/apply.py','390b38c0b152ac76d0c6da0f4c0f6ae0abfb75b5476419f66c05de1935fe1757'),
 ('b02-rejoin-grace/client-apply.py','3f77f530d564407e37ec5267593117a21fd3348a11f65f08729bf829faff87c7'),
 ('b02-receipt-visual/apply.py','43f96a1fdce9a8bde6dbabefc44a23efa8987d777acfe0163b167f151be7bcfd')]
with tempfile.TemporaryDirectory() as tmp:
 current=src
 for i,(script,digest) in enumerate(steps):
  out=Path(tmp)/f'step-{i}.html'
  subprocess.run([sys.executable,str(root/script),str(current),str(out)],check=True)
  assert sha(out)==digest
  current=out
 tag=b'<script id="AFP_ONLINE_RESULT_SYNC_V36068">'
 a=src.read_bytes().split(tag); c=current.read_bytes().split(tag)
 assert len(a)==len(c)==2 and a[0]==c[0]
 assert a[1].split(b'</script>',1)[1]==c[1].split(b'</script>',1)[1]
 with dst.open('xb') as f:f.write(current.read_bytes())
 print('B02 combined candidate',sha(dst))
