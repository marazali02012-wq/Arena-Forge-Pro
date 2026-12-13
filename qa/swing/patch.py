"""Recovered Astra Swing recipe. Input must be exact C55 FX; no original artwork changed."""
from pathlib import Path
from hashlib import sha256
import sys

def patch(data):
    if sha256(data).hexdigest() != '82e85fcf13d062348a1e086efeeb42b6a3c6354ff966fe17bf5cd083aafd0c71':
        raise ValueError('Expected 326 FX')
    def edit(a,b):
        nonlocal data
        if data.count(a.encode()) != 1:
            raise ValueError(a)
        data=data.replace(a.encode(),b.encode())

    a="const candidateScale=candidateAtlas?(meta.idle[0][1]-meta.idle[0][0])"
    edit(a,"const candidateScale=candidateAtlas?(type==='af37_golge_suikastci'&&state==='attack'&&candidateAtlas.frame<20?.91:1)*(meta.idle[0][1]-meta.idle[0][0])")
    a="   const pawWalk = type==='afn_gece_yirticisi'"
    edit(a,"""   // Match normal attack sheet tone to idle. Scope to one sprite, before pose transforms.
   if(!invalid&&state==='attack'&&'filter' in ctx&&
      (type==='afn_el_arabali_topcu'||(type==='af37_golge_suikastci'&&candidateAtlas&&candidateAtlas.frame<20))){
     ctx.beginPath();ctx.rect(-size,-size*.5,size*2,size*2);ctx.clip();
     ctx.filter=type==='afn_el_arabali_topcu'?'brightness(.84)':'saturate(.76) contrast(.92) brightness(1.07)';
   }
"""+a)
    anchor="    mulRot(out,WP[i]*6,out,FA[i]*6,R['h'+S][0],R['h'+S][1],th);"
    edit(anchor,"""    // M18 uses the painted blade in R.w, not a separate K.items quad.
    if(K.name==='af37_buz_sovalyesi'&&P.bulkGrip&&R.wh===S){
      const h=R['h'+S],blade=R.w[0],tip=blade.p[blade.p.length-1],o=FA[i]*6;
      const hy=out[o+1]*h[0]+out[o+3]*h[1]+out[o+5];
      const dx=tip[0]-h[0],dy=tip[1]-h[1],len=Math.hypot(dx,dy);
      const angle=angOf(out,o,dx,dy)+th;
      const cap=(K.anchor[1]-hy-blade.r)/len;
      if(Math.sin(angle)>cap)th+=wrap(Math.asin(clamp(cap,-1,1))-angle);
    }
"""+anchor)
    assert sha256(data).hexdigest()=='0372e5c31ea098215d5a94f1963cf17b1b5b2959a478cc018cef35391796c361'
    return data

if __name__=='__main__':
    data=patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2],'xb') as f:f.write(data)
    print(sha256(data).hexdigest())
