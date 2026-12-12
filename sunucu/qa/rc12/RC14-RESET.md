# RC1.4 taslak — yerel sıfırlama ve bulut

c3a4af7, d3ca799 ve f777ea2 değişikliklerini içerir. Sıfırlamadan sonra aynı seviyede kalan yeni yerel profil son görülen revizyonla buluta yazılabiliyordu. Koruma, eşitlemeyi sıfırlama öncesinde durdurur. Buluttan geri yükleme veya açıkça onaylanan yedekleme eşitlemeyi yeniden açar.

325 üzerinde yerel tarayıcı işlevleri VM içinde, HTTP yerine geçici PostgreSQL üzerinde gerçek afp_save_profile ile sınandı. Önce 9999 → 250 kredi, revizyon 2. Sonra sıfır POST, 9999 kredi, revizyon 1. 28 yerel kontrol ve elle yedekleme onayı geçti. 326 için değişen derleme adımları yeniden uygulandı. Hesap, bulut ve otomatik eşitleme betikleri korumalı 325 ile bayt eşit. Google oturumu, fiziksel cihaz ve AAB kabulü açık.

İlk satır Claude taslağına, ikinci satır bu yamaya aittir. Sıra istemci ve hakemdir. Sunucu tabanı 6be25e5. Aşağıdaki sunucu dosyaları yalnız korumalı çift içindir.

```
c3a4af7 85a40a1154c94154c136b3017fd94b4f15344e5120c49cfb9dbec418d0de54ca 8f67cb95cfc2ba1cebf36a50e655d683fe77e4a89b142547e9a0227820d210f1
protected 256d9a5709ea529af7c95d904d97996a0ab00a7f81d29d3379d3d83d57fac0b6 6dab19e9811c3d056f82c9b33d59c2a73acd60cdb02a869983cbdc8e8fbae722
Account, cloud, automatic sync scripts identical to protected 325
466e095cf0b89df52aedb1e88e45a9d110fbd33db26fa305656f99aafbd17fcd  server/duel/referee.cjs
ded9321d429cb6cb7ac5e340e93f2078ba77072b7d5735514e34a7ae8a043848  server/kolosus/host.cjs
784dcf8ed5617b635b88ebd1622561d4f7fc6e864298d96b95fd40a3f3974268  server/server.js
```
