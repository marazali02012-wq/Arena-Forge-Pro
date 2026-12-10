# A10 Kırık Saat Efendisi – alan ve gerçek hedef / ayrı #18 görsel RED

Dev exact 6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930. 740×360 ve 800×360, iki takım, üç koridor, beş koşul = 60 gerçek yerel 2D tarayıcı koşusu / 9.300 adım. Oyun, kaynak çizimleri, canlı ve Play değiştirilmedi.

| Koşul (12'şer) | Gerçek saat alanı / alınan işaretler |
| --- | --- |
| Geçerli alan | 1.248 çizim; yakın 702 ve 703 hedeflerinde gerçek ilk bir kez 0,52 sn sersem, yenilenen 0,38 sn yavaşlama. |
| Hedef darbeden önce şerit değiştirdi | **0 saat alanı, 0 durum işareti, 0 uygulama**. Gerçek hazırlık el hareketi normal; aşağıdaki eski mor efekt sorunlu. |
| İlk hedef bağışık, yanındaki uygun | Alan 1.248 çizim, sadece uygun 703 işaretlendi. Bağışık 702 işaretlenmedi/kontrol almadı. |
| Hedef etkiden sonra çıktı | Alan ilk şeritte kaldı; ayrılan 702 taze nabız/sersem almadı. Önceki geçerli yavaşlamanın süresi bitene kadar eski etkisi kaldı. |
| Hedef etkiden sonra bağışıklaştı | 702'nin hedef işareti hemen kapandı; yeni yavaşlama yok. 703 gerçek alan içinde etkilenmeye devam etti. |

Süre 2,6 sn; eski işaretler test sonunda yok. Dost, yan şerit ve dış menzil etkilenmedi; hiçbir özel senaryoda HP/portal değişmedi. Mevcut el çekirdeği 40 KayKit Interact poz anahtarı, M55 orijinal SHA d5b6cee5242ffd4cd1951d1ef91b1b8e7d7f0b3e93c075dd06e2eb02a6b22799 ile tam eşleşir. Bunlar el yuvası örnekleridir; yeni kemikli gövde, yeni görsel veya tam A10 estetik onayı değildir.

**Ayrı RED:** İki çözünürlük ve iki yönün gerçek iptal örnek karelerinde, hedef artık başka şeritte ve hiçbir gerçek alan/işaret yokken eski yerde mor darbe beliriyor. Exact izole handler deneyi: AF285_CLOCKS uzunluğu sıfır, ancak genel afp298Emit tek başına #18 atlasını önceki x/şeride 1 sn yayıyor. Mevcut #18 SHA a6a40f45abf3344512c1c9fb5d97681e60eaf9cbff596bc79970617d88f0c436. Kareler gerçek tarayıcıdan; özel #18 çağrısının kök neden ilişkisi ayrıca izole kaynak deneyi, tarayıcı draw-call sayısı iddiası yok. Düzeltme uygulanmadı ya da kabul edilmedi. Olası güvenli yön: yalnız bu mevcut mor onay efektini gerçek alan oluşturulmasına bağla; yasal alan, hazırlık ve statüler değişmesin. Fiziksel cihaz veya çevrimiçi test yok.

Tekrar: A10_SHA=<full SHA> run.py STOCK.html DIR; verify.py DIR STOCK.html M55_KEYS.json. check-source.cjs ve legacy-overlay-probe.cjs saf izole kaynak handler deneyi, gerçek maç yerine sayılmaz.
