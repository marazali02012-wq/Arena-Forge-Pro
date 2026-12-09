# H03: Kılıçlı Asker çifti ve üç koridor
- Taban recovery/v317-full-audit, 2dc200c68848647eaae1d527ea1b7682e466ec30. HTML SHA256 effc56bc2bbfcdde38e5085e6b9d9d9f71dbf07c93bcf90a6d57e63742774b65; oyun kodu değişmedi.
- Gerçek iki yalıtılmış Chromium oturumu (740×360 ve 800×360), yerel WS. Her koridor için ayrı Arena maçı, iki oyuncu doğal 2/2 enerjide birer 2 enerjili kart sürükledi. Her koşuda seçilen koridora takım başına iki, toplam dört ayrı birlik geldi; diğer koridora kaymadı.
- Üst 15, orta 14, alt 15 birimden birime normal vuruş gerçek pozitif can kaybı yaptı. Üç koşunun her birinde dört saldırganın da gerçek isabeti vardı. 44/44 vuruş aynı zaman ve değerle sayıya dönüştü. İki ekranda sayılar çizildi; isim ve durum yazıları geri gelmedi.
- Görsel açık: üst koridordaki kimi hasar sayıları yukarı çıkarken üst bilgi çubuğuyla çakışıyor. Sayılar kaldırılmadan ekran yerleşimi ayrı sınanmalı. [Kareler](KILICLI-ASKER.webp): sıra üst/orta/alt, sol 740 ve sağ 800.
- Yalnız yerel maç içi test; fiziksel Android, canlı ve sonuç ekranı bu koşunun kapsamı değil. verify.py ve summarize.py test kodudur. Yerel H03 WS (27861); QA_LANE 0/1/2.
