"""M12 experimental grip calibration, only on the exact separated-layer pilot."""
from pathlib import Path
import json,hashlib,sys
src=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(src).hexdigest()=='2b4e5efc4799cc8b2fc0043f666d68682f11e834520ac7b8c3e81fbe64483e8f'
text=src.decode();marker='Object.assign(AF321_RIGS,';rig=json.JSONDecoder().raw_decode(text[text.index(marker)+len(marker):])[0]['af37_dovus_ustasi_ii'];old=json.dumps(rig,separators=(',',':'));assert text.count(old)==1
rig['hR']=[173,156];rig['hL']=[66,159];rig['w'][0]['p']=[[151,226],[173,156],[198,48]];rig['afM12GripTrial']=True;new=json.dumps(rig,separators=(',',':'))
a='    // M18 uses the painted blade in R.w, not a separate K.items quad.'
b='''    // M12 pilot: the separated spear must remain at the actual gripping wrist.
    if(R.afM12GripTrial&&S==='R'&&ax&&P.bulkGrip){
      const angle=angOf(out,FA[i]*6,ax[0],ax[1])+th;
      const target=P.bulkGrip[3]*D2R;
      th+=wrap(target-angle)*P.bulkGrip[8];
    }
'''+a
c='  P.wt[W_]=thr*Hs;';d='  P.wt[W_]=R.afM12GripTrial?0:thr*Hs;';assert text.count(a)==text.count(c)==1
out=text.replace(old,new).replace(a,b).replace(c,d);assert out.replace(d,c).replace(b,a).replace(new,old)==text
assert hashlib.sha256(out.encode()).hexdigest()=='87a80dd5c6e7bafa2a40201f3eb06778711d3eb4e54c02bd64ba2d6f740080bd'
with Path(sys.argv[2]).open('x',encoding='utf8') as f:f.write(out)
print(hashlib.sha256(out.encode()).hexdigest())
