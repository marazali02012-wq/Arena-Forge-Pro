# V317 · Hazır paketin 59 kartta birleşik regresyonu

Uygulama HTML SHA256: `062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a`. `434630525ae27a1cfd6b39d0d47e31e0a7ad87f7` paket adayı, `399d022c9f8b247251d6835fb4f3b351517a4d36` QA üstünden doğrulandı. Bu turda uygulama veya oyun dengesi değişmedi.

- 740×360 mavi ve 800×360 kırmızı yerel Chromium Canvas. Arşivdeki 59 sıra ve güncel 59 kimlik birebir. Beş bağımsız test süiti aynı HTML'yi açtı; 40 ilk hareket/atlas, 7 ek poz, 1 Orman Okçusu, 2 ekipman, 9 yetenek efekti. Örtüşen veya boş kalan kart yok.
- 40+7 çizim yolu kart başına kontrollü savaş fazlarında görünür piksel çizimi çağırdı; Örnek mekanik karşılaşmalar ise ayrı motor adımlarıyla çalıştı. Bunlar 47 kartın her birinde baştan sona doğal maç değildir ve her kartın her özel yeteneğinin eksiksiz elden geçirildiği anlamına gelmez.
- Okçu, ekipman ve 9 efektin çağrıları gerçek motor adımlarında aktiftir; Okçu'nun gerçek atışı çözüldü. 59 tam FBX animasyon seti yoktur. İptal edilen M1 GIF/2.5D denemesi geri getirilmedi. Play, canlı sunucu ve fiziksel Android değişmedi.
- [59 kartın ayrı ayrı matrisi](KARTLAR.md), [sayısal çıktı](SONUC.json). Gerçek maçın kapsamı [ayrı kayıtta](../bulk-natural/RAPOR.md).

Tekrar: bu klasörde `CHROMIUM=... bash run.sh EXACT_ADAY ../bulk-fbx ../bulk-fbx-2 ../bulk-fbx-3 ../bulk-fbx-4 ../archer-fbx`; `python matrix.py SONUC.json`. `run.sh` mevcut beş aday doğrulamasını tekrar kullanır; yeni baştan çizim üretmez.
