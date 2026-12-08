# V317 B05 | Otomatik eşitleme: yeniden bağlantı ve iki istemci

- Dal: recovery/v317-full-audit. Kaynak kayıt: 222f24b0d502d3b97679bea4c0024bd43a61f0b7. Aday SHA: result.json.
- İzole Chromium, 740×360 ve 800×360 ayrı istemciler; aynı deneme hesabı ve ortak benzetilmiş bulut. Adayın gerçek otomatik eşitleme betiği yüklendi; oyun kayıt çağrısı ve veri kontrollü. Canlı trafik veya fiziksel cihaz yok.
- 3/3 geçti: kesintide yükleme yok, yerel ilerleme korunuyor; bağlantı geri geldiğinde 'online' olayı ile yeniden deneme ve kayıt başarılı; ikinci cihazın eski seviyedeki ilerlemesi yeni bulut kaydının üstüne yazmadı ve ikinci cihazın yerel kaydı korunuyor.
- Bu senaryolarda kod değişikliği gerektiren hata çıkmadı. Görsel değişiklik yok. Aynı anda yapılan değişikliklerin birleştirilmesi ve gerçek servis kabulü bu testin kapsamı dışında.
- Açık: canlı Google, fiziksel Android, canlı eşitleme. Sonraki bağımsız iş B06 sohbet, arkadaşlık ve özel mesaj geliştirme dalı denetimi.
