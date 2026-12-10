# Arena görsel denetimi · gerçek çevrimdışı Kupa Savaşı, 740×360

İki bağımsız gerçek Chromium maçı baştan sona kaydedildi. Exact V319 ve V320 HTML adayları yeniden üretildi. Taze, yalnız yerel misafir profili, oyunun stok Arena kuyruğunun çevrimdışı bot geçişi, gerçek kart sürüklemeleri ve gerçek portal KO'su kullanıldı. Kuyruk mevcut oyun işlevinden açıldı; savaş durumu, hasar, maç saati veya sonuç elle yazılmadı. Eğitim kapatma yerel hazırlık; canlı servis ve fiziksel Android yok.

| Aday | SHA256 (kısa) | Kuyruk → savaş | Motor süresi | Yerleşen kart | Son portal dost/rakip | Doğal sonuç | Yakalanan gerçek kare |
|---|---|---:|---:|---:|---|---|---:|
| V319 | 4ede02f1… | 15,231 s | 45 s | 9 | 37229 / 0 | tek ZAFER | 2169 |
| V320 | 585578e4… | 15,169 s | 41 s | 8 | 23909 / 0 | tek ZAFER | 1881 |

İkisinde 39819 / 39819 başlangıç, sıfır sayfa/capture hata kaydı, bir sonuç. Offline bot ekran üzerinde BOT olarak yazdı. Bu yerel profillerde normal Arena ödülü +25 kupa / +275 kredi; test gerçek sunucu ödülünü doğrulamaz. Rakip kimlikleri ve maç dizileri farklı; sonuçlar V319/V320 mekanik eşitliği veya görsel A/B değildir. Bu nedenle doğrudan kıyas videosu üretilmedi.

## Gözle denetlenen zaman kodları
- V319 kare 00170, 00700, 00850: arama, ortak geri sayım, savaş geçişi; süre ve temel HUD sonraki oyun karesinde görünür.
- V319 kare 01550, oyun saati 02:37: sağ portal üstünde `-17/-370/-648/-463` ve birim/efektler dar alanda. Mevcut **G09/G10** bölgesi, yeni kod değil. Anlık silüet okunurluğu sınırlı; kesin G12 çakışma kanıtı değil.
- V320 kare 01362, 02:39: aynı bölgede sağ portal/kalkan/hasar yazısı kümelenmesi ve sol portal darbe yazısı. G09 açık tutulmalı; tek görüntüde başlık–HP piksel kesişimi ölçülmedi. Kare 01550, 02:30: benzer portal yoğunluğu. G12 onayı veya mekanik hasar farkı çıkarılmaz.
- İki sonuç ekranında ZAFER ve ödüller okunabilir; ilk sandık rehberi sol görsel alanı kaplıyor, temel sonuç düğmesine engel gözlenmedi. G01–G17 ile karşılaştırıldı; ayrı yeni, tekrarlanabilir hata doğrulanmadığı için G18 ayrılmadı.
- [Seçilen gerçek kareler](KANIT.webp), [V319 saniye tablosu](V319-740-SANIYE.csv), [V320 saniye tablosu](V320-740-SANIYE.csv), [makine özeti](SONUC.json).

## Sınırlar ve tekrar
CDP kompozit görüntü zaman damgalarının pozitif medyan aralığı yaklaşık 18 ms olsa da iki kayıt aynı duvar saatinde yaklaşık 98 s ve 27 s kayıt boşlukları içeriyor. Kaydedilmeyen zamanlar doldurulmadı; telemetride sırasıyla 9 ve 14 oyun saniyesi örneksiz. Tam kare kapsamı, 40 ms sabit motor adımı, FPS ölçümü veya tüm 59 minyon kabulü DEĞİL. 800×360, kontrollü seed/başlangıç, G12 koordinat testi ve cihaz kabulü ayrı. Oyun kodu, yayına veya ana çalışma dalına dokunulmadı.

Reprodüksiyon: `apply_v319_exact.py` ve `patch_v320.py` ile aynı iki kaynağı kur; `CHROMIUM=/path/to/chrome python record.py v319.html v319-740 740` ve V320 eşdeğeri. `python collect.py v319-740 v320-740`. Geri dönüş: önizleme dalı/kanıt entegrasyonu atlanabilir; oyunda geri alınacak değişiklik yok.
