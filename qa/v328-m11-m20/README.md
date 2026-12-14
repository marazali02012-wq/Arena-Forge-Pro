# V328 · Ajan 2 · M11–M20 minyon görsel denetimi

Taban: onaylı 3.60.327-M Doruk R4, kaynak `f468af08`, HTML `c4170a64…` (özel, bu depoda yok).
Araç: başsız Chromium 158 (@sparticuz/chromium, WebGL SwiftShader) + Playwright, gerçek bot savaşı,
800×360 ve 740×360. `tools/` klasörü `qa/m59-sweep` aracının kopyası; iki fark:
tarayıcı `/tmp/chromium` ile açılır ve `probe.js` çizim sırasında `Math.random`'u ayrı tohumlu akışa alır.
Böylece görsel değişiklik savaş zarını kaydırmaz ve önce/sonra mekanik kayıtları birebir karşılaştırılabilir.

## R4 denetimi (değişiklik öncesi)

Bayraklar 800 ve 740'ta aynı, sayfa hatası yok. Puan, 2× büyütülmüş savaş karelerinden (duruş, yürüyüş,
saldırı, özel, sersemleme, ölüm/mezar, iki takım) verildi. Hedef 9/10.

| Minyon | Bayrak | Puan | Ana sorun |
|---|---|---|---|
| M11 | - | 7,5 | Asa sabit ve temiz; hafif bulanık, bazı karelerde gövdeye giriyor, savuruşta gövde durgun |
| M12 | jump2 | 5 | Mızrak ucu parçalanıyor/hayalet iz, sap bükülüyor, hamlede etek/bacak yırtılıyor |
| M13 | - | 6 | Balta sapı bükülüyor, baş üçgenlere dağılıyor, sırttaki balta esniyor |
| M14 | - | 5 | Özel karelerde beyaz akıntı/erime izleri, kılıç parçaları |
| M15 | sink-10/11 | 8 | Temiz kareler; silah hareketi az, baş yön değiştiriyor, ayak gölgenin biraz üstünde |
| M16 | nospecial | 8,5 | Temiz; özel (Son Kemik) ölümle tetikleniyor, yer gölgesi yok |
| M17 | - | 7,5 | Temiz ama saldırı neredeyse durağan |
| M18 | sink-12 | 6 | Buz kılıcı akıyor/lekeleniyor, özelde bacaklar parçalı |
| M19 | sink-11 | 3,5 | Kılıç özelde dev perde gibi esniyor, bıçakta delikler |
| M20 | sink-11 | 8 | İyi; gölgenin biraz üstünde süzülüyor |

`sink-N` taban ölçümü: en alt opak piksel zemin çizgisinin N px altında (gölge elipsi dahil), tüm R4 minyonlarında benzer.

## M19 Buz Muhafızı · `m19_blade_layer.py` · 3,5 → 9

- Kılıç bıçağı, kabza ve topuz atlasın boş sağ yarısına alındı; `box` silah öğesi olarak %100 silah kemiğine bağlı sert katman.
  Esneyen perde ve delikler gitti.
- Kılıcın altındaki gövde yalnız gövde çizgisi içinde yeniden boyandı (koyu pileli etek); dışı saydam.
- Saldırı anahtarları `slash` → `thrust`. Uzun kılıç `slash` bitişinde (76°) zemin çizgisinin ~20 px altına giriyordu;
  `thrust` ile kılıç hedefe yatay uzanıyor, ayaklar gölgede. Yalnız çizim anahtarları; hasar zamanı aynı.
- Mekanik: izole çizim RNG'si ile tohumlu bot savaşı 800 ve 740'ta müttefik 135 + rakip 173 kayıt (durum, x, can),
  olaylar ve ölüm anı birebir aynı; hata 0. Bayraklar tabanla aynı (`sink-11`), yeni bayrak yok.
- Aynı koşuda M18 ve M20 kareleri piksel olarak değişmedi (yalnız M19 değişti).
- WebGL yanında zorunlu 2D Canvas yolu (`__AF321_FORCE_2D`, CPU deri önbelleği af318SkinBake) da denendi: kılıç katmanı aynı biçimde sert ve gövdenin önünde çiziliyor.
- Atlas 14,9 → 16,4 KB WebP; ek 4 köşeli tek dörtgen, çizim maliyeti pratikte aynı.
- Kalan not: etek yeni bir çizim ayrıntısı; özel hamle de artık yatay uzanış.
- Girdi `c4170a64…`, çıktı `81c17458…` (numpy 2.5.3, Pillow 13.0.0).
- Kanıt: `/mnt/project-files/v328/evidence/M11-M20/M19/` (önce/sonra GIF ve kare tablosu, 800/740 savaş tabloları, mekanik JSON).
