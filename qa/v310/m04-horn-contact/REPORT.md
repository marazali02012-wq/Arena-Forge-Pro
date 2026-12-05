# Arena Forge Pro V310 · M04 normal kafa darbesi ve giriş

**Dal:** `experiment/v310-simple-fx-cleanup`, önceki `2c7b6ae629b5cc1e166861bf00e1e69a1e7e68ab`. Aktif taban değişmedi: `e19bc23033c7a80d22f2b4ec084283a6674b4b91`.

**Kök neden:** Normal birlik temasındaki `punch_shock` ortak sprite'ına, ilk vuruşta AF222'nin iki beyaz kılıç yayı ve altın patlaması biniyordu. VFX katmanlarını kontrollü sırayla kapatma, beyaz yayı AF222'ye bağladı. İlk aday yalnız ortak sprite'ı değiştirdiği için yoğun ışıktan okunmadı ve reddedildi. Yalnız parlaklığı artırma da aynı yığılmayı büyütecekti. Son aday gerçek pozitif kafa temasında sıcak iki kıvrımlı, derinlikli boynuz yüzeyi çizer; ilk temas daha dolgun okunur. Yalnız aynı Koçbaşı/vurulan birim/olay zamanına bağlı ilk vuruş yayını ve patlamasını, yeni atlas o karede alınabiliyorsa çizmez. Kuyruğun olayları, sayaç/tohum, pasif, hasar ve birim hareketi değişmez. Kalabalık atlas kapasitesi doluysa, düşük efekt kipi engelliyorsa veya dosya yüklenemezse orijinal yol kalır. Diğer kartlar ve gerçek özel iniş efekti değişmez.

**Sanat:** 344 üçgenli özgün GLB, Blender 4.3.2; aynı hacimli ağdan yedi animasyon karesi, alfa WebP 504×72, 10.858 bayt. Khronos glTF 0 hata/uyarı. Oyun 2D sprite çizer, gerçek zamanlı 3D model yüklemez. Minyon çizimi aynen kalır. Sahaya girişteki parlama dört taze maç yerleştirmesinde iki taraf/üç koridorda okunuyor; değiştirilmedi. Mevcut mezar taşı tutuldu.

**Test:** 11 eşli koşu × 64 gerçek motor adımı (704). 740/800×360, iki taraf, üç koridor: normal 50 ve 33 eş, emen kalkan 0 ve boynuz çizimi yok, kontrollü ölüm ve yeni hedef aynı, Alev Muhafızı/Ağır Zırhlı ayrı, dört özel iniş hasarı 34'er, iki gerçek Arena portal vuruşu eskiyle aynı. Bozuk atlas 64 adımda eski sonuçla birebir. Altı giriş/mezar senaryosu 180 adım birebir. `proof.webp` ve önizleme, iki minyonlu gerçek oyun motoru ekranı, yavaş oynatma; kontrollü yerel koşu tam maç, fiziksel Android, canlı veya FPS ölçümü değildir.

**Kaynak:** [Riot, etki biçimi ve oynanış okunurluğu](https://www.riotgames.com/en/artedu/visual-effects); [Heroic savaş animasyonu](https://www.behance.net/gallery/82615421/Heroic-Magic-Duel-UI). Dış varlık veya hareket kopyalanmadı. İzole çalışma; SHA:
- Önce `5a10979d6ab5c945db8b4caf118e3c3eff1e467b0a9554fa1be86551b8387f07`
- Sonra `be3f1e53e7eea9e54fb932c31b926516a499adcab7887edd614dfc5a56c85c3a`
- Video `388adcfd6f8fae3481f0ebaa25fe227863fdb8b0e9709a49e2e512a0d962da12`
- Geri dönüş: önceki tam zincirden bu patch adımını atla. Tam HTML, aktif dal, Play, APK/AAB, canlı değişmez. Sıradaki M05 Alize Bıçaklı.

Reprodüksiyon: önceki zincirle tabanı üret; `python patch.py stock.html v2.html`. `test.cjs` iki dosya, `entry.cjs` iki dosya; yalnız `m04HornContact` data URI gövdesini QA kopyasında `AAAA` yaparak `ONE=1` ile `test.cjs`. Sonra `compare.py stock-test candidate-test corrupt-test stock-entry candidate-entry`. Video için `replay.cjs` iki dosya ve `video.py old-frames new-frames output.mp4`. Playwright Chromium için `B` ve `NODE_PATH` tanımlanır.
