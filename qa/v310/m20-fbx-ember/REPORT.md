# M20 Alev Bekçisi · Köz Zırhı (Arena Forge Pro V310)
Yalnız görsel test dalı. Giriş M19 SHA256 52c6a9af54fe575878a0781c71f0b09989e7ed936a87a8c156fb53bc169ff2f5.
Aday SHA256 82c96d145087ac0b173919534922833533f32f9d96f6619ac6af79d20cbbb5fa.
Korumalı dönüşüm tersine çevrilerek kaynak baytları doğrulanır; aynı girişten
bağımsız tekrar üretimde aday dosyası bayt eşitliği kontrol edilir.
Aktif/ana dal, Play, canlı ağ, Android paketi değiştirilmedi.

- 2D doku, yüz, gauntlet ve gerçek sağ kol plakası korunur; yeni doku yok.
  [Quaternius UAL2](https://quaternius.com/packs/universalanimationlibrary2.html)
  CC0 Melee_Hook ve Melee_Hook_Rec normal kancayı oluşturur (f13/15 ve geri dönüş).
  [KayKit Character Animations, CC0](https://kaylousberg.itch.io/kaykit-character-animations)
  Melee_2H_Attack_Spin f25 özel kol açılışı; sabit kamera için tam tur atılmaz.
  Blender'da iki 30 fps gerçek kaynaktan el, kalça ve göğüs konumları uyarlanır.
- Kök neden: ateş kalkanı atlası hazırlıkta ve isabette tam gövde yüksekliğinde
  çiziliyor, aslında hasar emilimi yok. Başlık gövde üstüne geliyor. Eski renk
  paleti ve ateş atlası korunup hazırlık bileklere, isabet parlaması yere alındı.
  En çok 11 küçük hacimli, derinlik sıralı köz parçası aynı gerçek alan olayından
  doğar; düşük yolda yeni yüzler yerine kısa zemin parlaması. Yerel ve uzak
  olayların parametreleri değişmedi; yeni hasar ya da kalkan eklenmedi.
- İlk görüntüde kısılan ateş çok sönük kaldı; V2 zemindeki sıcaklığı ve köz
  boyutunu artırdı, başlık artık gövdenin üzerinde değil. [Görsel A/B](gorsel.jpg).
  [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunurluk referansı.
- Gerçek örnek: aynı koridorda iki ön ve iki arka hedef (7/2/8/5) ×8.4 ham→8.
  Yanma 24×.14=3.36/sn, 3 saniye; duyarlı hedef .014 koridorda dışarı itilir.
  Daha uzakta, komşu koridorda ve beşinci hedefte vuruş yok. Caster HP 202,
  emilim yok. 10.72 olay zamanı ve eski .65 olay ömrü aynı.
- Ölçüm yalnız yerel deterministik Chromium maç soruları; fiziksel Android,
  canlı online, tam maç ve gerçek cihaz FPS sonucu değildir. Geri dönüş exact M19.

Orijinal ve V2 512×256 karakter atlaslarının dışa alımı bayt birebir:
5ed040a1e3db642b4af727cce21cbfc4dc90e20ce4beb972b5f7a077589bc521.
İki ayrı giriş/ölüm gözleminde 138 eşli kare: 32 giriş ve 46 mezar çizimi,
konum ve süre aynı. Önceki M19 ilk mavi vakasında 13 hasar, kök ve dört
saniyelik ana kalkan yeniden doğrulandı.
Normal kanca ve iki takım Köz Zırhı 11.52 sn / 288 gerçek kare; tam ve yarı hız,
gözle ve FFmpeg tam decode ile kontrol edildi. 1022963 bayt, SHA256
d96ce27940366050fa75563b193dd00ca33a07235c35ac36d476d360aa42f394.
Normal klibin ilk fixture'ında iki kukla doğrudan ölü başlatıldığı için mezar
çizildi; bu görüntü reddedildi. Paylaşılan klipte bu iki kukla hiç yerleştirilmedi.
Tam kalite 8 karşılaştırmada yetenek atlası çizim yüksekliği en çok
114.393→32.708 piksel; ölçülen başlık/HUD veya rakam çakışması
12→0 kare. Orijinal 32 özel isabet ve 824 eşli mekanik kare aynı.
Bu oran görselde karakter üzerini örten alanı kısaltır, hasar alanını değil.
RED/ALT: gövdeyi örten kalkanı olduğu gibi bırakmak yanlış savunma işareti
veriyordu; tüm alevi kaldırmak isabeti susturuyordu. Seçilen bilek + zemin
bölüşümü ateşi hissettirir, tek bir kartın gerçek olayını kullanır.
Sıfır hedefli terminal olayında yeni halka/parçacık doğmaz; uzak sinyalin
zamanı veya hedefi değişmez. Düşük modda yeni katı yüz yok.
Kaynak FBX SHA256: UAL2 d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d;
CombatMelee 018ba1c4f2ad30e9d4b051f12c46eb3fa3da01c1d4cba3603f673dca3bf899ca.
Tekrar üretim/test için run-proof.sh. Aynı seed ve koreografi video için
görüntüyü üretir; yakınlaştırma yalnız düzenleme aşamasında yapılır.

Tam yamalar zinciri orijinal a7b255b9… HTML’den yeniden kuruldu; M20 adayına bayt eşit.

[46 A/B savaş senaryosu](results-proof.json), 3702 eşli kare; yerleştirme/ölüm
dahil **48 senaryo, 3840 eşli kare**. Normalde 16 isabet; Köz Zırhı
104 anlık isabet, yanma sonu dahil hasar/hedef/konum/süre eşit.
6 sersemletme ve 6 menzil dışı koşusunda özel isabet yok. Boss ve bariyer
bayraklı gerçek motor hedefleri itilmedi; bariyer yanmadı. Başlık kaba
kutu çakışması tüm matriste 54→3 kare; kalan 3 yalnız bariyer senaryosu,
tam ve düşük standart koşulda 24→0. Fiziksel Android açık.
