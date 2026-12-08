"""Check the previously accepted B02 client edits are already in the exact V317 file."""
import ast,hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='54025e57e5bb647e29f7d74cfe2e37bba028cfa68120193c437afae3aac438e4'
tag=b'<script id="AFP_ONLINE_RESULT_SYNC_V36068">'
assert src.count(tag)==1
script=src.split(tag)[1].split(b'</script>',1)[0]
base=Path(sys.argv[2])
total=0
for f in ('b02-result-timer/apply.py','b02-rejoin-grace/client-apply.py','b02-receipt-visual/apply.py'):
    tree=ast.parse((base/f).read_text())
    changes=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(i,ast.Name) and i.id=='changes' for i in n.targets)))
    for old,new in changes:
        assert script.count(old)==0 and script.count(new)==1,f
        total+=1
assert total==8
print('8/8 prior B02 client edits already present; no browser code re-applied.')
