"""Rebuild last tested V317 candidate from the verified 488f27a7 baseline, with every intermediate pinned."""
import hashlib,json,subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
source_root=Path(sys.argv[3]).resolve() if len(sys.argv)>3 else root.parent
stages=json.loads((root/'MANIFEST.json').read_text())
src,dst=map(lambda p:Path(p).resolve(),sys.argv[1:3])
def sha(p):return hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
assert src!=dst and not dst.exists(), 'Use a new output path; do not overwrite a known build'
assert sha(src)==stages[0]['input_sha256'], 'Wrong baseline HTML'
with tempfile.TemporaryDirectory(prefix='arena-b07-') as s:
 work=Path(s); cur=src
 for i,x in enumerate(stages,1):
  script=source_root/x['path']; assert sha(script)==x['script_sha256'],f"Unexpected patch bytes: {script.name}"
  for name,expected in x['companions'].items():
   assert sha(source_root/name)==expected,f'Unexpected companion bytes: {name}'
  next_=work/f"{i}.html";assert sha(cur)==x['input_sha256']
  subprocess.run([sys.executable,str(script),str(cur),str(next_)],check=True,capture_output=True)
  assert sha(next_)==x['output_sha256'],f'Bad stage {i}: {x["path"]}'
  if cur!=src: cur.unlink()
  cur=next_
 dst.write_bytes(cur.read_bytes())
assert sha(dst)==stages[-1]['output_sha256']
print(f'{len(stages)} steps verified: {sha(dst)}')
