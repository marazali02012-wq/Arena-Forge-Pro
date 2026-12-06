# Arena Forge Pro V310 / Noëlla: Buz Çatlağı (no_blink)

Yalnız kahraman büyüsünün savaş görseli. Önceki 17 büyü `fb331b384fa0db148ccc54b502b065a10e30d5d6`, `experiment/v310-real3d-effects`. Ürün `restart/v310-original-baseline` `e19bc23033c7a80d22f2b4ec084283a6674b4b91`. Mekanik, karakter/FBX/HUD, canlı ve Play değişmedi.
 
## Sorun ve tercih
- Eski merkez atlası iyi okunuyor ama buzul kabuğunun zeminle bağı ve alan genişliği sınırlı. ALT3: yalnız mevcut atlası büyüt (hacim yok), geniş düz halka (eski etkiyi gizler), çatlak zeminden yükselen 3B cam-buz sıraları ve merkezde mevcut atlas. Üçüncü. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) okunabilirlik için başvuru; dış varlık yok.
- Alan merkezine bağlı, radius .13 gerçek cast, taban 24 ve yaşayan taşınabilir hedefe .15 yönlü itme. Ölü/engel yer değiştirmez; bağışıklığın hasar ve hareket kuralları aynen kalır. Sv4+ 3 sn yavaşlatma, Sv7 kırılabilir gerçek engel ayrı sistem. Aday buz tarakları gerçek cast noktasında görünür, engelin konumu/görseli/hp/ömrü değiştirilmez. Boş alanda yalnız alan efekti; yapay vuruş/hasar yok.
- Normal 384/düşük 186 gerçek üçgen, 5/3 kısa eşzamanlı efekt tavanı. Şeffaf tabaka üstünde gelişen çok yüzlü kırık buzlar. Eski AFX atlası ve koridor okunabilirliği aynı; aynı karede güvenli 2B geri dönüş.

## Yeniden üretim
- `python patch.py old.html new.html`: `926703f0aea1585374a4aa6eefd53a2a5c419db706ddb184f073802b0c8bcbc8` → `24556aa06f2c5f1efa409bc0c0af134502bb6ed3034fd75c56bd17b09cec5e2a`. `--reverse` byte eşit. Temiz ürün + 38742 B özel delta SHA256 `ece89df40196af71fbe9e817ef7f258fb28a7274663c06c06855184764dfd455`, restore byte eşit. Tam HTML ve özel adres depoda yok.
- Chromium gerçek yerel misafir düellosu, AF334, Canvas/WebGL. `B` Chromium, `NODE_PATH` Playwright. `MOVIE=1 bash run.sh`, `python compare.py old-0/result.json new-0/result.json` (düşük 1), `bash fallback.sh`, `bash red.sh`, `bash previous.sh <büyü>`, `node mesh-check.cjs`, `python syntax.py new.html`. [Normal](NORMAL.webp) / [Düşük](LOW.webp) gerçek öncesi/sonrası.
- Fiziksel Android/FPS, canlı/Play ve kullanıcı görsel kabulü açık. Sırada Kış Barikatı (`no_rewind`).

## Sonuç
- [COMPARE.jsonl](COMPARE.jsonl): 64/64 eşli; 2816 gerçek motor adımı, 1000 çizim, 410 3B mesh ve 410 tek kompozit; 340 eski atlas çizimi adım adım aynı. Normal ve düşükte 205'er mesh; iki takım aynı anda örneğinde karede en fazla 2 görüldü.
- 740/800, normal/düşük, iki takım/üç koridor. Sv1/4/7. Nokta sınırı .97, yakın hedef, başka koridor, yer değiştirme, engel, savunma, bağışıklık, boş, ölü, aktif bekleme, Kök Sarsıntısı ile aynı kare, iki taraf. Kontrol örneğinde .63→.78 / .37→.22, ölü ve bariyer aynı; gerçek Sv7 engelin canı 369, gözlenen süre 10 s; engel örnekte .155 veya .845'te, alan her zaman gerçek hedef noktası.
- [REGRESSION.log](REGRESSION.log): önceki 17 büyünün seçili motor ve çizim kontrolleri eşit. [İlk](RED-viewport-fixture.log) ve [ikinci](RED-root-quake-fixture.log) kayıtlar bağımsız tarayıcı açılışında yalnız düşey koordinatta 2 px farkı saklar. [Tekrar ölçümü](REG-LAYOUT.log) Kırağı/Ayaz/Kök Sarsıntısı'nda gerçek koridor referansını ayrıca doğrudan ölçtü; tekrarın ham kayıtları üçünde de byte byte eşit.
- [FALLBACK.log](FALLBACK.log): WebGL yok, gerçek bağlam kaybı/geri dönüş ve aynı kare kopya hatası 3×44; eski atlas sayısı ve oyun aynı. [RED.log](RED.log): native .15→.08 itme mutasyonu yakalandı. 111 inline JS.
- Görsel denetim: iki takımın gerçek zaman çizgisinde yeni buz tabakaları mevcut merkez atlasını söndürmeden açıklığa yayılıyor, sonra çekiliyor. Ayrı yerdeki gerçek bariyer, HP ve hasar sayıları önce/sonra korunuyor. Video 720×764, 120 kare/6.00 s, 628523 B, SHA256 `f0ea215d1c802cd90fce91532c09f9da069607b3fe72681c8d94fa4a0dabb11b`; tam decode ve özel yedekte byte eşit.
