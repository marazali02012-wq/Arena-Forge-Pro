# V317 son paket · Doğal Kupa Savaşı ve kalabalık üst koridor

Aday: `434630525ae27a1cfd6b39d0d47e31e0a7ad87f7`, HTML SHA256 `062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a`. İki bağımsız Chromium oturumu, 740×360 ve 800×360, yerel WebSocket/PvP sunucusu. Başlangıç kuyruk kimliği ve kupa 100 test kurulumuydu. Enerji, kart çekimi, can, hasar ve sonuç hızlandırılmadı/yazılmadı. Gerçek kart sürüklemeleri, iki oyuncu koltuğu, bot yok, teslim olma yok. Yerel kimlik gerçek Google girişi değildir.

- Üst koridorda eş zamanlı iki takımdan 10 minyon, sahada en fazla 11. Test yaklaşık 42 saniyede portal düşmesiyle bitti.
- Karşılıklı sonuç tek kez işlendi: zafer 100→125, mağlubiyet 100→80. Sonuç bir kez kaydedildi; iki zafer yok.
- Çizim çağrıları 8536 ve 3368 hasar sayısı karesi (tekrarlanan kareler, ayrı vuruş sayısı değil). Can skorları ve süre DOM kutularıyla 0 kesişim; bu, bütün HUD yazılarının veya diğer modların genellenmiş garantisi değildir. Hasar sayılarının dışındaki savaş metni 0.
- [Kalabalık an ve iki sonuç ekranı](MAC.webp), [ölçümler](SONUC.json). Canlı sunucu, fiziksel Android/FPS ve diğer modlar doğrulanmadı. Oyun kodu değiştirilmedi.

Tekrar: yerel Arena sunucusu browser QA runner'ı ile bu dizindeki `verify.py EXACT_ADAY.html`; sonra `python collect.py proof-fixed .`. `monitor.js` yalnız test HTML'ine eklenir.
