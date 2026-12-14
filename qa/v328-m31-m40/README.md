# V328 · Ajan 4 · M31–M40 görsel denetim ve onarım

Özel HTML, atlaslar ve kare görüntüleri bu depoya yazılmaz. Burada yalnız yama tarifi, test aracı ve sonuçlar var.
Kanıt görüntüleri proje klasöründe: `v328/evidence/M31-M40/<M>/`.

Taban: 3.60.327-M Doruk R4, `node yayin/rc1/build-327m.cjs` çıktısı `c4170a64…8743` (yeniden üretildi, birebir).

## Araçlar

- `natural.cjs`: gerçek yerel BOT maçı. Hedef minyon destenin başına konur, kart gerçek oyun komutuyla oynanır, motor
  40 ms adımla ve çizimle sürülür; hedefin kareleri, ölüm kareleri, adım süreleri (p50/p95/maks) ve hatalar yazılır.
  `node natural.cjs HTML ÇIKIŞ KART [GENİŞLİK] [TOHUM] [CHROME]`. Not: aynı tohumla iki koşu aynı hamleleri vermiyor
  (bot zamanlaması gerçek saatten etkileniyor); bu yüzden mekanik eşitlik kanıtı olarak değil, "gerçek maçta hatasız
  çalışıyor" kanıtı olarak kullanılır.
- Mekanik eşitlik kanıtı: `qa/m59-sweep/sweep.cjs` (sabit 1/30 sn adım, tohumlu `Math.random`, sahte saat). Önce/sonra
  JSON'larında her adımın zamanı, faz, durum, x ve can değeri ile isabet/özel/çağırma sayıları ve ölüm anı karşılaştırılır.

## Sonuçlar

| M | Minyon | Önce | Sonra | Karar |
|---|---|---|---|---|
| M35 | Savaş Mühendisi | 6/10 | 9/10 | KABUL · `m35_cannon.py` |
| M40 | Mavi Büyücü | 6,5/10 | 9/10 | KABUL · `m40_staff_head.py` |

### M35 Savaş Mühendisi

- Kusur: saldırı ve özel harekette top namlusu ezilip yırtılıyor, turuncu-gri bir paçavraya dönüşüyor. 740 ve 800'de,
  dost ve düşman tarafında aynı.
- Kök neden: rig'in sağ omuz, dirsek ve el noktaları boyalı topun üstüne düşüyor; silah şeridi (r=14) namlunun üst
  yarısını kapsamıyor. Namlu pikselleri üst kol, ön kol, göğüs ve el kemiklerine bölünüyor; kol dönünce parçalar ayrılıyor.
- Denenen ve reddedilen: (1) mevcut `afRigidW` bayrağı (pay 4) neredeyse hiç fark yaratmadı; (2) namlu kutusunu tutan elin
  silah kemiğine bağlamak namluyu sağlam tuttu ama özel harekette top 90 derece yukarı ve sonra geriye döndü.
- Kabul edilen: namlu ve onu tutan yumruk iki kutuyla göğüs kemiğine tam rijit. Top gövdenin eğilme ve salınımıyla tek parça
  hareket ediyor, ağız alevi namlu ucunda.
- Mekanik: 740 ve 800'de 135 dost + 173 düşman adım satırı, fark 0; isabet/özel/çağırma sayıları ve ölüm anı aynı.
- Çizim maliyeti: iki birim için `drawHero` 5×400 ölçüm, ortalama önce 0,080 ms, sonra 0,070 ms (gürültü içinde eşit).
  Ağırlıklar dokuda bir kez hesaplanıyor; kare başına iş değişmiyor.
- Gerçek bot maçı: 800 (tohum 3101) kazanıldı 73,6 sn; 740 (tohum 3102) kazanıldı 57,9 sn. Sayfa hatası 0, çizim hatası 0.
- Kalan küçük not: top artık koldan bağımsız geri tepmiyor; geri tepme hissi gövde salınımından geliyor. 9/10.
- Tarif: `python3 m35_cannon.py R4.html ÇIKIŞ.html` → `9f6db62d…cc94b`; `--revert` R4'ü bayt bayt geri verir.

### M40 Mavi Büyücü

- Kusur: saldırıda (ve özel harekette daha hafif) asanın mavi kristali ve altın pençesi uzun bir bıçak ya da tırpan gibi yana
  çekiliyor. R4'teki asa rijitliği sapı düzeltmişti, başı düzeltmemişti.
- Kök neden: rijit kural kristali 20 px'lik daireyle kapsıyor; parıltı ve pençe dairenin dışında, başka kemiklere bağlı.
- Adaylar: daire 27 (kristal sağlam, pençe hâlâ çekiliyor), 32 (pençe büyük ölçüde sağlam), 35 (asa başı temiz ama şapka kenarı
  asaya yapışıp özel harekette sivri uç çıkarıyor: reddedildi). Kabul edilen: daire 35 + ortak rijit kuralda şapka kutusu
  içindeki pikseller silaha bağlanmaz.
- Yan etki denetimi: şapka kuralı afRigidW taşıyan M21 ve M34'ü de kapsıyor. İkisinde de 740 ve 800'de 308 satırın hepsinde
  piksel özeti ve kutu birebir aynı.
- Mekanik: M40 740 ve 800'de 308 satır, fark 0; isabet/özel sayıları ve ölüm anı aynı.
- Çizim maliyeti: `drawHero` 5×400, ortalama önce 0,090 ms, sonra 0,067 ms; tek başına gerçek maçta tick p50 önce 3,9/3,5 ms,
  sonra 3,9/3,8 ms (gürültü içinde eşit).
- Gerçek bot maçı: 740 kazanıldı 46,2 sn, 800 kazanıldı 44,8 sn; hata 0.
- Kalan küçük not: saldırıda asa başının yanında oyun ölçeğinde görünmeyen 1–2 px altın tel kalıyor. 9/10.
- Tarif: `python3 m40_staff_head.py R4.html ÇIKIŞ.html` → `86321baf…652804`. M35 ile iki sırada da `2b95fec7…590617`.
