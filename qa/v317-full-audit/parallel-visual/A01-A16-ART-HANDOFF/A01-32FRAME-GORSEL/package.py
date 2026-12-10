import json,hashlib
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
P=Path('proof'); s=json.loads((P/'SONUC.json').read_text()); assert len(s['runs'])==20
print('diff',sum(len(a['mechanicalDiffs']) for a in s['runs'].values()))
out=P/'A01-32-kare-once-sonra-oyun-ici.zip'
with ZipFile(out,'w',compression=ZIP_DEFLATED) as z:
 for f in [*P.glob('*.mp4'),*P.glob('*.webp'),*P.glob('*.csv'),*P.glob('*.json')]:z.write(f,f.name)
 for f in ['previous-art/trace.json','new-art/trace.json','fixture.js','run.py','visual-exact.py','video.py']:z.write(f,f)
with ZipFile(out) as z:assert z.testzip() is None
print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
