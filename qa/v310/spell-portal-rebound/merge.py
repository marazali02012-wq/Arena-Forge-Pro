import json,re
from pathlib import Path
plain=Path('final'); corners=Path('corners'); out=Path('evidence')
for q in ['normal','low']:
 for v in ['old','new']:
  n=q+'-'+v
  a=json.loads((plain/n/'partial.json').read_text())
  b=json.loads((corners/n/'result.json').read_text())
  rows=[x for x in a['rows'] if x['key'].endswith('-plain')]
  assert len(rows)==18 and len(b['rows'])==4 and a['low']==b['low']
  for r in b['rows']: assert re.search(r'-(dual|mixed|lethal|extend)$',r['key'])
  d=out/n
  json_file=d/'result.json'
  json_file.write_text(json.dumps(dict(low=a['low'],rows=rows+b['rows'])))
