# Ortak aday bağımsız savaş QA — üç koridor, iki doğal bot maçı

Tam SHA256 `8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351` (entegrasyonun paylaştığı A07/A12/Q08 içeren yedili aday). Farklı bir ortak revizyon için sonuç genellenmez.

- Gerçek 740×360 ve 800×360 Chromium Canvas, iki bağımsız misafir profili ve yerel Arena botu. Test adayının Arena giriş adaptörü çağırıldı; kartlar sonrasında gerçek kullanıcı arayüzünde sürükle-bırak ile kullanıldı. Can, hasar, oyun saati, enerji, oyuncu kadrosu, bot veya sonuç değiştirilmedi. Canlı rakip/eşleşme veya fiziksel cihaz değildir.
- Gerçek kaydedilen bırakma: 10 / 9; takım/sürü kartlarından 14 / 13 asker çıktığı olayla görüldü. Üç koridora gerçek birim yerleşti. Tepe 12 / 11 birim.
- İki maç rakip portalının 39.819→0 olmasıyla yaklaşık 59,14 / 58,55 savaş saniyesinde doğal bitti. Yerel zafer birer kere (+25 kupa, yenilgi 0), hata 0. Oyuncu portalı 17.857 / 30.645; profil başlangıç [0 zafer, 0 yenilgi, 0 kupa] → [1,0,25]. Sonuç ve koridor ekranlarından 8 kare gözle incelendi.
- İlk QA hook sürümünde paylaşılan HTML'in satır sonu çıpası yanlıştı; başlamadan durdu. Ayrı sayısal çizim gözlemi regex hatası içerdiğinden bu koşudan sayı çizimi hakkında olumlu/olumsuz iddia yok. Gerçek portal ve maç sonu sonuçları bağımsız oyun durumuna ve ekran görüntüsüne dayanır.
- Kaynak/ortak dal/Play/üretim değişmedi. Yeniden üretim: `CHROMIUM=… python shared-natural.py [HTML] [SHA] [OUT]`; `python shared-natural-compare.py [OUT] [SHA]`.

[Özel Drive maç ve sonuç görüntüleri](https://drive.google.com/file/d/16H-9bKdJupElRwwY6NNu5kt6gIaMotol/view) SHA256 `8183899b58a90e3a70f1ab6bf3fd99eec25fac1484b18efbfefde70402f79c62` geri okundu.
