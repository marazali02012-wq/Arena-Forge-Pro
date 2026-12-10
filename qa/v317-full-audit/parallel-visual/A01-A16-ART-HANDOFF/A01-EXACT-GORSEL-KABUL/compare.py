import sys,json,hashlib,collections,base64,io
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
P,Q,O,ST,NEW=map(Path,sys.argv[1:6]);O.mkdir(exist_ok=True)
A,B=(json.loads((d/'trace.json').read_text()) for d in (P,Q))
assert A['sha']=='d159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8' and B['sha']=='d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7'
assert hashlib.sha256(ST.read_bytes()).hexdigest()==A['sha'] and hashlib.sha256(NEW.read_bytes()).hexdigest()==B['sha']
def contours(p):
 d=p.read_bytes();k=b'const embedded=';i=d.index(k)+len(k);src=json.JSONDecoder().raw_decode(d[i:d.index(b'\n',i)].decode())[0]
 rows={}
 for state in ('idle','walk','attack','skill','hurt','death'):
  enc=src.get(f'afn_gece_yirticisi/{state}')
  if not enc:continue
  data=base64.b64decode(enc.split(',',1)[1]);im=Image.open(io.BytesIO(data)).convert('RGBA');c=im.width//4;cells=[]
  for f in range(8):
   x=f%4*c;y=f//4*c;i=im.crop((x,y,x+c,y+c));alpha=i.getchannel('A');bx=alpha.point(lambda x:255 if x>=64 else 0).getbbox()
   cells.append({'c':c,'bbox':bx,'sha':hashlib.sha256(i.tobytes()).hexdigest()})
  rows[state]={'srcSHA':hashlib.sha256(data).hexdigest(),'cells':cells}
 return rows
art=[contours(ST),contours(NEW)];assert art[0]['death']==art[1]['death']
aa={r['key']:r for r in A['runs']};bb={r['key']:r for r in B['runs']};assert aa.keys()==bb.keys() and len(aa)==72
ks=('t','stones','alive','hp','xs','phase','jaw','captive','pulls','travel','targetDead','offset','attacks','portal')
diff=[];numDiff=0;stats={};ground=[collections.defaultdict(list),collections.defaultdict(list)]
for key,a in aa.items():
 b=bb[key];assert a['dims']==b['dims'] and a['dims'][4]=='2d'
 s=stats.setdefault(a['scenario'],{'runs':0,'ticks':0,'drawStates':[collections.Counter(),collections.Counter()],'visibleFrames':[collections.defaultdict(set),collections.defaultdict(set)],'endAttacks':[set(),set()],'endHP':[set(),set()],'graveFirst':[[],[]],'jawTicks':[0,0],'hitFrames':[collections.Counter(),collections.Counter()]});s['runs']+=1
 for j,(x,z) in enumerate(zip(a['steps'],b['steps'],strict=True)):
  s['ticks']+=1;dl=[l for l in ks if x[l]!=z[l]]
  if dl:
   numDiff+=1
   if len(diff)<12:diff.append({'key':key,'tick':j,'fields':dl,'stock':{k:x[k] for k in dl},'candidate':{k:z[k] for k in dl}})
  for q,t in enumerate((x,z)):
   for f in t['frames']:
    st=f['state'];s['drawStates'][q][st]+=1;s['visibleFrames'][q][st].add(f['frame'])
    cell=art[q][st]['cells'][f['frame']];c=cell['c'];assert f['nativeW']==4*c
    h=f['groundY']-f['y']+f['hover']*f['px']+(f['feet']-cell['bbox'][3]*80/c)*f['scale'];ground[q][st].append(h)
   if t['jaw']:s['jawTicks'][q]+=1
   seq=(a if q==0 else b)['steps']
   if j and t['attacks'][0]>seq[j-1]['attacks'][0]:s['hitFrames'][q][str([(f['state'],f['frame']) for f in t['frames']])]+=1
   if t['stones'] and (j==0 or not seq[j-1]['stones']):s['graveFirst'][q].append([key,j,*[[g['x'],g['y'],g['alpha']] for g in t['stones']]])
 for q,r in enumerate((a,b)):
  s['endHP'][q].add(tuple(r['steps'][-1]['hp']));s['endAttacks'][q].add(tuple(r['steps'][-1]['attacks']))
for s in stats.values():
 s['visibleFrames']=[{k:sorted(v) for k,v in row.items()} for row in s['visibleFrames']]
 s['endHP']=[sorted(x) for x in s['endHP']];s['endAttacks']=[sorted(x) for x in s['endAttacks']]
ground=[{k:[round(min(v),3),round(max(v),3)] for k,v in x.items()} for x in ground]
metrics={'stockSHA':A['sha'],'newSHA':B['sha'],'comparisonRuns':len(aa),'mechanicsFields':ks,'nonVisualDifferingTicks':numDiff,'firstDiff':diff,'groundCoreAboveLanePx':ground,'scenarios':stats}
(O/'SONUC.json').write_text(json.dumps(metrics,indent=2,ensure_ascii=False)+'\n')
(O/'ALFA.json').write_text(json.dumps(art,indent=2)+'\n')
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
for w in (740,800):
 for team in ('ally','enemy'):
  out=Image.new('RGB',(760,876),'#172330');draw=ImageDraw.Draw(out)
  for j,case in enumerate(('idle','walk','normal','hurt','special','grave')):
   key=f'{w}-{team}-L1-{case}';r=aa[key]['steps'];fallback={'idle':21,'walk':45,'normal':30,'hurt':33,'special':60,'grave':36}[case]
   check={'grave':lambda x:bool(x['stones']),'hurt':lambda x:x['hp'][0]<r[0]['hp'][0],'normal':lambda x:x['attacks'][0]>0,'special':lambda x:bool(x['jaw'])}
   i=next((i for i,x in enumerate(r) if check[case](x)),fallback) if case in check else fallback
   i=min((len(r)-1)//3*3,((i+2)//3)*3)
   for col,d in enumerate((P,Q)):
    im=Image.open(d/f'{key}-t{i:03}.webp').convert('RGB');im.thumbnail((364,118));x=7+380*col;y=16+146*j
    out.paste(im,(x+(364-im.width)//2,y+19));draw.text((x,y),f'{"STOK" if col==0 else "YENI"} · {w} · {team} · {case} · t{i}',font=font,fill='white')
  out.save(O/f'A01-{w}-{team}-AB.webp',quality=91)
print('runs',len(aa),'diff',numDiff,'ground',ground)
for k,s in stats.items():print(k,s['runs'],s['ticks'],s['endHP'],s['jawTicks'],[len(t) for t in s['graveFirst']],s['drawStates'])
