import hashlib,json,sys
from pathlib import Path
r,g=(json.loads(Path(f).read_text()) for f in sys.argv[1:3])
assert [r['status'],g['status']]==['RED','GREEN'] and r['width']==g['width']
assert not r['errors'] and not g['errors']
def projection(a):
 rows=[a['before'],a['loss']['state'],a['retryStart'],a['win']['state'],*a['reopened']]
 return [{'credits':x['credits'],'cups':x['cups'],'progress':x['progress'],'stage':x['story']['level'],
          'active':x['story']['active'],'tokens':x['ledger']['tokens'],'wins':x['ledger']['wins'],
          'losses':x['ledger']['losses'],'shards':x['book']['shards'],'claimed':x['book']['claimed'],
          'itemCount':len(x['book']['items'])} for x in rows]
assert projection(r)==projection(g),(projection(r),projection(g))
get_tile=lambda case,m,n: next((x[2] for x in case[m]['read']['tiles'] if x[1]==n),0)
families=['Sandık','Hikâye Sayfası','Kahraman parçası','Kahraman eşyası']
extra={n:{'loss':get_tile(r,'lossUI',n),'stock_retry':get_tile(r,'winUI',n),'candidate_retry':get_tile(g,'winUI',n)} for n in families}
for n,x in extra.items(): assert x['stock_retry']==x['loss']+x['candidate_retry'], (n,x)
out={'width':r['width'],'profile_path_same':projection(r),'stock':r['dimensions'],'candidate':g['dimensions'],
     'extra_display_tiles':extra,'natural_elapsed':{'stock':[r[k]['result']['sec'] for k in ('loss','win')],
     'candidate':[g[k]['result']['sec'] for k in ('loss','win')]},
     'defeat_deploys':[r['loss']['result']['stats']['deployed'],g['loss']['result']['stats']['deployed']],
     'zero_page_errors':True,'scope':'Isolated localhost Chromium, real gameplay inputs after local test profile setup; not physical Android'}
if 'chest_delta' in r and 'chest_delta' in g:
    assert [r['chest_delta'][k] for k in ('loss_actual','win_actual')]==[g['chest_delta'][k] for k in ('loss_actual','win_actual')]
    out['actual_chest_counts']={case:[len(v['chestIds']) for v in [a['before'],a['loss']['state'],a['retryStart'],a['win']['state'],*a['reopened']]]
                               for case,a in [('stock',r),('candidate',g)]}
    out['actual_chest_delta']={case:a['chest_delta'] for case,a in [('stock',r),('candidate',g)]}
print(json.dumps(out,indent=2,ensure_ascii=False))
