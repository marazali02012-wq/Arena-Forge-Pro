"""2D leg-puppet walk synthesis from one existing atlas frame (design-preserving warp). QA prototype."""
import numpy as np
from PIL import Image
import sys,math

def cell(img,idx,cs,cols=4):
    x=(idx%cols)*cs;y=(idx//cols)*cs
    return np.asarray(img.crop((x,y,x+cs,y+cs))).astype(np.float32)

def feet(a,ground):
    al=a[...,3];ys=np.where(al.max(1)>140)[0];gy=ys.max()
    band=al[gy-4:gy+1].max(0)>140;xs=np.where(band)[0]
    cl=[];s=p=xs[0]
    for x in xs[1:]:
        if x-p>4: cl.append((s+p)/2); s=x
        p=x
    cl.append((s+p)/2)
    return gy,cl,ys.min()

def synth(a,n=8,leg=.32,step=.11,lift=.065,bob=.018,split=None,forward=1,soft=.05):
    H,W=a.shape[:2];gy,cl,top=feet(a,None);h=gy-top
    hy=int(gy-leg*h);A=step*h;Lf=lift*h;B=bob*h
    al=a[...,3];band=np.where(al[int(gy-.12*h):gy+1].max(0)>140)[0];legx=(band.min(),band.max())
    sx=split if split is not None else ( (cl[0]+cl[-1])/2 if len(cl)>=2 else W/2 )
    out=[]
    yy=np.arange(H,dtype=np.float32)
    for k in range(n):
        q0=k/n
        off=[];lifts=[]
        for i in range(2):
            q=(q0+.5*i)%1
            if q<.5: o=A*(1-4*q);l=0
            else:
                u=(q-.5)/.5;e=u*u*(3-2*u);o=-A+2*A*e;l=Lf*math.sin(math.pi*u)
            off.append(o*forward);lifts.append(l)
        # body bob: low at double support (q0 = 0, .5), high at passing (.25,.75)
        b=-B*math.sin(2*math.pi*q0*2-math.pi/2)  # +B down at contact
        res=np.zeros_like(a)
        # inverse map per output pixel
        X,Y=np.meshgrid(np.arange(W,dtype=np.float32),yy)
        t=np.clip((Y-hy)/max(1,gy-hy),0,1)**1.4
        lo,hi=legx[0]-.10*h,legx[1]+.10*h;wx=np.clip(np.minimum(X-lo,hi-X)/(.06*h),0,1)
        t=t*wx
        srcY=Y-b*(1-t)   # upper body moves by b, feet stay
        sig=1/(1+np.exp(-(sx-X)/max(2.0,soft*h)))   # 1 = left leg weight, smooth across the split
        offx=off[1]+(off[0]-off[1])*sig;lf=lifts[1]+(lifts[0]-lifts[1])*sig
        srcX=X-offx*t;srcY=srcY+lf*t
        x0=np.clip(np.floor(srcX).astype(int),0,W-2);y0=np.clip(np.floor(srcY).astype(int),0,H-2)
        fx=np.clip(srcX-x0,0,1)[...,None];fy=np.clip(srcY-y0,0,1)[...,None]
        pa=a.copy();pa[...,:3]*=a[...,3:4]/255.  # premultiplied bilinear
        c=(pa[y0,x0]*(1-fx)*(1-fy)+pa[y0,x0+1]*fx*(1-fy)+pa[y0+1,x0]*(1-fx)*fy+pa[y0+1,x0+1]*fx*fy)
        al=c[...,3:4];res=c.copy();res[...,:3]=np.where(al>0,c[...,:3]*255./np.maximum(al,1e-3),0)
        out.append(res)
    return out,dict(legx=[int(legx[0]),int(legx[1])],gy=int(gy),hy=hy,sx=float(sx),A=A,h=int(h),feet=cl)

if __name__=='__main__':
    f,cs,idx,outp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    kw=dict(a.split('=') for a in sys.argv[5:]);kw={k:float(v) for k,v in kw.items()}
    if 'forward' in kw: kw['forward']=int(kw['forward'])
    img=Image.open(f).convert('RGBA');a=cell(img,idx,cs)
    fr,info=synth(a,**kw);print(info)
    sheet=Image.new('RGBA',(cs*len(fr),cs),(255,255,255,255))
    for i,r in enumerate(fr):
        im=Image.fromarray(r.astype(np.uint8),'RGBA');sheet.alpha_composite(im,(i*cs,0))
    from PIL import ImageDraw
    d=ImageDraw.Draw(sheet)
    for i in range(len(fr)):d.line([(i*cs,info['gy']),(i*cs+cs,info['gy'])],fill=(255,0,0,255))
    sheet.save(outp)
