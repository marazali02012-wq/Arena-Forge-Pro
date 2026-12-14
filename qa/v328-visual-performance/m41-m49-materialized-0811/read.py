from pathlib import Path
import sys,hashlib,json,subprocess,re
p=Path(sys.argv[1]);src=p.read_bytes();sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(src)=='375607be52fe4f107eccdddfabe5d8e2e64d439f8d10175416cdf740e7290a21'
a=b'w.confirmed=true;w.uid=v.uid;w.x=v.x;w.at=elapsed;w.d=d;w.root=root;'
z=a+b'\n if(d>0||root)w.f.x1=v.x;'
assert src.count(a)==1
cand=src.replace(a,z,1);assert cand.count(z)==1 and cand.replace(z,a,1)==src
if len(sys.argv)==2:
 i=cand.index(z);start=list(re.finditer(rb'(?m)^<script(?:[ \t][^>\r\n]*)?>',cand[:i]))[-1];end=cand.index(b'</script>',i)
 whole=cand[start.end():end];subprocess.run(['node','--check','-'],check=True,input=whole)
 print(json.dumps(dict(stock=sha(src),candidate=sha(cand),delta=len(cand)-len(src),script_sha=sha(whole),reverse=sha(cand.replace(z,a,1)))))
 raise SystemExit
s=src if sys.argv[2]=='stock' else cand
def clip(a,z,tail=0):
 i=s.index(a);return s[i:s.index(z,i)+tail]
parts=[
 clip(b'const M49_WRISTS=',b'// V310 M50 sample'),
 clip(b'AF285_DEFS.afn_firtina_baglayici={',b'\n};',3),
 clip(b'AF285_VFX.chain_hop=function',b'\n};',3),
]
for name in ['af285NetFx','af285ApplyNetFx','af285Later','af285ResetBattleEffects','af264Root','af264Ready','af264Hittable','af285Hittable','af264Hidden','af264Buried','af264Targetable','af285Foes','af285Front','af285Dir','af285Pos']:
 token=('function '+name+'(').encode()
 i=s.find(token)
 if i<0:continue
 e=s.index(b'\n',i);line=s[i:e]
 parts.append(line if line.count(b'{')==line.count(b'}') else clip(token,b'\n}',2))
sys.stdout.buffer.write(b'\n'.join(parts))
