from pathlib import Path
import sys,base64,hashlib
here=Path(__file__).resolve().parent
orig=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(orig).hexdigest()=='40bd03f46959a08715c2c416cd26958124fc236ba0ba50f6e67b74f5d833d135'
a=orig.decode()
atlas=(here/'soul.webp').read_bytes() if '--broken' not in sys.argv else b'invalid atlas'
js=(here/'soul.js').read_text().replace('@ATLAS@',base64.b64encode(atlas).decode())
before=""" function curse(u){
   const effect=u._af334SoulBurn;
   const s=effect&&elapsed<effect.until&&sheet('afnew_ru_ash');
   if(!s?.ok)return;
   const [x,y,px]=point(u),age=Math.max(0,elapsed-effect.started);"""
after=""" function curse(u){
   const effect=u._af334SoulBurn;
   if(effect&&elapsed<effect.until&&u._vis&&afV310DrawSoulAsh(u,effect,Math.max(0,elapsed-effect.started)))return;
   const s=effect&&elapsed<effect.until&&sheet('afnew_ru_ash');
   if(!s?.ok)return;
   const [x,y,px]=point(u),age=Math.max(0,elapsed-effect.started);"""
assert a.count(before)==1
if '--red' in sys.argv:after=after.replace("   if(effect&&elapsed<effect.until&&u._vis&&afV310DrawSoulAsh(u,effect,Math.max(0,elapsed-effect.started)))return;","   // RED: bypass the new layer only.")
new=a.replace(before,js+after)
assert new.replace(js+after,before).encode()==orig
Path(sys.argv[2]).write_bytes(new.encode())
