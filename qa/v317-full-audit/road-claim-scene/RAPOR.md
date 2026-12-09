# V317 · Minyon ödülünü sahnede göster

Önceki küçük yeşil onay çubuğu yerine Kupa Yolu'nda orijinal portre sahnenin odağı. Alınan kart yaklaşık 0,9 saniyede kaide üzerinde öne geliyor; altın yansıma ve hafif parçacıklar sönünce büyük portre ve kalıcı koleksiyon onayı kalıyor. Tam ekran flaş, döngü veya yeni 3D model yok. Hareket azaltmada aynı sahne animasyonsuz. Mevcut ekran okuyucu mesajı korundu.

- Sahne yalnız kaydı doğrulanmış **yeni** ödülde açılır. Önizleme, kilitli ödül, tekrar açılan alınmış kart veya oyun başlatması bu sahneyi oynatmaz.
- 740×360 ve 800×360 yerel Chromium. Mavi Büyücü 450 kupa: kilidin önizlenmesi, aynı orijinal resmin açılış sahnesi, bir koleksiyon artışı, ikinci alım yok, sayfa yenilenince kalıcı. 27 Kupa Yolu minyonu ve 6 mağaza kategorisi değişmedi. Hareket azaltılmış 800'de animasyon yok, portre var. Ödül/fiyat/mağaza ya da savaş motoru değişmedi. Gerçek telefon ve Play değiştirilmedi.
- [Açılışın kareleri](EFEKT.webp): önceki ekran ve yeni 80/370/730 ms. Bunlar tarayıcıda animasyon saati sabitlenip çekilen gerçek karelerdir, bağımsız çizim değildir. [Sonuç](SONUC.json).

Tekrar: python apply.py ONCEKI.html ADAY.html; CHROMIUM=... EXPECT_STYLE=0 python verify.py ONCEKI.html base; CHROMIUM=... python verify.py ADAY.html final; python collect.py base final.

Önceki SHA256: 86f3f2555d83e9714d3f3cb2b1d65293e8040dbe1d8b12b09b9adfe5ea8c3490. Yeni SHA256: 09e2b12264a20c604a6878ea41f7d4123930a37bcdd12a5992b2a2a924e7fd47.
