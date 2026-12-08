"""QA only: use all measured sole points, not the twelve rest-pose points."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3]); a=src.read_bytes()
assert src.resolve()!=dst.resolve()
assert hashlib.sha256(a).hexdigest()=='17fb5a7fc7b9e865882a0c4a54761c5219527686d1338a7a5e9f15f982528978'
old=b'''        const bone=AF321.BONES.SH[i];
        let sole=-Infinity,weight=0;
        for(const q of K._af317StoneWalk[i]){
          const y=afp286PosY(M,q);
          if(y>sole){sole=y;weight=0;for(let j=0;j<4;j++)if(q[2+j]===bone)weight+=q[6+j];}
        }
        if(!Number.isFinite(sole)||weight<.5)continue;
        const err=(sole-K.anchor[1])*k;
        const delta=-Math.sign(err)*Math.max(0,Math.abs(err)-.60)/weight;'''
new=b'''        const bone=AF321.BONES.SH[i];
        // Match the QA silhouette domain: rest-pose bottom twelve can miss
        // the lowest point after rotation. Cache points, not world positions.
        if(!K._af317ContactFull){
          const cloud=afp286Silh(K);
          K._af317ContactFull=AF321.BONES.SH.map((b,j)=>{
            const toe=K.rig[j?'fR':'fL'][1]-8;
            return cloud.filter(q=>q[1]>toe&&[0,1,2,3].some(n=>q[2+n]===b&&q[6+n]>=.5)).map(q=>{
              let w=0;for(let n=0;n<4;n++)if(q[2+n]===b)w+=q[6+n];return [q,w];
            });
          });
        }
        let err=-Infinity,up=Infinity,down=Infinity;
        for(const [q,w] of K._af317ContactFull[i]){
          const e=(afp286PosY(M,q)-K.anchor[1])*k;
          if(!Number.isFinite(e)||w<.5)continue;
          err=Math.max(err,e);up=Math.min(up,(.60-e)/w);down=Math.min(down,(-.60-e)/w);
        }
        if(!Number.isFinite(err)||Math.abs(err)<=.60)continue;
        const delta=err>0?up:down;
        if(!Number.isFinite(delta))continue;'''
assert a.count(old)==1
b=a.replace(old,new,1)
assert b.count(new)==1 and b.replace(new,old,1)==a
dst.write_bytes(b);print(hashlib.sha256(b).hexdigest())
