import json,sys
from pathlib import Path
root=Path(sys.argv[1])/'51150'
sha='dcf88a0a64e4473ac180dc07e7dae625efd79711a3cf9650d16e2cf6fe619066'
results=[]
for m in sys.argv[2:]:
    r=json.loads((root/f'{m}.json').read_text())
    assert r['sha']==sha and not r.get('error') and not r['errors'],(m,r.get('error'),r.get('errors'))
    assert len(r['tally'])==1 and not r['summary']['playing'] and not r['summary']['errors'],m
    assert r['moves'],m
    if m in ('arena','flag'):
        deploy=[round(x['t'],2) for x in r['botActions'] if x['ok'] and x['type']=='playCard']
        assert deploy and deploy[0]==5.16,deploy
    assert len(r['setupRec']) if m in ('dark','secret') else True
    results.append((m,r['summary']['time'],r['tally'][0]['result']))
print(json.dumps(results))
