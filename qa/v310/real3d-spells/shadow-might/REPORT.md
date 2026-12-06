# Arena Forge Pro V310 / Alay’na: Gölgeli Kudret (al_dark)

Yalnız büyünün görseli. Ürün `restart/v310-original-baseline` (`e19bc23033c7a80d22f2b4ec084283a6674b4b91`) ve önceki 21 büyüden gelen aday (`0d03e809f7b3c76d49d2d0bb63019314518b270c`) ayrıdır. Canlı ve Play kapsam dışıdır.

## Gerekçe
- ALT3: tüm bölgeyi koyulaştırmak, minyonu yeni bir modele dönüştürmek veya yalnız gerçekten güçlenen minyona yükselen iki mor zırh parçası, yeşil oyuk işaretler ve kristaller eklemek. Son seçenek, dost birimini ve bitecek olan gücü sahada gösterir; boş yere hedef işareti çıkarmaz. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) gerçek durumu doğru anlatma; [Heroic](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) beş kahraman ve koridor savaşı referansı. Dış varlık kullanılmadı.
- Native: Sv1 r .12, Sv4 .20, Sv7 tüm koridor; .25 sn sonra mevcut dost hedefleri. 8 saniye, ölçekli .30 × azami can emici kalkanı, 1.3 hasar çarpanı; gerçek HP iyileşmesi veya yeni hasar yok. Mevcut emici kalkanın daha büyük kısmı korunur. Yerleştikten sonra efekt birimin hareketini izler; ölünce veya süre dolunca kalkar. Başka bir büyünün uzunluğu Gölgeli Kudret’e taşınmaz.
- 156/112 gerçek üçgen; 7/4 eşli çizim tavanı, eskiden gelen atlas ve 2B karakter değişmez. WebGL yoksa taban çizim görünür. Fiziksel Android/FPS ve kullanıcı görsel onayı ayrı.

## Tekrar üretim
- `python patch.py old.html new.html`: `88321c763aceca9598cc85d96a840519fe2af3692f9674a924c6fd5e6a149a6a` → `295b90cd4e2bae6f99277f355b962ca9a2cf14905d183e6b964233c0b0a7546a`; geri dönüş `--reverse`.
- `MOVIE=1 bash run.sh`; `python compare.py old-0/result.json new-0/result.json` (düşük grafik 1). `bash fallback.sh`, `bash red.sh`, `python syntax.py new.html`. `B`: Chromium; `NODE_PATH`: Playwright.

İlk adayda mor plaka güçlü eski parlamanın içinde sönük kaldı. V2 genişlik ve yüzey ışığını artırdı; eski atlas, portre ve kalkan aynı kaldı.

## Gölgeli Kudret sonucu
- 68 önce/sonra çifti (34 senaryo × normal/düşük; iki taraf, üç koridor, 740/800), 4.878 gerçek motor adımı ve 1.292 çizim adımı. Tüm motor izleri eşit; 1.809 eski atlas çizimi birebir, 3.330 yeni 3B çizim ve 996 tek kompozit.
- Yerinde/koridor hedefleme, boş alan, bekleme süresi, büyünün aynı ve diğer takım ile çakışması, erken yer değiştirme, ölüm, bağışıklık ve önceden yüksek emici kalkan kontrol edildi. Her yeni 3B çizim, yalnız aynı takımın gerçek al_dark makbuzuna ve o anki birim konumuna bağlı. Native 8 sn bitişi, yenileme, ölüm ve koridor değiştirme ayrıca çizilen karelerde doğrulandı. Kontrol örneklerinde mutlak maç saati ~18.28'de bitiş, ~18.32'de 3B yok.
- Üç WebGL geri dönüş senaryosunda 54'er adım ve aynı 2B atlas: WebGL yok, gerçek context kaybı/geri dönüş ve aynı karede kamera birleştirme hatası (bir beklenen rollback). RED: makbuz yokluğu, yanlış takıma aktarım ve erken bitiş mutasyonları reddedildi. 111 gömülü JS sözdizimi geçerli.
- İki takımlı [normal](NORMAL.webp) ve [düşük](LOW.webp) görsel karşılaştırması. MP4 720×764, 136 kare, 6,8 sn, 608074 bayt, SHA256 `34ca0c8bfe5ebe5c13b0c570888207623f96a5f975c48a98d083cd511d90f95d`; tam çözümleme ve özel uzak kopya checksum doğrulandı. Düşük grafikte 3B tavanı dolduğunda sonraki gerçek hedef eski kalkan efektini korur.
- `boundaries.py new-0/result.json new-1/result.json`; `prior-paired.sh` önceki raporların ayrı probe dosyaları ve `FIXTURES`/`PROOFS` dizinleriyle çalışır. Kaynakta 3B blokların ayrımı test edildi; Gölge Dikilitaşı için ayrıca ölçülü laneY ankraj probu kullanıldı.
- Önceki 21 büyü kontrollü sahne çiftlerinde değişmedi. 14 ham iz birebir; 7 için shader çıktısı oyun motorunun ölçülmüş koridor ankrajıyla karşılaştırıldı. Gölge Dikilitaşı ham ilk tekrarında 2 px yerel başlangıç ankraj farkı vardı; tekrarın native laneY ölçümü hem eski hem adayda doğru konumu, HP ve gerçek kırılma eşitliğini gösterdi. [Regresyon](REGRESSION.log), [senaryolar](COMPARE.jsonl), [süre/ölüm/hareket sınırları](BOUNDARIES.log), [yedek çizim](FALLBACK.log) ve [RED](RED.log) kayıtları.
- Sırada **Gece Kanadı** (al_blades). Fiziksel Android ve kullanıcı görsel kabulü açık; ana dal, canlı ve Play bu değişikliğe dahil değildir.
