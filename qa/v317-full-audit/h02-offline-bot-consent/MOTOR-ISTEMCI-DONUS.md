# V317 Arena 1v1 · Savaşı yürüten oyuncunun bağlantısı

- Aday HTML SHA256 `56fc91b8d440702c63b22076376bf91df7a243ccd5f9402e74e405e84d2af886`; yerel WebSocket sunucu SHA256 `6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a`. İki bağımsız Chromium istemcisi: 740×360 ve 800×360; yerel test hesapları ve taklit Supabase yazımı.
- Bu kez **maç motorunu çalıştıran 1. koltuğun** bağlantısı, iki portal hasar aldıktan sonra (37.690 / 34.149) kapatıldı. Birinci koltuk `close:4001 → open → rejoin_ok`, ikinci koltuk `peer_reconnecting → peer_rejoined` aldı. İkisi aynı oda ve koltukta kaldı, 1. koltuğun motor yetkisi korundu, bot girmedi. Dönüşte iki ekranda savaş ve sayaç (yaklaşık 02:47) görüldü.
- İki taraf kart sürükledi; maç 40,13 saniyede portal yıkımıyla normal bitti. 1. koltuk Zafer (+25 kupa, +375 kredi), 2. koltuk Kaybettin (−20 kupa, +115 kredi). İki sonuç ekranı görsel denetlendi. Her profilde bir sonuç kaydı, test ödeme çağrısı toplam bir ve sayfa hatası yok.
- Kısa kopmada her iki koltuk ayrı ayrı sınandı; [önceki 2. koltuk sonucu](YENIDEN-BAGLANTI.md). Bu testte tarayıcı kapatılmadı; uzun kesinti, gerçek Android ve canlı sunucu açık. Oyun, AAB, canlı ve Play değişmedi.

[Çalıştırılan test](verify-reconnect-host.py) yerel H02 sunucusu ve `CHROMIUM` ile çalışır.
