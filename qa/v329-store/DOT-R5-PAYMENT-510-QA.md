# V329 R5 ödeme QA

R5 giriş SHA-256: `7e65e8972f3f802efdb48b153cd555787a94f6d34519a3ed97c17524da4d76e4`.
Aday SHA-256: `75c5a55cf77811c1a169af9b56dae567dda73d151842b2eaa7ae59ca9f3e8c96`.
Dört makbuz/kuyruk yamasının kaynak zinciri doğrulandı: d97c46f, 13e301e, 3cfdf15, 952f1a8 (devir raporu 47a69d8). Yalnız ödeme JS'i değişti. HTML dışı, katalog, fiyatlar, ekonomi ve görsel kodu korunuyor. Özel kaynak yamasının ileri ve ters uygulaması birebir doğrulandı.

- 75 makbuz, 70 hesap/SKU, 75 kayıt koruması ve 240 satış kilidi kontrolü geçti. Eşzamanlı yeni makbuz için bağımsız 50 kontrol: önce 10 geçti / 40 kaldı; sonra 50/50. Toplam 510/510 yerel VM. Satış kapalıyken ağ/yerel köprü çağrısı, yazma ve profil değişikliği yok.
- Chromium 740×360 ve 800×360: sezon Premium fiyatı 99,99 TL taslak, düğme kapalı; kredi satın alma etiketi yok. Ödül kredileri aynen duruyor.
- Otomatik zamanlanmış yeniden deneme, Android Play lisans testi, iade ve test sunucusunda teslim henüz doğrulanmadı. Satış kapalı. V328 Alpha, canlı, Play ve ekonomi değiştirilmedi.
