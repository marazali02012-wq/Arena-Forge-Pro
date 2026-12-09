"""Read only the application record from the copied disposable emulator DB."""
import hashlib,json,re,sys
from pathlib import Path

KEY=b'arenaForgeProProfileV19'
def decode(raw):
    if not raw or raw[0] not in (0,1): raise ValueError('unknown DOMStorage string encoding')
    return raw[1:].decode('utf-16-le' if raw[0]==0 else 'latin-1')
def summarize(raw):
    data=json.loads(decode(raw))
    ident=data.get('af328',{}).get('id')
    assert isinstance(ident,str) and re.fullmatch(r'AFP-[A-Z0-9]{8}',ident),'guest identity missing'
    counters={}
    for key in ('level','xp','credits','wins','battles'):
        v=data.get(key,0) if key in ('wins','battles') else data[key]
        assert isinstance(v,int) and not isinstance(v,bool) and v>=0, key
        counters[key]=v
    guide=data.get('afpGuide',{}); ftue=guide.get('ftue',{})
    stage=ftue.get('stage',0); done=ftue.get('done',False)
    assert type(stage) is int and 0<=stage<=3 and type(done) is bool, 'invalid tutorial completion state'
    counters.update(ftue_stage=stage,ftue_done=done)
    return {'identity_sha256':hashlib.sha256(ident.encode()).hexdigest(),
            'record_sha256':hashlib.sha256(raw).hexdigest(),**counters}
if __name__=='__main__':
    import plyvel
    with plyvel.DB(sys.argv[1],create_if_missing=False) as db:
        values=[(k,v) for k,v in db if k.endswith(KEY) and (k.startswith(b'_https://appassets.androidplatform.net\x00') or k.startswith(b'_file://\x00'))]
        assert len(values)==1, f'found {len(values)} matching local V19 records'
    key,raw=values[0]
    origin='appassets' if key.startswith(b'_https:') else 'file'
    Path(sys.argv[2]).write_text(json.dumps({**summarize(raw),'origin':origin},indent=2)+'\n')
