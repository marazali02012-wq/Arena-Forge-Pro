# Arena Forge Pro V310 · M05 normal hançer teması ve giriş

Taban: `experiment/v310-simple-fx-cleanup` commit `c03edf910cc1ce2f1855444acd5397445c6f1ff7`. Aktif taban, Play, APK/AAB ve canlıya dokunulmadı.

**Sorun ve seçim:** Alize'nin normal hançerinin ortak `dagger_stab` parlaması, birlikler yaklaştığında gövdenin içine karışıyor. Tam kılıç yayı veya özel yetenekteki turkuaz izi yeniden kullanmak normalle özeli karıştıracaktı. Kısa, gümüş-mor, dokunduğu taraftan okunan kama ve üç ince parça seçildi. 2D karakter ve mevcut animasyon değişmedi. Yalnız gerçek pozitif M05 yakın temasında, atlas hazır ve alanı varsa çizilir. Hasar/kalkan/tempo/pozisyon/arkaya geçiş yoklaması değişmez; orijinal sprite eksik dosya/kısıtlı efekt/kapasite durumunda korunur. M06 gibi diğer hançer kullanıcıları orijinal yolu kullanır.

**Üretim:** 32 üçgenli özgün GLB, Blender 4.3.2, Khronos 0/0. Bir ağdan 8 zaman karesi alfa WebP 560×70, 7.334 bayt. Telefon için önceden işlenen efekt; minyon 3D modele dönüşmez, gerçek zamanlı 3D değildir. Kullanıcı onaylı turkuaz özel iz ve son rüzgâr teması korunur.

**Kontrol:** 9 eşli koşu × 64 gerçek motor adımı (576), iki takım, üç koridor, 740/800×360. Normal, tamamen emen kalkan, öldürme, ortak sprite kullanan başka minyon, Ağır Zırhlı ve Rüzgâr Kesiği ayrıldı. 64 adımlık bozuk atlas normal geri dönüşü birebir. Altı yerleştirme/mezar koşusu 180 adım birebir. Ortak mavi/kırmızı giriş parlaması sahada okunur, korunur. İki birimli önizleme gerçek Chromium görüntüsü, yavaş oynatma. Bunlar tam maç, fiziksel Android, çevrim içi veya cihaz FPS ölçümü değil.

[Riot VFX okunurluğu](https://www.riotgames.com/en/artedu/visual-effects); [Katarina resmî karakter sayfası](https://www.leagueoflegends.com/en-us/champions/katarina/). Yalnız etki ölçeği/rol ayrımı referans; varlık kopyalanmadı.

- Önce SHA256 `2925d75291f4ea0707b13c3e0e779151666dbb3d3cce3c1cb06f983da906efec`
- Sonra SHA256 `49c666c19fbf46600183ef0fa23bd581640fb3a3a899796f92f7d31562690899`
- Video SHA256 `7fa1fc87d7d9c5585060e4ccb16b79d38e70f01fa5bc9142ee12a5e8381e71f4`
- `python patch.py old.html candidate.html`; `test.cjs`, `entry.cjs` için Playwright `B`, `NODE_PATH`. Bozuk atlas QA kopyasında yalnız `m05DaggerContact` URI gövdesi `AAAA`, `ONE=1`. `compare.py stock-dir new-dir broken-dir stock-entry-dir new-entry-dir`. `replay.cjs` ile video kareleri; `video.py old-dir new-dir output.mp4`.
- Geri dönüş: bu patch adımını atla. Sıradaki M06 Bulut Dalgıcı, mevcut uçuş açık kalırken dalış hazırlığı/inişi ve hedeflemenin aynı kalması.
