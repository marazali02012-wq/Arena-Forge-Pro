from pathlib import Path
import re,subprocess,tempfile,sys
text=Path(sys.argv[1]).read_bytes()
with tempfile.TemporaryDirectory() as d:
 parts=[]
 for at,code in re.findall(rb'<script\b([^>]*)>(.*?)</script\s*>',text,re.S|re.I):
  if re.search(rb'\bsrc=|application/(?:json|ld\+json)|text/plain',at,re.I) or not code.strip():continue
  p=Path(d)/(str(len(parts))+('.mjs' if re.search(rb'type=[\'"]module',at,re.I) else '.js'));p.write_bytes(code);parts.append(str(p))
 from concurrent.futures import ThreadPoolExecutor
 with ThreadPoolExecutor(max_workers=3) as e:
  list(e.map(lambda x: subprocess.run(['node','--check',x],check=True),parts))
 print('JavaScript syntax:',len(parts),'scripts PASS')
