"""Distinct actual two-source poses, no gameplay root movement.
Quaternius high single blow; KayKit one wide spin excerpt with preserved oriented face.
"""
import json,sys,math
from pathlib import Path
k,u,d=map(Path,sys.argv[1:])
K=json.loads(k.read_text());U=json.loads(u.read_text())
assert K['fps']==U['fps']==30
assert K['sha256']=='018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca'
assert U['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
def C(x,a,b):return min(b,max(a,x))
def proj(t,f,weight,ang,wide):
 r=K['actions']['Melee_2H_Attack_Spin']['values'][f-1] if wide else U['actions']['Sword_Regular_A']['frames'][f-1]
 p,c,h,g=(r[n] for n in (('hips','chest','handslot.r','handslot.l') if wide else ('pelvis','spine_03','hand_r','hand_l')))
 dx=(h[1]-c[1]+(.35 if wide else .19))*44
 rz=(h[2]-c[2]+(.20 if wide else .30))*32
 left=70+C((g[1]-c[1])*(42 if wide else 28),-10,43)
 ly=155-C((g[2]-c[2]+.22)*41,-10,25)
 ry=148-C(rz,-5,30)
 dy=C((.83-p[2])*19,-2,6) if not wide else 1.5
 lean=C(33*(c[1]-p[1]),-12,13)
 return [round(x,5) for x in (t,left,ly,ang,155+C(dx,-16,35),ry,dy,lean,weight,f)]
spec={
'normal':[(-1,1,0,-17),(-.80,2,.35,-29),(-.62,4,.71,-65),(-.42,6,.94,-103),(-.24,8,1,-125),(-.09,9,1,-76),(0,10,1,-8),(.13,11,1,21),(.32,12,1,37),(.55,13,.74,33),(.79,14,.40,12),(1,14,0,-17)],
'wide':[(-1,1,0,-17),(-.90,4,.34,-39),(-.78,7,.70,-69),(-.63,10,.95,-97),(-.48,13,1,-120),(-.32,17,1,-144),(-.20,19,1,-153),(-.13,21,1,-118),(-.06,23,1,-65),(0,25,1,-4),(.12,27,1,25),(.26,43,1,44),(.42,47,.93,39),(.59,53,.79,23),(.79,63,.46,3),(1,73,0,-17)]}
d.write_text(json.dumps({n:[proj(t,f,w,a,n=='wide') for t,f,w,a in rows] for n,rows in spec.items()},separators=(',',':'))+'\n')
