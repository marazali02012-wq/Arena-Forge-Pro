# A01 Gece Yırtıcısı · ayrı ön pati zemin kayması QA

- Birleşik V320 yedi yama + A01 çizim adayının HTML SHA256: `d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7`. Bu eski V320 veya fiziksel telefon değil; yerel Chromium Canvas savaş izi. Aynı veri 740×360, 800×360, iki takım, üç koridor.
- `walk.webp` SHA256 `4aa58e72ea2a03c6725db6e47023f8f800c9ba53539aeed4419a932660ac0eab`. 240×240 ham hücre 1’de gözle seçilen öndeki yakın pati altındaki (49,181) opak nokta; bu y seviyesinde hücrede daha aşağıda opak silüet yok. A01’in 80 mantıksal piksel ve 61 ayak çıpası ölçeği ile gösterilen şerit zemininden 1.0644–1.1532 CSS px yukarıdadır.
- Tick 9→18 (144 ms) aynı hücreyi gösterir. İşaretli pati, gövdeyle birlikte 740’ta 8.9510 ve 800’de 9.6768 CSS px kayar (rakipte ters işaret), 12/12 koşul. Görselde iki kare ortak dünya koordinatında kırpıldı; altın halka aynı resim pikselini gösterir. Bütün patiler, temas döngüleri veya fiziksel cihaz ölçülmedi.
- FBX karşılaştırması bağlama değildir: önceki gerçek Wolf Walk klibi (30 FPS, 33 örnek), vücuda göre 4 ayağın ayrı hareket ettiğini gösteriyor. Oyun adayındaki 8 hücre ise bu koşulda yaklaşık 9–10 tick boyunca değişmeyen pozu hareket eden köke kilitliyor. Fark görünür; Wolf rig’inin A01’e bağlı olduğu anlamına gelmez.
- Durum: bu tek ön pati için görsel kayma; tam görsel kabul değil. A01 adayı d14bde928… ve mevcut işleyiş, hız, yere basış çıpası, hasar, ölüm/mezar taşı, diğer minyonlar değiştirilmedi. Sonraki kontrol: onaylı atlasın yeni temas fazı varsa aynı işarete ek olarak dört ayrı pati izlenmeli; yalnız genel görüntü alt sınırı veya daha hızlı oynatma yeterli değildir.

Çalıştırma: `python verify-feet.py /path/to/combined/trace.json /path/to/walk.webp /path/to/qa-out`. İzle birlikte aynı klasörde 740/800 orta koridor walk-t009 ve walk-t018 savaş resimleri gerekir.

