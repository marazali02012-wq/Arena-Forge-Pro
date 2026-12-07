# Dokuz mod, maç videosu ve Karanlık Geçit sonucu

Gerçek yerel Chromium oyun ekranından 9 açılış, çatışma ve bitiş çekimi. 46,68 saniye MP4 (SHA256 `ce3075848f564429f27ca63789b1c84b022ea1020e80977c26b0383b389d75bf`), [video bölüm sıralaması](chapters.json) ve [görsel denetim panosu](contact.jpg). Video kurgulu kısa kesitlerden oluşur; motorun tüm maçları bitti, oyun hızlandırılmış saatle sürüldü; gösterim fiziksel FPS testi değildir.

- **Karanlık Geçit:** İlk gerçek maçta 26,02 sn'de portal sıfırlandı ve boss hiç doğmadan zafer çıktı. Boss bekleyen modlar listesinden Karanlık Geçit eksikti: ana döngü erken bitince dıştaki boss tetikleyicisi çalışamadı. Yerel Geçit'te portal 1 canla korunur, canlı boss bir kez çıkar; gerçek online ve Gizli Bölge'de bu kural devreye girmez. Boss ölünce koruma kalkar. Yeniden kayıtta boss 31,58 sn'de çıktı, portal 1, boss 151→73 can; oyuncu portalı 0 olunca 33,26 sn'de gerçek yenilgi. Kontrollü RED/GREEN: erken portal, ikinci çağrı, boss öldükten sonra kalkanın kalkması, Gizli Bölge ve gerçek online bağlamı.
- **Yankı:** İlk kayıt aracının ara dalgayı motordan atlatması pencereyi ekranda bıraktı. Ürün hatası değil; kaydı yeniden aldım ve üç ara ekranın gerçek Devam düğmesini kullandım. 4. dalga Ayna Celladı savaşta gözle görülüyor.
- **Hikâye:** Seviye 20 yüksek test destesinin bossu 0,16 sn'de bitirmesi düzenli oyuncu için hata sayılmadı. Önerilen seviye 1 ile tekrar: boss 40,02 sn'de, zafer 42,66 sn'de. Boss canı/denge değiştirilmedi.
- **Açık görsel sorun:** Kule, Gökyüzü ve Yankı'nın kalabalık sahnelerinde hasar rakamları ve bildirimler aynı yerde kümeleniyor; portal önünde küçük birliklerin hareketi zor okunuyor. Himaye edilen düzeltme sonraki incelemede hasar miktarlarını değiştirmeden çizim sıralaması/etiket yükü üzerinden yapılmalı. 9 kesit tüm olası hataları kapatmaz.

## 180 maç denetimi

Dokuz modun her biri 20 ayrı tohum, beş deste seviyesi ve iki tarayıcı grafik ayarı. Her maçta gerçek motor bitişi aranır, açılış/çatışma/sonuç kesiti ve otomatik şüphe listesi saklanır. İlk 9 kayıt ile karıştırılmamalı; GitHub işlerinin sonucu ve insan gözünden video incelemesi henüz ayrı aşama. Ana dal, AAB ve Play değiştirilmedi.
