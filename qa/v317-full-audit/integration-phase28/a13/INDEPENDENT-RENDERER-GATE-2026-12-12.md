# A13 bağımsız yeniden denetim — 12.12.2026

Durum: kontrollü çizici ve arşiv doğrulaması GREEN; tam oyun / entegrasyon AÇIK.

Kaynak HEAD 5c4fc2c48149354f3ed422ecd28ed96e095479a1. V3 budama tabanı kabul edilmedi. Yedekleri koruyan f37c (f37c504f4733d335ab184c1e402f270c23a20219838debbd1017c8d340ec3d09) ve bffb (bffb8a2f5f9c1431c1a8a2489cd9766e9756a244a6fb255fffd2662fe262f102) ayrı adaydır.

## Bu oturumda gerçek bağımsız doğrulama
- Drive'dan A13_Nihai_QA.zip ve dört f37c/bffb kanıt ZIP'i indirildi, ZIP CRC kontrolleri geçti. Donor ZIP SHA256 1b2f1206f07d842bc15911d5d88f6adb88513b00709fce01010c306110bcd018. Draw.js Git blob f649ae9ccd7a250196b331eb997746ce6b02e6c6, atlas SHA256 ed52abf088a31b5ad4af873169c5276937e2099157bf06637bd4a61f368f0bf3, manifest SHA256 c3f2e7b9f687a5693db15e81e5f9264dfefc3cbe6788f62708e60045b2f5e613.
- Pillow gerçek alfa sınırları 16/16 manifest ile eşit; 1024×1024 WebP.
- Linux gerçek Chromium Canvas; motor bağımlılıkları stub olan **izole çizici**, tam oyun değil. 740×360 ve 800×360, dost/rakip, 16 kare: 64/64. Her boyutta 32 kare. Piksel sayısı 941–1131, tüm karelerde örnek zemin pikseli y=159 (çizim tabanı y=160, px=50). Yön, frame seçimi, boş olmayan çizim, transform ve alpha geri yüklenmesi geçti; ölüm/ghost/boss çizici çıkışları geçti. İlk test hasar örnekleme sınırında fixture hatası verdi; zaman örneği 60 ms dilimin iç kısmına alındı, ürün kodu değiştirilmeden yeniden test GREEN. 2/2 soğuk çizici çağrısı false, vis değişmedi; decode sonrası 1024×1024, JS hatası 0. Bu, motorun gerçek fallback yolunun yeni testi değildir.
- Arşivlerden bağımsız piksel yeniden karşılaştırması: cold-fallback dört 136×151 A/B actor PNG'nin RGBA dizisi eşit (740 dost normal/portal, 800 rakip normal/portal). Grave alpha PNG A0/B RGBA 2/2 eşit, 520 ve 482 alfa destek pikseli. Bunlar önceden kaydedilmiş doğal çizici çıktılarının yeniden okunması, yeni gerçek savaş çalıştırması değil.
- A13 atlas önizlemesinde iskelet, kılıç, kalkan ayrımı anlaşılır; dört kareli yürüyüş/hurt sınırlı, kesin akıcılık veya 9/10 iddia edilmez.

## Açık engel
Exact bffb/f37c tam HTML bu oturumda elde edilemedi; özel in-memory zincirin dosya yolları taşınabilir değil. Önceki geniş ekran A/B RED (3029 / 1974 fark pikseli) kapanmadı; izole mezar GREEN bu sonucu geçersiz kılmaz. Doğal dost/rakip üçlü savaş, tüm koridorlar, WebGL/context-loss, fiziksel Android ve yayın açık. A14 düşük okunurluk RED; A13 entegrasyon kabulü değildir. Ürün HTML, ana/ortak dal, canlı servis ve Play değişmedi.

Yeni izole test çıktısı SHA256 a078932d2ded53919035882ed85e8b5cec250b155ef5b42d221880400526891d; test script SHA256 397cdfa721f100ba61f4749facc09c66340e401767111155e7e1fc28f38a7717. Test dosyası ve JSON yerel kanıt paketinde; bu commit yalnız QA kaydıdır.
