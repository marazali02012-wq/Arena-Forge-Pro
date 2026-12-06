# Arena Forge Pro V310 / Alay’na: Gece Kanadı (al_blades)

Yalnız büyü efekti. Önceki 22 büyü `9da8bc6225d94da038afc7c659d9bec34b0b556f`, ürün `e19bc23033c7a80d22f2b4ec084283a6674b4b91`. Ürün, canlı, Play, animasyon ve karakterler ayrı.

## Kök neden ve seçim
- Native .45 saniye hazırlık ve çözüm anında koridor yönüne göre ilk canlı rakip; mekanik fiziksel mermi simülasyonu değil. Geometrik 3B uçuş sadece hazırlık görseli; çarpma ve alan yerini yalnız değişmeyen gerçek isabet belirler. Boş koridorda patlama, hasar, portal teması veya alan yok.
- Native taban 34 alan hasarı; r .09, Sv4 +3 sn temel yavaşlatma, Sv7 4 sn alan. Seviye, mod ve koruma çarpanları aynı. Rakip koridor değiştirir veya düşerse native başka ilk hedef seçebilir. Uçuş tahmini veya efekti hasar kararı değildir.
- ALT3: büyük yer patlaması tek başına kaynağı anlatmaz; kartalın düz sprite yeniden boyaması hacimli dönüşü çizmez; kanatları olan yönlü 3B kartal ve gerçek darbe noktasından tüy parçaları seçildi. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) durum okunabilirliği; [Nordeus Heroic](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) koridor savaşı referansı. Harici varlık yok.
- Gerçek 188/88/22 (düşük 140/48/12) üçgen: uçuş, isabet, alan. 4/2 eşli olay sınırı, tek kompozit. Eski atlas korunur; fiziksel Android FPS ölçülmedi.

## Tekrar
- `python patch.py old.html new.html`: 295b90cd4e2bae6f99277f355b962ca9a2cf14905d183e6b964233c0b0a7546a → c926aee8821eb36f83854604bac221db91039668ee5ae062b5c843c31855fb5f; `--reverse` byte eşit.
- Chromium/Playwright: `MOVIE=1 bash run.sh`, `python compare.py old-0/result.json new-0/result.json` ve düşük 1; `python boundaries.py new-0/result.json new-1/result.json`, `bash fallback.sh`, `bash red.sh`, `python syntax.py new.html`. Önceki büyülerin ayrık fixture kaynakları `FIXTURES` ve sonuç dizini `PROOFS` ile `bash prior-paired.sh ...`.

## Test ve görsel denetim
- 68 önce/sonra çifti (34 senaryo × normal/düşük, iki takım, üç koridor, 740/800). 4.338 motor adımı ve 1.360 çizim adımı. İki sürümde motor izleri ve 630 eski atlas çizimi aynı. 1.338 yeni 3B geometri çizimi ve 1.069 tek kompozit.
- Doğru ilk hedef, AoE sınırı, korumalı/bağışık hedef, ölünün veya koridor değiştirenin atlanması, portala zarar vermeyen boş koridor, bekleme süresi ve iki takım çakışması. Sv4 yavaşlatma yeri ve Sv7 alanın gerçek isabeti izlemesi doğrulandı. İki ayardaki doğal örnekte alan, isabetten dört saniye sonra ilk örneklenen ~14.52 maç saniyesinde yok.
- Üç WebGL geri dönüş senaryosu 54'er adım: WebGL kapalı, gerçek bağlam kaybı/geri gelişi, aynı karede birleştirme hatası (bir beklenen geri dönüş); motor ve 2B atlas aynı. RED gerçek olmayan boş patlama, kaydırılmış isabet ve uçuşun kaybını reddetti. 111 JS parçası sözdizimi geçti.
- [Normal](NORMAL.webp) ve [düşük](LOW.webp) sahne, iki takım. MP4 720×764, 136 kare, 6,8 sn, 599716 bayt, SHA256 `0bd2e05a020705e73aa9f35f92a742c6129c7ad39c4e007425607927e6d750a4`. Tam video çözümleme ve Drive checksum doğrulandı. [Motor ve çizim eşleri](COMPARE.jsonl), [olay sınırları](BOUNDARIES.log), [geri dönüş](FALLBACK.log), [RED](RED.log).
- Önceki 22 büyünün kontrollü sahne çiftleri eşit. 14 ham iz birebir; sekizinde shader çıktısı motorun ölçülen koridor çizgisine göre eşitlendi (örneğin önceki Gölgeli Kudret’in ilk HTML çiziminde 2 px native yerleşim farkı, doğru görüntü çıpasını değiştirmiyor). [Regresyon ve ölçülen çıpalar](REGRESSION.log).
- Sırada **Karanlık Boynuz** (al_drain). Kullanıcının görsel kabulü ve fiziksel Android ayrı; canlı, ürün dalı ve Google Play değiştirilmedi.
