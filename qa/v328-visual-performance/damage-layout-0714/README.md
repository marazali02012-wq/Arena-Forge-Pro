# V328 · 07.14 hasar yazısı ve altı grup

Exact R4 SHA-256 `c4170a64f1c1a954935dd79c1db3e5ae088392501d9bd40f53b045f8bb938743`. QA tarifleri; oyuna birleştirme, hiçbir HTML/varlık/paket yükleme, fiziksel cihaz veya canlı yayın yok.

## Hasar yazısı yer araması

Aynı ekran noktasını ikinci yönde daha yüksek puanla tekrar sınamayı ve mevcut en iyi konumdan daha kötü konumun çakışma kontrolünü atla. Henüz geçerli konum yokken stok sırası korunur. Yazı, metin ömrü, hasar, engel kutuları ve öncelik değişmez. Gerçek `af310UpperDamageSlot` + sentetik kutu/yazı genişliği: 740/800, 10/20/30/50 yazı, iki ayna, iki boyut, 4 yerleşim, 128 senaryo ve altışar kare. **1.241.750→822.806** çakışma kontrolü (−%33,74), 15.317 gösterim ve 5.803 yer bulamama kararı, konumlar ve yuva sırası birebir. Tam kapalı kontrolünde 633.600→601.920. Bu kontrol sayısı, C55 veya FPS ölçümü değil. Önceki deneme kapalı durumda kontrolü azaltmadığı için son biçimde yinelenen merkez sınaması da kaldırıldı.

`python dense-numbers.py R4.html PRIVATE.html`; `node dense-numbers.test.cjs R4.html PRIVATE.html`; aday SHA `c777d6f48b2cea57b72264de33e9e8111ed722b6afd864fe1c6bbeba98f5f0ca`. Aynı R4’ü iki girdi vermek “azalmadı” kontrolünde RED; exact ters.

## Grup çıktıları

- **M05:** gerçek geçersiz iniş CAST→REC olsa bile eski fallback özel vuruş karesi seçiliyordu. Var olan iniş makbuzu penceresine iki küçük çizim kapısı. 30/36→36/36, iki yön; ayrıca 12 kontrollü tetikleyici izi. Atılma/darbe/zaman korunuyor. `node m05-rec.cjs R4.html PRIVATE.html`; SHA `9ab500d7b47ae2513264fb6ed50b1d5d421e7c7b2cc23ed1d34b2fa7781ef4e4`.
- **M16/M17:** 3a92f7b6 önceki aday 16/48, stok 40/48. Aynı dünya konumu ve zaman olsa da ekran ölçeği veya x değişince FL3 çıpası eski kalıyordu. Yeni aday yalnız aynı ekran x/ölçekte yürüyüşü tekrar kullanır ve yeniden projeksiyonda adım ilerletmeden referansı yeniler. 48/48; önceki 64 senaryo da 64/64. Önce özel klasörde `python ../phase-recheck/walk.py R4.html`, sonra `python repaint.py R4.html PRIVATE.html` ve `node repaint.cjs repair`; `candidate` eski RED. SHA `bcdfc2bc2dfcf31c8a7028f654aab6da0a753eff7c08dc7aba1675139edb15f3`; tam ters.
- **M28:** yerel/otorite fallback ayrı SHA öneki `bbfd800b`; canlı kabul makbuzu ve kimlik yoksa çizmez. Uzak alıcıda aktif havuzun 24 efekt sınırı nedeniyle atılması ile havuzun hiç olmaması aynı payload üretebiliyor. Alıcıda güvenli tahmin veya protokol/oynanış değişikliği yapılmadı.
- **M34:** iki yön normal mermi ve namlu aynı çizim çıpası (kontrollü matris); özel zırhlı öncelik ve tek hasar. 48 ms cache raster farkı ölçülmedi; yama yok.
- **M46:** stok hedef koruması mevcut ve bırakıldı. 960 kaynak senaryosu, 2.688 çizim komutu ve hasar/zehir çağrısı aynı; M46 isabetinde kullanılmayan `units.find` atlanınca 2.688→0. Yanlış sahiplik mutasyonu 24/24 dosta saptı, stok 0. `node m46.cjs R4.html`; yalnız closure adayı, tam HTML/yayın yok.
- **M52:** 240 kaynak fixture; 34 absorb / 3 sn doğru dostta, engel/yan koridor seçilmez; ölme, süre ve tükenmede bitiş. Onarım kendi portalına +300, yıkılmış portal dirilmez. Görsel tarihsel kısa burst ayrı, yama yok.
- 33de0bc5 M12 görünür mızrak pilotu kendi başına nötr pikselleri koruyor; yakın önceki maske aynı türde bot/el birleşiminde açıldı. Bu farklı pilotun doğal iki darbe ve eklem/örtme kapısı hâlâ açık; eklenmedi.

Fiziksel C55, gerçek maç, 59/59 görsel kabul, Drive ve Play değişmedi.
