# H03 — Minyon üstünde yalnız gerçek hasar
Kullanıcı kapsamı: “Hasar kalsın.” f013ec09 test tabanı, minyon durum metniyle beraber hasar sayısını da kesiyordu. Yakın vuruş ve genel birim hasarı, daha önce hesaplanan gerçek can kaybını tekrar gösterir. İkinci oyuncu için yalnız kısa ömürlü görsel kayıt taşınır, darbe tekrar hesaplanmaz. Mevcut yığılma sınırı ve konumlandırma korunur. İsim, enerji, durum ve iyileştirme yazıları kapalı; portal ve can arayüzü aynen bırakıldı.
- RED: iki yerel istemcide 18 minyon isabet aldığı halde saha içi hasar gösterim talebi 0/0.
- GREEN: gerçek maç başlangıcı ve iki kart sürükleme (yerel WS, Chromium 740×360 / 800×360; yalnız test enerjisi hazırlandı), üç koridorda 18 İskelet Kalkanlı; 91/91 saha içi gösterim talebi, ikinci ekranda 91 ayrı kimlik. Yoğunluk sınırlaması nedeniyle bu sayım ekrana basılan 91 eşzamanlı etiket anlamına gelmez. Yasaklı durum metinleri yok; iki görüntüde hasar, can çubukları ve portal görüldü.
- Kontrollü Kılıçlı Asker ve Orman Okçusu testlerinde ilk pozitif isabet 72 can kaybı ve −72 metni verdi. Testler fiziksel Android veya canlı sunucu değildir.
- Taban SHA256: 88b03a5daf2b6c41b0e3866c5d7eddec6d01b0ee53d4b7438b966122d81a7008
- Aday SHA256: 3372dcc00371e69e7cbd6e9fd5d6f1897f49c08b8e95ede130b7fa5943bda3f8
- Tekrar: apply.py taban.html aday.html; QA_SHA olarak adayın hash'iyle verify.py (önceki H03 yerel WS QA bootstrap). Kaynak dönüşü apply.py içinde bayt bayt doğrulanır. Geri dönüş: f013ec09 tabanı. Yayımlama yok.
