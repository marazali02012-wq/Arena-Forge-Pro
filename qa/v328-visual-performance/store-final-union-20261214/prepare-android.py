"""Prepare version-matched private Android assets; not a build or Play reservation."""
from pathlib import Path
import hashlib,json,re,sys
BASE='4782a50813b094bce563e86686f8e9113f21d4c3957cc57de9cc989cec538c93'
sha=lambda b:hashlib.sha256(b).hexdigest()
if len(sys.argv)!=4:raise SystemExit('Usage: python prepare-android.py V328.html VERSION_CODE NEW_STAGE_DIRECTORY')
src=Path(sys.argv[1]).read_bytes();version=int(sys.argv[2]);dst=Path(sys.argv[3]);assert sha(src)==BASE,'incorrect private source';assert 328<=version<=2100000000,'version must exceed approved V327; confirm Play availability separately'
assert src.count(b'const GROWTH_SALES=false;')==1 and b'const GROWTH_SALES=true;' not in src
code=f'3.60.{version}'.encode();s=src
for p,r in ((rb'(<meta name="afp-build" content=")v3\.60\.\d+("\s*/?>)',rb'\g<1>v'+code+rb'\g<2>'),(rb'<title>Arena Forge Pro v3\.60\.\d+[^<]*</title>',b'<title>Arena Forge Pro v'+code+b'</title>')):
 assert len(re.findall(p,s))==1;s=re.sub(p,r,s,count=1)
# Only meta and title change. Verify exact inverse using their own anchors.
rev=re.sub(rb'(<meta name="afp-build" content=")v3\.60\.\d+("\s*/?>)',rb'\g<1>v3.60.327\g<2>',s,count=1)
rev=re.sub(rb'<title>Arena Forge Pro v3\.60\.\d+[^<]*</title>',b'<title>Arena Forge Pro v3.60.327</title>',rev,count=1);assert rev==src
assert not dst.exists();dst.mkdir(mode=0o700,parents=True)
(dst/'index.html').write_bytes(s);(dst/'version.properties').write_text(f'versionCode={version}\n')
receipt={'purpose':'private build preparation, no build or publication','native_commit':'a0247585151eae37367452110823a5e21db125c4','app_id':'com.arenaforgepro.game','version_code':version,'source_sha256':BASE,'staged_html_sha256':sha(s),'bytes':len(s),'sales_enabled':False,'play_version_verified':False,'aab_built':False}
(dst/'manifest.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
