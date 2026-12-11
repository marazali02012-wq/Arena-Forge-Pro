# Dört koltuklu Kolosus QA

Bu klasör yerel oda, oturum, kopma ve dönüş testlerini, WebSocket denetimini ve izole saha simülasyonunu içerir. Socket denetimi dört bağlantıyla çalışır. Dört tam oyun istemcisiyle yapılan 2v2 kabul testi ayrı bir yayın adımıdır.

Bu klasörden ortam değişkensiz oda, tekrar ve yeniden bağlanma testleri çalıştırılabilir.

```sh
node --test colossus-room.test.cjs colossus-replay.test.cjs colossus-reconnect.test.cjs colossus-session-reconnect.test.cjs
```

Saha, deste ve boss testleri için [12 yamalı aday](../evidence/staging/P0-TWELVE-PATCH-PIN.md) HTML dosyasının mutlak yolunu `EXACT_HTML` olarak ver. Socket denetimi ayrıca `ws` gerektirir. `colossus-contract.cjs` ayrı olarak [11 yamalı kaynak](../evidence/staging/P0-ELEVEN-PATCH-PIN.md) ile çalışır.

Faz 28 tabanı `80796b2f…` ve hızlı ödül arayüzü adayı `297901b0…` de hash kapısından geçer. `colossus-socket.audit.cjs` dört ayrı bağlantının aynı takım sonucunu ve aynı terminal parmak izini aldığını kontrol eder. `colossus-contract.cjs` seçilen HTML'nin bağlantı sözleşmesini ayrıca okur.
