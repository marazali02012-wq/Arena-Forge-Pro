"""QA-only transition parity; command intent must be observed in real ticks."""
import json, math, sys
from pathlib import Path
CASES=[(740,'ally'),(740,'enemy'),(800,'ally'),(800,'enemy')]
PHASES=[('idle',15),('forward',36),('stop',20),('reverse',36),('final-stop',20)]
COMMANDS=[name for name,n in PHASES for _ in range(n)]
KEYS='command t hp enemyHp x enemyX facing hits phase enemyStun effects quake kind'.split()
def require(ok, msg):
    if not ok: raise ValueError(msg)
def metrics(trace,team):
    require(len(trace)==len(COMMANDS),'trace length')
    require([v['command'] for v in trace]==COMMANDS,'command sequence')
    require(all(v['kind']=='af317_tas_body_candidate' and not v['err'] for v in trace),'wrong body or render error')
    require(all(math.isfinite(v[k]) for v in trace for k in ('t','x','walk','p','sf')),'nonfinite state')
    require(all(len(v['soles'])==2 and all(math.isfinite(y) for y in v['soles']) and math.isfinite(v['vis']['y']) for v in trace),'invalid sole points')
    require(all(v['t']>u['t'] for u,v in zip(trace,trace[1:])),'non-increasing time')
    direction=1 if team=='ally' else -1
    out={}; start=0
    for name,n in PHASES:
        rows=trace[start:start+n]; start+=n
        dx=rows[-1]['x']-rows[0]['x']
        peak=max(v['walk'] for v in rows)
        if name in ('forward','reverse'):
            sign=direction if name=='forward' else -direction
            require(sign*dx>.03, name+' movement not observed')
            require(peak>.72 and rows[-1]['facing']==sign,name+' pose/direction not observed')
        else:
            require(abs(dx)<1e-6,name+' stillness not observed')
            require(rows[-1]['walk']<.15,name+' idle pose not reached')
        errors=[v['soles'][side]-v['vis']['y'] for v in rows if v['walk']>.72 for side in (0,1) if (v['p']+.5*side)%1<v['sf']]
        out[name]={'dx':dx,'peak_walk':peak,'end_walk':rows[-1]['walk'],'support_samples':len(errors),'max_sink_px':max([0]+errors),'max_air_px':max([0]+[-e for e in errors])}
    return out
def validate(a,b):
    require([(v['w'],v['team']) for v in a]==CASES and [(v['w'],v['team']) for v in b]==CASES,'scenario coverage')
    result=[]
    for p,q in zip(a,b):
        require(p['lane']==q['lane']==1,'lane mismatch')
        x,y=p['trace'],q['trace']; old=metrics(x,p['team']);new=metrics(y,q['team'])
        require(all(all(v[k]==w[k] for k in KEYS) for v,w in zip(x,y)),'mechanics mismatch')
        result.append({'width':p['w'],'team':p['team'],'before':old,'after':new})
    return result
if __name__=='__main__':
    a,b=[json.loads((Path(s)/'transition.json').read_text()) for s in sys.argv[1:3]]
    print(json.dumps(validate(a,b),indent=2))
