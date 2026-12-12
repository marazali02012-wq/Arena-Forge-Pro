#!/usr/bin/env python3
"""Fail-closed mobile UI follow-up proof verifier; no browser, no source mutations."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json,struct

PIN='a3fb7defeb4084006684f3438ce3f964bbcb7a198d4ac1b878b8c68de7b5c2e0'
PRE='dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b'
APPROVED=('compose.py','runtime_stream.py','prior_compose.py','season_patch.py','trophy_patch.py','sky_patch.py',
          'manifest.json','README.md','run-smoke.sh','test_compose.py','source-tests.log',
          'smoke/season.py','smoke/trophy.py','smoke/sky.py','smoke/sefer-740.py','smoke/sefer-800.py','smoke/echo.py')
def need(ok,what):
    if not ok:raise ValueError(what)

def load(p):return json.loads(p.read_text())

def dims(p,wh=None):
    with p.open('rb') as file:h=file.read(24)
    need(h[:8]==b'\x89PNG\r\n\x1a\n' and h[12:16]==b'IHDR',f'Missing or not PNG: {p.name}')
    got=struct.unpack('>II',h[16:24])
    if wh:need(got==wh,f'Unexpected dimensions {got} for {p.name}')
    return got

def phase(source,initial,retry,sefer740=None):
    f=load(source/'manifest.json')
    need(f['combined_sha256']==PIN and f['prior_sha256']==PRE and f['bytes']==87515005,'Source manifest pin')
    need(f['candidate_anchor_count']==8 and f['forward_orders_verified']==f['reverse_orders_verified']==6
         and f['independent_canonical_equals_composition'] and f['prior_echo_and_campaign_bytes_unchanged'],'Source manifest reversibility')
    summary={'candidate_sha256':PIN,'prior_sha256':PRE,'html_bytes':f['bytes'],'scope':'Isolated localhost Chromium only',
             'season':[],'trophy':[],'sky':[],'sefer':[]}
    selected=[(source/name,'source/'+name) for name in APPROVED]
    def proof(suite,root,name):selected.append((root/suite/name,f'proof/{suite}/{name}'))
    def shot(suite,root,name,w):
        p=root/suite/name;dims(p,(w,360));proof(suite,root,name)
    def rows(suite,size):
        proof(suite,initial,'results.json')
        r=load(initial/suite/'results.json')
        need(len(r)==size and all(x['sha256']==PIN and x['status']=='PASS' and x['variant']=='green' for x in r),suite+' rows')
        return r
    season=rows('season',2)
    need({x['width'] for x in season}=={740,800},'Season viewport')
    for r in season:
        w=r['width'];b,z=r['before'],r['after']; actions=r['initial_actions']
        need(r['page_errors']==[] and r['reopened']==z and z['current']==z['stored'],'Season persistence')
        need('battle' not in actions[0]+actions[1] and 'battle' in actions[2] and not actions[3],'Season eligibility')
        need(z['current']['credits']-b['current']['credits']==350 and z['pts']-b['pts']==400,'Season credit/points')
        need(len(z['current']['chests'])-len(b['current']['chests'])==1 and z['current']['chests'][-1][1]=='battle','Season chest')
        for n in (1,2):shot('season',initial,f'{w}-green-week-{n}.png',w)
        summary['season'].append({'width':w,'credit_delta':350,'sep_delta':400,'usta_chest_delta':1,'reload_equal':True})
    trophy=rows('trophy',4)
    need({(x['width'],x['target']) for x in trophy}=={(740,25),(740,250),(800,25),(800,250)},'Trophy case matrix')
    for r in trophy:
        w,c=r['width'],r['target']; b,z=r['before']['live'],r['after']['live']; a=r['after_tap']; expect=75 if c==25 else 325
        need(r['errors']==[] and z==r['after']['disk'] and a['writes_after']-a['writes_before']==1,'Trophy write')
        need(z['credits']-b['credits']==expect and all(z['shards'][k]-b['shards'][k]==(3 if k=='amber' or c==250 else 0) for k in ('amber','shadow')),'Trophy deltas')
        need(r['reward_labels']['afn_kehribar_sovalye']+' +3 geliştirme parçası' in r['receipt'],'Trophy amber receipt')
        need((r['reward_labels']['af37_golge_avcisi']+' +3 geliştirme parçası' in r['receipt'])==(c==250),'Trophy shadow receipt')
        need(r['layout']['overflow'] is False and (not c==25 or bool(r['rejected'])),'Trophy overflow/reject')
        shot('trophy',initial,f'{w}-green-{c}.png',w)
        summary['trophy'].append({'width':w,'cups':c,'credit_delta':expect,'receipt':r['receipt'],'write_count':1})
    for w in (740,800):
        suite=f'sky{w}';proof(suite,initial,'result.json')
        r=load(initial/suite/'result.json'); a,b=r['after'],r['before']
        need(r['sha256']==PIN and r['width']==w and r['errors']==[] and r['reopened']==[a,a],'Sky pin/reloads')
        need([x['v'] for x in r['ends']]==['win'] and a['credits']-b['credits']==265 and a['tokens']-b['tokens']==2,'Sky result')
        need('+65 kredi' in r['guide'] and '+2 Gök Kristali' in r['guide'] and '+265' in r['resultUi'],'Sky guide/content')
        for n in ('sky-guide.png','sky-result.png','sky-battle.png'):shot(suite,initial,n,w)
        summary['sky'].append({'width':w,'guide':r['guide'],'credit_delta':265,'token_delta':2,'reopens':2})
        suite=f'sefer{w}'; match_root=sefer740 if w==740 and sefer740 else retry
        proof(suite,match_root,'result.json')
        r=load(match_root/suite/'result.json'); d=r['dimensions']
        need(r['sha256']==PIN and r['width']==w and r['status']=='GREEN' and r['errors']==[] and len(r['reopened'])==2,'Sefer pin/status')
        need(d['before_loss']==[40,35,45] and d['retry_win_actual']==d['retry_win_shown']==[282,100,120],'Sefer deltas')
        need(r['loss']['result']['v']=='loss' and r['loss']['result']['stats']['deployed']==1 and r['win']['result']['v']=='win','Sefer natural route')
        win=r['win'].get('settled',r['win']['state'])
        for re in r['reopened']:
            need(all(re[k]==win[k] for k in ('credits','progress','story','ledger','book')),'Sefer saved profile')
        if w==740:
            settled=r['loss']['settled']
            need(settled['chestIds']==r['retryStart']['chestIds'] and r['chest_delta']=={'loss_actual':1,'win_actual':1,'win_shown':1},'Sefer settled chest')
        for n in ('loss.png','retry.png','win.png'):shot(suite,match_root,n,w)
        summary['sefer'].append({'width':w,**d,'reopens':2,'chest_delta':r.get('chest_delta')})
    proof('echo',retry,'result.json')
    e=load(retry/'echo'/'result.json')
    need(e['candidate_sha256']==PIN and e['pass'] is True and e['errors']==[] and e['natural']['title']=='1. DALGA TEMİZLENDİ','Echo pin/wave')
    compare=e['comparisons'];need({x['width'] for x in compare}=={740,800},'Echo viewport')
    for r in compare:
        w=r['width']
        for k in ('stock-modern','candidate-modern','stock-no-inset','candidate-no-inset'):
            n=f'{w}-{k}.png'; path=retry/'echo'/n
            shot('echo',retry,n,w)
            need(sha256(path.read_bytes()).hexdigest()==r[k]['sha256'],'Echo PNG SHA')
        need(r['candidate-no-inset']['corners']==4 and r['stock-no-inset']['corners']==1,'Echo geometry')
    need(e['after_continue']['wave'].startswith('2/4') and e['before_continue']['allyHP']==e['after_continue']['allyHP'],'Echo wave continuation')
    summary['echo']={'natural_width':e['natural']['width'],'before':e['before_continue'],'after':e['after_continue'],
                     'geometry_widths':[740,800]}
    summary['combined_runtime_status']='PASS'
    for suite in ('season','trophy','sky740','sky800','sefer740','sefer800','echo'):
        suite_root=initial if suite in ('season','trophy','sky740','sky800') else (sefer740 if suite=='sefer740' and sefer740 else retry)
        log=suite_root/(suite+'.log')
        selected.append((log,'proof/'+suite+'.log'))
    if sefer740:
        selected.append((sefer740/'sefer-740-settled.py','source/smoke/sefer-740-settled.py'))
    selected.append((Path(__file__).with_name('check-tween.cjs'),'source/check-tween.cjs'))
    return summary,selected

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('original_proof',type=Path);p.add_argument('completed_retry',type=Path)
    p.add_argument('--package',type=Path); p.add_argument('--sefer740-root',type=Path); a=p.parse_args()
    summary,files=phase(a.source,a.original_proof,a.completed_retry,a.sefer740_root)
    payload=json.dumps(summary,ensure_ascii=False,indent=2)+'\n'
    if a.package:
        need(all(path.is_file() for path,_ in files),'Missing package file')
        with ZipFile(a.package,'x',ZIP_DEFLATED,compresslevel=9) as z:
            z.write(Path(__file__),'source/accept.py')
            for path,name in files:z.write(path,name)
            z.writestr('RUNTIME.json',payload)
        with ZipFile(a.package) as z:need(z.testzip() is None,'ZIP verification failed')
    print(payload,end='')
