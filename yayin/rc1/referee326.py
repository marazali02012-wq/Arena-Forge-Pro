"""Derive the private referee from the QA package, preserving the wire protocol."""
from pathlib import Path
from hashlib import sha256
import sys

def derive(data):
    if sha256(data).hexdigest() != 'bcd7f00e339883499fba614eb1c5e0ba45a8d32c272341adcb5dbc6a45ca119b':
        raise ValueError('unexpected client')
    # Match build_rc.py before android_stamp. Only two display markers differ.
    for marker in (b'<meta name="afp-build" content="v3.60.326" />', b'<title>Arena Forge Pro v3.60.326</title>'):
        if data.count(marker) != 1:
            raise ValueError('invalid Android stamp')
        data=data.replace(marker,marker.replace(b'326',b'316'))
    return data

if __name__=='__main__':
    data=derive(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2],'xb') as out:
        out.write(data)
    print(sha256(data).hexdigest())
