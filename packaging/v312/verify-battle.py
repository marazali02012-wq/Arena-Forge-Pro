import json,sys
from pathlib import Path
root=Path(sys.argv[1])/'51150'
sha='b6c10399108c9b2a208b161b8c689df6f2e5d0ee5a2bd573108a6e3992c28b2e'
results=[]
for m in sys.argv[2:]:
    r=json.loads((root/f'{m}.json').read_text())
    assert r['sha']==sha and not r.get('error') and not r['errors'],(m,r.get('error'),r.get('errors'))
    assert len(r['tally'])==1 and not r['summary']['playing'] and not r['summary']['errors'],m
    assert r['moves'],m
    assert len(r['setupRec']) if m in ('dark','secret') else True
    results.append((m,r['summary']['time'],r['tally'][0]['result']))
print(json.dumps(results))
