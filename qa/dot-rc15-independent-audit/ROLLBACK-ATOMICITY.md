# RC1.5 geri dönüş · tek işlem kapısı açık

2026-12-13 · Claude `2a332e7d5ab2cc9f5855bee06722015532143888`. Bağımsız salt kaynak denetimi. Uygulama veya veritabanı değişmedi.

- `sunucu/rc1/rollback-journals.sql` blob `22c4307cfbf8b08bdd0274e6814355d44d3300b6`: kendi BEGIN (5) / COMMIT (38) sınırına sahip. `rollback.sql` ayrı işlem. Önceki silme bir kez commit olunca sonraki veri-koruma doğrulaması önceki işlemi geri alamaz.
- `sunucu/rc1/journal-migration.test.cjs` blob `ad16b16771140db7ea360316d0cd58228976ff2e`, 51–52: örnek referans özeti ilk işlemden sonra alınıyor. Var olan başarı, geçiş öncesi referansla iki adımın birlikte korunmasını kanıtlamaz.
- Sonraki kabul: izole kopyada, yazmalar kapalıyken, yetkili geçiş **öncesi** özeti, veri kontrolleri ve iki geri dönüş adımı tek işlemde; herhangi bir ret durumda iki günlük tablosu ve kaynak katalog/veri durumu eksiksiz korunmalı. Ayrı başarılı prova sonucu ve tam geri yükleme kapsamı korunmalı.

Hata yaması değil; aktif Claude dosyalarına, gerçek hesaba, canlıya ve Play'e dokunulmadı. Geçiş kararı açık.
