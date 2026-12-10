# A11 – Delen Buz Mızrağı: mevcut #32 yanlış temas RED

Kesin paylaşılan geliştirme 19865bae4dbfaa2938ab7c476e9dae027c40a937164dc224d4afb28c1f81db29. Yerel gerçek 2D Chromium; 740×360 + 800×360, iki taraf, üç şerit, beş koşul: 60 çalışma, 5.160 adım, her koşul 12 defa. Oyun kaynakları ve kanonik dal değiştirilmedi; yeni sanat, efekt veya Play/çevrimiçi işlem yok.

| Koşul (12) | Son can kaynak/ön/arka | #19 uçuş çizimi | #32 ilk hedef zemini | Mevcut eski geometrik burst çizimi |
| --- | --- | ---: | ---: | ---: |
| Normal | 3000 / 2977 / 2989 | 420 | 372 (geçerli) | 0 |
| Ön hedef hareketle şerit değiştirir | 3000 / 3000 / 2989 | 420 | **372 yanlış** | 0 |
| Ön hedef bağışık | 3000 / 3000 / 2989 | 420 | **372 yanlış** | 0 |
| Ön hedef kalkan emer | 3000 / 3000 / 2989; kalkan 240→217.2 | 420 | 372 (temas gerçek) | 0 |
| Arka hedef zamanında şerit değiştirir | 3000 / 2977 / 3000 | 420 | 372 (geçerli) | 0 |

İlk doğrulayıcı eski geometrik burst çizimini de beklediği için RED ile durdu; hata/çıktı gizlenmedi, bu doğrulayıcı değiştirilmedi. Ham gerçek adımlar ayrı sayıldı: mevcut renderer burstu zaten çizmiyor. Yanlış görünür hedef geri bildirimi **744 #32 draw call**. #19 geçerli atış akışı ve mevcut iki hit korunmalı. Kaynakta #32, gerçek ön temas başarısından bağımsız genel impact wrapper ile eski hedef konumunda çıkar. Ön hedefe gerçek HP hasarı veya gerçek kalkan tüketimi yoksa yalnız #32 raster çizimini durdurma olasıdır. Doğru kalkan emilimini, asıl hasarı, mızrağı ve ikinci gerçek isabeti kaldırmayın. Bu özel düzeltme doğrulanmadı / uygulanmadı; ilk aday eşli tarayıcı koşusu yapılmadı. İzin denetimi, aynı işlemde kaynak ve test beklentisi güncellemeyi kabul etmedi; başarılı olarak işaretlenmedi.

Önceki M38 kaynak 42 KayKit Throw poz anahtarı eec0830d028268fb10d73a059d3c565a8819653dff6a44674f84c9071f52cc5e ile aynı. Mevcut #19 SHA 0a461e019c22b3d0138596ff4b30afd7507eb205785a2b562331754b2474a6a6, #32 SHA 642c3f53c193e80316ad3274ad88bb8a258b95b7109ab41f7d4521ad0893c6ca. İki dev kaynakta (11a5→19865) özel tanımı ve atlas seçimleri aynı. Geometriyi canlandırma veya yeni varlık gerektirmez.
