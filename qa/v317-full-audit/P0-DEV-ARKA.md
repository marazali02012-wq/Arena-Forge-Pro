# P0 — arka koridordaki minyonu takip edebilme

Doğal perspektifi bozup devin içinden ikinci bir beden gösterme. Dev ve arka minyon aynı konum ve boyda; yalnız çok üst üste geldiklerinde, arkadaki normal minyonun zaten oyunda kullanılan takım renkli can dolgusu, canı tam olsa da mevcut HUD yerleşimiyle görünür. Ek kalkan, elmas, dış çizgi, sayı, titreşim, opaklık düşürme yok. Yalnız komşu koridor ve en fazla iki birim, görünmez/gömülü/tutulan birimler hariç, gövde gerçek konumuyla çizilir.

İlk %61 dikdörtgen eşik testi RED: merkezden geçişte küçük birimin gövde bölgesinin yaklaşık %42'si çakışıyordu, gösterge açılmadı. Ölçülen gövde bölgesine göre giriş .38, çıkış .28 ve en çok .13 saniye tolerans. Bu gerçek alfa-maskesi ölçümü değil, ekran gövde sınırı kestirimi. Tam görünmezlik, fiziksel Android, sıkışık kalabalık ve gerçek GPU ayrı test gerektirir.

Geri dönüşlü aday: mevcut `19297ceeee21ca6c5b963c376bf37d8341e3d04a08cfe7ed983141d4aedb2149` sonuna `apply-occlusion-hud.py`; yeni SHA256 `3c5e425a1f6bd509f8d7e4042bd2d9e5fe2b0e76a01d6ab8b14e89badac935f2`. Doğrudan V316'ya uygulama. Eski dallar, mezar taşı ve Play değişmedi.

**Karar: RED; aday uygulanmadı.** Referans: [2D kare](DEV-ARKA-KANIT.webp). İkinci eşikle 740'ta 28 adımın yalnız 12–16 aralığında, 800 aynalı geçişte yalnız 13–15 aralığında arka can göstergesi göründü. Ön koridorda hiçbir koşulda yeni çubuk çıkmadı; durum/değer ve boy aynı. Bununla birlikte mevcut HUD alt sınırı çubuğu başın üstünde değil bazen minyonun silüeti üzerinde gösteriyor. Bu, arkadaki gövde okunurluğunu çözmüyor ve kullanıcıya çözüm diye sunulmuyor. Kanıt/test dosyaları QA için, yama yayın zincirine alınmadı. Ön dev katman onarımı kalır. Arka gövdenin doğal örtüşmesi ayrı açık.
