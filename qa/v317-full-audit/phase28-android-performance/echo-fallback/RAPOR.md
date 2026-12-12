# Faz 28 · Yankı dalga paneli legacy CSS fallback adayı

Yalnız `#af203Choice` kuralına `top:0;right:0;bottom:0;left:0;` eklendi. `inset:0` sonunda kaldığı için modern CSS mevcut davranışla eşdeğer; eski parser bu tek kısaltmayı yok saysa fiziksel kenarları uygular. Giriş paneli, HUD, overlay z-index, kurallar, saat, hasar/ödül ve sürüm/paket dosyaları değişmedi. Exact stock SHA d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b → özel aday SHA a23149d8e822ea215cb417c1a367172c2a1a9997b4a986532c854b800307ad6c. Kaynak testi 4/4: tek özgün selector, yalnız 30 bayt ek, ters SHA ve yabancı/değiştirilmiş girdiyi reddetme. Ters dönüş: `python apply.py --reverse ADAY.html ORIJINAL.html`; aynı dosyaya yazmaz.

Önceki 80e51c0 masaüstü teşhisi dalga panelini UI-only fixture ile açmıştı. WebView83'ü çalıştırmadı. Bu adayın yeni deneyi doğal dalga üzerinden aynı modali açmayı hedefler. Modern masaüstünde yalnız bir CSS özelliğinin yokluğu, kuralı parsera vermeden önce `inset:0;` çıkarılarak taklit edilir. CSSOM'dan shorthand silmek tek başına doğru paired test değildir: browser shorthand/longhand'i aynı özellikler saydığı için fallback'i de silebilir. Aday ve stok aynı duraklatılmış sahnede, aynı viewport ve DPR ile kıyaslanır. `verify.py` test-only yerel misafir seviyelerini 20 yapar; düşman/hasar/spawn/saat zorlanmaz. 740 doğal dalga, 800 aynı duraklatılmış dalga üstünde geometri. Native Android/gerçek WebView83/C55 ve tam maç açık.

Android araç düzeltmesi: Tarihsel ayrı QA klasöründe Android 36 platformu ve Build Tools var. Bu çalışmada aktif/konfigüre SDK, ADB/emülatör platform-tools veya KVM yok; APK/AAB oluşturma, test ve yayın yapılmadı.

## Sonuç: aday masaüstü kapısını geçti

Gerçek 740×360 Yankı birinci dalga, 7 kart sürükleme ve 28,49 saniyede normal motor koşuluyla temizlendi. Duraklatılan aynı dalgada 740 ve 800, dört CSS kombinasyonu: 8/8 ölçüm ve 8 kare gözle incelendi; sayfa hatası 0. Desteksiz stokta panel iki boyutta 724×141 ve 1/4 köşeyi kaplıyor, `DEVAM ET` Y 75 px. Aday 740×360 / 800×360 ve 4/4 köşe, düğme Y 184,5 px. Modern stok/aday düğme kutuları aynı. Daha da güçlü kontrol: modern stok referansına göre hem modern hem de kısaltmasız adayın iki boyutta RGB piksel farkı 0 (4/4 tam kare karşılaştırması). Bu sonuç fiziksel Android değil.

Kısaltmasız adayda gerçek `DEVAM ET` tıklaması 1/4'ten 2/4'e geçti; dost portal 38.894 HP ve mevcut 4 birim korundu. Eski WebView cihazında doğal maç ve Android acceptance bekliyor; tam maç/ödül doğrulaması iddiası yok. Ortak oyun değiştirilmedi.

Kaynak testi: `PHASE28_HTML=/private/original.html python -m unittest -v test_apply`. Tarayıcı: `CHROMIUM=/path/to/chrome-headless-shell python verify.py /private/original.html /private/proof`. PNG'ler özel arşivde; GitHub yalnız dönüştürücü, koşucu, rapor ve sayısal kanıtı taşır.
