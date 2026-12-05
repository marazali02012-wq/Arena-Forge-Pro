"""Project two distinct UAL2 clips into original fixed camera sprite space."""
import json
from pathlib import Path
H=Path(__file__).parent;J=json.loads((H/'ual-samples.json').read_text())
assert J['fps']==30 and J['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
C=lambda a,x,y:max(x,min(a,y))
spec={
 'ward':[(-1,1,0,30),(-.84,2,.45,26),(-.67,3,.72,23),(-.49,4,.91,17),(-.28,5,1,11),(-.12,6,1,7),(0,7,1,5),(.20,10,.93,8),(.40,15,.78,14),(.61,20,.54,20),(.81,23,.27,27),(1,26,0,30)],
 'normal':[(-1,43,0,30),(-.85,44,.38,5),(-.68,45,.73,-35),(-.47,46,.94,-69),(-.27,47,1,-100),(-.11,48,1,-57),(0,50,1,13),(.14,51,1,42),(.33,54,.89,58),(.53,63,.64,48),(.75,75,.31,37),(1,91,0,30)]
}
out={}
for k,rows in spec.items():
 f=J['actions']['Shield_OneShot' if k=='ward' else 'Sword_Regular_Combo']['frames']
 B=f[rows[0][1]-1];vals=[]
 for t,j,w,deg in rows:
  x=f[j-1];r='pelvis'
  def delta(n,naxis):return (x[n][naxis]-x[r][naxis])-(B[n][naxis]-B[r][naxis])
  if k=='ward':
   lx=98+C(delta('hand_r',1)*17,-10,5);ly=180+C(-delta('hand_r',2)*18,-5,5)
   rx=156+C(delta('hand_l',1)*37,0,10);ry=175+C(-delta('hand_l',2)*51,-16,0)
   dy=C((B[r][2]-x[r][2])*55,0,6);lean=C(delta('spine_03',1)*55,-5,6)
  else:
   lx=98+C((x['hand_r'][1]-x['spine_03'][1])*.46*70,-21,26);ly=180+C(-delta('hand_r',2)*25,-19,11)
   rx=156+C(delta('hand_l',1)*10,-5,8);ry=175+C(-delta('hand_l',2)*10,-5,6)
   dy=C((B[r][2]-x[r][2])*22,0,6);lean=C(delta('spine_03',1)*41,-6,9)
  vals.append([round(v,6) for v in (t,lx,ly,deg,rx,ry,dy,lean,w,j)])
 out[k]=vals
(H/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
