import json
from pathlib import Path
for stem in ['ash','prior','red']:
 a,b=(json.loads(Path(stem+'-'+j+'/result.json').read_text())['rows'][0] for j in ('old','new'))
 assert a['key']==b['key']
 label='trace' if stem=='ash' else 'tr'
 x,y=a[label],b[label]
 assert len(x)==len(y)
 diff={k for r,s in zip(x,y) for k in r if r[k]!=s[k]}
 assert not diff-{'vis'},(stem,diff)
 print(stem,a['key'],len(x),'ticks','exact' if not diff else 'same except independent viewport Y')
