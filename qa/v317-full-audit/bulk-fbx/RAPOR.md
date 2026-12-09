# Arena Forge V317 · V310 FBX hazırlıklarının toplu aktarımı

Eski test oyunu veya hasar kuralları birleştirilmedi. Kaynak: 228d032538938460a4bc9d321f2f8081afe55c32, qa/v310 M01–M59. 59 kart tek manifestte. Paket, önceki M03 normal atış adayının üstüne tek işlemle uygulanır. Sonradan iptal edilen ayrı M01 GIF/havada vuruş denemesi bu pakette yok; M01'in önceki Sword_Regular_C normal atış verisi kullanılır.

- Gövde/kol verisi olan kartlar arşivdeki gerçek bilek örneklerini kendi karakterine bağlıyor. Beş kart mevcut WebP FBX hareket atlasını kullanıyor: Sıçrayan Koçbaşı, Alize, Bulut Dalgıcı, Toprak Yarıcı, Gölge Suikastçı. Orman Okçusu’nun normal atışı önceki ayrı doğrulamadan aynen kalır; bu işlem Okçu'ya yeni özel veya yürüyüş eklemez.
- Arşivdeki yalnız efekt/nesne için hazırlanmış veya farklı şemaya ihtiyaç duyan kartlar manifestte ayrıldı, **oynatılıyor sayılmadı**. Çok darbeli özel hareketlerin her alt vuruşu, kesiliş, karşı hamle, hasar ve ölüm kanalları kapsanmış değildir.
- Kapsam: 740×360 ve 800×360, iki takım, tarayıcı Canvas. Toplu 59 kimlik taraması kontrollü görsel fazları sınar, doğal 59 maç değildir. Gerçek motor karşılaştırması her boyutta 6 eşli karşılaşma, toplam 1200 adım; ölçülen isabet, can, pozisyon ve özel durum birebir. Fiziksel Android, gerçek GPU, online, FPS ve Play kapalı.
- Varlık boyutu: özel atlaslar gömülü ve gerektiğinde açılır, yeni 3D/WebGL kütüphanesi eklenmez. Tüm sanat çizimleri 2D; canlıya veya ana dala dağıtım yok.

Kurulum: `python apply.py ONCEKI_M03_ADAY.html TOPLU_ADAY.html archive`. `pack.json` derlenmiş katalog; `pack.py` orijinal V310 dizininden üretir. Depodaki `archive/` içindeki beş dosya zaten mevcut GitHub varlıklarının birebir kopyasıdır. Test: `CHROMIUM=... EXPECT_BULK=0 python verify.py TABAN before`, `CHROMIUM=... python verify.py ADAY after`, `python compare.py before/checks.json after/checks.json`. Geri dönüş: tek toplu yamayı uygulama, SHA256'sı kayıtlı M03 adayını kullan.

## Doğrulanan sonuç
Tam HTML: `d5e826e145796714862e0394daa26ca689d5ac7ef312982ac590869685f4be52`. Her boyutta 40 yeni çizim yolu gerçekten seçildi. Önceki Okçu ile 41/59 kartta pakete bağlı en az bir hareket var. Kalan 18 aktifleştirilmedi. RED tabanda 0 yeni yol; yalnız hazır poz, sersemleme ve boş duruşta yeni çizim yok. Seçili [gerçek Canvas kareleri](GORSEL.webp) ve [sayısal sonuçlar](SONUC.json) ayrı. Önceden onaylı Okçu yolu yeni 40'ın sayacına dâhil edilmedi.

Canvas uzuv cache'i her karede en çok bir yeni bölme yapar. Küçük parçalar kendi sınırına kırpılır; aynı kaynak gövde tekrar kullanılır. Bu bir fiziksel cihaz performans ölçümü değildir.
