"""Reconstruct a pinned V317 QA snapshot using tracked (not embedded) WebP assets."""
import base64, hashlib, json, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC='12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc'
DST='488f27a7c6956699b9785b4e1b90e04a7076f62c101736207859954965336602'
MARK='__V317_TRACKED_BULK_WEBP_LINE__'
PREFIX='const afBulkAtlases='
SUFFIX=',afBulkAtlasImages=new Map();'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def atlasline(atlas, root):
    for info in atlas.values():
        file=(root/'bulk-fbx/archive'/info['file']).read_bytes()
        assert sha(file)==info['sha256'] and file[8:12]==b'WEBP'
        info['src']='data:image/webp;base64,'+base64.b64encode(file).decode('ascii')
    return PREFIX+json.dumps(atlas,ensure_ascii=False,separators=(',',':'))+SUFFIX
def run():
    src,dst,qa=map(lambda p:Path(p).resolve(),sys.argv[1:4])
    assert src!=dst and not dst.exists()
    data=src.read_bytes()
    assert sha(data)==SRC
    delta=json.loads(zlib.decompress(base64.b64decode(ROOT.joinpath('BRIDGE.json.zlib.b64').read_bytes())).decode())
    atlas=atlasline(delta['atlas'],qa)
    lines=data.splitlines(keepends=True)
    out=[]
    prev=0
    for start,end,replacement in delta['edits']:
        assert prev<=start<=end<=len(lines)
        out.extend(lines[prev:start])
        out.append(replacement.replace(MARK,atlas).encode())
        prev=end
    out.extend(lines[prev:])
    raw=b''.join(out)
    assert sha(raw)==DST
    with dst.open('xb') as f:f.write(raw)
    print(DST)
if __name__=='__main__':run()
