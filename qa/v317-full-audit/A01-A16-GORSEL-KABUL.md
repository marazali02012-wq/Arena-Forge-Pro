# A01–A16 özgün görsel yenileme — P0 kabul listesi

**Yayın adayı görsel kabul: 0/16.** Görev yalnız bu 16 mevcut minyonu kapsar. Diğer 43 minyon, Ork/Muhafız deneyleri ve eski GIF çalışması bu listeye dahil değildir. M numarası ve A numarası farklıdır. Önceki QA veya FBX hareket kanıtı bu görsel yenilemenin kabulü değildir.

Her durum gerçekten oyun motorunda kaydedilir: bekleme/duruş, yürüyüş veya doğal uçuş biçimi, normal saldırı (gerçek isabet), özel yetenek, hasar alma, ölüm ve mezar taşı geçişi. Önce/sonra aynı sahne koşullarında 740×360 ve 800×360, iki takım, üç koridor. Kaynak/aday HTML SHA256, sahne ve kare zamanları, mekanik eşitlik, özgün dosya ve geri dönüş yolu gerekir. Sabit kart portresi, dosya varlığı, model render’ı veya yalnız sentetik görüntü yeterli değil. Tek bir RED dahi varsa kabul yok; satırı açık bırak ve kusuru kaydet. Fiziksel cihaz kanıtı tarayıcı kanıtından ayrı.

| Kod | Minyon | Duruş | Yürüyüş | Normal | Özel | Hasar | Ölüm/mezar | 740×360 | 800×360 | Görsel karar |
|:---:|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---|
| A01 | Gece Yırtıcısı | — | — | — | — | — | — | — | — | Eski aday RED; V13 yalnız kısmi yürüyüş kanıtı. ChatGPT yeni aday teslim etti; 6.540 motor adımı eş, görsel RED — pati kayması ve yürüyüş paleti. Düzeltme ChatGPT’ye devredildi. |
| A02 | Kök Titanı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A03 | Toprak Yarıcı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A04 | Kehribar Şövalye | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A05 | Sıçrayan Koçbaşı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A06 | Ateş Elementali | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A07 | Buz Elementali | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A08 | Zincir Kıran | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A09 | Kırık Kuklacı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A10 | Kırık Saat Efendisi | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A11 | Donuk Mızrakçı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A12 | Kapı Ustası | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A13 | İskelet Savaşçı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A14 | İskelet Kalkanlı | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A15 | Taş Devi | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |
| A16 | Orman Ruhu | — | — | — | — | — | — | — | — | AÇIK, doğrulanmış kabul yok. |

`—` = bu yenilemeye ait doğrulanmış kanıt yok. A01 önce: özgün çizim (ChatGPT; ajanlar yeni varlık üretmiyor), oyun motorunda altı durum ve mekanik eşitlik (FBX ajanı), eşli doğrulama ve kabul (entegrasyon). İki kol arasında tek varlık kimliği ve tek kaynak SHA kaydı. Kalitesiz, pürüzlü, bulanık veya mekanik sapmalı RED adaylar oyuna eklenmez. Canlı oyun, ana dal, Play ve ekonomi değişmez.

### A01 önceki adayların sınırı
- [V317 ilk atlas](P1-GECE-YIRTICISI-ATLAS-ADAY.md) yalnız Canvas izole çizicide çalıştı; ölüm eski atlasın ölçeklenmiş hali, gerçek uçtan uca maç ve yetenek yok. Raporun kararı RED/pending.
- [V13 eski arka pençe yaması](A01-V13-TEMAS-QA.md) iki yönde 360 kontrollü Canvas yürüyüş adımı ve eski V12’ye göre daha küçük arka tırnak geçiş sıçraması gösterir. Bu tüm pençelerin zemin teması, savaş/yetenek/ölüm veya yeni çizim kabulü değildir. Orijinal adayların kayıtları korunur; yeni çizim ayrı kaynak/aday olarak bağlanır.

Yeni çizim teslim kaynağı ve stok referanslar: [A01–A16 çizim devri](A01-A16-CIZIM-DEVRI.md). A01 stok altı durum kontrolü [8bdeca9](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8bdeca9d59d65faf43a77c6259721f4becc0dcaf) (72 fixture/6.048, yeni çizim yok).

A01 exact yerel overlay d14bde928…: [kaynak, geri dönüş ve mekanik](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/e66517239751b2a7caf559066cfcae10daaba211), [RED kaynak düzeltme kapısı](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/e43e9f9c94b3e8287c3846537aec326933fd835b). Çizim bekleme/yürüme/normal/özel/hasar seçimi ve 12 mezar mekanik eşliği, görsel kabul anlamına gelmez. Renderer denemesi Canvas fallback; fiziksel/GL/natural, yeniden çizim ve kalıcı aktarım açık, **yeni kabul 0/16**.
