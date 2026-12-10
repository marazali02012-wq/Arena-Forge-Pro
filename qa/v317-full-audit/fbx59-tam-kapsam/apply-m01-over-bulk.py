"""Build M01 extensions over the exact delivered 59-card bulk FBX candidate."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil,subprocess,sys
src,out=map(Path,sys.argv[1:]);root=Path(__file__).resolve().parent
def digest(path):
    with path.open('rb') as fd:return __import__('hashlib').file_digest(fd,'sha256').hexdigest()
base_sha='062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a'
assert digest(src)==base_sha and not out.exists(), 'not the delivered bulk base or output would overwrite'
moves=root/'m01-source-motion.json'
with TemporaryDirectory(prefix='m01-bulk-',dir=out.resolve().parent) as d:
    d=Path(d);a,b,c,e=[d/x for x in ('walk.html','idle.html','hurt.html','special.html')]
    def run(script,*args):
        subprocess.run([sys.executable,str(root/script),*map(str,args)],check=True)
    run('m01-walk.py',src,a,moves,base_sha)
    run('m01-idle.py',a,b,moves,digest(a))
    run('m01-own-hurt.py',b,c,moves,digest(b))
    run('m01-yan-yana.py',c,e,digest(c))
    raw=e.read_bytes()
    old=b"if(K.name==='af37_kilicli_asker'&&!env.dead&&!env.stun&&!eng&&dh>=0&&dh<.18)"
    new=old.replace(b'&&!eng',b'&&!P.m01React&&!eng')
    assert raw.count(old)==1 and new!=old
    raw=raw.replace(old,new)
    stock=src.read_bytes()
    for x,y in ((b'const afBulkRig=',b'function afBulkMix'),(b'// V310 M49 sample SHA256',b'function af285Text')):
        def chunk(blob):
            i=blob.index(x);return blob[i:blob.index(y,i)]
        assert chunk(raw)==chunk(stock),(x,y)
    with out.open('xb') as fd:fd.write(raw)
    assert digest(src)==base_sha
    print(digest(out), 'combined QA candidate; original bulk rig and FX table byte verified')
