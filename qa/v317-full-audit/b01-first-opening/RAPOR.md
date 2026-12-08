# V317 B01 | İlk maç açılışında siyah ekran kontrolü

- Dal: recovery/v317-full-audit. Giriş fa389b022bc3fce9b54e2364108ef977b34796f4, tam aday SHA256 0dde31cb378ed2854b4117b7c0f2b1490bbdc8c30cfd96a86f2b07e25b8d2bce.
- Yeni Chromium bağlamında misafir girişi, ana menüden Yankı İstilası ve Savaşa Başla düğmesi. Test gerçek istemci menüsünden başlatıldı; canlı ağ istekleri kapalı. Saha ve savaş HUD'u açıldı.
- 740×360: 137 kare, en yüksek siyaha yakın piksel payı %1.56. 800×360: 135 kare, %1.53. Eşik: küçültülmüş görüntüde RGB kanallarının tümü 16'dan düşük pikseller ekranın %90'ından fazla. İki koşuda da bu eşiği geçen kare yok.
- Birbirini izleyen kaydedilmiş kareler arasında en büyük boşluk 344.71 ve 378.53 ms. Bu ölçüm 30/60 FPS testi değildir; boşluğun içinde kaydedilmemiş kısa geçişi dışlamaz. Eski M06 kayıtları boyut/DPR değişimiydi; buradaki test ilk açılıştır.
- İlk deneme görünmeyen eski DOM menüsünü beklediği için maça girmedi (first-menu-probe.log); bu RED test seçici hatası. Son koşuda ekrandaki aktif ana menü kullanıldı. Oyun koduna yama yapılmadı.
- ILK-MAC.webp: menü ve sahadan gerçek Chromium kareleri. Gerçek Android, diğer modlar ve kare süreleri açık. Canlı, Play ve ana dal değişmedi.
