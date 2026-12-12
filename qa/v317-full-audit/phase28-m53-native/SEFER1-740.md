# M53 Kırağı Dokuyucusu · Sefer 1 · 740×360 · kısmi maç kanıtı

Taban: `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`. İzole yama: `374c41f881c5ad7ed4ea588cf1b8516d601bad47`. Doğrulanan aday: `8bd868e1816ac304b9d5c2406c5f766fc69ca1f95127a3414569bd47e12dbafb` (116058262 bayt). Yama tarifi tersine uygulanınca özgün taban döner. Bu commit yalnız QA kaydıdır.

- Yerel, çevrim dışı temiz profilde yalnız test mühürleriyle dokuz gerçek mağaza onayı; minyon normal deste ekranından alındı. Tarihsel test rotasının mağaza/deste/Sefer davranışına ait 20 benzersiz kaynak parçası bu adayda birebir eşleşti. İzinli oyun içi kullanıcı işlemleri dışında maç durumu yazılmadı.
- Sefer 1, 39,64 sn doğal maç, oyuncu/bot 10/5 hamle, rakip portalları yıkıldı, Zafer. Sayfa, çizim ve oyun adımı hatası 0.
- M53 bir kez oynandı. Üst koridorda rakip Cüce Savaşçı UID 5 33,0399 s'de tutuldu; 3 ve 7 numaralı efekt karelerinde gerçek hedef seçildi, merkez ve boyut birebir. Test kaydı painter olaylarını kanıtlar; eklenen savaş ekranı, isabet anına kilitli karşılaştırma karesi değildir.
- Rakip hedefin yanında ters çizim sıralı ikinci uygun minyon yoktu: rekabetçi örnek 0, beklenen yanlış-öncelik düzeltmesinin gerçek maç kabulü açık. Önceki kontrollü 24/24 kanıt ayrı; 800×360 bu adayın doğal M53 maçı olarak doğrulanmadı.
- R1 tarihsel rota hash'i ile adayın hash'i karıştırıldığı için savaştan önce durdu. R2 yalnız doğrulayıcı testi düzeltti; oyun baytları değişmedi. Sonuç sınıfı `native-basic-only`, tam görsel kabul veya entegrasyon değildir.
- Yetkili özel kanıt arşivi doğrulandı: 1323548 bayt, SHA-256 `1544dfe29faeaf9e08776131ef64d87f916eeed50e388fbb79348598c320174c`. Ortak dal, canlı, Play ve fiziksel Android değişmedi.
