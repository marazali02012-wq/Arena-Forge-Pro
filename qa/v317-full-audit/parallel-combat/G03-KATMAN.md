# G03 — Yan koridor örtüşmesi: kontrollü Canvas regresyonu

**Durum:** V320 ve G01 adayının gerçek Canvas savaş çiziminde hata yeniden görülmedi. Oyun yaması eklenmedi. Tarihi V316 sorunu arka WebGL devinin sonradan ön Canvas atlasının üstüne birleşmesiydi; V320'nin mevcut WebGL şerit birleştirme kuralı değişmedi. Bu turda WebGL, fiziksel cihaz, kalabalık savaş veya bütün dev kartları kabul edilmedi.

- **Kaynak:** Exact V320 ve SHA korumalı G01 adayı. Mevcut Taş Devi (orta koridor), Zincir Kıran (ön/arka yan koridor), iki takım ve 740×360/800×360. Savaş başlatıldı, aktörler bir defa yerleştirildi; yürüyüş/konumlar gerçek 40 ms motor tick'leriyle ilerledi. Bot devre dışı; tam doğal maç değil.
- **Önde:** zincirli minyonun ayak hattı devin altındadır ve atlas gövdesi son çizilir. **Arkada:** ayak hattı devin üzerindedir; dev son çizilir. Doğal arka örtülme korunur. Her vakada yatay konum 29. adımda tam eşitlendi. Aynı X'te ayak hatları arka/orta/ön ≈ 101,23 / 152,48 / 203,74 CSS px; dev boyut metriği iki sürüm ve takımlarda 87,18 px. Dev küçülmedi ve fizik değişmedi.
- Her 8 senaryoda 85 kare; 680 eş satırda ayak taban çizim sırası, gerçek Canvas çizim yolları, HP/X, savaş RNG, vuruş sayısı, can/yön, portal ve gövde merkez/ölçek aynı. Dört seçili G01 aday ekranı iki çözünürlük açısından gözle denetlendi. İlk iki test, eksik Canvas renderer hook'u nedeniyle RED; test düzeltilip gerçek skin2D ve atlas çizimleri yakalandı. Oyun hatası olarak sayılmadı.
- Yeniden üretim: `CHROMIUM=/path/to/chromium python g03-verify.py v320.html g03-v320`; aynı komutu G01 HTML ve `g03-after` için çalıştır; `python g03-compare.py g03-v320 g03-after`. Koşuları seri başlat.
- **Açık kalan:** Kullanıcı daha belirli farklı dev/karakter veya yoğun savaşta görünmezlik bildirirse o vaka yeniden kurulmalı. Tam örtülen arka minyonun okunurluğu ayrı görsel sorun; öne çizilerek düzeltilmemeli.

[Özel Drive görseli](https://drive.google.com/file/d/18ROR3huNxXJkWhNJoqW0fZnY_0izL4Gq/view?usp=drivesdk) SHA256 `b6b629c7ddd68a9acbed2d004c3efcf756a5fe8dfeeab373fda7355509c8c3e5`.
