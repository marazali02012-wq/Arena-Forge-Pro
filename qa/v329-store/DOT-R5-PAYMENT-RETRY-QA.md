# V329 R5 otomatik yeniden deneme — Android/Play testi bekliyor

Ödeme entegrasyonu tabanı: `75c5a55cf77811c1a169af9b56dae567dda73d151842b2eaa7ae59ca9f3e8c96` (önceki QA `c75d48b`).
Zamanlama adayı SHA-256: `2e71e3a4269e97c6e604fe92ddb2cb3dfe6a1de7b6a1234bda6cf9234ccf1cb9`.

Ağ hatası, bekleyen ödeme veya sunucu sonlandırması için ön planda 10/30/90/300 saniyelik en fazla dört zamanlı deneme. Zamanlı tur yalnız aynı hesaptaki geçici makbuzları işler. Kapalı satış, gizli ekran, hesap değişimi, kalıcı hata ve bozuk depolama koşullarında zamanlayıcı yeni doğrulama yapmaz. Makbuz saklanır. Başarıda zamanlayıcı durur. Geri dönüş: değişmeden saklanan önceki SHA üzerindeki R5 ödeme adayı.

- Taklit saatle RED 2/13, GREEN 13/13; önceki 510/510 yerel VM kontrolü de geçti. Önceki testlerin yalnızca yeni fonksiyon imzasını bulan başlangıç işareti değişti; doğrulama koşulları aynı.
- Chromium 740×360 / 800×360 sezon görseli ve kapalı 99,99 TL düğmesi doğrulandı. Satış kapalı kilidi 240 kontrolde sıfır ağ, köprü, yazma ve profil değişikliği. Öne çıkan/gelişim çekimlerinde piksel farkı yok.
- Gerçek Android, Google Play ödemesi, iade ve sunucu teslimi yapılmadı. İzole test sunucusu ve Play lisans hesabıyla doğrulanmadan açılmaz. V328 Alpha, canlı altyapı, Play ve fiyatlar değiştirilmedi. Drive kopyası doğrulanmadı.
