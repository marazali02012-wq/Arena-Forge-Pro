# H02: Onaylı Arena pesinde tek mağlubiyet kaydı

Kök neden: Çevrim içi pes zamanı yerel ödülsüz bitiş yoluna giriyor; normal kayıp istatistiği bu aşamada atlanıyor. Yetkili mevcut kupa makbuzu ana üs ve kupa kayıtlarını güncelliyor ama `af328` maç geçmişi ile mağlubiyet sayacına dokunmuyordu.

Yalnız sunucunun onayladığı ve devreye alınmış, tekil Arena kupa makbuzunda savaş istatistiğine bir mağlubiyet ve geçmişe bir yenilgi ekleniyor. Kupa, makbuz anahtarı, sayaç ve geçmiş tek kayıt işleminde yazılıyor; kayıt reddinde önceki değerler geri geliyor. Haftalık/günlük görev, kredi, XP ve diğer modlar değişmedi. Kupa otoritesi kapalı/ödülsüz makbuz yolu bu yamanın kapsamı dışında.

- Yerel birim testleri: stokta beklenen iki RED (sayaç yerinde kalıyor); adayda 4/4. Çift makbuz aynı maçı tekrar saymıyor, kayıt reddi geri alınıp sonraki denemede tek kayıt, yanlış oda/işlenmemiş makbuz yazmıyor, Bayrak makbuzu değişmiyor.
- Yerel iki Chromium oturumu 740×360/800×360, ayrı tarayıcı profilleri, tam loopback WebSocket sunucu adayı, deneme hesapları ve sahte SQL. Aynı odaya ve koltuğa dönüş; mevcut çıkış düğmesinden pes. Koltuk 2: kupa 100 → 80, mağlubiyet 0 → 1, kaydedilen geçmişte bir yenilgi ve −20 kupa. Kredi 250 ve günlük/haftalık sayaç değişmedi. Koltuk 1: 100 → 125, bir zafer; toplam tek sunucu kupa isteği.
- [Gerçek Son savaşlar ekranı](GECMIS.webp) · [Ölçüm](SONUC.json). Tam doğal süre, fiziksel Android, gerçek SQL ve canlı sunucu doğrulaması açık. Oyun Play'e gönderilmedi.

Girdi SHA256 `76f12576e9a98ad276d4dd9222a79705113564c778b3e72c7c51adb5c4153bb3`. Çıktı `256c06a6432622f8907e89c71876974b161c770eae0b22eb26a2b2bcee98350e`. Geri dönüş: bu son yamayı atla. Tekrar: `python apply.py GIRDI.html candidate.html`, `node test-receipt.cjs candidate.html`; önceki H02 koşusuyla aynı yerel sunucu ve `QA_VARIANT=fixed CHROMIUM=… python verify.py candidate.html`.
