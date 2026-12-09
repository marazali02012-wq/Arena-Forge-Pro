# H02 · Yeniden bağlanma, doğal maç sonu ve tek kupa işlemi

1v1 [bağlantı adayı](../h02-exact-reconnect/RAPOR.md) SHA256 `39812a75e3e29872d3347bebea28284954babbf9a4c046c988e06e6e165c5895`. 740×360 ve 800×360 iki bağımsız Chromium oturumu, yerel 1v1 sunucu ve mevcut PostgreSQL (PGlite) kabul altyapısı. Her iki test profili 100 kupayla, aynı maçta başladı.

- Normal meteor 1.111 portal hasarı verdi. Ardından ikinci koltuğun yerel bağlantısı kesildi; kullanıcı arayüzünden KAPAT yalnız uyarıyı kapattı. Aynı oda/koltuk geri geldi. Bu anda iki profil de 100 kupada, sonuç ve makbuz yoktu.
- Doğal sayaç 181,82 saniyede bitti; portallar 39.819 / 38.708. İki ekranda bir zafer, bir mağlubiyet. Tek kupa işlemi, iki oyuncu satırı ve istemci başına tek makbuz: 100→125, 100→80. Sıfır tarayıcı hatası. [Sonuç görüntüleri](MAC-KUPA.webp) ve [ham kayıt](SONUC.json).
- [verify.py](verify.py) ve [collect.py](collect.py), [önceki yerel PG test altyapısıyla](../h02-pg-match/RAPOR.md) kullanılır. Net bağlantı kesilmesi simüle edildi; maç komutları gerçek oyun kontrollerinden, SQL işlemi gerçek yerel veritabanından.
- Bu bir yerel entegrasyon kanıtı; gerçek hesap, canlı Supabase, sunucu yeniden başlatıldıktan sonraki kalıcılık, diğer modlar ve fiziksel cihaz kapsam dışında. Oyun fiyatı, hasar, kupa kuralları ve dağıtım ayarları değişmedi. Geri dönüş: bu QA dosyalarını geri al.
