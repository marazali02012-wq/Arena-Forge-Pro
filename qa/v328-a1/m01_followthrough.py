#!/usr/bin/env python3
"""V328 Ajan 1 · M01 Kılıçlı Asker takip açısı (yalnız çizim).
R4'te normal saldırının takip anahtarlarında kılıç açısı 142°'ye (arka-aşağı) dönüyor;
vuruş sonrası kılıç karakterin arkasını gösteriyor. Bu betik yalnız afBulkRig.af37_kilicli_asker.normal
içindeki 4. sütunu (phi, derece, ileri uzay) .12–.66 aralığında öne-aşağı 68–88° bandında tutar.
Zamanlama, el konumu, ağırlık, hasar, isabet, hitbox değişmez. Ayrıca kalkan elini iki elli kavramadan çıkarır (--no-shield ile kapatılır). Kullanım: m01_followthrough.py IN OUT"""
import sys,hashlib
src,dst=sys.argv[1],sys.argv[2]
b=open(src,'rb').read()
OLD=(b'[0.12,146.85629,137.7385,443.36148,5.97655,13,1],[0.23,138.40907,137.5465,502.63282,6.51084,13,0.9],'
     b'[0.36,137.67062,137.65575,500.14027,6.30338,13,0.68],[0.5,140.9549,139.34125,482.15433,5.25734,13,0.45],'
     b'[0.66,143.05442,138.309,425.73915,0.84387,12.60482,0.28]')
NEW=(b'[0.12,146.85629,137.7385,428.0,5.97655,13,1],[0.23,138.40907,137.5465,444.0,6.51084,13,0.9],'
     b'[0.36,137.67062,137.65575,448.0,6.30338,13,0.68],[0.5,140.9549,139.34125,440.0,5.25734,13,0.45],'
     b'[0.66,143.05442,138.309,425.73915,0.84387,12.60482,0.28]')
assert b.count(OLD)==1,'anchor'
assert b.count(b'"af37_kilicli_asker":{"m":1,"model":"grip","normal":[[-1,130.98218')==1
out=b.replace(OLD,NEW)
# Kalkan eli iki elli kavrayışa çekilmesin: yalnız silah eli (R.wh) kavrama hedefine gider.
HDR=b"function afBulkHands(K,M,i,r){\n const R=K.rig,S=i?'R':'L',h=R['h'+S],p=apply(M,FA[i]*6,h[0],h[1]),d=afBulkRig[K.name];\n"
assert out.count(HDR)==1,'hands anchor'
if '--no-shield' not in sys.argv:
    out=out.replace(HDR,HDR+b" if(K.name==='af37_kilicli_asker'&&S!==R.wh)return; // V328 A1: kalkan eli kavramaya cekilmez\n")
# --rigid: kavrama karelerinde (bulkGrip) M01'i deri ağı yerine kemik parçalı (bowCanvas) çiz.
DSP=b"else if(!u._afBattleGhost&&AF59_ACTIVE_SET.has(u.heroType)&&AF321.skin2D(ctx,K,M,V,afGhostAlpha,flash,outline,u,[st.P.cx,st.P.cy])){}"
assert out.count(DSP)==1,'dispatch anchor'
if '--rigid' in sys.argv:
    out=out.replace(DSP,DSP.replace(b"else if(!u._afBattleGhost&&",b"else if(!u._afBattleGhost&&!(st.P.bulkGrip&&u.heroType==='af37_kilicli_asker')&&"))
TH=b"const max=Math.max(...ws);if(max<.50)continue;"
assert out.count(TH)==1,'threshold anchor'
if '--rigid' in sys.argv and '--th' in sys.argv:
    t=sys.argv[sys.argv.index('--th')+1].encode()
    out=out.replace(TH,b"const max=Math.max(...ws);if(max<(K.name==='af37_kilicli_asker'?"+t+b":.50))continue;")
# --fill: parçalara ayrılan kol/kılıç piksellerinin gövdede bıraktığı iç boşlukları komşu gövde rengiyle doldur (yalnız M01).
FA_=b" g.putImageData(im,0,0);\n const entry={art,body,parts};"
assert out.count(FA_)==1,'fill anchor'
FILL=(b" if(K.name==='af37_kilicli_asker'){ /* V328 A1: kol/kilic tasindiginda govdede acilan ic bosluk dolgusu (kapama + yayilim) */\n"
      b"  const N=256,B=new Uint8Array(N*N),T=new Uint8Array(N*N),C=new Uint8Array(N*N),r=7;for(let q=0;q<N*N;q++)B[q]=src[q*4+3]>160?1:0;\n"
      b"  const pass1=(I,O,dil,hor)=>{for(let a=0;a<N;a++)for(let c=0;c<N;c++){let v=dil?0:1;for(let k=-r;k<=r;k++){const cc=c+k;let w;if(cc<0||cc>=N)w=dil?0:1;else w=hor?I[a*N+cc]:I[cc*N+a];if(dil){if(w){v=1;break;}}else if(!w){v=0;break;}}if(hor)O[a*N+c]=v;else O[c*N+a]=v;}};\n"
      b"  pass1(B,T,1,1);pass1(T,C,1,0);pass1(C,T,0,1);pass1(T,C,0,0);\n"
      b"  const mask=new Uint8Array(N*N);let mc=0;for(let q=0;q<N*N;q++)if(C[q]&&!B[q]&&labels[q]){mask[q]=1;mc++;}\n"
      b"  for(let pass=0;pass<40&&mc;pass++){const add=[];\n"
      b"   for(let y=1;y<255;y++)for(let x=1;x<255;x++){const q=y*256+x;if(!mask[q])continue;let n=0,rr=0,gg=0,bb=0;\n"
      b"    for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){if(!dx&&!dy)continue;const o=((y+dy)*256+x+dx)*4;if(src[o+3]>160){n++;rr+=src[o];gg+=src[o+1];bb+=src[o+2];}}\n"
      b"    if(n>=2)add.push(q,rr/n,gg/n,bb/n);}\n"
      b"   if(!add.length)break;for(let j=0;j<add.length;j+=4){const q=add[j],o=q*4;src[o]=add[j+1];src[o+1]=add[j+2];src[o+2]=add[j+3];src[o+3]=255;mask[q]=0;mc--;}}\n"
      b"  const lab=new Int32Array(N*N),sz=[0];let id=0;for(let q0=0;q0<N*N;q0++){if(lab[q0]||src[q0*4+3]<=40)continue;id++;let n=0;const st=[q0];lab[q0]=id;\n"
      b"   while(st.length){const q=st.pop();n++;const x=q%N,y=(q/N)|0;for(const d of [x>0?-1:0,x<N-1?1:0,y>0?-N:0,y<N-1?N:0]){if(!d)continue;const t=q+d;if(!lab[t]&&src[t*4+3]>40){lab[t]=id;st.push(t);}}}sz.push(n);}\n"
      b"  let big=1;for(let k=1;k<=id;k++)if(sz[k]>sz[big])big=k;for(let q=0;q<N*N;q++)if(lab[q]&&lab[q]!==big&&sz[lab[q]]<400)src[q*4+3]=0;\n"
      b" }\n")
if '--fill' in sys.argv:
    out=out.replace(FA_,FILL+FA_)
open(dst,'wb').write(out)
print(hashlib.sha256(b).hexdigest()[:8],'->',hashlib.sha256(out).hexdigest()[:8],len(out))
