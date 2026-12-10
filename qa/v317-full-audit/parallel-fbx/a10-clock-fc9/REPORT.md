# A10 Kırık Saat Efendisi — sahte onay efekti
V320 tabanlı geliştirme adayında saf görsel onarım: fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb → c5e7b1e7cba03f2d9f7a54f90b1743d698e1c3e22ce45d322c8ee7a5305cf9c8.

Doğal yetenek hazırlığı sırasında asıl hedef başka koridora ayrıldığında gerçek alan ve hedef işareti oluşmuyordu fakat #18 mor onay efekti görünüyordu. Önceki 4249242a40ce36c6fb99a7c7a44ad3dfb3549156 commitindeki overlay-patch.py yalnız başarılı gerçek alan kaydı olan A10 impact çizimini onaylar. Kart, hasar, mana, hedef, animasyon verisi, görseller ve ağ/oyun durumu şeması değişmedi.

Gerçek yerel misafir Canvas savaşında her adayda 2 çözünürlük (740x360/800x360), 2 yön, 3 koridor, 5 vaka; eşleşen 60/60 ve 9300/9300 oyun adımı. Gerçek alan olmayan 12 vakada 480 yanlış #18 çizimi → 0. Başarılı alan, bağışık hedef + uygun ikinci hedef, alan sonrası ayrılma ve sonradan bağışıklık kontrollerindeki 1920 doğru #18 çizimi ve diğer tüm ölçülmüş alanlar birebir. 2.6 sn alan, tekrar etmeyen 0.52 sn sersemletme, 0.38 sn tazelenen yavaşlatma, geçerli eski yavaşlamanın doğal bitmesi ve HP eşliği korundu. Kaynak arşivin 40 Interact değeri eşleşir; bu, doğrudan FBX iskeleti veya yeni sanat kabulü değildir.

Görsel ajanı pre-depart 740/800, positive 740, immune 800 eski/yeni gerçek kareleri bağımsız inceledi ve bu dar kapsamı onayladı. Fiziksel cihaz, gerçek online, yayın veya ana geliştirme dalı kabulü değildir.

Çalıştırma: mevcut a10-clock-gate/overlay-patch.py ile tam kaynak SHA vererek aday oluşturulur; run.py ve battle-fixture.js yalnız test gözlemi ekler. Daha sonra a10-clock-gate/verify.py her iz için ve paired.py BEFORE AFTER çalıştırılır. Geri dönüş: bu izole yamayı uygulamamak veya önceki kesin fc9… adayı kullanmak; canlıya dokunulmadı.
