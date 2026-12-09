from pathlib import Path
import json,sys
p=Path(sys.argv[1]);r=json.loads(p.read_text())
a,b=[{c['m']:c for c in f['cards']} for f in r['runs']]
labels={'movement':'Arşiv kol/silah veya atlas','pose':'Vücut/üst parça pozu','archer':'Yay ve ok çıkışı','equipment':'Ekipman','ability_effect':'Yetenek efekti'}
s=['# V317 · 59 minyonun çizim doğrulaması','',
   '| Minyon | Kart | Hazır aktarım | 740×360 | 800×360 |','|---|---|---|---|---|']
for m in range(1,60):
 x,y=a[m],b[m];assert x['kind']==y['kind'] and x['id']==y['id']
 phases={'normal':'hazırlık','release':'vuruş sonrası','special':'özel hazırlık','cast':'özel uygulama'}
 def stat(f):
  return ', '.join(phases.get(k,k) for k in f['phases']) if 'phases' in f else str(f['painted_engine_steps'])+' çizimli adım'
 s.append(f"| M{m:02} | `{x['id']}` | {labels[x['kind']]} | {stat(x)} | {stat(y)} |")
Path('KARTLAR.md').write_text('\n'.join(s)+'\n')
