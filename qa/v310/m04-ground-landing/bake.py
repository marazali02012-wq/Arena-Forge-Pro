"""Original ram landing: irregular raised paving, coal fissures and dust, in 3D."""
import numpy as np, math,sys
from pathlib import Path
D=Path(__file__).resolve().parent
W,H=132,70
COL=[(.47,.39,.33),(.78,.66,.54),(.88,.73,.53),(.59,.49,.38),(.99,.83,.53),(.20,.16,.14)]
def prism(points,z,h,tilt):
    cx=np.mean([p[0] for p in points]);cy=np.mean([p[1] for p in points])
    v=np.array([(x,y,z) for x,y in points]+[(cx+.91*(x-cx),cy+.91*(y-cy),z+h*(1+tilt*(x-cx))) for x,y in points])
    n=len(points);f=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    f += [(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]
    return v,f
def shard(cx,cy,cz,l,w,h,a,shape=0):
    C,S=math.cos(a),math.sin(a)
    n=[(-.55,-.38),(.06,-.62),(.58,-.28),(.46,.35),(.09,.53),(-.54,.28)] if shape%2 else [(-.56,-.28),(.21,-.56),(.64,-.08),(.29,.43),(-.41,.51)]
    return prism([(cx+C*x*l-S*y*w,cy+S*x*l+C*y*w) for x,y in n],cz,h,.61)
def poly_strip(path,width,z):
    out=[]
    for (x,y),(a,b) in zip(path,path[1:]):
        d=np.array([a-x,b-y]);n=np.array([-d[1],d[0]])*width/np.linalg.norm(d)
        out.append(prism([(x+n[0],y+n[1]),(x-n[0],y-n[1]),(a-n[0],b-n[1]),(a+n[0],b+n[1])],z,.005,0))
    return out
CRACK=[
([(0,.05),(-.25,-.04),(-.50,-.03),(-.72,-.18),(-1.11,-.24)],.026),
([(0,.06),(.21,-.01),(.36,.03),(.62,-.08),(1.06,-.12)],.031),
([(.08,.05),(.17,.18),(.40,.25),(.54,.44),(.82,.45)],.026),
([(-.17,.08),(-.29,.20),(-.49,.23),(-.8,.35)],.023),
([(.35,.03),(.47,-.18),(.72,-.25),(.80,-.50)],.014),
([(-.53,-.04),(-.71,.05),(-1.0,.02)],.014)]
def scene(i):
    q=i/11
    shock=1-math.pow(1-min(1,q*2.4),2)
    # Existing center remains under the hoof. Raise uneven pavers, not a circular wall.
    for j,(x,y,l,w,h,a) in enumerate([
     (-.53,-.22,.64,.37,.19,-.33),(-.59,.18,.52,.26,.14,.19),(-.18,.28,.45,.20,.13,-.42),
     (.20,.14,.61,.29,.17,.35),(.56,-.19,.59,.30,.22,-.22),(.58,.22,.40,.24,.11,.66),
     (-.08,-.39,.48,.23,.16,.13),(.88,.09,.32,.21,.12,-.11)]):
      k=1-q*.26
      yield (*shard(x*(.97+.30*shock),y*(.94+.22*shock),max(-.04,math.sin(math.pi*min(1,q*1.8))*.10-.07*q),l*k,w*k,h*(1-.71*q),a+.35*shock,j),j%4,j)
    for j,(x,y) in enumerate([(.4,-.23),(-.55,.26),(.42,.31),(-.35,.27),(.75,.15),(-.76,-.10),(.12,-.35),(-.30,-.35)]):
      z=(.11+.51*math.sin(math.pi*min(1,q*1.55)))*(1+.12*(j%3))
      yield (*shard(x*(1+.46*shock),y*(1+.40*shock),z,.17*(1-.62*q),.14*(1-.58*q),.08,j*.84+q,j),(2 if j%3 else 1),j+8)
    for path,width in CRACK:
      points=[(x*(.74+.40*shock),y*(.78+.31*shock)) for x,y in path]
      for v,f in poly_strip(points,width*1.87,.002):yield v,f,5,21
      for v,f in poly_strip(points,width*.94,.007):yield v,f,4,22
def render():
    from PIL import Image,ImageDraw,ImageFilter
    Z=3;atlas=Image.new('RGBA',(W*4,H*3))
    light=np.array([-.48,-.48,.73]);light/=np.linalg.norm(light)
    for i in range(12):
     q=i/11
     shadow=Image.new('RGBA',(W*Z,H*Z));b=ImageDraw.Draw(shadow)
     for k,(x,y,r) in enumerate([(42,42,13),(69,46,20),(91,38,14)]):
      r=r*(.6+q*.55);al=int(128*(1-q)**1.3)
      b.ellipse(((x-r)*Z,(y-r*.38)*Z,(x+r)*Z,(y+r*.38)*Z),fill=(143,107,65,al))
     im=shadow.filter(ImageFilter.GaussianBlur(1.8*Z));d=ImageDraw.Draw(im);faces=[]
     # One local directional contact accent, never a circular field or global flash.
     if i<=4:
      flare=Image.new('RGBA',(W*Z,H*Z));fd=ImageDraw.Draw(flare)
      aa=round(206*(1-i/5))
      for xx,yy,ll in [(47,47,19),(65,43,31),(80,48,15)]:
       fd.polygon([((xx-ll)*Z,(yy+4)*Z),((xx+ll)*Z,(yy-2)*Z),((xx+2)*Z,(yy-6)*Z)],fill=(255,202,125,aa))
      im.alpha_composite(flare.filter(ImageFilter.GaussianBlur(1.20*Z)));d=ImageDraw.Draw(im)
     for v,fs,m,j in scene(i):
      for ids in fs:
       p=v[list(ids)]
       n=np.cross(p[1]-p[0],p[2]-p[0]);n/=np.linalg.norm(n)
       veye=np.array([-.06,.61,.76])
       if np.dot(n,veye)<-.07 and j<21:continue
       lit=max(0.,np.dot(n,light))
       rgb=tuple(round(255*min(.99,c*(.64+.53*lit)+.14*lit**8)) for c in COL[m])
       xy=[(Z*(W*.50+(x+y*.26)*44),Z*(H*.655+(x*.032-y*.48-z*.85)*45)) for x,y,z in p]
       dep=float(np.mean(p@veye));al=244*(1-q**2.2*.985) if j<21 else (198 if j==21 else 224)*(1-q)**1.45
       faces.append((dep if j<21 else -4+dep+(0.1 if j==22 else 0),xy,(*rgb,round(al))))
     for _,xy,c in sorted(faces,key=lambda z:z[0]):d.polygon(xy,fill=c)
     atlas.paste(im.resize((W,H),Image.Resampling.LANCZOS),(i%4*W,i//4*H))
    atlas.save(D/'ram-landing.webp',quality=89,method=6)
def glb():
    import bpy
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
    mats=[]
    for i,c in enumerate(COL):
      m=bpy.data.materials.new('Paving facet '+str(i));m.diffuse_color=(*c,1);mats.append(m)
    for i,(v,f,k,_) in enumerate(scene(2)):
      m=bpy.data.meshes.new('Fragment '+str(i));m.from_pydata(v.tolist(),[],f);m.update()
      o=bpy.data.objects.new(m.name,m);o.data.materials.append(mats[k]);bpy.context.collection.objects.link(o)
    bpy.ops.export_scene.gltf(filepath=str(D/'ram-landing.glb'),export_format='GLB')
if __name__=='__main__':glb() if '--glb' in sys.argv else render()
