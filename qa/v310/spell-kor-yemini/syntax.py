from pathlib import Path
import sys,re,subprocess,tempfile
s=Path(sys.argv[1]).read_text()
n=0
for tag,js in re.findall(r'<script\b([^>]*?)>(.*?)</script\s*>',s,re.I|re.S):
 if re.search(r'\bsrc\s*=',tag,re.I) or re.search(r'\btype\s*=\s*["\'](?!text/javascript|application/javascript|module)',tag,re.I):continue
 if not js.strip():continue
 with tempfile.NamedTemporaryFile(suffix='.js') as f:
  f.write(js.encode());f.flush()
  subprocess.run(['node','--check',f.name],check=True)
 n+=1
print(f'{n} inline JS syntax checks passed')
