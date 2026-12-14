from gate import *
import html
reference={(f['width'],f['facing']):f for f in ref['rows'] if f['phase']==2 and f['i']==5}
SVG=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="420" viewBox="0 0 900 420"><rect width="900" height="420" fill="#101827"/><text x="28" y="36" fill="#f5f6f9" font-family="sans-serif" font-size="24">M13 | İki el balta tutuşu</text><text x="28" y="59" fill="#a4b0c5" font-family="sans-serif" font-size="14">Kaynak pozundan geometrik kılavuz, yeni oyun görseli değil.</text>']
def path(*pts,color,width):
 pts=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
 return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
for i,((width,facing),f) in enumerate(reference.items()):
 q=make(f);x=20+i*220;cx=x+106
 u=q['axe']; far=q['hands']['far'];near=q['hands']['near']
 points=list(u.values())+list(far.values())+list(near.values())+[f['shoulder'],f['shoulderR']]
 base=tuple((min(p[i] for p in points)+max(p[i] for p in points))/2 for i in (0,1))
 P=lambda a:(cx+3.1*(a[0]-base[0]),225+3.1*(a[1]-base[1]))
 SVG.append(f'<rect x="{x}" y="92" width="205" height="243" fill="#172339" rx="12"/><text x="{x+20}" y="119" fill="#edf2fc" font-family="sans-serif" font-size="15">{width}×360 · '+('Sağ' if facing==1 else 'Sol')+'</text>')
 for k,ch,col in [('shoulder',far,'#5f9cfd'),('shoulderR',near,'#ffad60')]:
  SVG.append(path(P(f[k]),P(ch['elbow']),P(ch['wrist']),color=col,width=7))
 SVG.append(path(P(u['butt']),P(u['tip']),color='#d5ebf2',width=5))
 for key,col in [('farSocket','#5f9cfd'),('nearSocket','#ffad60')]:
  X,Y=P(u[key]); SVG.append(f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="5" fill="{col}" stroke="#101827" stroke-width="2"/>')
 SVG.append(f'<text x="{x+20}" y="316" fill="#aabbd0" font-family="sans-serif" font-size="13">Özel saldırı · orta kare</text>')
SVG+=['<text x="29" y="367" fill="#b6c6dc" font-family="sans-serif" font-size="15">Mavi: uzak kol  ·  turuncu: yakın kol  ·  beyaz: balta sap ekseni  ·  noktalar: tutuş yuvaları</text>','<text x="29" y="393" fill="#b6c6dc" font-family="sans-serif" font-size="15">En önde: yalnız sapı kavrayan parmaklar. Avuç ve ön kol baltanın arkasında.</text>','</svg>']
(D/'guide.svg').write_text(''.join(SVG))
