# Taş Devi 2.5D yürüyüş adayı V4

Bu çalışma kullanıcının yeni 2.5D gövdesinde, oyun dalına alınmamış ayrı çizim denemesidir. V316'nin altın-mavi olmayan mevcut gövdesini ve yayımdaki oyunu değiştirmez. Kaynak SHA256 `3fb6fbb131adf8131d3f8d48954d1ce644e1a881bcc9df770c7a48a5eaffc57f`, V4 `1a5ede32990b8a792b857108c231cc2aecbf309ab82e62a3b303ba8663c0591c`.

- V3 ilk tarafta adım ritmini değiştiremedi. Geç yüklenen yeni çizim, önceden hazırlanmış eski iskeletin adım uzunluğunu kullanıyordu. V4, çizim ilk kez gerçekten değişince yalnız yürüyüşün mesafe önbelleğini tazeliyor; saldırı zamanı, hedef, hasar veya hız değişmiyor.
- Zemin teması için taban örnekleri bir kez hazırlanıyor. Yürürken destek ayağından hesaplanan küçük, yumuşak yükseklik düzeltmesi var. Dövüş ve darbe tepkisinde bu düzeltme sönüyor. Aynı yürüyüş hızıyla daha uzun adım alıyor.
- Gerçek motor iki takımda 91'er adım, 740/800. Adım ritmi 3.24→2.75 / 3.50→2.97 adım/sn. Ortalama mutlak taban sapması 1.23→.82 / 1.20→.86 px. En kötü kısa yukarı boşluk yaklaşık 2.3→3.2 px; bu nedenle kusursuz/final denmedi. [Ölçüm](YURUYUS-V4-SONUC.json).
- 113 eşli savaş adımında yürüyüş konumu, HP, isabet, özel Yer Sarsıntısı ve sersemletme/efekt aynı; normal vuruş 2, alınan darbe korunur. [Kareler](YURUYUS-V4-SAHNE.webp), [savaş ölçümü](YURUYUS-V4-SAVAS-SONUC.json).
- Açık: kamera/kadans gözle hareket doğrulaması, seyrek kısa taban yüksekliği, adım-duruş ve dönüşler, Android. Deney üretim zincirine eklenmedi. Geri dönüş: QA yamasını çalıştırma.
- [Oyun görüntüsü, ayağa yakın MP4](Tas-Devi-Yuruyus-Once-Sonra.mp4): 25 kare/s, 100 gerçek motor karesi, 4 sn, iki eşli sahne. Kamera kırpması görseli okunur yapmak için her karede karakterin X'ini izliyor; gerçek oyun hareketi değiştirilmedi. Sol mevcut 2.5D, sağ V4. SHA256 `3edbe0646ba97596850ed2739ce3a8c5c94e7ad29c3a7d5804bc7f3b69bfa85f`.
