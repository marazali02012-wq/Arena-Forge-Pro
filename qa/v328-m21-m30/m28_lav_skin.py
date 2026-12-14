"""V328 · M28 Lav Golemi · yumruk ve kasık deri ağırlığı (Ajan 3).

Kök neden (tarayıcıda deri ağı ölçümüyle, en çok gerilen üçgenlerin köşe ağırlıkları): af37_lav_golemi'de boyalı
yumrukların alt ve dış kenarı (sol ~y196-200, sağ x204-212 ve y196-200) el bandının dışında kalıyor; weightsAt bu
köşeleri ROOT veya karşı baldıra bağlıyor. Ayrıca iki bacak arasındaki kasık köşeleri sol ve sağ baldıra karışık
bağlı (iki bacağa eşit uzaklık) ve bu hücreler bacak-bacak olduğu için ağın kopma mantığına girmiyor.
Kol vurunca yumruk kenarı gövdede kalır: yumruktan aşağı sarkan ince koyu şeritler; bacaklar açılınca kasıktan
dize uzanan lastik çizgi (saldırı ve özel saldırı karelerinde, gerilme medyanın 10-17 katı).
Aday: yalnız bu rig'de (opt-in afFist), boyalı yumruk diskleri ön kol kemiğine (FA) bağlanır; bacak segmentine çok
yakın pikseller ve boyalı uyluğun kenarı (afArmCut) dışarıda kalır; kol ile uyluk arasındaki köşeler iki tarafa karışık bağlanmaz, baskın taraf alır
(çekirdekteki kopma mantığı böylece hücreyi temiz ayırır); aynı kural sol ve sağ bacak için de geçerli ve bacak-bacak
hücreleri ve pelvis altında kolu gövdeye bağlayan yumruk kenarı hücreleri de ayrılır. Ayrılan hücrenin köşeleri hücre merkezinin baskın kemiğine tam bağlanır (hücre tek parça kalır, köşesi
gövdede kalıp lastik gibi uzamaz). Eklem noktaları, poz, efekt çıkış noktası, atlas, hasar, menzil, zamanlama değişmez.
Giriş: R4 c4170a64…; geri dönüş: ters yama girişi bayt bayt geri verir.
Kullanım: python3 m28_lav_skin.py GİRİŞ.html ÇIKIŞ.html
"""
from pathlib import Path
from hashlib import sha256
import sys

BASE = 'c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743'
FISTS = '[[72,178,24],[190,178,24]]'  # [x, y, yarıçap] 256'lık gövde dokusunda: sol, sağ
CUT = '[99,176,150]'  # pelvis altında sol kol x>99, sağ kol x<176 boyalı uyluktur, kola bağlanmaz

ANCHOR = b'ad[i]=Math.min(dU,dF,dH);}'
RULE = (b'ad[i]=Math.min(dU,dF,dH);\n'
        b'    /* V328 M28: painted fist disc follows the forearm (opt-in per rig) */\n'
        b'    if(R.afFist){const c=R.afFist[i],dC=Math.hypot(x-c[0],y-c[1]),bc=band(dC,c[2],3);'
        b'if(bc>0&&Math.min(segD(x,y,R.iL,R.kL)[0],segD(x,y,R.kL,R.fL)[0],segD(x,y,R.iR,R.kR)[0],segD(x,y,R.kR,R.fR)[0])>=R.lr*.8)'
        b'{arm[i]=Math.max(arm[i],bc);fore[i]=Math.max(fore[i],bc);ad[i]=Math.min(ad[i],Math.max(0,dC-c[2]));}'
        b'const k=R.afArmCut;if(k&&y>=k[2]&&(i?x<k[1]:x>k[0]))arm[i]=0;}}')


ANCHOR2 = b'  // keep the four strongest influences\n'
RULE2 = (b'  /* V328 M28: no vertex blends an arm with a leg or the two legs; the dominant side keeps it (opt-in per rig) */\n'
         b'  if(R.afFist){let a=0,l=0;const AB=[UA[0],FA[0],UA[1],FA[1]],LB=[TH[0],SH[0],TH[1],SH[1]];'
         b'for(const b of AB)a+=w[b];for(const b of LB)l+=w[b];if(a>0&&l>0)for(const b of (a>=l?LB:AB))w[b]=0;'
         b'const L0=[TH[0],SH[0]],L1=[TH[1],SH[1]];let p=0,q=0;for(const b of L0)p+=w[b];for(const b of L1)q+=w[b];'
         b'if(p>0&&q>0)for(const b of (p>=q?L1:L0))w[b]=0;}\n'
         + ANCHOR2)


ANCHOR4 = b'let o;if(s<.05){o=wc;}'
RULE4 = b'let o;if(R.afFist){o=[wc[0],0,0,0,1,0,0,0];}else if(s<.05){o=wc;}'
ANCHOR3 = b'if(!((arms&&legs)||both))continue;'
RULE3 = b'if(!((arms&&legs)||both||(R.afFist&&((gs.includes(3)&&gs.includes(4))||(arms&&gs.some(g=>g!==1&&g!==2)&&verts[cs[0]*2+1]>=R.pv[1])))))continue;'


def edits():
    return [(ANCHOR, RULE), (ANCHOR2, RULE2), (ANCHOR3, RULE3), (ANCHOR4, RULE4),
            (b'"af37_lav_golemi":{"f":1,', ('"af37_lav_golemi":{"afFist":%s,"afArmCut":%s,"f":1,' % (FISTS, CUT)).encode())]


def patch(data, check=True):
    if check:
        assert sha256(data).hexdigest() == BASE, 'wrong base'
    before = data
    for a, b in edits():
        assert data.count(a) == 1 and data.count(b) == 0, a[:60]
        data = data.replace(a, b)
    rev = data
    for a, b in reversed(edits()):
        assert rev.count(b) == 1
        rev = rev.replace(b, a)
    assert rev == before
    return data


if __name__ == '__main__':
    data = patch(Path(sys.argv[1]).read_bytes())
    with open(sys.argv[2], 'xb') as f:
        f.write(data)
    print(sha256(data).hexdigest())
