from pathlib import Path
import sys
old,new=(Path(x).read_bytes() for x in sys.argv[1:])
a=new.index(b'// The visual receipt belongs to the native cast')
z=new.index(b'function af327DrawFx(){',a)
new=new[:a]+new[z:]
p=b"  if(f.ev?.sp.id==='va_bolt')afV310BoltDraw(f.ev,now);\n"
assert new.count(p)==1
new=new.replace(p,b'')
a=b"const dealt=af327DealDamage(e,a,opt);total+=dealt;if(dealt>0&&sp.id==='va_bolt'&&o.r&&single&&e!==single)afV310BoltRecord(ev,e,single);"
assert new.count(a)==1
assert new.replace(a,b'total+=af327DealDamage(e,a,opt);')==old
print('Exact byte rollback: one receipt, one painter, one guarded call.')
