# Arena Forge Pro V310 / Alay’na: Gölge Dikilitaşı (al_clone)

Yalnız kahraman büyüsünün savaş görseli. Önceki 20 büyü `bd1b00f445a7e043021f321e12b9eb656be5eecc`, `experiment/v310-real3d-effects`. Ürün `restart/v310-original-baseline` `e19bc23033c7a80d22f2b4ec084283a6674b4b91`. Mekanik/karakter/FBX/HUD, canlı ve Play aynı.

## Tercih ve mekanik
- Eski engel kuvvetli bir sahne işareti olarak korunur. ALT3: kalıcı modeli değiştirmek (silüet/HUD ve yük), ortak buz kaplaması (başka büyüyle karışır), gerçek al_clone doğuşunda mor damarlı, çok yüzlü koyu dikilitaş ve sahada gerçek yıkılmaya bağlı taş parçaları. Üçüncü. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) gerçek eylem/okunabilirlik referansı; dış varlık yok.
- Native gerçek konum sınırı oyuncu .14–.49 / rakip .51–.86. Taş engel süresiz, hasar canı sıfıra indirirse kalkar. Sv1'de yıkılma hasarsız; Sv4+ native 28 taban alan, r .1; Sv7 daha fazla HP. Yeni efekt bu kuralları değiştirmez. Oluşum yalnız gerçekte doğan taşa, yıkılma yalnız sahibi olduğu gerçek ölen taşa. Kış Barikatı/Buz Çatlağı guardian’ına yeni Gölge efekti yok; sahte süre sonu yok.
- Normal 194/düşük 120 gerçek üçgen; 7/4 eşli olay tavanı. Eski oluşum/karakter/duvar/HP aynı. Gerçek yıkılma animasyonu yeni başlarken önceki doğuş hemen kalkar.
 
## Tekrar üretim
- `python patch.py old.html new.html`: `55f99a821d576feffd46d23b4c159e9a6dc89e6defbd71599fdaf4acd59b01b6` → `88321c763aceca9598cc85d96a840519fe2af3692f9674a924c6fd5e6a149a6a`. `--reverse` byte eşit. Temiz ürün + 42417 B özel delta `3b5f98ce7bf45b6e00525eb6c76389498ca3d52ef95f670edb250e22860bf091` exact. Tam HTML ve özel link depoda yok.
- Chromium gerçek misafir düellosu ve AF334. `B` Chromium, `NODE_PATH` Playwright. `MOVIE=1 bash run.sh`; `python compare.py old-0/result.json new-0/result.json` (düşük 1); `bash fallback.sh`, `bash red.sh`, `node mesh-check.cjs`, `python syntax.py new.html`. [Normal](NORMAL.webp) / [Düşük](LOW.webp) gerçek sahne. Fiziksel Android/FPS, canlı/Play ve kullanıcı görsel kabulü ayrı. Sırada Gölgeli Kudret (`al_dark`).

## Sonuç

- 68 önce/sonra karşılaştırması (34 senaryo × normal/düşük; 740/800 genişlik, iki takım, üç koridor), 6.136 motor adımı, 1.274 çizim karesi. 662 yeni mesh çizimi, 644 tek kompozit, 948 birebir eski atlas karşılaştırması. Aynı anda en fazla iki yeni olay gözlendi. Motor çıktıları eşit.
- Saha sınırı, seçilen konum, seviye, 26,8 sn boyunca doğal kalıcılık, hasarla gerçek yıkılma, Sv1'de hasarsız yıkılma, Sv4+ alan hasarı, Sv7 dayanıklılık, tıklama/yıkılma ayrımı, çift taş, yabancı bariyer ve bekleme süresi reddi kontrol edildi. Sv4 örneğinde yakın hedef 700 → 665, uzak ve diğer koridor hedefleri değişmedi.
- Önceki 20 büyü regresyonu eşit; altı vakada ilk render çizim konumu göreli hizalandı ve ayrı ölçümde raporlandı. 10 stok/pilot mekanik vakası birebir. GPU yokluğu, gerçek WebGL kaybı/geri gelişi ve aynı karede kompozit hatası senaryolarının 54'er kontrolünde 2B yedek ve kurallar korundu. RED testi, kalıcı engeli süreli yapan değişikliği yakaladı. 111 gömülü JS parçası sözdizimi kontrolünden, ağ yapısı 194/120 üçgen kontrolünden geçti.
- İki takımlı önce/sonra MP4: 720×764, 136 kare, 6,8 sn, 612233 bayt, SHA256 `87fb8cdda641fd589e648e93e49a831f5bb59f1891ebbdc786e9c5c0b5e0288c`. Tam video çözümü ve özel uzak kopya SHA doğrulandı; sahne karşılaştırmaları yukarıdaki panolarda.
