# A10 #18 aday – kaynak doğrulandı, tarayıcı henüz bekliyor

Stok RED aynen duruyor: 60 gerçek koşuda mekanik/alan geçti fakat şerit değişince eski mor temas 740/800 görüntüde yanlış. Buna ait orijinal stok raporu, ham iz, görüntüler ve olumsuz kaynak kanıtı değişmedi.

- Examined exact stock SHA 6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930; source candidate f7183f309a8829bf29589a2f11ac91ed065c3bdd21ce36ce48d01e39b5b73714.
- Gerçek alan listesine başarıyla eklendiğinde yalnız o yetenek bağlamına geçici onay verilir. Genel atlas sarmalayıcıya yalnız A10 + #18 + impact + geçerli alan onayı yoksa filtre eklenir. Önceki saat/geçerli sersem/yavaşlama, bağışık birimin yanındaki gerçek hedef, ayrılmış birimde süresi olan eski yavaşlama ve diğer atlaslar aynı. Tam dolu alan kapasitesi (8), iptal ve eski şerit reddi, geçersiz parlamayı yaratmaz. Yeni yapı/çizim/efekt/damage mantığı yok.
- Üç benzersiz kaynak eşlemesi tersinden tam geri alınır. Stok ve adayın 1.015 image URI oluşumu bayt düzeyinde aynı (tüm mevcut çizimler). Test oyun kaynaklarına yazmaz.
- Sekiz tam SHA kontrol edilmiş izole, taklit edilmiş dünya senaryosunda, alan/HP/gerçek hedef durumu/işaretler/diğer efekt olayları birebir; yalnız alan yokken #18 kaldırıldı. Bu, gerçek aday tarayıcı veya görsel kabul değildir.
- Sıra: aynen 740/800 gerçek eşli tarayıcı ve Visual bağımsız gözle kontrol. Hazırlıkla uzaklaşan hedef, geçerli alan + bağışık hedefin yanında gerçek hedef, alandan sonra çıkış/bağışıklık ayrı kanıtlanmalı. Aday ana dala alınmadı ve yayın değildir.

Tekrar: overlay-patch.py STOCK.html TRIAL.html FULL_SHA; node overlay-candidate-test.cjs STOCK.html TRIAL.html.
