"""V328 gelişim mağazası (satış kapalı). Girdi: beş ajanlı özel aday ea96f350 (agent-five-union-20261214) veya mağaza önizlemesi f8c8090.
Yalnızca mağaza betiği değişir. --test-base: 64fbc0db üzerine önizleme düzenlemeleriyle yalnızca test kopyası üretir."""
from pathlib import Path
import hashlib,re,sys,subprocess,os,json,importlib.util
HERE=Path(__file__).resolve().parent
PREVIEW='f8c8090fb095bdf5798cac86e72c74fe41c791f20c1c96b94afe2d812d3e793c'
FIVE='ea96f350444d151001bd8f3606dee62deab8805b7bece0f1ffff01c456123fe4'
PAY_FROM_FIVE='a47712c7062ab9de00473254215bd77d5822f7f70a152c20256e64d0a0fcdffb'
TEST_BASE='64fbc0db'
sha=lambda b:hashlib.sha256(b).hexdigest()
spec=importlib.util.spec_from_file_location('growth_preview',HERE.parent/'growth-store-20261214'/'compose.py');G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)
A=' // Separate preview catalogue: never add consumables to the legacy entitlement IDS.\n'
B=" function renderShelf(){\n  return '<div id=\"afp175PlayShelf\">'+renderGrowthPreview()+'</div>';\n }"
def pay(raw):
 s=raw.decode('utf-8');assert s.count(A)==1 and s.count(B)==1
 a=s.index(A);b=s.index(B)
 js=(HERE/'growth-store.js').read_text('utf-8').replace('__PACKS__',json.dumps(G.PACKS,ensure_ascii=False,separators=(',',':')))
 assert js.count('const GROWTH_SALES=false;')==1
 out=s[:a]+js+s[b:]
 return out.encode()
if __name__=='__main__':
 args=sys.argv[1:];test='--test-base' in args;lic='--license-test' in args;args=[x for x in args if x not in ('--test-base','--license-test')]
 raw=Path(args[0]).read_bytes()
 if test:
  assert sha(raw).startswith(TEST_BASE),'test tabanı 64fbc0db olmalı'
  G.BASE=sha(raw);mid=G.patch(raw)
 else:
  assert sha(raw) in (PREVIEW,FIVE),'girdi ea96f350 veya f8c8090 olmalı';mid=raw
 out=pay(mid)
 pat=rb'<script\b[^>]*>(.*?)</script\s*>';a,b=[list(re.finditer(pat,v,re.I|re.S)) for v in (raw,out)];assert len(a)==len(b)==116
 changed=[i for i,(x,y) in enumerate(zip(a,b)) if x[1]!=y[1]];assert changed==([19,33] if test else [19]),changed
 if sha(raw)==FIVE:assert sha(out)==PAY_FROM_FIVE,sha(out)
 for i in changed:subprocess.run(['node','--check'],input=b[i][1],check=True)
 if lic:
  # Yalnız Play iç test kanalındaki lisans testleri için: istemci bayrağı açılır. Sunucu bayrağı ayrıca gerekir. Yayın paketi DEĞİLDİR.
  assert not test and out.count(b'const GROWTH_SALES=false;')==1
  out=out.replace(b'const GROWTH_SALES=false;',b'const GROWTH_SALES=true; /* LISANS TESTI KOPYASI - YAYINLAMA */',1)
 with os.fdopen(os.open(args[1],os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'wb') as f:f.write(out)
 print(json.dumps({'input':sha(raw),'preview':sha(mid),'sha':sha(out),'bytes':len(out),'changedScripts':changed,'testOnly':test,'licenseTest':lic}))
