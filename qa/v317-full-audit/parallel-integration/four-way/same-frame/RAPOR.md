# G12 + G18 aynı kare / gerçek Canvas ve DOM

Exact V320 stock 585578e4… ile dört yama adayı 866ca6b6… (önceki uyum kaydı 6d4e304…). Sıfırlanan bulut alanı kayıtlı commitlerden aynı SHA ile geri kuruldu. 740×360 ve 800×360, gerçek Chromium Canvas + gerçek DOM; 115 px üst panel **QA tarafından kasıtlı büyütüldü**, doğal panel değil. Çalışan kart seçimi/yerleştirme önizlemesi ve gerçek Toprak Çıkışı onarımlı render tek karede.

- Her ölçüde 41 karede TOPRAK ÇIKIŞI, ÜST, ORTA ve ALT çizildi. Beceri yazısı/panel kesişimi 41+41→0; yazı/yerleştirme rozeti kesişimi iki sürümde de 0; eksik beceri yazısı yok. 128/128 süre, oyun RNG, HP, konum, portal, enerji ve 15 seçili koordinatın sonucu eşit (1.920 koordinat karşılaştırması).
- **Açık kalan kusur:** zorlanmış 115 px DOM paneli ÜST rozetini 41+41 karede stokta da adayda da örtüyor. ORTA ve ALT görünür; ÜST’ün canvas draw çağrısını görünürlük kabulü saymadım. Görüntüde de doğrulandı. Bu, doğal panelde kaç kez olur sorusunu yanıtlamaz.
- [Gerçek iki boyut karşılaştırması](KARE-KIYAS.webp), sonuç ve tekrar koşma betikleri bu klasörde. WebGL, fiziksel Android, doğal panel varyantları ve G02 açık; üretim kodu değiştirilmedi.
