# G18 — Sürükleme şerit rehberi katman düzeltmesi

- V320 kaynak SHA256: `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`.
- G18 aday SHA256: `73ce0443d1cd737faf985d7aeae26640095cb58ffb77de732600482af949cf98`.
- Gerçek ilk bulgu: G18-ADAY.md; V320 800×360 doğal bot maçı, 02:45, kare 01417. Sonrasında aynı kontrollü Taş Devi/Okçu durumu 740×360 ve 800×360 boyutunda gerçek oyun çizim yolunda oynatıldı. Önce harf ve çerçeve örtülüyor; sonra ALT ve ORTA okunabilir. Karşılaştırma resmi iki çözünürlüğün gerçek tuval görüntülerinden kırpıldı.
- Kök neden: şerit rozetinin zemin kılavuzuyla birlikte minyon gövdesinden önce çizilmesi. Yalnız ÜST/ORTA/ALT rozet çizimi gövde, efekt, işaret ve mezar katmanından sonra, mevcut birim HUD'undan önce taşındı. Kılavuz alanı, çizgiler, ÖN SINIR, yerleştirme doğrulaması, HUD ve G12 fonksiyonları değiştirilmedi.
- 12 eşlenik sahne; 8 gövdeli aktif kılavuzda üç rozetin çağrı sırası doğrulandı, 2 sürüklemesiz sahnede rozet çizilmedi. 204 aynı koordinat testi (şerit ve temas sonucu, geçerli/geçersiz, güvenli konum ve kod) eşleşti. 4 gerçek motor bırakma testi (her genişlikte bir geçerli ve bir geçersiz): alt şerit x=.311, 1 Okçu, 10→8 enerji; geçersiz 0 birim, enerji 10, iki koşulda sürükleme temiz.
- Kontrollü fikstür sol portalda aynı minyonu, lane/team ve kart türü/bedeli ile enerjiyi sabitler; özgün rastgele el kimlikleri ve bot kozmetiği bu testin parçası değil. Dokunmatik tarayıcı görünümü Canvas 2D; yazılım WebGL oyun tarafından reddedildi. Gerçek GPU/WebGL, fiziksel Android ve yeni V320+G12 birleşik aday kabulü açık. Üç önceki tam maç videosu/kanıtı değişmedi.
- Geri alma: G18 onarım betiğini oluşturan aday uygulanmaz; önceki HTML SHA ile yeniden oluşturulur. Recovery/main/canlıya aktarılmadı.

## Yeniden üretim
`python patch_g18.py v320.html v320-g18.html`.
`CHROMIUM=/path/to/chromium python probe.py v320.html before` ve aynı komutla `v320-g18.html after`.
`python verify.py before after proof`; Playwright/Pillow gerekir. Ağ istekleri yerel HTML dışında engellenir.
