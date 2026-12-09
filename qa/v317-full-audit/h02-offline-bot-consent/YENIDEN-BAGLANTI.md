# V317 bot onayı adayı · Arena 1v1 bağlantı kopması ve dönüşü

- HTML SHA256: `56fc91b8d440702c63b22076376bf91df7a243ccd5f9402e74e405e84d2af886`. Yerel sunucu adayı SHA256: `6bcada581d0643832da9baee62bd5eabd19d635daf9576f8753b4cb1b47ba23a`. 740×360 ve 800×360 bağımsız Chromium istemcileri, gerçek yerel WebSocket. Hesap ve Supabase yazımı test karşılığı.
- İki ayrı maçta ikinci koltuğun WebSocket bağlantısı kapatıldı: ilk minyon çıktıktan hemen sonra ve ikinci maçta iki portal da hasar aldıktan sonra (36.579 / 32.643 canlılık). Her seferinde diğer istemci `peer_reconnecting → peer_rejoined`, dönen istemci `close:4001 → open → rejoin_ok` aldı. Oda ve koltuklar korundu, bot girmedi.
- Hasar sonrası dönüşte sayaç 02:46; iki boyuttaki dönüş karelerinde canlı savaş var. Dönen oyuncu tekrar kart sürükledi. Yaklaşık 44 saniyelik ikinci maçın sonu doğal portal yıkımı: 1. koltuk Zafer (+25 kupa; +375 kredi), 2. koltuk Kaybettin (−20 kupa; +115 kredi). İki maçta da tarayıcı hatası yok; maç başına her profilde bir sonuç kaydı ve tek test ödeme çağrısı.
- Bu testte yalnız 2. koltuğun kısa kesintisi sınandı. 1. koltuk (motoru çalıştıran oyuncu), uzun kopma, canlı sunucu ve fiziksel Android açık. AAB, canlı sunucu ve Play değişmedi.

[Yeniden çalıştırma betiği](verify-reconnect-mid.py): aday HTML yolunu ilk argüman, Chromium ikili yolunu `CHROMIUM` olarak ver. Betik yalnız 127.0.0.1:27861 üzerindeki H02 test sunucusuna bağlanır; canlı kimlikle çalıştırma.
