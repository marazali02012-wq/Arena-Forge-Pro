# Builds exact edit lists from Dot's private RC1.2 generator files and proves each reproduces Dot's recorded candidate on 40c5bc00.
import ast, hashlib, json, runpy, sys, re
OUT=sys.argv[1]
from pathlib import Path
Z=Path('/var/tmp/afp-rc13/dotzip'); B=Path('/var/tmp/afp-rc12-324/index.html').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(B)=='40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e'
def lit(path,names,func=None):
    t=ast.parse(open(path).read()); body=t.body
    if func: body=next(n for n in t.body if isinstance(n,ast.FunctionDef) and n.name==func).body
    ns={}
    for n in body:
        if isinstance(n,ast.Assign) and any(getattr(x,'id',None) in names for x in n.targets):
            exec(compile(ast.Module([n],[]),path,'exec'),{},ns)
    return ns
E={}
ns=lit(Z/'a/M22/m22-candidate.py',['pairs']); E['m22']=[(a,b,1) for a,b in ns['pairs']]
ns=lit(Z/'b/M24/m24.py',['KEY','NEW']); E['m24']=[(ns['KEY'],ns['NEW'],1)]
ns=lit(Z/'a/M31/m31_atom.py',['a','b','x','y'],'splice'); E['m31']=[(ns['a'],ns['b'],1),(ns['x'],ns['y'],1)]
ns=lit(Z/'a/M33/m33.py',['H']); E['m33']=[(a.encode(),b.encode(),1) for a,b in ns['H']]
ns=lit(Z/'a/M36/apply.py',['OLD','NEW']); E['m36']=[(ns['OLD'],ns['NEW'],1)]
ns=lit(Z/'b/M54/m54.py',['OLD','NEW']); E['m54']=[(ns['OLD'],ns['NEW'],1)]
ns=lit(Z/'a/M44/m44_rc12_delta.py',['PATCHES']); ed=[]
for p in ns['PATCHES']:
    a,n,i=p['anchor_offset'],p['anchor_length'],p['insertion_offset']
    w0,wl=p['window_offset'],p['window_length']; win=B[w0:w0+wl]; assert sha(win)==p['window_sha256']
    ins=p['insert_utf8'].encode(); new=B[w0:i]+ins+B[i:w0+wl]; ed.append((win,new,1))
E['m44']=ed
sys.argv=['x']; X=runpy.run_path(str(Z/'a/M47/extract-m47.py')); ns=lit(Z/'a/M47/patch-m47.py',['helper','ed'])
sp=X['extract'](B); ed=[]
for kind,pairs in ns['ed'].items():
    i,j,orig=sp[kind]; ch=orig
    for a,b in pairs: a=a.encode(); b=b.encode(); assert ch.count(a)==1; ch=ch.replace(a,b,1)
    ed.append((orig,ch,2 if kind=='hot' else 1))
E['m47']=ed
# M52: two insertions around ' af285BoneWall(t,n,d);\n' inside afM52Wall
a=B.find(b'function afM52Wall('); e=B.find(b'\n}',a)+2; blk=B[a:e]
k=b' af285BoneWall(t,n,d);\n'; assert blk.count(k)==1
nb=blk.replace(k,b' const previousDomeColor=t._af285DomeC;\n'+k+b' if(before>0&&prior>elapsed&&!(t.absorb>before))t._af285DomeC=previousDomeColor;\n')
E['m52']=[(blk,nb,1)]
src=open(Z/'a/M52/m52-rc12-shield-gate.py').read(); assert 'const previousDomeColor=t._af285DomeC;' in src and 'if(before>0&&prior>elapsed&&!(t.absorb>before))t._af285DomeC=previousDomeColor;' in src
# M59: insertions inside afM59Draw block, literal list from the generator
t=ast.parse(open(Z/'a/M59/m59-rc12-endpoint.py').read())
ins_node=None
for n in ast.walk(t):
    if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='insertions': ins_node=n
ins=eval(compile(ast.Expression(ins_node.value),'m59','eval'),{'len':len})
a=B.find(b'function afM59Draw()'); e=B.find(b'\n}',a)+2; blk=B[a:e]; ed=[]
for key,shift,new in ins:
    i=B.find(key); assert a<=i<e and B.find(key,i+1)<0; ed.append((i+shift,new))
alt=blk
for i,new in reversed(ed): o=i-a; alt=alt[:o]+new+alt[o:]
E['m59']=[(blk,alt,1)]
EXP={'m22':'2ff0d648858eeb47d995fbce619b655187ce5186c35a35d5ce9dca61bc02b51a','m24':'68cd61f85658703dc86233d6e1cfcc73f6823d6c3fe5fca57e06648318b69336',
 'm31':'ad1ebcf62753f88b4eb00fab1101a2a3df0cf7fd21758d231f11f5c0bdcc44fb','m33':'e272195306e643eb134e83605516eea8732fe0da36a5640410e1f1abe343c4a2',
 'm36':'4543881850ff68212aad10f90068236b953becde210ddb9a47ff04148574c9c7','m44':'e9092a1e75c73f7fbf785f171cd634dbd5ea6981038ae75a0f3fad60be5983f2',
 'm47':'b4a8445123cc85cd3c647a1f79191ed1040bc2e8d9a8686318e7da6cd99791d1','m52':'5ca69f79c734d327b1a85a1c68aea8b90645add16493485e6a72722b27a27911',
 'm54':'ecf3844673b626fe87b2731122eb2a72b2923f897a12cd24324a9a09613bda08','m59':'1024abe053a0ffac35541a47daa078437a44a98c8739af0e35ee5cc948105be9'}
out={}
for k,ed in E.items():
    d=B
    for a,b,c in ed:
        assert d.count(a)==c,(k,d.count(a),c); d=d.replace(a,b)
    ok=sha(d)==EXP[k]; print(k,'MATCH' if ok else 'DIFF',len(d)-len(B))
    if ok: out[k]={'dot_candidate':EXP[k],'delta':len(d)-len(B),'edits':[{'old_hex':a.hex(),'new_hex':b.hex(),'count':c} for a,b,c in ed]}
json.dump(out,open(OUT,'w'),ensure_ascii=False,indent=1)
