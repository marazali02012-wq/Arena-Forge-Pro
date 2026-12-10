# Sonuç ekranından yanlış moda Tekrar Oyna

## 740×360 Chromium / saf yerel oyun
- Ortak kaynak SHA256: bdf9f635a041ec7b407bfb97e6718c877b184823abbc0e52303129c9e923c7c8 (G03 sonrası doğrulanan kaynak).
- İzole aday SHA256: ebed69c5830499be8f91307099964d19afb2e92dab5d7989ba9af3a46dd00c60.
- Stock: Gökyüzü #1 gerçek portal galibiyeti (26 s), DEVAM doğru Gökyüzü lobisi, Geri ana üs, Hikâye Seferi #1 gerçek portal galibiyeti (25 s). Sefer sonuç ekranında Tekrar Oyna, yanlış Gökyüzü #2 maçını başlattı. İlk denemede test seçicisi iki Geri/Ana Ekran kontrolüyle eşleşti; ilk ham çıktı korunur, gerçek hata kanıtı ikinci koşuda.
- Aday: aynı rota, iki doğal galibiyet (31/26 s), aynı Sefer sonucundan Sefer #2 açıldı. Her koşuda kredi 250→515→697→697, kupa sıfırda, iki moda birer tarihçe; düğme tıklaması yeni ödül yazmadı; 0 sayfa hatası. Birinci Sky ve Sefer'de gerçek portal hasarı 39.819; yeni maç tamamlanmadı, başlangıcı ölçüldü.
- Fixture: misafir + yalıtık ağ, başlangıç hikâyesi normal düğmelerle geçildi, açık minyonlara geçerli seviye 20 seçildi; can, hız, fiyat, süre, ödül motoru ve sonuç durumları zorlanmadı. Başlat, Devam, Geri, Tekrar Oyna tıklamaları Playwright gerçek düğmeleri; mod lobisi mevcut uygulama yönlendiricisi ile açıldı.

## Kök neden ve en küçük düzeltme
Üç yönlendirme kontrolü, başka maç bitse bile Sky/Flag `af36Run.lastMode` değerini sonucun modu sanıyor. Adayda custom replay ancak `gameMode` ve `lastMode` aynıysa; doğru mod başlatılıyor. Eski değer saklı kalabilir, ödül/tarihçe ve ilerleme kodu değişmez. Rekabetçi tekrarın çevrim içi kolu değişmedi. `apply.py` tam SHA ve tekil üç çapa ile yazar ve byte tersine çevirmeyi doğrular.

## Ek kaynak testi ve açık işler
Gerçek replay ve setKind fonksiyonlarını çıkarıp Node gölge DOM/kuyruk üzerinde her dosya için 9 kontrol: yanlış Dark/Secret tekrar seçeneğini kaldırma, doğru Sky tekrarını koruma, aktif savaşta tekrar kapalı, online Flag kendi kuyruğu. Bu Chromium/çevrim içi test değildir. 800×360, fiziksel Android, canlı veya diğer tam maçlar açık. Birleştirme yok.

[Özel kanıt paketi](https://drive.google.com/file/d/1Y0dyBKMkUVlWf7JcZuy_zXTWyERC1LR1/view) · SHA256 `5e63581a671a3d8bf90c4fa4dbf0d34ee83658b6fc126d9bef5c443314feae76` · CRC ve Drive kontrolü geçti.
