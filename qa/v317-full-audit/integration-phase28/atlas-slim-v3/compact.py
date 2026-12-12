from pathlib import Path
import hashlib,re,base64,io,json,sys
from PIL import Image,features
import numpy as np
BASE='beb7ac2df43939ecc780b8a24790150f1c5ac0b9069452268e2e099b61fc5440'
def sha(b):return hashlib.sha256(b).hexdigest()
def build(raw,previous_report,quality=94):
 assert sha(raw)==BASE
 targets={x['new_sha256'] for x in previous_report['converted']};assert len(targets)==17
 report=[];patches=[];seen=set();out=raw
 for m in re.finditer(rb'data:image/webp;base64,[A-Za-z0-9+/=]+',raw):
  uri=m[0];data=base64.b64decode(uri.split(b',',1)[1]);h=sha(data)
  if h not in targets:continue
  assert h not in seen;seen.add(h)
  im=Image.open(io.BytesIO(data)).convert('RGBA');buf=io.BytesIO();im.save(buf,'WEBP',quality=quality,method=4,alpha_quality=100,exact=True)
  new=buf.getvalue();dec=Image.open(io.BytesIO(new)).convert('RGBA');a=np.asarray(im);b=np.asarray(dec);assert im.size==dec.size and np.array_equal(a[:,:,3],b[:,:,3]);mask=a[:,:,3]>=128
  err=np.abs(a[:,:,:3].astype(np.int16)-b[:,:,:3].astype(np.int16))[mask]
  old=im.resize((max(1,im.width//4),max(1,im.height//4)),Image.Resampling.LANCZOS);nv=dec.resize(old.size,Image.Resampling.LANCZOS)
  bg=Image.new('RGBA',old.size,(80,68,56,255));oldc=Image.alpha_composite(bg,old);newc=Image.alpha_composite(bg,nv)
  ed=np.abs(np.asarray(oldc).astype(np.int16)[:,:,:3]-np.asarray(newc).astype(np.int16)[:,:,:3]);active=np.asarray(old)[:,:,3]>=64;v=ed[active]
  row={'old_sha256':h,'new_sha256':sha(new),'size':list(im.size),'alpha_exact':True,'before':len(uri),'after':len(new)*4/3,'native_visible_mean_abs':float(err.mean()),'native_visible_p95':float(np.percentile(err,95)),'scaled_visible_mean_abs':float(v.mean()),'scaled_visible_p95':float(np.percentile(v,95)),'scaled_visible_max':int(v.max())}
  assert row['scaled_visible_mean_abs']<=3 and row['scaled_visible_p95']<=8,row
  dest=b'data:image/webp;base64,'+base64.b64encode(new)
  if len(dest)>=len(uri):
   print('KEEP',len(uri),len(dest),flush=True);continue
  assert out.count(uri)==1
  out=out.replace(uri,dest,1);patches.append((uri,dest));report.append(row);print('PASS',len(report),len(uri),len(dest),row['scaled_visible_mean_abs'],row['scaled_visible_p95'],flush=True)
 assert seen==targets
 rev=out
 for a,b in reversed(patches):assert rev.count(b)==1;rev=rev.replace(b,a,1)
 assert rev==raw
 return out,{'source':BASE,'candidate':sha(out),'before':len(raw),'after':len(out),'saved':len(raw)-len(out),'quality':quality,'alpha_exact':True,'rollback_exact':True,'pillow':Image.__version__,'libwebp':features.version('webp'),'assets':report}
if __name__=='__main__':
 src,prev,dst,rep=map(Path,sys.argv[1:]);out,r=build(src.read_bytes(),json.loads(prev.read_text()));
 with dst.open('xb') as f:f.write(out)
 rep.write_text(json.dumps(r,indent=2));print({k:v for k,v in r.items() if k!='assets'},flush=True)
