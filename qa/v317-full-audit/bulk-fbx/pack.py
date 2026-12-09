"""Compile exact V310 artifact data, not V310 gameplay patches."""
from pathlib import Path
import hashlib,json,re,sys
D=Path(sys.argv[1])
B={}
AT={}
rows=[]
manual={1:'af37_kilicli_asker',2:'af37_agir_zirhli',3:'af37_orman_okcu',4:'afn_sicrayan_kocbasi',5:'afn_alize_bicakli',6:'afn_bulut_dalgici',7:'afn_toprak_yarici',8:'af37_golge_suikastci',9:'af37_cuce_savasci',10:'af37_kizil_duellocu'}
special={9:'special',10:'special',11:'special',12:'first',13:'wide',14:'guard',15:'charge',17:'ward',18:'ridge',19:'root',20:'nova',21:'gift'}
cuts={28:[0,25,42,57],30:[0,3,21,28],31:[0,21,43,63],33:[0,8,16,32],34:[0,8,21,32],35:[0,28,48,97],36:[0,0,32,32],39:[0,8,16,20],40:[0,17,55,76],42:[0,12,22,30],43:[0,11,21,50],44:[0,12,20,30],45:[0,13,22,31],46:[0,17,34,48],47:[0,34,47,83],48:[0,21,38,60]}
def valid(a):
 return isinstance(a,list) and len(a)>2 and all(len(t)==len(a[0]) and all(isinstance(i,(float,int)) for i in t) for t in a) and all(x[0]<y[0] for x,y in zip(a,a[1:]))
def ch(v):return v.get('keys') if isinstance(v,dict) else v
def n(a):
 assert valid(a)
 return a
def spec(a,lo=None):
 a=n(a)
 return {'keys':a,'cuts':lo or [a[0][0],0,.56,a[-1][0]]}
for i in range(1,60):
 ds=sorted(D.glob(f'm{i:02d}-fbx*'))
 assert ds,i
 raw={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for d in ds for p in sorted(d.glob('*.json'))}
 d=ds[0];kind=manual.get(i)
 if not kind:
  m=re.search("afM%02dKind=['\"]([^'\"]+)"%i,'\n'.join(p.read_text() for p in d.glob('*.js')))
  assert m,i
  kind=m[1]
 row={'m':i,'id':kind,'source':[x.name for x in ds],'keySHA256':raw,'route':'hold'}
 rows.append(row)
 if i==1:
  B[kind]={'m':i,'model':'grip','normal':n(json.loads((D/'m01-fbx-normal/normal-keys.json').read_text())['keys'])};row['route']='rig-normal'
 elif i==2:
  B[kind]={'m':i,'model':'shield','special':{'keys':n(json.loads((d/'m02-keys.json').read_text())['guard']),'cuts':[-.62,-.14,0,.325]}};row['route']='rig-special'
 elif i==3:row['route']='existing-archer-normal'
 elif i<9:
  f=next(d.glob('*.webp'));cell,normal,phases,offset={4:(80,[9,15],[[24,6],[30,12],[42,6]],0),5:(144,[9,15],[[24,8],[32,8],[40,8]],0),6:(136,[9,15],[[24,6],[30,11],None],0),7:(80,[9,15],[[24,6],None,None],0),8:(128,[8,12],[[20,7],[27,4],None],121)}[i]
  AT[kind]={'m':i,'file':str(f.relative_to(D)),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'cell':cell,'normal':normal,'phases':phases,'anchor':offset}
  row['route']='atlas-normal-special-safe-phases'
 else:
  a=json.loads((d/'keys.json').read_text())
  x={'m':i,'model':'arms'}
  if i in range(9,22) and isinstance(a,dict):
   if 'normal' in a:x['normal']=n(ch(a['normal']))
   if i==15:x['normal']=n(a['chop'])
   if i in special:x['special']=spec(ch(a[special[i]]),[-1,0,.32 if i==14 else .56,a[special[i]][-1][0]] if i==14 else None)
  if i==16:x['normal']=n(a)
  if i==26:
   x['normal']=[[(t[0]-13)/13,*t[1:]] for t in n(a['normal'])]
   x['special']=spec(a['slam'],[0,10,15,26])
  if i==27:x['special']=spec(a['guard'],[0,18,27,27])
  if i in cuts:x['special']=spec(a,cuts[i])
  if i==32:x.update(model="scout",special=spec(a,[0,40,63,81]))
  if i==41:x['phaseClips']=[n(a[k]) for k in ['enter','shoot','exit']]
  if len(x)>2:
   B[kind]=x;row['route']='rig-'+('normal' if 'normal' in x else '')+('+' if 'normal' in x and ('special' in x or 'phaseClips' in x) else '')+('special' if 'special' in x or 'phaseClips' in x else '')
  else:
   row['route']='effect-or-unmapped-not-body'
out={'archive':'228d032538938460a4bc9d321f2f8081afe55c32','actors':rows,'rig':B,'atlas':AT}
print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
