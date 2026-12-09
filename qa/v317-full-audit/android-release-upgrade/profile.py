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
    return {'identity_sha256':hashlib.sha256(ident.encode()).hexdigest(),
            'record_sha256':hashlib.sha256(raw).hexdigest(),**counters}
if __name__=='__main__':
    import plyvel
    with plyvel.DB(sys.argv[1],create_if_missing=False) as db:
        values=[v for k,v in db if k.endswith(KEY) and k.startswith(b'_file://')]
        assert len(values)==1, f'found {len(values)} matching file-origin V19 records'
    Path(sys.argv[2]).write_text(json.dumps(summarize(values[0]),indent=2)+'\n')
