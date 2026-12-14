# M10 — özel saldırıdan çıkışta Canvas önbelleği

Durum: **ayrı V328 kaynak adayı; doğal maç/Android kabulü bekliyor.** Oyun HTML'si veya özel atlas bu committe değildir.

Kök neden: özel toparlanma pozu, özel durum, bulk grip ve temas saati temizlendikten sonra da CPU bitmap önbelleğinde kalabiliyordu. Tarif yalnız M10 için daha önce gerçekten çizilmiş toparlanma karesinin çıkışını bir yenileme nedeni sayar. Ortak çizim sayısı/zamanı/sırası sınırları aynen korunur; kuyruk doluyken atlama yok.

- Girdi `af55c35500020bde51a38e9bae5d718d4b695f978a066132bdf9e56d6eabf8d8`, aday `772f1a54be17c7927cf04c73a2ee45b17c706a2ba30d999656dc1a7a95f62032` (+218 bayt).
- `verify.cjs` girdiyi stdin'den alır, iki benzersiz ankora göre uygular ve birebir geri almayı doğrular. `--emit` adayı, aday üzerinde `--reverse` eski kaynağı stdout'a verir. Varsayılan doğrulama yalnız hash raporu yazar.
- `check.cjs` özel M10 rig/RGBA çıkarımıyla gerçek kaynak CPU skin rasterını kontrollü VM'de çalıştırır (Canvas bağlayıcısı test ikamesi). Repo dışında tutulan girdiler: `v328-m10.ui0YMl/source.json` ve `atlas.rgba`. Exact kaynak stdin, stok için argüman yok, aday için `green`, bütçe deneyleri için `green block=1|2|3`. `evidence.json` sonuç özeti.
- 740/800 ve iki yön: eski poz 3×16 ms daha görünüyordu; 4/4 aday ilk karede güncellendi. Sınır dolu, süre dolu ve başka birimin sırası olan 12/12 koşulda ilk kare atlandı; sonraki izinli kare güncellendi. Zincir başına iki normal vuruş, 39 bitmap üretimi ve geometri/mekanik kodu değişmedi. Art arda meşgul bütçede bekleme hâlâ mümkündür.
- KÖK NEDEN / RED→GREEN / FRAME-AUDIT / PERF-BUDGET / rollback: kaynak düzeyinde. Üç koridor doğal savaş, WebGL, fiziksel cihaz ve FPS bu commit ile kanıtlanmamıştır. Yayın yok.
