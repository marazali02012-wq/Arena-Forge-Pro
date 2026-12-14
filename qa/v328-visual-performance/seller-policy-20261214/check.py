"""Rerun pinned existing flow suite plus two policy-disclosure scenarios."""
from pathlib import Path
import subprocess,sys,tempfile
BASE='4782a50813b094bce563e86686f8e9113f21d4c3957cc57de9cc989cec538c93'
NEXT='0cfaa994b55302c83635c46ef18135189dca3ec4f340130227d51d93638a9e11'
source=Path(sys.argv[1]).read_text(); assert source.count(BASE)==1
source=source.replace(BASE,NEXT)
anchor=' console.log(JSON.stringify({checks,'
assert source.count(anchor)==1
addition=''' for(const off of [true,false])await t('seller disclosure precedes offers, off='+off,async()=>{let w=world({off});if(!off)await w.ready();const h=w.S.render();a.equal((h.match(/data-afp-refund-policy=/g)||[]).length,1);a(h.indexOf('data-afp-refund-policy=')<h.indexOf('afp175-products'));a(h.includes('gönüllü iade sunulmaz'));a(h.includes('Yasal haklarınız ve Google Play iade kuralları saklıdır.'));a(h.includes('data-afp-seller-terms="2026-12-14"'));a(h.includes('otomatik yenileme yoktur'));a(h.includes('geçerli iade talebi tek başına ihlal değildir'));a(!h.includes('3 gün içinde'));});
'''
source=source.replace(anchor,addition+anchor)
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'flow.cjs';p.write_text(source);subprocess.run(['node',str(p),str(Path(sys.argv[2]).resolve())],check=True)
