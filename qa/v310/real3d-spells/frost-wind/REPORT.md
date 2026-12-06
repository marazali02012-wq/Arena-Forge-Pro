# Arena Forge Pro V310 / Noëlla: Ayaz Soluğu (no_slow)

Yalnız kahraman büyüsünün savaş görseli. Önceki 15 büyü SHA `a193bb4d20e37b197c038b50ca00c0ae5ee397e8`, deneme dalı `experiment/v310-real3d-effects`. Ürün `restart/v310-original-baseline` `e19bc23033c7a80d22f2b4ec084283a6674b4b91`; kurallar, karakter/FBX/HUD, diğer büyüler, Play ve canlı değişmedi.

## Asıl sorun ve seçim
- Eski tek merkez efekti kısa, koridor yönü belirgin değil. ALT3: büyük aynı merkez atlası (yön yok), parlak düz çizgi (hacim yok), rüzgârın arkasında açılan kıvrımlı 3B buz örgüsü ve bağımsız kırağı parçaları. Üçüncü. [Riot VFX](https://www.riotgames.com/it/artedu/visual-effects) görünür eylem/zamanlama için referans; harici varlık yok.
- Native AF334 **bir anda** hedef koridora sersemletme ve Sv4+ don kaydını uygular. Rüzgârın gezmesi görsel sunumdur, yeni mermi/isabet/yavaşlama yok. Sv1/Sv4 1.1 s, Sv7 1.6 s; don 3 s, taban 5 DPS (seviye çarpanı mevcut). Koridorda hedef yokken yalnız döküm izi, hasar yok. Karşı takıma doğru (oyuncu soldan sağa, rakip sağdan sola), sahada gerçek boyut ve koridor eğimi.
- V1 buz plakaları fazla geniş/yoğun görünüyordu. V2 daha ufak köşeli kristaller, kıvrılan kamçı biçiminde katmanlı rüzgâr, aralarda saydamlık ve koyu/aydınlık derinlik değerleri. Normal 824/düşük 248 gerçek üçgen, 4/3 eşli dalga tavanı. Aynı karede varsa eski atlas ve durum işaretleri, WebGL kaybında eski 2B.
 
## Tekrar üretim
- `python patch.py old.html new.html`: `599065ebe3ea1c3be77f6ad351ca2f721c113ff8567480e0c0961ed014f95e43` → `7bf01feff58c7142bcec887a69f28f6ca32942390ae946e87ec5ed262763237d`. `--reverse` byte eşit. Temiz ürün + 36534 B özel zstd SHA256 `2d426db05efa6f63011de388728084082a7bf5e13066544484b92fdcabfec2d8`, restore byte eşit. Tam HTML ve özel adres depoda yok.
- Yerel gerçek Chromium misafir düellosu, motor 40 ms adımı, AF334 ve Canvas/WebGL. `B` Chromium, `NODE_PATH` Playwright. `MOVIE=1 bash run.sh`, `python compare.py old-0/result.json new-0/result.json` (düşük için 1), `bash fallback.sh`, `bash red.sh`, `bash previous.sh <büyü>`, `node mesh-check.cjs`, `python syntax.py new.html`.
- [Normal](NORMAL.webp) ve [Düşük](LOW.webp) gerçek sahne; `proof.py` MP4. Fiziksel Android/FPS, gerçek çevrim içi ve kullanıcı görsel kabulü açık. Sırada Kırağı İğneleri (`no_shield`).

## Sonuç
- [COMPARE.jsonl](COMPARE.jsonl): 60/60 eşli senaryo, 6600 gerçek motor adımı, 1186 çizim adımı, 512 gerçek mesh, 504 tek kompozit. 188 eski atlas çizimi her adımda bire bir eşit. İki grafik ayarının her birinde 256 mesh; çift takım örneğinde karede 2 eş zamanlı rüzgâr.
- İki taraf, üç koridor, 740/800 ve Sv1/4/7. Sersemletme native 1.1→1.6 s; aynı kararda don HP 700→682/678 (Sv4/Sv7) ve hedef dışında HP 617. Kalkan/bağışık hedefin native don kaydı, gerçek hasar sonucu ve sersemletmesi aynı. Ölü, bariyerli, boş koridor, koridor değiştiren, reddedilen komut, çift takım ve Kök Sarsıntısı ile aynı kare ayrı.
- [REGRESSION.log](REGRESSION.log): önceki 15 büyü için seçili gerçek motor/çizim sonucu byte byte aynı. [FALLBACK.log](FALLBACK.log): WebGL yok, gerçek bağlam kaybı/geri dönüşü ve aynı kare kopya hatası; 3×110 eşli, orijinal atlas aynı. [RED.log](RED.log): 1.1→.4 s native sersemletme mutasyonu yakalandı. 111 inline JS ve exact reverse.
- İki takımın gerçek zaman dizisinde sayaç ve HP, kıvrımın geliş yönü, parçaların grup üzerinden geçişi ve çözülme ayrı incelendi. Sağdan ve soldan ters yönler açık; eski don göstergeleri duruyor.
- Video 720×764, 140 kare/7.00 s, 750054 B, SHA256 `46a9d5bc9765267732f9b9e5ea2bda45620f0edccc27353b188b081681102be8`; tam decode ve özel yedekte byte eşit.
