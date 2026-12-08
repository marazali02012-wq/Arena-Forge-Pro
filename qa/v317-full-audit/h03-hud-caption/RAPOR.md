# V317 H03 · Üst koridordaki dev ve statik maç yazısı

Sorun: Geçici olay yazısı değil. 740×360'da 02:52–02:39 boyunca aynı yerde kalan Kupa Savaşı · Çevrim İçi başlığı, Taş Devi geçerken gövdeye çiziliyordu. İlk adayda gövdeyi temsil etmeyen mevcut HUD etiketi yüksekliği kullanıldığı için düzeltme tetiklenmedi; gerçek ayak çıpası ve sprite boyundan üst gövde alanı hesaplandı. Kart, büyü, sayaç, portal veya savaş kurallarına dokunulmadı.

Düzeltme: Yalnız etkin çevrim içi Arena'da, yalnız üst koridordaki büyük birim başlıkla örtüşürken statik başlık görünmez; birim uzaklaşınca tekrar görünür. Konum ve kutu ölçüleri, mod adı metni, olay şeridi ve erişilebilir metin korunur. Olay bildirimi, dostluk, Bayrak ve diğer modlar bu düzeltmenin dışında.

QA: Aynı saha, aynı iki gerçek kart ve 740/800 Chromium, izole WebSocket ve hazırlanmış test destesi/enerji. Yazılım WebGL, fiziksel cihaz değil. 740 görünürlük 1→0→1; 800'de doğal istemci durumunda statik başlık zaten gizliydi ve değişmedi. Sayaç ve başlık yerleri iki boyutta aynı. Node 9/9 koşul doğrulaması. [Önce/sonra kareleri](HUD-KANIT.webp) ve [ölçümler](SONUC.json).

Girdi SHA256 `d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3`, aday `78a6de2eec1b5c4e489b9fd66efd2bb2116541e0fd9e8907afddb58aef7daf2c`. Ters yama girdiye bayt bayt dönüyor. Aday yaması geri alınabilir; canlı, Google Play, ana dal ve AAB değişmedi.

Koltuklar ters çevrilerek 800×360 birinci istemci de ayrı koşuldu: statik başlık geçişte 0, sonra 1/1; [ayrı ölçüm](SONUC-800.json).
