# A12 Kapı Ustası — tam dokulu QA kabulü

8,5/10 yeterlilik eşiği kapsamında ayrı QA adayı. Görsel puan öznel; dört kareli yürüyüş ve hasar tepkisinin kaydırılmış duruş olması kabul edilen küçük kusurlardır. Bağımsız el/çekiç ve kalkan kilidi piksel ölçümü yapılmadı.
- A11 girdi SHA256: a262d3ed7ff3b78cc4595ddd8bdb6f4e5bd7c21aa799358d9ea951cf7d58dfd2.
- A12 çıktı SHA256: cb4dcd8010ebca2795aa4ef6e18a79b9c5a8a3981a20fc1d2d1feed7914781b8. İkinci üretim cmp bayt eş, ters yama geri dönüşü exact.
- Atlas: 20 kare, RGBA, minimum 32 px kenar boşluğu; tüm karelerde tek bağlı silüet. Atlas SHA256: a023afa74715026a4e2b9385fc4858346bebb238f2cb65088628c69e3216d2f8. Manifest: 756afbaecbafc18a0d8f2d0e12911710cd04068c165961b8cc01b4839b0ed490.
- Tam dokulu Canvas A/B: dost üst portal onarımı 29, rakip alt dost kalkanı 29, rakip orta normal/yürüyüş 176, dost alt portal ölüm 66. Toplam 300/300 mekanik adım eş; portal 34819→35930 (+1111 ölçeklenmiş oyun HP), hedef kalkanı +17, normal 18+18 HP, mezar oluşumu ve temizlenmesi eş. İki destek senaryosunda gerçek başarı kaydıyla kare 14 çizildi. Görsel alanlar mekanik eşlik karşılaştırması dışında.
- İlk tam bot denemesi 42 oyun saniyesinde araç zaman aşımına uğradı; nihai kabul sayılmadı. Tekrar denemesi: 50,1 oyun saniyesinde zafer, 10 geçerli kart komutu, 1 A12, 363 çizim kaydı, beş animasyon durumu, JS/motor hatası 0, test çıkış kodu 0. Çevrimdışı Canvas, kontrollü başlangıç eli, test gözlem kancaları ve depolama shim'i.
- R1.2 ASSET-GATE, mevcut yürüyüş fazı, gerçek isabet/onarım kaydı, A/B ve geri dönüş uygulandı. Bağımsız INERTIAL-BLEND uygulanmadı. Mekanik kurallar değişmedi.
- Özel Drive Faz 28 / 04: A12_Nihai_QA.zip, 6.966.864 bayt, SHA256 e93b38e6e508e886a88357ec4db6b5349ecc952ab1a6ff9f71dc689bfb6a8ad1. ZIP CRC ve Drive metadata doğrulandı.
- Kurulum: python build.py A11.html A12_Atlas.png manifest.json A12.html. Girdi/çıktı özetlerini doğrula. Fiziksel Android, WebGL, canlı PvP ve tüm takım/koridor kombinasyonları açık. Üretim HTML, ortak entegrasyon, ana dal, Play ve canlı değiştirilmedi. Sıradaki A13 İskelet Savaşçı.
