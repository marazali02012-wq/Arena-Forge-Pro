# H10 · Yan koridor ayrı, uzun bitiş muhasebesi RED

Eski solo boss kodunda bir Örümcek Kraliçe istisnası A tarafının başka koridordaki boss'u hedeflemesine izin veriyor, B için aynı kural yok. QA Kolosus adayında yalnız işaretli ortak boss için üç eski istisna kapatıldı: hedef seçme, hedefi elde tutma ve merminin son temas kontrolü. Örümcek Kraliçe istisnası, normal yakın/uzak saldırı, hasar ve boss'un kendi Yer Sarsıntısı kapsamı korunuyor.

- 740×360 eski kural koşusunda sadece yan koridorlarda kart oynandı; A tek başına 336 hasar verip boss'u 15,59 saniyede öldürdü, B 0. Bu, canlı mod sonucu değil rötuş öncesi QA ölçümü.
- Düzeltilmiş 740×360 ve 800×360 yerel adaylarında ilk 24 saniyede pilot yan koridorlara oynadı; ölçülen boss canı 336'da kaldı. Ardından orta koridor açıldı, üç koridorda gerçek kart oynandı ve boss Yer Sarsıntısı iki tarafa ulaştı. Süreler yaklaşık 37,04 ve 33,50 saniye, 36 ve 31 kabul edilen hamle, 0 sayfa hatası.
- **Bitiş RED:** İki koşuda görüntüdeki can 0 olsa da hasar olayları gerçek can düşüşüyle tam eşleşmedi: 740'ta 116; 800'de iyileşme hesaba katıldığında 7,48 puan eksik. Bu nedenle iki düzeltilmiş koşuda kayıt/ödül yayınlanmadı. Takımı tahmin ederek veya kalan hasarı dağıtarak test yeşile çevrilmedi. Sıradaki adım: can yazımlarını ve gerçek hasar olaylarını aynı zaman damgasında karşılaştırmak.
- Bu rapor koridor alt kontrolünün kanıtı, tam 2v2 kabulü değil. Canlı, Play ve ana HTML değişmedi; kazanan kuralı/ödül açık.

Test: önce `python ../kolosus-natural-sweep/make.py`, sonra `python make.py`. `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740 317` ve 800/811; önceki koridor istisnası için `QA_LEGACY=1`. Kırmızı bitiş kayıtları saklandı. Geri dönüş: yalnız bu QA klasörünü kaldır.
