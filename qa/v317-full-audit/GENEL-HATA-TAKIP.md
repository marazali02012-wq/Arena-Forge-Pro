# Arena Forge Pro — tek genel hata ve denetim takip kaydı
10.12.2026 | Dal: recovery/v317-full-audit | Kontrol edilen baş: 1b176d2137deddce2b5ba04f7157266d23eb1ee7.

Bu dosya ana şartnameyi DEĞİŞTİRMEZ. [Ana liste](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/restart/v310-original-baseline/yayin/v310-SIFIRDAN-LISTE.md), [komut merkezi](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/control/v310-command-center/AGENTS.md), [devralma](DEVRALMA.md), [darbe](P0-DARBE.md), [dev katmanı](P0-DEV-KATMAN.md), [V319/V320](v319-visual-candidate/RAPOR.md) birlikte okunacak. Her yeni hata benzersiz kimlik, sürüm, mod, zaman/kare, çözünürlük, yeniden üretim, kök neden (bilinmiyorsa açık), aday, test, geri dönüş ve commit ile kaydedilecek. Hata kaydı silinmez; doğrulanınca durum değiştirilir. Görsel örnek veya JS hatası olmaması kabul değildir. Kullanıcı onayı gereken görsel iş kapatılmaz. Ana üs/giriş korunur; yalnız denetim ve kayıt, izinsiz tasarım değişikliği yok. Reklam ve mağaza askıda. Her ilerlemede bu dosya ve orijinal liste kontrol edilir. Başka dalı körlemesine birleştirme.

## Kanıt kapsamı
- Saniye bazlı CSV: V318 00–35 (36 kayıt), V319 00–56 (57 kayıt); toplam 93 örnek. Tam doğal maçın tüm ara kareleri değildir; VS giriş görüntüsü ayrı. Önceki notlarda görsel örnek olduğu, kesin ayrı hata kaydı olmayan kareler de var. 40 ms örneklemeli dar ekran ve özel efekt fixture'ları ayrı tutulur.
- M01: V319/V320 800×360, 120+120 kare, 40 ms, iki takım/üç koridor; kontrollü fixture, iki birimin HP'si 1'e ayarlanmış. Her iki trace errors=[]; 50. indeks, motor zamanı 2.040 s: rakip lane 2 HP 88/89, aynı X 0.5338400000000011. Neden henüz kanıtlanmadı. Bütün kareler kaydedildi; her pikselin ve tüm hareketlerin insan gözüyle tek tek onaylandığı iddia edilmez.
- V320 SHA256 585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777. M03 farklı taban; hash koruması kaldırılmaz. V318–V320 yalnız ayrı adaylar; üretim onayı yok.

## Hata günlüğü (açık / aday düzeltme / test bekliyor)
| ID | Öncelik | Somut bulgu veya risk | Durum ve kanıt |
|---|---|---|---|
| G01 | P0 | M01 yakın dövüş gövdelerinin aşırı örtüşmesi | AÇIK; 1.56–1.76 s seçili kareler. Genel çarpışma kuralını değiştirme; özel sıçrama korunur. |
| G02 | P0 | V319/V320 M01 rakip alt koridor HP farkı 1 | AÇIK/BLOKER; 2.040 s, 50. indeks. Aynı X, 88/89 HP. Determinizm ve görsel RNG ayrımı araştırılacak. |
| G03 | P0 | Dev gövdesi öndeki yan koridor minyonunu yanlış örtebiliyor | AYRI V316 aday testi var; V320 2D/GL regresyon açık, dev küçültülmez. |
| G04 | P0 | Darbe tepkisi fazla savrulma/normal saldırı kesintisi | AYRI V316 aday testi var; tüm 59 ve doğal savaş doğrulanmadı. |
| G05 | P0 | FBX atlas ölçüsü, taban hizası, saldırıya geçişte boy değişimi | V318 ADAY; beş atlas için ölçü normalizasyonu, tüm hareketler kabul edilmedi. |
| G06 | P0 | 2D iskelette uzuv/silah ayrılması ve katman sırası | V318/V319 ADAY; ağırlıklı mesh ve parçalı sprite yolu. CPU yükü, tutuş ve geçişler açık. |
| G07 | P0 | Ayak kayması, havada asılı durma, yürüyüş/saldırı geçişleri | AÇIK; her minyonun basış, zıplama ve dönüş fazını ayrı denetle. |
| G08 | P0 | Ölümde yanlış iskelet/mezar regresyonu | AÇIK; M01 1.56 s mezar görülmüş, 59/59 doğrulanmadı. |
| G09 | P0 | Hasar yazıları portal önünde üst üste | V319 ADAY; V318 12–35 s örnekleri, iki portal ve yoğun savaş yeniden test. |
| G10 | P0 | Kalkan gövdeyi kapatıyor | V319 ADAY; V318 29–33 s, V319 30/47 s okunurluk artışı; 38/48 s yoğun efektler açık. |
| G11 | P1 | Yetenek başlığı HUD'a fazla yaklaşıyor | V319 ADAY; 53 s Toprak Çıkışı. |
| G12 | P1 | 740×360 üst koridor yetenek başlığı/HP çubuğu/hasar metni çakışması | V320 ADAY; 60+60 karelik 40 ms kıyas. Boş slot yoksa başlık saklanabilir; yeni risk, açık. |
| G13 | P1 | M03 Donduran Ok hazırlık/salım FBX pozu ve uçuş görünümü | Ayrı M03 adayında hazırlık/salım test edilmiş; gerçek ok uçuşu/yay ucu ve V320 entegrasyonu açık. |
| G14 | P1 | Çift gölge ve görsel çizim katmanları | V318 ADAY; yoğun 2D/GL, iki taraf üç koridor açık. |
| G15 | P1 | CPU mesh, eski WebView, yoğun savaş FPS/GC/bellek | RİSK, ölçülmedi; fiziksel C55 hedef 30 FPS, 740/800 çözünürlük. |
| G16 | P1 | M01 eski sarı çizgi kullanıcı reddi ve M07 eski görsel RED | AÇIK; önceki reddi kabul sayma. |

## Ana geliştirme listesi — tüm oyun kapsamı
Bunlar henüz test edilmemiş kapsam maddeleridir; doğrulanmış yeni hata olarak sayılmaz. Orijinal liste sırası ve önceki kullanıcı kararları geçerli.
- [ ] 01: 59 minyon; hedefleme, gerçek isabet/HP, normal/özel saldırı, yürüyüş, hasar, ölüm, silah/ayak, iki takım üç koridor. M01 açık; G01/G02 önce.
- [ ] 02: Savaş giriş VS/geri sayım, kart yerleştirme/enerji, üç koridor, 10 saha, kamera, portal, HUD, sayaç, efektler, ses, bitiş/sonuç. Menü/giriş/eğitim/ana üs yalnız gözlem; korunacak.
- [ ] 03: İki gerçek cihaz online eşleşme, bot fallback, tek sonuç, kupa/ödül/sıralama; bağlantı kopması ve hile koruması.
- [ ] 04: Dokuz mevcut modda baştan sona doğal maç, Kolosus/2v2 boss, Yankı, Bayrak ve diğer modların koşul/sonuçları.
- [ ] 05: Sandık, Pass, Kupa Yolu, minyon parçası, etkinlik ödülü, ekonomi/kayıt; reklam/mağaza askıda.
- [ ] 06: Sohbet, arkadaş, PM, canlı sosyal SQL ve yetkilendirme.
- [ ] 07: Fiziksel Android, FPS, frame-time, GC/RAM, yükleme, WebGL/Canvas, 740×360 ve 800×360, C55.
- [ ] 08: Ölüm/yanlış iskelet, mezar taşı, tüm minyonlar ve boss.
- [ ] 09: Özgün 2.5D/FBX görsel kalite, ışık/gölge, rol/boy, silah, özel efekt ve ses; varlık kimlikleri korunur.
- [ ] 10: SDK, Google giriş, kayıt/senkron, fiziksel cihaz, dokuz mod tam regresyon; APK/AAB/yayın en son.

## 59 aktif kartın denetim sayacı (V320 kaynak AF59_SELECTED_IDS)
Kaynak kimlik sırası M numarası değildir. Her satır tüm bireysel kabul koşulları geçince işaretlenir; önceki ayrı dal onaylarını geçersiz kılmaz. V320 bütünleşik kabul 0/59.
- [ ] `af37_agir_zirhli`
- [ ] `af37_alev_muhafizi`
- [ ] `af37_alev_silahcisi`
- [ ] `af37_altin_muhafiz`
- [ ] `af37_arbaletci`
- [ ] `af37_ates_buyucusu`
- [ ] `af37_ates_elementali`
- [ ] `af37_buz_elementali`
- [ ] `af37_buz_muhafizi`
- [ ] `af37_buz_sovalyesi`
- [ ] `af37_cuce_savasci`
- [ ] `af37_dovus_ustasi`
- [ ] `af37_dovus_ustasi_ii`
- [ ] `af37_elit_kadin_savasci`
- [ ] `af37_golge_avcisi`
- [ ] `af37_golge_buyucusu`
- [ ] `af37_golge_suikastci`
- [ ] `af37_isik_sifacisi`
- [ ] `af37_iskelet_kalkanli`
- [ ] `af37_iskelet_savasci`
- [ ] `af37_kesifci`
- [ ] `af37_kilicli_asker` — M01: 240 kayıt, G01/G02 açık
- [ ] `af37_kizil_duellocu`
- [ ] `af37_kristal_golem`
- [ ] `af37_lav_golemi`
- [ ] `af37_mavi_buyucu`
- [ ] `af37_muhendis_nisanci`
- [ ] `af37_nekromanci`
- [ ] `af37_ork_savasci`
- [ ] `af37_orman_okcu` — ayrı M03 adayı var, entegrasyon açık
- [ ] `af37_orman_ruhu`
- [ ] `af37_ruh_cagirici`
- [ ] `af37_samuray`
- [ ] `af37_savas_muhendisi`
- [ ] `af37_tas_devi`
- [ ] `af37_zehirci`
- [ ] `afn_alize_bicakli`
- [ ] `afn_ayaz_kalkanlisi`
- [ ] `afn_bulut_dalgici`
- [ ] `afn_buz_zurnacisi`
- [ ] `afn_donuk_mizrakci`
- [ ] `afn_el_arabali_topcu`
- [ ] `afn_firtina_baglayici`
- [ ] `afn_gece_yirticisi`
- [ ] `afn_kapi_ustasi`
- [ ] `afn_kar_fenercisi`
- [ ] `afn_kehribar_sovalye`
- [ ] `afn_kiragi_dokuyucusu`
- [ ] `afn_kirik_kuklaci`
- [ ] `afn_kirik_saat_efendisi`
- [ ] `afn_kok_titani`
- [ ] `afn_kutup_kiricisi`
- [ ] `afn_mantar_davulcusu`
- [ ] `afn_ocak_dovucusu`
- [ ] `afn_sedef_pervane`
- [ ] `afn_sicrayan_kocbasi`
- [ ] `afn_toprak_yarici`
- [ ] `afn_zincir_kiran`
- [ ] `mage`
