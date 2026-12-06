# M30 Alev Dalgası · Kullanıcı geri bildirimi sonrası kuvvetli aday

V310, yalnız `experiment/v310-simple-fx-cleanup`. V3 düşürülmüş alev görseli kullanıcının geri bildirimi üzerine görsel kabulden çıkarıldı. V5 ayrı adaydır. Ana dal, aktif oyun, canlı ve Play'e yükleme yapılmadı.

- Kök neden: V3, atış zamanını ve okunurluğu düzeltirken eski dokunun yüksekliğini ve alanını fazla azalttı. Aynı görüntüde gerçek fark gözlendi. V4 genişliği/yüksekliği artırdı; V5 daha güçlü ve alev tepesi isabete yakın. Eski alevin özgün dokusu, 10 perspektif dilimi, zemin rengi ve korları korunur. Alev yükselse de düşmanların başı, can çubukları ve -14 hasar yazısı ayrı görünür. Ortak efektler kısılmadı.
- Gerçek görüntüde eski / sönük V3 / güçlü V5, aynı iki takım ve aynı başlangıç. Eski alevin geç görsel zirvesi adayda birebir taklit edilmedi: V5 daha güçlü teması gerçek hasar çevresine taşır. Etkiyi daha parlak gösterme veya görünürlük iddiası yalnız örneklenen kadrajlar için.
- Görsel çizici dışında V3 ile bayt düzeyinde aynı. Aynı Ranged_Magic_Shoot FBX hareketi, hasar, isabet, itme ve 2 saniye yanma; ölüm pasifi, düşük kip, ağ FX paketi olduğu gibi.
- V3 SHA-256: `1a65a88217bd2460e07d42574000869f90cd686ee4bcb28a372ae6da0af4d4d4`. V5 SHA-256: `a84fc1e24cc5694c8b9714a6e46bef99a03bfe09ad64d41bb7f8612b7969f256`.
- [İki takım üç sürüm](VISUAL.jpg). Mekanik test kapısı: [M30 test sürücüsü](../m30-fbx-fire/test.sh) ve `scope.py`. Kullanıcıya ayrı önizleme gönderilir. Fiziksel Android/FPS ve canlı tam maç ayrı.
- Yardımcı görsel ölçüm: `measure.py` sabit bölgede sıcak alev piksellerini sayar; kalite puanı değildir. Tepe (eski / V3 / V5): mavi 1.570 / 324 / 1.086; kırmızı 721 / 498 / 778. Eski mavi zirvesi daha yüksek ama geç (örnek kare 34); V5'in tepe bölgesi 21–22. karede, gerçek isabete yakın. Bu yüzden “eskinin tüm zirve parlaklığını birebir geri getirdik” denmez.
- Üçlü eşli video 220 kare, 8,8 sn; H.264 tam açıldı ve Drive kopyası bayt düzeyinde karşılaştırıldı. SHA-256 `fb88b359bc3ea9dff298617f7a9f2b88a758c6086a8059b46c9fb5b3bfe21397`.

- 34 eşli gerçek Chromium senaryosu / 2.160 birebir oyun adımı; hareket, isabet, yanma doğal bitişi, ölüm pasifi, düşük kip ve FX paket eşliği geçti.
