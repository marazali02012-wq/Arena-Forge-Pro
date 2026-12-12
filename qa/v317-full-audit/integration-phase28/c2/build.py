from pathlib import Path
import hashlib,sys,re,json,subprocess
sha=lambda b:hashlib.sha256(b).hexdigest()
BASE='6ec31c85fd72f0c58fc0f39496b8579ef410ca75b0a7e36771b471fcfd0b1ac1'
OLD=b'''   if(active.length>=cap()){
     if(p.minor)return;
     const drop=active.findIndex(e=>e.minor);'''
NEW=b'''   // C2 current-base: only overlapping ordinary unit-impact sprites; existing global limits stay intact.
   if(p.unitImpact){
     let nearby=0;
     for(const e of active){
       const radius=Math.max(p.size,e.size);
       if(e.unitImpact&&elapsed-e.start<e.duration*.7&&Math.abs(e.x-p.x)<radius&&Math.abs(e.y-p.y)<radius)nearby++;
     }
     if(nearby>=2)return;
     if(nearby===1)p={...p,size:p.size*.85,alpha:p.alpha*.62};
   }
'''+OLD
if __name__=='__main__':
 raw=Path(sys.argv[1]).read_bytes();assert sha(raw)==BASE;assert raw.count(OLD)==1;new=raw.replace(OLD,NEW,1);assert new.count(NEW)==1 and new.replace(NEW,OLD,1)==raw
 out=Path(sys.argv[2]);out.write_bytes(new);i=new.index(NEW);a=new.rfind(b'<script',0,i);a=new.index(b'>',a)+1;b=new.index(b'</script>',i);p=out.with_suffix('.js');p.write_bytes(new[a:b]);subprocess.run(['node','--check',str(p)],check=True);p.unlink();print(json.dumps({'base':BASE,'candidate':sha(new),'delta':len(new)-len(raw),'rollback':True,'syntax':True}))
