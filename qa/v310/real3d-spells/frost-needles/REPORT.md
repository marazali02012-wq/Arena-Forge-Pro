# Arena Forge Pro V310 / Noëlla: Kırağı İğneleri (no_shield)

Yalnız kahraman büyüsünün savaş görseli. Önceki 16 büyü `2b2ae880d02ed2b249dc55d75b31593aef09af9e`; `experiment/v310-real3d-effects`. Ürün `restart/v310-original-baseline` `e19bc23033c7a80d22f2b4ec084283a6674b4b91`; hasar, ekonomi, diğer büyüler, karakter, HUD, canlı ve Play değişmedi.

## Sorun ve tercih
- Eski küçük buz patlaması teması işaretliyor ama mızrağın geliş yönü ve art arda darbeleri zayıf okunuyor. ALT3: eski atlası büyüt (yön eksik), çizgi/ışın (hacim eksik), gerçek temas noktasından geriye uzanan yönlü, çok yüzlü buz mızrağı ve dağılan parçalar. Üçüncü seçildi. [Riot VFX](https://www.riotgames.com/it/artedu/visual-effects) okunabilir eylem için referans; dış varlık yok.
- Başlangıç Sv1/4 üç, Sv7 dört native alt olay; her olay yönüne en yakın canlı rakibi yeniden seçer. İlk hedef ölürse bir sonraki yaşayan hedef. Ham 20 hasar, native seviye çarpanı ve 2 s yavaşlama korunur. Sv4+ geçerli pozitif native portal darbesi varsa portal görseli. Sv1 boş veya yıkılmış portalda hayalî 3B temas yok. Gösterim, doğrulanmış isabetten sonra kısa mızrak silüeti; gerçek çarpışma veya hasar zamanını değiştiren mermi yok.
- V1 parçalar fazla iri ve dağınıktı. V2 küçük sivri kırıntı ve dar dağılım; uzun kırağı mızrağı hâlâ yönü gösteriyor. Normal/düşük 160/96 gerçek xyz üçgen, 8/5 eşzamanlı görsel tavanı. Eski 2B atlas tutularak aynı karede kompozit. Karakter/HP engellenmez.
 
## Tekrar üretim
- `python patch.py old.html new.html`: `7bf01feff58c7142bcec887a69f28f6ca32942390ae946e87ec5ed262763237d` → `926703f0aea1585374a4aa6eefd53a2a5c419db706ddb184f073802b0c8bcbc8`. `--reverse` byte eşit. Tam kaynak/özel adres depoda yok. Temiz ürün + 37731 B özel zstd SHA256 `4270e4ea08a52123f6e951a50d7103b05c6bba85962763ad5b34940334c604d9`, restore byte eşit.
- Yerel Chromium misafir savaşı, gerçek AF334 planlı darbe, 40 ms motor ve Canvas/WebGL. `B` Chromium, `NODE_PATH` Playwright. `MOVIE=1 bash run.sh`; `python compare.py old-0/result.json new-0/result.json` (düşük 1); `bash fallback.sh`; `bash red.sh`; `bash previous.sh <büyü>`; `node mesh-check.cjs`; `python syntax.py new.html`. [Normal](NORMAL.webp) ve [Düşük](LOW.webp) gerçek önce/sonra.
- Fiziksel Android/FPS, canlı/Play ve kullanıcı görsel kabulü ayrı. Sırada Buz Çatlağı (`no_blink`).

## Sonuç
- [COMPARE.jsonl](COMPARE.jsonl): 66/66 eşli senaryo, 3168 gerçek motor/1098 çizim adımı, 756 gerçek 3B mesh/427 ortak kompozit. Normal 375 mesh ve karede 6, düşük 381 mesh ve karede 5 görüldü. 442 eski atlas çizimi adım adım bire bir aynı. Konum, hasar, portal, hedef, yavaşlama ve zamanlar aynı.
- İki takım, üç koridor, 740/800, Sv1/4/7. 40 ms kontrollü gözlem: 10.32/10.44/10.64 ve Sv7 10.80. Canlı ön hedef aynı kalır; ölünce [7,5,5,5] veya [7,5,4,1] geçişi. Sv1 boşta yeni temas yok; Sv4/Sv7 boşta yalnız gerçekten portal hasarı varsa 3/4 iz. Yıkık portal, başka koridor, kalkan/bağışıklık, hedef bariyer, hedef koridor değişimi ve çift taraf ayrı.
- [REGRESSION.log](REGRESSION.log): önceki 16 büyünün seçili karşılaştırmaları eşit. İlk Ayaz yakalamasında yalnız ekran Y konumu 2 px oynadı ([RED-viewport-fixture.log](RED-viewport-fixture.log)); [ek ölçümde](REG-FROST.log), iki sürüm gerçek koridor Y'sine aynı toleransla bağlı ve tekrarın ham kaydı byte eşit. [RED-float-fixture.log](RED-float-fixture.log): float32 yaş 1.0'a yuvarlandığı tek çekim çizim aralığı, ±0.000002 ölçüm toleransıyla doğrulandı; oyun kodu değişmedi.
- [FALLBACK.log](FALLBACK.log): WebGL yok, gerçek bağlam kaybı/geri dönmesi, aynı kare kopya istisnası 3×48 eşli; eski atlas aynı. İlk kısmi frame bölmeli testte atlas asenkron açılıyor ([RED-preload-fixture.log](RED-preload-fixture.log)); [fixture](test-warm.cjs) iki sürümde aynı orijinal atlasın yüklenmesini bekleyince bire bir. [RED.log](RED.log): 3→2 native mızrak mutasyonu yakalandı. 111 inline JS; ters yama byte eşit.
- Görsel denetim: oyuncu ve rakip mızrağı ters yönlerde gerçek hedefe bağlanıyor; parçalar temas çevresinde dağılıp sönüyor. Orijinal hasar sayısı ve durum çizimleri duruyor. 

- Video 720×764, 128 kare / 6.40 s, 575352 B, SHA256 `951dc30928c2511fe578f3dbe3258be3bbec4f98b647d2591b7078fd14712383`, tam decode ve özel yedekte byte eşit.
