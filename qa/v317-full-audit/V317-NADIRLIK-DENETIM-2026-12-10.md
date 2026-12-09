# V317 — nadirlik sistemi ve kart görseli denetimi
10.12.2026. Başlangıç HEAD b266bac864914be4994b2a1f526af04228cbeb56. Yalnız recovery/v317-full-audit. Exact HTML 3757dd8d602c097695e09a09219d169829a89a05665a2f6109e5ecd248ad1028; önceki seat-deck CI gerçek katalog adımı RED, bu koşu ayrı exact kaynağı yeniden kurdu. AGENTS ve yetkili komut merkezi okundu. Ana dal, canlı, Play, reklam/ödeme değiştirilmedi.

## Gerçek önce ekranları ve kök neden
CI [48432903361](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48432903361) success. Kanıt artifact 16349166205, ZIP SHA256 5015d59ecf09980ec495418805316e8bbff3c8c1218bb0048f9b11d13ddae5be, CRC temiz. Aynı exact HTML, iki bağımsız yeni misafir 740×360 ve 800×360; yalnız görsel denetim için FTUE kapalı. Profil/ödül açma enjeksiyonu yok. 59 kartın runtime kayıtları iki ölçüde eşit; 12 açık, 47 kilitli, seviye 1, 0 parça. Eski üç Boss ayrıca listelendi.
- 740/800-platinum-detail.png: Kırık Saat Efendisi detayda Mitik. 740/800-collection-platinum.png: PLATİN sekmesi, Platin Rünü. Aynı kimlik için görünüm adı tutarsız.
- 740/800-deck-original.png: 12 kartın tamamı rgb(139,152,173) çerçeve; Sıradan, Nadir ve Efsanevi aynı. Koleksiyon şeridindeki açık kartlar aynı altın tonunda, kilitliler gri. Eski decorateDeck() kart title metnini name ile eşleştiriyor, fakat title artık sürükleme açıklamasını içeriyor. RC yalnız Platin'i tanıyor, Mitik/Mythic için c. Gerçek kök neden hem kimlik eşlemesi hem eski renk eşleyicisi.
- 740/800-actual-drag-selection.png: gerçek CDP dokunuşu, tek ghost ve drop target; iptalde 12 kart sırası korunuyor. Bu yolda altın glow etkin DEĞİL. 740-collection-boss.png gözle: seçili Nadir Gece Yırtıcısı kartı altın çerçeve, sınıf metni NADİR. .afp134-card.is-focus altın border uyguluyor; seçim ve sınıf ayrılmalı.
- 740/800-platinum-detail: kilit açıklaması Kupa Yolu, collection-platinum: ETKİNLİK. Dört Platin için runtime trophyNeed null. Bu ayrı kilit açıklaması sorunu; ilk renk yamasında açılış şartı değiştirilmedi.
- Kart zinciri CI 48432007753 RED; bu rapor doğal sandık/maç/kalıcı ödül zincirinin kabulü değildir.

## 59 kart kimliği ve mevcut sınıf kuralları
Kaynak: AF59_SELECTED_IDS, AF273_RARITY, AF132_RAR, AF132_GROUPS, afDeckMaxCopies, af132PuCost, af132ShardReq, upgradeSelectedHero, AF_RARITY_KEYS, afCardPoolForRarity. Gerçek guest runtime katalog + Node VM gerçek fonksiyon denetimi 5/5. 
| Sınıf | Adet | Açık başlangıç | Kupa açılışı kayıtlı (starter hariç) | Pass | Kupa/Pass olmayan kilitli (etkinlik yolu UI; açma eylemi doğrulanmadı) | Standart sandık havuzu | Rün/aşama SV1 | Parça SV1→2 | Kopya |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|
| Sıradan |14|9|3|0|2|14|Sıradan Rünü 3|3|2|
| Nadir |13|2|5|0|6|13|Nadir Rünü 2|3 (mage 2)|2|
| Epik |16|0|8|1|7|15|Epik Rünü 2|2|2|
| Efsanevi |12|1|11|0|0|12|Efsanevi Rün 1|2|1|
| Platin |4|0|0|0|4|0|Platin Rünü 1|2|1|
Her seviyede 5 aşama; mevcut +%1 can/saldırı ve seviye artışı korunur. Rün/aşama bedeli base+floor((SV-1)/2), parça gereksinimi başlangıç+SV-1, kredi 50+(SV-1)*25, en yüksek SV30. Kaynakta eğitim TP ile otomatik seviye atlama koşulu da var. İlk kart sandıkta açılma / mevcut kart +1 parça; premium-only hariç. Kupa, etkinlik, Pass, rün alım ve gerçek yükseltme sonuçları ayrı runtime test gerektirir. Şans, fiyat, güç, enerji değişmedi.

- Sıradan: af37_arbaletci, af37_cuce_savasci, af37_dovus_ustasi, af37_iskelet_kalkanli, af37_iskelet_savasci, af37_kesifci, af37_kilicli_asker, af37_kizil_duellocu, af37_orman_okcu, afn_alize_bicakli, afn_donuk_mizrakci, afn_el_arabali_topcu, afn_mantar_davulcusu, afn_ocak_dovucusu.
- Nadir: af37_buz_muhafizi, af37_dovus_ustasi_ii, af37_elit_kadin_savasci, af37_isik_sifacisi, af37_ork_savasci, af37_samuray, afn_bulut_dalgici, afn_gece_yirticisi, afn_kapi_ustasi, afn_kar_fenercisi, afn_kehribar_sovalye, afn_sedef_pervane, mage.
- Epik: af37_alev_muhafizi, af37_alev_silahcisi, af37_ates_buyucusu, af37_golge_avcisi, af37_golge_buyucusu, af37_golge_suikastci, af37_mavi_buyucu, af37_muhendis_nisanci, af37_orman_ruhu, afn_ayaz_kalkanlisi, afn_buz_zurnacisi, afn_kiragi_dokuyucusu, afn_kirik_kuklaci, afn_kutup_kiricisi, afn_sicrayan_kocbasi, afn_zincir_kiran.
- Efsanevi: af37_agir_zirhli, af37_altin_muhafiz, af37_ates_elementali, af37_buz_elementali, af37_buz_sovalyesi, af37_kristal_golem, af37_lav_golemi, af37_nekromanci, af37_ruh_cagirici, af37_savas_muhendisi, af37_tas_devi, af37_zehirci.
- Platin (kaynak Mitik): afn_firtina_baglayici, afn_kirik_saat_efendisi, afn_kok_titani, afn_toprak_yarici.

## Boss ayrımı
Runtime AFP36Col eski DB: boss_kullerin_hukumdari, boss_ucurum_ejderi, boss_bosluk_imparatoru (üçü Boss · Çok Nadir). 59'a dahil değil; gerçek afCardPoolForRarity testinde hiçbir standart havuzda yok. AF291_BOSS_CARDS ise 59'un alt kümesi: afn_gece_yirticisi Nadir, afn_zincir_kiran Epik, afn_kirik_saat_efendisi Platin, af37_ruh_cagirici Efsanevi, afn_toprak_yarici Platin. Gerçek Boss filtresi bu alt kümeyi gösteriyor; kendi sınıfını korur, ayrı altıncı nadirlik değil. Gece Yırtıcısı Nadir havuzunda olması tanımlı sınıfı nedeniyle; ürün hatası diye değiştirilmedi. Legacy Boss'un normal ödülde karışması kaynak testinde gözlenmedi, tüm ödül yüzeyleri kabul edilmedi.

## En küçük ilk onarım
patch.py (58d7a77b0b3a7725df15c7c6ce7977e4c1c2ad4d) mevcut renk/ID tablosunu kullanır; HERO_INFO nadirlik veya kayıt göçü değiştirilmedi. Deste ve koleksiyonda ince renkli çerçeve, beş şekil, seçim nötr kesik outline; detayda Platin. Sabit kart ID, eski AF39 title çıkarımı yerine. Aday SHA256 a7fdae97556be7ac9c592bb3980f68471e61dc9d9b082de16b1eb7a6664c987f. Tersine dönüş byte eşitliği; iki değişen script node --check geçti; yerel visual-check RED 1/5 GREEN 5/5, kural/ödül/enerji/kayıt byte parity. İlk parity testinde helper öncesi/sonrası kesit hatası düzeltildi; kaynak yaması değişmedi. [Son CI 48434342590](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48434342590) iki ekran ve görünüm testi henüz kabul edilmedi. Geri alma: patch.py adımını kaldır; exact önceki hash korunur.

## Durum ve sıradaki kabul
1. Tek anlam KISMEN: kaynak alias kuralları VAR, eski görünüm RED; yeni deste/koleksiyon/detay yaması aday. Rün çantası kaynak doğru, sandık/ödül ve bütün yüzeyler runtime açık.
2. Görsel KISMEN: gerçek önce ekranları incelendi, aday kaynak testi geçti. Sonra ekranı gözle kontrol, renksiz, kilit/açık/hazır, savaş eli enerji önceliği açık. Yeni portre yok.
3. Kurallar KISMEN: 59 yerel kopya ve rün kuralı geçti. Sunucu recovery dalı server.js blob b083f04860f94df9de4efc6d6d03748ddcf83a65 read-only: cleanCommander 12'ye kesiyor ve biçim doğruluyor; Kolosus hazırlığı tam 12 string denetliyor. 59 izinli ID ve 2/1 kopya sınırı sunucuda doğrulanmıyor. Ayrı sunucu onarımı/gerçek test açık; mevcut 1v1 davranışı değiştirilmedi.
4. Ödül DOĞRULANMADI: gerçek doğal zincir son koşu RED, fiyat/olasılık/yetki/kayıt değiştirilmedi. 54 standart havuz kartı doğrulandı, 4 Platin ve 1 premium-only Epik hariç. Ödül kimliği, ilk açılma/parça, yanlış rün, yetersiz, iki tap, kayıt reddi, yeniden açılış ayrı kabul.
5. Görsel kabul KISMEN: gerçek eski 740/800 kanıtı var; aday sonrası görüntü, grayscale, 5 sınıfla gerçek maç eli/ödül, eski WebView ve fiziksel telefon açık. Gerçek iki hesap/online kabul değil. 59/12/2/3/39819/10 sn korunur.
