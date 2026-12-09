# H10 · İki takım tek Kolosus canını düşürüyor

İzole V317 deneyinde normal Kolosus orta koridorun ortasına sabitlendi. Eski motorun birimi düşman olarak saklama ve çizme biçimi korunurken, yalnız bu işaretli boss iki takıma da normal bir saldırı hedefi olarak açıldı. Aynı taraftaki diğer birlikler hâlâ hedef olmaz. Hasar değeri seçilmedi veya dışarıdan yazılmadı: gerçek motor isabet hattındaki düşüş ölçüldü. Can yalnız motor görüntüsünden iletilir; tarayıcı kart komutuyla can değeri gönderemez.

- 740×360 ve 800×360: dört gerçek test ekranından Orman Okçusu kartı ve orta koridor seçildi. İki rakip takım aynı boss'a vurdu. Dört ayrı tarayıcı da her saha görüntüsünde aynı boss canını gösterdi; yeniden bağlanan koltuk da son görüntüyü aldı. Hata sayısı 0.
- Normal rastgele açılışla 740 geçti; ilk 800 koşusunda 26 saniyede iki takımın vuruşu birden görülmedi. Bu kırmızı sonucu yok saymadım. İki çözünürlükte aynı kontrolü tekrarlamak için gerçek destedeki Orman Okçusu kartının açılış eli konumu sabitlendi; yenilenen iki koşu geçti. Tüm kartlar ve doğal maç çeşitliliği bu sonuçla kabul edilmez.
- KOLOSUS-ORTAK.webp gerçek V317 sahası ve ayrı denetim ekranı. İki takımın ayrı vuruşları ve önce/sonra can fixed740/coverage.json ve fixed800/coverage.json'da.

Boss'un iki tarafa karşı kendi saldırı davranışı, yürüyüşü, sıfır can sonrası tek ortak sonuç ve ödül açık. Bu üretim oyununun tarafsız boss davranışı değildir; yalnız yerel aday. Android, Play, canlı ve 1v1 değişmedi. Geri dönüş: bu QA klasörünü geri al.

Test: `node check.cjs`; `QA_WS_MODULE=<ws-mutlak-yol> CHROME=<chromium> python browser.py <tam-v317-html> <çıktı> 740` ve 800 için tekrar.
