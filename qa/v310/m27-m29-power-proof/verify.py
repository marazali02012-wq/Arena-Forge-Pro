from pathlib import Path
import hashlib,json,subprocess,sys
base=Path(sys.argv[1]);out=Path(sys.argv[2]);D=Path(__file__).parent
previous=base
for n,L,R in [(29,b'function afM29Draw(f,p){',b'const afM30Kind='),(28,b'function afM28Ground(){',b'const afM29Kind='),(27,b'function afM27Draw(f,p){',b'const afM28Kind=')]:
 def take(p):
  s=p.read_bytes();a=s.index(L);b=s.index(R,a)
  return s[:a],s[a:b],s[b:]
 new=out/f'a{n}.html'
 a,b,c=take(previous);d,e,f=take(new)
 assert a==d and c==f and b!=e
 print(n,'only rendering section changed',hashlib.sha256(new.read_bytes()).hexdigest())
 previous=new
for n in (29,28,27):
 nout=out/str(n);a,b=[json.loads((nout/x/'results.json').read_text()) for x in ('old','new')]
 assert a==b and len(a)==(17 if n==29 else 15), (n,len(a),len(b))
 r=subprocess.run([sys.executable,str(D/f'{n}-compare.py'),str(nout/'old/results.json'),str(nout/'new/results.json')],capture_output=True,check=True,text=True)
 (D/f'm{n}-result.json').write_text(r.stdout)
 print(n,len(a),sum(len(x['trace']) for x in a),'same events, animation samples and gameplay')
