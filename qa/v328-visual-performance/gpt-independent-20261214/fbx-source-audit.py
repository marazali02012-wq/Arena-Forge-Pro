from pathlib import Path
import zipfile,struct,hashlib,json,zlib,io,sys,math
from collections import Counter,defaultdict
from PIL import Image
import numpy as np
sha=lambda b:hashlib.sha256(b).hexdigest()

def inspect_fbx(b):
 assert b[:23]==b'Kaydara FBX Binary  \x00\x1a\x00'
 version=struct.unpack_from('<I',b,23)[0];assert version==7400
 counts=Counter();objects=defaultdict(list);curves=[];clusters=[];connections=[];nodes=0
 def node(i,parent=None):
  nonlocal nodes
  end,n,plen,nlen=struct.unpack_from('<IIIB',b,i)
  if end==0: return i+13,None,None,[]
  assert i<end<=len(b)
  name=b[i+13:i+13+nlen].decode();q=i+13+nlen;p=[]
  for k in range(n):
   t=chr(b[q]);q+=1
   if t in 'YCBIFDL':
    fmt={'Y':'h','C':'?','B':'?','I':'i','F':'f','D':'d','L':'q'}[t];p.append(struct.unpack_from('<'+fmt,b,q)[0]);q+=struct.calcsize('<'+fmt)
   elif t in 'SR':
    l=struct.unpack_from('<I',b,q)[0];q+=4;p.append(b[q:q+l]);q+=l
   elif t in 'fdlibc':
    l,enc,cl=struct.unpack_from('<III',b,q);q+=12;assert enc in (0,1);buf=b[q:q+cl];q+=cl
    dtype={'f':'<f4','d':'<f8','l':'<i8','i':'<i4','b':'u1','c':'u1'}[t]
    if name in ('KeyTime','KeyValueFloat','Indexes','Weights','Vertices','PolygonVertexIndex'):
     raw=zlib.decompress(buf) if enc else buf
     arr=np.frombuffer(raw,dtype=dtype);assert len(arr)==l;p.append(arr)
    else:p.append((t,l))
   else:raise ValueError(t)
  assert q==i+13+nlen+plen,(name,q,i+13+nlen+plen)
  nodes+=1;counts[name]+=1
  kids=[]
  while q<end:
   if q+13>end:raise ValueError('truncated child')
   q2,nm,ps,ks=node(q,name);assert q2<=end and q2>q;q=q2
   if nm is None:break
   if nm in ('KeyTime','KeyValueFloat','Indexes','Weights','Vertices','PolygonVertexIndex','Mode'):kids.append((nm,ps))
  if parent=='Objects' and len(p)>=3:
   label=p[1].split(b'\x00')[0].decode(errors='replace') if isinstance(p[1],bytes) else str(p[1]);typ=p[2].decode(errors='replace') if isinstance(p[2],bytes) else str(p[2]);objects[name].append((int(p[0]),label,typ))
   kv=dict(kids)
   if name=='AnimationCurve':
    times=kv.get('KeyTime',[np.array([])])[0];vals=kv.get('KeyValueFloat',[np.array([])])[0]
    assert len(times)==len(vals) and len(times)>0 and np.isfinite(vals).all() and (np.diff(times)>0).all();curves.append(len(times))
   if name=='Deformer' and typ=='Cluster':
    ix=kv.get('Indexes',[np.array([])])[0];w=kv.get('Weights',[np.array([])])[0];assert len(ix)==len(w) and np.isfinite(w).all() and (w>=0).all() and (w<=1.0001).all();clusters.append((int(p[0]),ix,w)); counts['cluster_mode:'+str(kv.get('Mode',['unspecified'])[0])]+=1
  if name=='C' and parent=='Connections':connections.append(p)
  return end,name,p,kids
 i=27
 while i+13<=len(b):
  i,n,p,k=node(i)
  if n is None:break
 groups=defaultdict(list)
 cluster_ids={x[0] for x in clusters}; skin_ids={x[0] for x in objects['Deformer'] if x[2]=='Skin'}
 for v in connections:
  if len(v)>=3 and v[0]==b'OO' and v[1] in cluster_ids and v[2] in skin_ids:groups[v[2]].append(v[1])
 cluster_map={i:(ix,w) for i,ix,w in clusters};assert set(i for ids in groups.values() for i in ids)==cluster_ids
 errors=[];vertex_count=0
 for ids in groups.values():
  sums=defaultdict(float)
  for i in ids:
   ix,w=cluster_map[i]
   for j,x in zip(ix,w):sums[int(j)]+=float(x)
  vertex_count+=len(sums);errors.extend(abs(v-1) for v in sums.values())
 return dict(cluster_modes={k:v for k,v in counts.items() if k.startswith('cluster_mode:')},skin_count=len(groups),weighted_vertices=vertex_count,weight_sum_max_error=max(errors,default=0),weight_sums_outside_1e3=sum(x>1e-3 for x in errors),version=version,sha256=sha(b),bytes=len(b),nodes=nodes,animations=[x[1] for x in objects['AnimationStack']],bone_count=sum(x[2]=='LimbNode' for x in objects['Model']),curves=len(curves),keys=sum(curves),clusters=len(clusters),weighted_influences=sum(len(x[1]) for x in clusters),cluster_weights_nonfinite=0,curves_bad=0)

def inspect_glb(b):
 magic,ver,total,l,typ=struct.unpack_from('<5I',b);assert magic==0x46546c67 and ver==2 and total==len(b) and typ==0x4e4f534a;g=json.loads(b[20:20+l]);o=20+l;bl,bt=struct.unpack_from('<II',b,o);assert bt==0x004e4942;buf=b[o+8:o+8+bl]
 def data(i):
  a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];p=v.get('byteOffset',0)+a.get('byteOffset',0);n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];dt=np.dtype({5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']]);stride=v.get('byteStride',dt.itemsize*n);return np.ndarray((a['count'],n),dtype=dt,buffer=buf,offset=p,strides=(stride,dt.itemsize))
 keys=0; channels=0; duration={}
 for an in g['animations']:
  end=0
  for sm in an['samplers']:
   t=data(sm['input']).ravel();v=data(sm['output']);assert len(t)>0 and np.isfinite(t).all() and np.isfinite(v).all() and (np.diff(t)>0).all();assert len(v)==len(t)*(3 if sm.get('interpolation')=='CUBICSPLINE' else 1);end=max(end,float(t[-1]));keys+=len(t)
  for ch in an['channels']:assert 0<=ch['sampler']<len(an['samplers']) and 0<=ch['target']['node']<len(g['nodes'])
  channels+=len(an['channels']);duration[an['name']]=round(end,3)
 weight_count=0;weight_error=0;weight_bad=0
 for m in g['meshes']:
  for p in m['primitives']:
   attr=p['attributes'];w=data(attr['WEIGHTS_0']);j=data(attr['JOINTS_0']);assert w.shape==j.shape and np.isfinite(w).all() and (w>=0).all() and (j>=0).all() and (j<len(g['skins'][0]['joints'])).all();e=np.abs(w.sum(axis=1)-1);weight_count+=len(w);weight_error=max(weight_error,float(e.max()));weight_bad+=int(np.count_nonzero(e>1e-3))
 return dict(weight_vertices=weight_count,weight_sum_max_error=weight_error,weight_sums_outside_1e3=weight_bad,sha256=sha(b),bytes=len(b),animations=len(duration),channels=channels,keys=keys,bones=[len(s['joints']) for s in g['skins']],durations=duration)

def main():
 out={}
 for zpath in sys.argv[1:3]:
  z=zipfile.ZipFile(zpath);assert z.testzip() is None
  r={}
  for n in z.namelist():
   if n.endswith('License.txt'):r['license']=z.read(n).decode().strip()
   if n.endswith(('UAL1_Standard.fbx','UAL2_Standard.fbx','UAL1_Standard_RM.fbx','UAL2_Standard_RM.fbx')):r[Path(n).name]=inspect_fbx(z.read(n))
   if n.endswith(('UAL1_Standard.glb','UAL2_Standard.glb')):r[Path(n).name]=inspect_glb(z.read(n))
  out[Path(zpath).name]=r
 p=Path(sys.argv[3]);raw=p.read_bytes();assert sha(raw)=='c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743';s=raw.decode()
 def obj(m):return json.JSONDecoder().raw_decode(s[s.index(m)+len(m):])[0]
 rigs=obj('const AF321_RIGS=');rigs.update(obj('Object.assign(AF321_RIGS,'));pack=obj("s.id='AF_ART_PACK';s.text='");active=obj('const AF59_SELECTED_IDS=Object.freeze(')
 rows=[]
 for k in active:
  if k not in rigs or 'unit.atlas.'+k not in pack:continue
  import base64
  im=Image.open(io.BytesIO(base64.b64decode(pack['unit.atlas.'+k].split(',',1)[1]))).convert('RGBA');assert im.size==(512,256)
  a=np.asarray(im)[:,:,3];rows.append(dict(id=k,body_pixels=int(np.count_nonzero(a[:,:256])),equipment_pixels=int(np.count_nonzero(a[:,256:])),painted_weapon=bool(rigs[k].get('w')),separate_declared=any('box' in w for w in rigs[k].get('w',[]))))
 out['r4']={'hash':sha(raw),'roster':len(active),'rigs':rows,'empty_equipment':sum(x['equipment_pixels']==0 for x in rows),'painted_weapon_empty_equipment':sum(x['equipment_pixels']==0 and x['painted_weapon'] for x in rows)}
 Path(sys.argv[4]).write_text(json.dumps(out,indent=2));print([(k,[(n,{q:v[q] for q in ['bone_count','curves','keys','clusters','weighted_influences']}) if n.endswith('.fbx') else (n,{q:v[q] for q in ['animations','bones','channels']}) for n,v in r.items() if n.endswith(('.fbx','.glb'))]) for k,r in out.items() if k!='r4']);print('R4:',len(rows),out['r4']['empty_equipment'],out['r4']['painted_weapon_empty_equipment'])
if __name__=='__main__':main()
