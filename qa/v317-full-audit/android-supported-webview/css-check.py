from hashlib import sha256
from pathlib import Path
import sys

def check(raw):
    selectors=(b'#afpFtue{position:fixed;',b'#afpFtue .f-slide{position:absolute;',
               b'#afpFtue .f-shade{position:absolute;',b'#afpFtue .f-gift{position:absolute;')
    for base in selectors:
        assert raw.count(base+b'inset:0;')==1,base
        assert base+b'top:0;right:0;bottom:0;left:0;inset:0;' not in raw,base
    return len(selectors)

if __name__=='__main__':
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()=='28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687'
    print(f'Verified V316: {check(raw)} FTUE rules use inset without explicit offsets.')
