"""Stage pinned Gradle runtime coordinates from official repositories using curl."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse, hashlib, re, subprocess, tempfile
import xml.etree.ElementTree as ET
p=argparse.ArgumentParser()
p.add_argument('coordinates',type=Path);p.add_argument('repo',type=Path)
a=p.parse_args()
items=set(re.findall(r'^QA_COORD ([\w.\-]+):([\w.\-]+):([\w.\-]+)$',a.coordinates.read_text(),re.M))
assert len(items)>=20,len(items)
def is_google(group):
 return group.startswith(('androidx.','com.google.android.','com.android.'))
def fetch(url,out):
 out.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.NamedTemporaryFile(dir=out.parent,delete=False) as f:tmp=Path(f.name)
 try:
  r=subprocess.run(['curl','--proto','=https','-fsSL','--retry','2','--max-time','32',url,'-o',str(tmp)],capture_output=True)
  if r.returncode:raise RuntimeError(f'{url}: curl {r.returncode}')
  tmp.replace(out)
 finally:tmp.unlink(missing_ok=True)
def one(item):
 g,n,v=item
 rel=f'{g.replace(".","/")}/{n}/{v}/{n}-{v}'
 base=('https://dl.google.com/dl/android/maven2/' if is_google(g) else 'https://repo.maven.apache.org/maven2/')+rel
 pom=a.repo/(rel+'.pom');fetch(base+'.pom',pom)
 root=ET.parse(pom).getroot()
 ext=root.findtext('{*}packaging','jar')
 if ext=='pom':return [pom]
 assert ext in ('aar','jar','bundle'),(item,ext)
 ext='jar' if ext=='bundle' else ext
 artifact=a.repo/f'{rel}.{ext}';fetch(base+'.'+ext,artifact)
 with artifact.open('rb') as f:assert f.read(4)==b'PK\x03\x04',item
 return [pom,artifact]
with ThreadPoolExecutor(max_workers=6) as pool:
 paths=[p for pts in pool.map(one,sorted(items)) for p in pts]
for p in sorted(paths):
 print(hashlib.sha256(p.read_bytes()).hexdigest(),p.relative_to(a.repo))
