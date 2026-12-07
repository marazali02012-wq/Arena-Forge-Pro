from pathlib import Path
from statistics import median
import collections,json,sys,xml.etree.ElementTree as ET
p=Path(sys.argv[1])
sha='d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02'
rows={}
for f in sorted(p.glob('*/batch.json')):
 a=json.loads(f.read_text())
 assert a['sha']==sha and not a['failures'] and a['mode'] not in rows
 m=a['matches']
 assert len(m)==20 and {x['seed'] for x in m}=={51150+i*131 for i in range(20)}
 assert all( isinstance(x['outcome'],bool) and x['moves']>0 for x in m)
 rows[a['mode']]={'matches':len(m),'outcomes':dict(collections.Counter(x['outcome'] for x in m)),'medianEngineSeconds':median(x['seconds'] for x in m)}
assert set(rows)=={'arena','flag','tower','boss','campaign','sky','echo','dark','secret'}
native=p/'emulator-startup';launch={}
for res in ('360x740','375x667'):
 lines=(native/f'start-{res}.txt').read_text().splitlines()
 assert 'Status: ok' in lines and 'LaunchState: COLD' in lines
 assert 'FATAL EXCEPTION' not in (native/f'runtime-{res}.txt').read_text()
 strings={k for n in ET.parse(native/f'window-{res}.xml').iter('node') for k in (n.get('text'),n.get('content-desc')) if k}
 assert any(k.startswith('Misafir olarak oyna') for k in strings) and (native/f'arena-{res}.png').read_bytes()[:8]==b'\x89PNG\x0d\x0a\x1a\x0a'
 launch[res]={'amStartMs':int(next(x.split(': ',1)[1] for x in lines if x.startswith('TotalTime: '))),'guestButton':True,'fatal':False}
print(json.dumps({'actions':47751196769,'html':sha,'modes':rows,'nativeApi30':launch,'matchCount':sum(a['matches'] for a in rows.values()),'scope':'Scripted isolated engine matches, not live matchmaking. Emulator checks reached the account entry screen, not Android battle FPS.'},ensure_ascii=False,indent=2))
