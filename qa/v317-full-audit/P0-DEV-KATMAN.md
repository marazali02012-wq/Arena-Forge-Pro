# P0: devden öndeki yan koridor minyonunun çizim sırası

Kök neden: sahne koridor sırasını dolaşsa da WebGL iskeletleri en sonda topluca Canvas'a birleştiriliyor. Öndeki koridorda doğrudan Canvas atlasıyla çizilen minyon önce ekrana basılırsa, arka koridordaki devin WebGL art'ı sonradan onun üstüne çizilebilir. Bu fizik motoru ve gerçek çarpışma değildir.

ALT3: (1) boy küçültme reddedildi, hedef dışı; (2) ayak işareti yeni yapay çizgiydi ve gerçek ön/arka sırasını onarmadı, RED; (3) yalnız çizimleri çakışan arka WebGL ağır gövde ile ön Canvas atlasının arasına doğru birleştirme noktası eklendi. Diğer koşullarda eski akış aynı. Önde dev varsa arkadaki minyonun doğal olarak örtülmesi korunur; tam saklı arka minyonun okunurluğu başka mesele ve açık.

Geri dönüşlü aday: önce V316 exact HTML `apply-hurt.py` ile `eae36666107bba91d365b809948c539f2516b83edd63303ac71f73f54747c729`, ardından `apply-depth-v2.py` ile `19297ceeee21ca6c5b963c376bf37d8341e3d04a08cfe7ed983141d4aedb2149`. Dev boyu, ayak koordinatı, HP, gerçek hız, menzil, koridor, düşen minyon ve mezar taşı kodu değişmez. Geri dönüş: derinlik yamasını uygulamamak; darbe düzeltmesi ayrı kalır.

Kontrol araçları: `test-depth-v2.cjs`, `test-depth-mirror.cjs`, `verify-layers.py`. SwiftShader yalnız test HTML'inde devreye alındı; üretim fallback korunur. Staged geçiştir, doğal maç veya gerçek fiziksel GPU testi değildir. İlk hareketli fixture aynı diziyi renderer ile paylaşmış, sıralama sonucu test aktörlerini değiştirmişti. Bu deneme RED, fixture bağımsız sabit nesne referanslarıyla yeniden yapıldı. Fiziksel cihaz, yoğun savaş FPS ve diğer dev kartlarının tamamı açık; kamuya yayın yok.

**Sonuç:** 740×360 dost dev ve 800×360 rakip dev; ön/arka × Canvas/WebGL, sekiz eşli kontrollü geçiş. Ön sıradaki atlas minyonu yalnız yatay kesişme çevresinde üste geldi (740: 11 kare, 800: 7 kare). Uzakta ve diğer altı senaryoda sıralama değişmedi. Adım adım iki birimin HP'si, koridor ve dünya X'i ile çizim boyu aynı. [Kareler](DEV-KATMAN-KONTROL.webp) ve [ölçüm](DEV-KATMAN-SONUC.json). Ön gövde artık devin ayağının altında kesilip iç içeymiş gibi görünmüyor; arka gövdenin doğal örtülmesi aynen kalıyor.
