# V320: Yankı giriş/çıkış bellek ve dinleyici takibi
**Karar:** Küresel savaş girdisi dinleyicilerinde tekrar birikme doğrulanmadı. CDP'nin tüm hedefleri sayan dinleyici toplamı artıyor; kaynağı açık. Kısa senaryoda büyük JS heap artışı görülmedi; bu tam maç, GPU/RSS, Android veya sürüm kabulü değildir. Uygulama yaması yok.

Stok SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, Chromium 142.0.7444.59, çevrimdışı. 740×360 ve ardından 800×360, aynı sayfada her genişlikte beş gerçek Yankı giriş → yerleşim → erken çıkış → ana üs döngüsü. Menü açıcı test noktası ve aynı kartın hazırlanması kontrollü; Başla/Çıkış ve kart sürükleme gerçek UI. 10/10 tamamlandı, yakalanan sayfa hatası yok. İki gerçek savaş resmi gözle incelendi: iki yönün birimleri ve üç koridor görünür. Stok yazılım WebGL algısı Canvas yedeğine geçti; donanım WebGL ölçülmedi.

| Ölçü (ana üs, zorunlu GC sonrası) | 740×360 | 800×360 |
| --- | --- | --- |
| JS heap, MiB: soğuk → dönüş 1…5 | 62.62 → 64.82 / 64.83 / 65.03 / 65.18 / 65.20 | 62.37 → 64.55 / 64.59 / 64.86 / 64.94 / 64.97 |
| Chromium CDP JS dinleyici: soğuk → dönüş 1…5 | 679 → 777 / 787 / 797 / 797 / 803 | 691 → 789 / 799 / 803 / 811 / 817 |
| Tarayıcı window/document alt kümesi | 160 → 170 / 170 / 170 / 170 / 170 | 160 → 170 / 170 / 170 / 170 / 170 |
| Sıcak JS heap farkı (5−1) | +0.38 MiB | +0.42 MiB |
| DOM node, sıcak fark (5−1) | +13 | +14 |

İlk +10 uzun ömürlü kayıt doğrudan yığın izinden: 8 korumalı savaş kartı sürükleme (`afBattleDragBindGlobal`), 1 kez Echo sonuç yönlendirme, 1 kez emote paneli dış tıklama. Sonraki girişlerde bu üç site yeni kalıcı kayıt eklemedi. Ek 740 doğrulaması (5/5, ayrı WeakRef izleyici): yerel `addEventListener` yaşayan toplamı soğuk 207, sıcak her çıkış 223; bağlı olmayan hedeflerde kayıt sayısı 17→17, büyümedi. Tam 12 kart kaydı, o turun mevcut dört düğmesine aitti (pointerdown/click/contextmenu); önceki turdan bu üç noktada eski hedef izlenmedi. CDP tüm hedefler 691→791→805→811→817→817. WeakRef izleyici güçlü DOM/callback referansı tutmaz, ancak metadata üretir ve `onload`/`onerror` gibi IDL atamalarını, once/AbortSignal kayıtlarını veya içeriden kurulan işleyicileri saymaz. Bu nedenle toplamın farkı ne global ne kart düğmesi sızıntısı olarak sınıflandırılabilir.

Savaş bitmap havuzu bu kısa senaryoda kullanılmadığından atlas stres kabulü verilmez. Eski +49 MiB süreç RSS bulgusuyla bu bölümün JS heap ölçüsü karşılaştırılamaz. En iyi sonraki teşhis: IDL olay atamaları ve süreli önbellekleri ayrı ölç; ardından geniş ve değişken birlik kadrosuyla uzun maçta Android gerçek WebView/RSS. G15 zamanlayıcı RED kararı değişmedi.

- [740 normalize ham kayıt](echo-listeners-740.json), [800 normalize ham kayıt](echo-listeners-800.json), [WeakRef sahiplilik kaydı](echo-listeners-weak-740.json).
- [Ham taban verisi ve iki gerçek ekran, özel Drive ZIP](https://drive.google.com/file/d/1-Nl738hbqyhsvUE3G7l2bAFvVZFTZdvb/view), 1.222.299 B, SHA256 `2dab8d502af1dd3869f8cda8595a9465e2faea457fb16aeed2a5edc865b6c5aa`; ZIP ve içerik manifesti doğrulandı.
