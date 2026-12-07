import json,sys
from pathlib import Path
root=Path(sys.argv[1])/'51150'
sha='31b40d738eb42ee95ac875823ac217b79189234f23aae727e9a6d9b9f60aca5f'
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
