import json
from pathlib import Path
from PIL import Image,ImageDraw
expected='920f72fba349517bcd3a05b316df27a75bfd439a63963397986788e96d02929c'
modes=['flag','secret'];matrix=[]
board=Image.new('RGB',(1100,980),'#0f171f');d=ImageDraw.Draw(board)
for i,m in enumerate(modes):
 p=Path(m)/'proof-fixed';ar=json.loads((p/'result.json').read_text());mx=json.loads((p/'metrics.json').read_text())
 assert ar['sha256']==expected and not ar['errors'] and ar['mode']==m
 assert len(mx)==2 and sorted(r['seat'] for r in ar['result'])==[1,2]
 assert all(r['settled']==1 and r['resultApplied'] and not r['conceded'] for r in ar['result'])
 assert all(x['localPaidPlays']>5 and x['cardDraws']>=5 for x in mx)
 assert all(x['hud']==0 and x['damage']>0 for x in mx)
 assert all(r['reason']=='flags' for r in ar['result']) if m=='flag' else all(r['reason'] in ('portal','timeout') for r in ar['result'])
 if m=='secret':assert all(x['lanes'][2]>0 for x in mx)
 else:assert all(all(v>0 for v in x['lanes']) for x in mx)
 s=dict(mode=m,wall_seconds=ar['real_seconds'],main_lane=ar['main_lane'],clients=[])
 for j,l in enumerate('AB'):
  r=ar['result'][j];x=mx[j];w=740+60*j
  assert r['final']==ar['result'][1-j]['final']
  s['clients'].append(dict(width=w,seat=r['seat'],outcome=r['consensus'],reason=r['reason'],cups=[ar['start'][j]['trophies'],r['trophies']],credits=[ar['start'][j]['credits'],r['credits']],settlement_count=r['settled'],paid_plays=x['localPaidPlays'],draws=x['cardDraws'],units_peak=x['peak'],lane_draws=x['lanes'],damage_draws=x['damage'],hud_intersections=x['hud']))
  x0=j*550;y0=i*488
  title='Sancak Hakimiyeti' if m=='flag' else 'Gizli Bolge'
  d.text((x0+10,y0+8),f"{title} | {w} | {r['consensus'].upper()} | {x['localPaidPlays']} kart / {x['cardDraws']} cekim",fill='#ffe4ac')
  # Fixed early-battle checkpoint: separate the guaranteed live frame from the result frame.
  for k,n in enumerate(['LIVE','NORMAL-RESULT']):
   im=Image.open(p/f'{l}-{n}.png').convert('RGB');im.thumbnail((540,218))
   board.paste(im,(x0+(550-im.width)//2,y0+29+k*220))
 matrix.append(s)
Path('SONUC.json').write_text(json.dumps(dict(sha256=expected,cases=matrix),ensure_ascii=False,indent=2)+'\n')
board.save('MACLAR.webp',quality=82)
