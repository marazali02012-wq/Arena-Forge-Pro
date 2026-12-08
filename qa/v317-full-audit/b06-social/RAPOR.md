# V317 B06 | Sosyal panel: iki istemci ve kesinti

- Dal: recovery/v317-full-audit; önceki baş d42cfd3809da83008ce76cca3ab3d118cb94dacf. Aday SHA256: result.json.
- Gerçek AFP_SOCIAL_V1 istemci modülü ve ana ekran sosyal düğmesi, 740×360 ve 800×360 iki ayrı Chromium bağlamında çalıştırıldı. İki deneme hesabı ve RPC cevapları benzetilmiş; gerçek sunucu ve telefon kullanılmadı.
- 8/8: arkadaş koduyla istek, diğer istemcide kabul, özel mesaj gönderip alma, genel sohbet gönderip alma ve özel metnin genel sohbette görünmemesi, bağlantı kesintisinde gönderilmemiş metnin korunması, yeniden denemede bir gönderim.
- Bu akışlarda düzeltme gerektiren hata çıkmadı. Oyun kodu, görseller, canlı ve Play değiştirilmedi.
- Açık: mevcut depo şeması ve istemcinin olağan hata akışları (davet reddi, arkadaş kaldırma, engel sonrası arayüz, servis kullanılamazken bildirim). Gerçek iki istemci ve canlı RPC kabulü ayrı.
