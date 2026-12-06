from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
verify=Path(__file__).with_name('verify.py').resolve()
mutations=[
 ('unready-launch','low-main/sky.json',lambda a:a['initial'].update(ready=False)),
 ('duplicate-result','trial/arena.json',lambda a:a['tally'].append(dict(a['tally'][0]))),
 ('early-flag','wave/flag.json',lambda a:a['tally'][0]['snap']['flag']['score'].update(ally=89.0)),
 ('echo-kupa','wave/echo.json',lambda a:a['after']['profile'].update(trophies=123)),
 ('lost-wave','wave/echo.json',lambda a:a['trans'].pop()),
 ('broken-tower','pve/tower.json',lambda a:a['after']['profile'].update(towerFloor=1))]
for name,rel,mut in mutations:
 with TemporaryDirectory(prefix='afp-nine-red-') as tmp:
  d=Path(tmp)
  for k in ('trial','wave','pve','portals','low-main','low-side'):
   (d/k).mkdir()
   for f in (root/k).glob('*.json'):(d/k/f.name).symlink_to(f)
  dest=d/rel;a=json.loads(dest.read_text());mut(a);dest.unlink();dest.write_text(json.dumps(a))
  got=subprocess.run([sys.executable,str(verify),str(d)],capture_output=True,text=True)
  assert got.returncode!=0 and 'AssertionError' in got.stderr,(name,got.returncode,got.stderr)
  print(name,'rejected')
