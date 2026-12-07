# Arena Forge Pro · Savaş akışı geri dönüş adayı

Kullanıcı V312'de savaşı ve karakterleri reddetti. Bu dal yalnız test içindir. Play, ana dal, canlı sunucu ve imzalama değişmedi.

## Kök neden ve düzeltme

1. **Açılış temposu:** V312'nin test botu, ilk 4 saniyelik beklemeyi kaldırmış ve önceki kart aralığını 0,85 sn ön sınır + 1,15/2,35 sn karar aralığına indirmişti. Aynı Arena ve Bayrak senaryosunda bot ilk kartı **0,76 sn**'de attı; test tabanı V311'de **5,16 sn**. Aday ilk beklemeyi ve zorluğa bağlı eski kart aralığını geri getiriyor. V312'nin aynı enerji/oyun komutunu kullanma, gizli kart bilgisi kullanmama ve Bayrak hedefleme kuralları korunuyor.
2. **Karakter:** V312 2B gövdeyi yeni kol/bacak parçalarına ayırıyordu. Reddedilen bu deneme, özel Mızrak Ustası kesimi ve görsel kaydırma katmanı adaydan çıkarıldı. 59 kart kaydı, iskelet pozları, 2B çizici ve eski yedek çizici V311 tabanıyla bayt bayt aynı. Bu, eski 2B çizicinin bütün kol hareketlerinin kusursuz olduğu iddiası değildir.
3. **Yakın dövüş ve geçiş:** Doğrulanmış hareket mesafesi ve tek dar saldırı hamlesi sınırı korundu; gerçek vuruş menzili/hasarı değiştirilmedi. Mezar taşı, sade hasar tepkisi, açılış kararması düzeltmesi, Karanlık Geçit boss engeli ve Hikâye hedef metni korunuyor. Deneysel hasar yazısı filtresi kaldırıldı. Canlı iki cihaz davranışı veya cihaz FPS'i doğrulanmadı.

## Karar ve fikirler

- Seçilen yol: geri dönüşü küçük tut, açılış temposu ve görsel kimliği testle sabitle.
- Karakter iyileştirmesi sonra gerekirse: tek karakter, mevcut görsel, gerçek vurma anı; önce sağ/sol takım ve üç koridor videosu. FBX ham dosyasını eklemek veya toplu animasyon değiştirmek kabul kriteri değil.
- Yoğun büyüde amaç efekti büyütmek değil; hedefi önceden anlaşılır yapmak, etki bitince birimi yeniden göstermek. Bu yaklaşım [Nordeus'un Heroic savaş örneği](https://engineering.nordeus.com/heroic-magic-duel-deep-rl/) ve [Riot'un düşük ayarda oynanış işaretlerini koruma ilkesi](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) ile uyumlu. Hiçbir referans varlığı kopyalanmadı.

## Kanıt

[İlk kartın aynı testteki karşılaştırması](opening-comparison.jpg). Son aday SHA256 `8f3d0ee7cff4d567b66a370d7cb9f65678c8f68b0aa0946d66ad6f3b5d465597`. 740×360 düşük ayar yerel Chromium: 9 mod birer tam motor maçına ulaştı, üç minyon iki takım yönünde görsel/temas kontrolünden geçti. Önceki V312 (tasarımsal olarak reddedilmiş) ve V311 tabanı ayrı ölçüldü. Fiziksel Android ve canlı eşleşme açık; yeni AAB yok.

## Tekrar

`packaging/v312/reconstruct.sh` kesin V312 HTML'yi oluşturur. V311 tabanını üretmek için `v310-source/index.html` ile `packaging/v310-android/patch.zst` üzerine aynı betikteki zstd ve `packaging/v311-android/apply.py` adımlarını kullan, çıktıya `tools/set-version.py 311` uygula. Bu adımın SHA'sı `0b60e2b63dbcc4a20df49a461c2c8c3936ce7c026856249c8e6d0aae94b68adf`.

```sh
python3 qa/flow-recovery/flow-reset.py base-v311.html flow-tempo.html qa/v311/fairbot/apply.py qa/v311/nine-video/apply.py
python3 qa/flow-recovery/contact-keep.py flow-tempo.html exact-v312.html flow-final.html
```

Sonra yerleşik `qa/v311/combat-readability/test.cjs` ile `results.json` içindeki aynı modları, 51150 seed'i ve Hikâye için 1, diğerleri için 14 kart seviyesiyle oynat. Eşleşmiş açılış için betikte açılış kare sayısı 50 yapıldı; oyunun kendisi bu kayıt için değiştirilmedi. `verify.py` karşılaştırılan HTML ve test çıktılarının ortak kayıt dizinini doğrular.
