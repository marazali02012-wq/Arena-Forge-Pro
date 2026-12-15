# V329 R5 — Sezon Bileti'nde kredi düğmesi kaldırıldı

Kullanıcı 5.000 kredi fiyatının hâlâ görünmesini reddetti. R4 RED: Sezon Bileti ekranında eski kredi satın alma düğmesi hâlâ var. R5, yalnız bu düğmenin render'ını kaldırır. Ücretsiz kredi ödülleri, paket içerik miktarları, geçmiş Premium hakları ve hesap/ödül mekanikleri değişmez. TL taslağı mevcut Premium SKU'dan okunur; kapalı düğme hiçbir işlem tetiklemez. Kaynakta iki satış bayrağı false; V328 Alpha ve canlı değişmedi.

R4 kaynak SHA-256 `4456cd6539ec88785d30b8b02dfaed7b92dcc25580e20c1002e8b28b32db5d02`; R5 aday SHA-256 `7e65e8972f3f802efdb48b153cd555787a94f6d34519a3ed97c17524da4d76e4`. Ters değişim birebir R4.

Gerçek Chromium, 740×360 + 800×360: ana ekrandan Sezon Bileti'ne dokun; başlıkta tek kapalı düğme, 99,99 TL taslak; 5.000 kredi satın alma düğmesi DOM'da yok, 0 hata. Üç diğer mağaza sekmesi kontrolden geçti; dört gelişim paketi Öne Çıkan’da; Premium orada yok. İki boyut öncesi/sonrası görüntü karşılaştırıldı. Fiziksel cihaz, gerçek ödeme veya canlı test yok. Özel kanıt, tam oyun kaynakları ve küçük yama bu public commit'te yer almaz.
