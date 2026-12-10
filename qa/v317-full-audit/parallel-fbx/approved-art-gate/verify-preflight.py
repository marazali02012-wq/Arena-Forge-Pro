from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from hashlib import sha256
import json
root=Path(__file__).parent
spec=Path(__import__('sys').argv[1]).resolve()
with TemporaryDirectory() as t:
 t=Path(t);a=t/'pack';a.mkdir()
 raw=json.dumps({'id':'afn_gece_yirticisi','sourceHtmlSha256':'not-v320'}).encode()
 (a/'manifest.json').write_bytes(raw)
 v={'manifestSha256':sha256(raw).hexdigest(),'sourceHtmlSha256':'not-v320','cardId':'afn_gece_yirticisi'}
 def case(label,who,expected,opt=False):
  q=run(['python',*(['-O'] if opt else []),str(root/'preflight.py'),str(spec),str(a),str(who)],capture_output=True,text=True)
  assert q.returncode!=0 and expected in q.stderr,(label,q.stderr)
  print(label+' rejected')
 (a/'approval.json').write_text(json.dumps(v))
 case('receipt from untrusted pack',a/'approval.json','trusted separate file')
 approval=t/'receipt.json';approval.write_text(json.dumps(v))
 case('wrong reference HTML',approval,"approval['sourceHtmlSha256']")
 v['manifestSha256']='x';approval.write_text(json.dumps(v))
 case('wrong manifest hash',approval,"approval['manifestSha256']")
 case('checks disabled',approval,'requires checks enabled',True)
