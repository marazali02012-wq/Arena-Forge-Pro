from pathlib import Path
from zipfile import ZipFile
import hashlib,json,sys
cases={'M01':['M01_NORMAL_C_KEYS','m01BladeAxis'],'M03':['M03_BOW_FBX'],'M09':['M09_KEYS','afM09ContactTime'],'M15':['M15_KEYS','afM15Phase'],'M30':['M30_KEYS','afM30Pose'],'M35':['M35_KEYS','afM35Pose'],'M48':['M48_KEYS','afM48Pose'],'M56':['M56_WORK','afM56Draw'],'M58':['M58_HOOK','afM58Draw'],'M59':['M59_THRUST','afM59Draw']}
out={}
with ZipFile(sys.argv[1]) as z:
 data=z.read('base/assets/www/index.html')
for k,p,s in [('V316 AAB içi',data,'28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687'),('V317 yerel aday',Path(sys.argv[2]).read_bytes(),'94775b0a6c0761c29b3c69c92c6bd3624984ae724abac1a9c48945320ab9302f')]:
 assert hashlib.sha256(p).hexdigest()==s
 c={name:{k:p.count(k.encode()) for k in keys} for name,keys in cases.items()}
 assert not any(n for syms in c.values() for n in syms.values())
 out[k]={'html_sha256':s,'experimental_symbol_count':c,'legacy_2d_batch_renderer':b'function afBatchDraw2D' in p}
print(json.dumps(out,ensure_ascii=False,indent=2))
