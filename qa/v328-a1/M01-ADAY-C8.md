# V328 Ajan 1 · M01 Kılıçlı Asker · aday C8 (KABUL BEKLİYOR, 8,5/10)

Taban R4 `c4170a64`. Aday HTML `bee817bf…3efd` (121.577.468 B), yalnız özel çalışma klasöründe; public depoya girmez.
Üretim: `python3 qa/v328-a1/m01_followthrough.py R4.html OUT.html --rigid --fill`

## R4'te görülen kusurlar (gerçek bot savaşı, 740 ve 800, DPR 2)
1. Normal saldırının takip anahtarlarında kılıç açısı 142°'ye (arka-aşağı) dönüyor: vuruştan sonra kılıç karakterin arkasını gösteriyor (dost ve düşman).
2. `grip` kavrama modeli iki eli de kılıca çekiyor; kalkan eli gövdenin önünden geçerken deri ağı yırtılıyor, kalkan 2–3 kare kayboluyor, sırtta yelpaze şeritler çıkıyor.
3. Kılıç gövde resmine boyalı; kılıç kalkınca uyluk ve kalçada kılıç biçimli boşluk açılıyor, sırtta kol kırıntıları kalıyor.

## C8 değişikliği (yalnız çizim, yalnız `af37_kilicli_asker`)
- `afBulkRig.af37_kilicli_asker.normal` .12–.5 anahtarlarında yalnız kılıç açısı: 443/502/500/482 → 428/444/448/440 (öne-aşağı 68–88°). Zaman, el konumu, ağırlık aynı.
- `afBulkHands`: kalkan eli (R.wh dışı) kavramaya çekilmez.
- Kavrama karelerinde (bulkGrip) deri ağı yerine kemik parçalı çizim (`af317BowCanvas`).
- `af317BowMakeParts`: M01 gövdesinde kol/kılıç ayrılınca açılan iç boşluk kapama (r=7) + komşu renk yayılımıyla doldurulur; 400 pikselden küçük kopuk kırıntılar silinir. Tek seferlik, önbellekli.

## Kanıt (`/mnt/project-files/v328/evidence/M01-M10/M01/`)
- `M01-saldiri-R4-ust-C8-alt-800.png`, `...-740.png`, `M01-dusman-R4-ust-C8-alt-800.png`
- `r4-800`, `r4-740`, `c8-800`, `c8-740`: sweep tabakaları, sahne, JSON.

## Testler (qa/m59-sweep/sweep.cjs, Chromium 158, tohumlu)
- M01 mekanik farkı (t, durum, x, HP), isabet/özel sayacı, ölüm anı: 740'ta 0, 800'de 0. 308 satır.
- M02–M10 aynı sırayla R4 ve C8: piksel karması dahil fark 0 (yan etki yok).
- Sayfa hatası 0. Bayraklar R4 ile aynı (`nospecial` fixtürde ikili asker yok).
- Not: sweep sonuçları çalıştırma sırasına bağlı; önce/sonra karşılaştırması aynı minyon listesiyle yapılmalı.
- Çizim maliyeti kare başına ölçülmedi. Kavrama karelerinde ağ yerine 7 parça drawImage çiziliyor; tek seferlik dolgu ölçülmedi.

## Puan (10 madde)
R4 ≈ 6/10 (yön ve yırtılma). C8 ≈ 8,5/10: yön, kalkan, kılıç görünürlüğü ve boşluk düzeldi.
Kalan: kavramaya geçişte 1 karelik bacak duruşu sıçraması (deri ağı adım/hamle bacakları ↔ parçalı çizimde sanat duruşu),
rüzgâr başlangıcındaki 2 genel kare hâlâ deri ağında hafif şeritli. Bu yüzden kabul eşiği (9) dolmadı.

## Reddedilen
- C10: bacakları da parçalı çizmek. Uyluk kayboluyor, bacak kopuk görünüyor. `RED-C10-bacak-parcali.png`.
- M01 sarı bıçak çizgisi kullanıcı reddi korunur; bu aday çizgi eklemez.
