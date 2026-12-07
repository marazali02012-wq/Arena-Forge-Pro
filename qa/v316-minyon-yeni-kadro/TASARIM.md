# Arena Forge Pro: yeni minyon gövdeleri

Taban: V316 `84ec443cd74ae404b43943601959121bdfb31df3`. Çizim, 2.5D gövde ve mobil sahadaki okunabilirlik kapsamda. Efekt, hasar, yetenek, denge, kadro, kart kimliği, oyun modları, ana dal ve Play sürümü kapsam dışı. Önceki Buz Elementali varyantı bu dala aktarılmadı.

## Gönderilen dokuz görsel ve mevcut tariflerle eşleşme

Referans görselleri T pozunda. Oyun duruşu kollar indirilmiş ve 3/4 açıyla; gövdenin kimliği, silüeti ve malzeme renkleri korunur. Dosya adları yalnız bu çalışmadaki referansları tanımlar. Mevcut yetenek ve kimliklerin kaynağı: [minyon envanteri](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/claude/minyon-yetenekleri-af285/minyon-yetenekleri/ENVANTER.md).

| Gönderilen görünüm | Karakter eşleşmesi | Kimliği taşıyan detaylar | Durum |
|---|---|---|---|
| Mavi taş ve altın zırh | Taş Devi / `af37_tas_devi` | Taş yumruklar, geniş omuz, altın çerçeve, mavi kristal ve yüz | İlk gövde |
| Kızıl zırhlı yeşil ork | Ork Savaşçı / `af37_ork_savasci` | Dişler, topuz, kırmızı omuzluk, geniş dövüşçü duruşu | Sırada |
| Mor cüppeli uçan iskelet | Nekromancı / `af37_nekromanci` | Kafatası, mor kumaş ve havada biten silüet | Sırada |
| Yeşil pelerinli elf | Orman Okçusu / `af37_orman_okcu` | Sadak, yaprak dokusu, sarı saç. Oyun yayı elle bağlanır. | Sırada |
| Mavi-beyaz kanatlı kartal | Bulut Dalgıcı / `afn_bulut_dalgici` olası | Baş, pençe, ayrı okunur kanatlar; dalış/kanat eklemi kontrol edilmeden bağlanmaz. | Kimlik önerisi |
| Gözlüklü goblin | Mühendis Nişancı / `af37_muhendis_nisanci` olası | Küçük silüet, bakır gözlük, kulaklar; oyun silahı ve namlu eşleşmesi gerekir. | Kimlik önerisi |
| Aslan omuzluklu, kırmızı taşlı şövalye | Ağır Zırhlı / `af37_agir_zirhli` olası | Miğfer, aslan kabartması, gümüş zırh ve kırmızı sancak; varsa orijinal kalkan korunur. | Kimlik önerisi |
| Mor-altın giysili kurt adam | Kart eşleşmesi henüz kesin değil | Gri kürk, sivri kulaklar, altın işlemeli mor giysi, kırmızı taşlar, pençe ayaklar; rol ve saldırı silüeti doğrulanmadan kart seçilmez. | Referans kayda alındı |
| Beyaz saçlı, maskeli ejder zırhlı savaşçı | Samuray / `af37_samuray` olası | Beyaz at kuyruğu, maske, ejderha omuzlukları, mor-altın zırh ve kızıl taşlar korunur; alfa kenarları ve mevcut kılıç eli doğrulanır. | Referans kayda alındı |

59 minyonun geri kalanı otomatik renk değişimiyle veya aynı modelle doldurulmaz. Pano, gerçek saha, yürüyüş, normal/özel saldırı ve hasar ayrı denetlenir. Bu kayıtta bir gövde işlenir; diğer sekizi henüz oyunda değildir.

## Taş Devi: ilk oyun içi karşılaştırma

Yeni gövde, kullanıcının taş devinden 3/4 oyun duruşuna uyarlandı. 512×256, 23.460 bayt şeffaf WebP atlas; mevcut AF321 yumruk şablonu korundu, atlas için iskelet bağları yeniden konumlandırıldı. Bu FBX veya 3B model değildir. Normal kadro Taş Devi çizimi dışında değişiklik yok: diğer kartlar, portreler, bosslar, orijinal efekt çizimi ve savaş verisi aynı. Sıkışık testi daha açık tutmak için farklı görsel katman eklenmedi; karelerde iki iri birim çarpışırken görülen örtüşme V316'da da mevcut.

- [Oyun içi önce/sonra](TAS-DEVI-ONCE-SONRA.webp): aynı eski/aday Chromium 2D, 740×360 dost ve 800×360 rakip. Her iki tarafta yürüyüş/vuruş/hasar, 12 gerçek motor karesi. Sabit konsept bu karşılaştırmanın yerine kullanılmadı.
- Her taraf için 66 adım: zaman, iki birimin HP ve konumu, yön ve vuruş sayısı adım adım aynı. Her tarafta üç normal vuruş ve alınan darbe izlendi. Görsel ağ: 2227 → 1824 tepe, FPS yükselişi iddiası değildir.
- İlk karşılık testleri, sabit rakip mesafesinden hasar üretmedi ve başarısız sayıldı; hareket eden karşılıklı Taş Devi düzeneği kullanıldı.
- Aday HTML SHA256: `3fb6fbb131adf8131d3f8d48954d1ce644e1a881bcc9df770c7a48a5eaffc57f`. Kaynak HTML yerine geri alınabilir yama, atlas ve bağlar depoda. Uygulama, test raporu ve yama bu özel deney içindir; yayın dalında/Play'de değiştirilmiş oyun yok.
- Açık: özel Yer Sarsıntısı, render modları ve diğer koridorlar, tam maç, fiziksel Android, kart/portre çizimlerinin ayrı eşlemesi. Performans ölçülmedi; yayıma hazır denmedi.

### Yer Sarsıntısı: 6/6 kontrollü karşılaştırma

- 3 koridor × 2 ekip; her eşleşme 68 adım. Yalnız gerçek özel saldırı: normal ataklar testte devre dışı, yetenek motoru çalışır. Eski ve adayda ilk isabet adımı 53, hasar 56, hedefin itildiği normalleştirilmiş mesafe .044, sersemleme bitişi aynı, efekti besleyen olaylar aynı. Yeni gövdeye özgü performans iddiası yok.
- [Gerçek oyun kareleri](TAS-DEVI-YER-SARSINTISI.webp) ve [sayısal sonuç](QUAKE-OZET.json). Üst koridor HUD örtüşmesi eski sürümde de görüldü; görsel kapsam gereği HUD değiştirilmedi.
- Kullanıcının canlı renkler ve özgün detayların korunması talimatı geçerli. Renk paleti/karakter kimliği sıradaki gövdelerde de korunacak.
- Android / WebGL, fiziksel cihaz ve tam maç ayrı açık. Aday yalnız deney dalında, Play yayını değil.
