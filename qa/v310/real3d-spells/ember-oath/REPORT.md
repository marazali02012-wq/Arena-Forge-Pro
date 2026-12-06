# V310 · Gerçek 3B büyüler: Kor Yemini

Yalnız büyü efekti. Exact taban, Rüzgâr Siperi pilotu `96a899bc88be3f6c767286d3790aaf7de8df6c8f` ve HTML SHA256 `f741481d47b26e5f934dfd7303c664ea362a389965081d497209ae6d632160bd`. Eski kullanıcı reddi alan atlas denemesi kullanılmadı. Ürün dalı, karakterler, 2D animasyon, arayüz, canlı ve Play değişmedi.

## Neden ve tasarım

Orijinal kısa ateşli büyü açılışı aynı. Kalıcı 2D genel halkayı büyütmek diğer desteklerle karışır; tam gövdeyi boyamak zırh/ saldırı okunurluğunu azaltır; aynı rüzgâr sarmalı da iki büyüyü aynılaştırır. Bu nedenle Kor Yemini'nin göstergesi yalnız gerçekten güç alan dost birimin ayak yanındaki dönen, çatlakları aydınlanan 3B kömür ve ateş kümesidir. Siyaha dönük katı kömür, sıcak ince damar/kenar ve asimetrik kor tepesi ayrı yüz normalleriyle anlık ışık alır. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) ve [Heroic](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) tür ve okunurluk referansları; hazır görüntü, model, atlas veya harici kod alınmadı.

- `ru_spirit` kaydı yalnız görsel WeakMap'tedir. 0,43 sn gecikmeyle özgün 3B kor, sadece mevcut 1,30 çarpan ve aynı süre kaydı aktifken orijinal genel halkayı değiştirir. Önceki güçlü çarpan, sonradan başka destek/büyüme, nedensiz başka takım/koridor ve ölüm kendi durumunu korur. Zayıf/diğer durumlar için yeni kor yok. Orijinal açılış, Lv1/Lv4 8 saniye, Lv7 11 saniye ve Lv4 hareket desteği değişmedi.
- Rüzgâr Siperi ile **aynı** ayrı WebGL yüzeyi, farklı üçgen geometri ve malzeme. Normalde en fazla 8, düşükte 4 kor kümesi; bütün anlık büyü bileşimi Canvas'a kare başına en çok bir kez aktarılır. Düşük ayarda daha az kömür ve yüz. WebGL yok ya da bağlam kaybolursa asıl genel halka çalışmaya devam eder. Fiziksel Android performansı ölçülmedi.

## Tekrar

`sh run.sh ORIGINAL_INDEX` exact Rüzgâr pilotu girişi, Chromium için `B`, Playwright için `NODE_PATH`, Pillow ve FFmpeg ister. İzole gerçek oyun motoru ve 40ms kontrollü adımlar; tam maç değildir. `scope.py` görsel yamayı geri yürütür ve önceki Wind HTML ile bayt eşliğini ister. İptal/geri dönüş: yalnız bu Kor Yemini yamasını atla; önceki Rüzgâr çalışmaya devam eder.

İlk tamamlayıcı tarayıcı koşuları aşırı eşzamanlı açılışta [altyapı zaman aşımına uğradı](INFRA-INITIAL.log). Aynı kodla kontrollü kısa testler sırayla yeniden başlatıldı; aşağıdaki sonuçlar yalnız tamamlanan gerçek koşulardan alınır.

## Doğrulanan sonuç

- [50 eşli senaryo](COMPARE.json), 15.300 motor adımı, 2.340 eş çizim, 658 orijinal açılış çizimi aynı, 3.142 gerçek 3B kor kümesi çizimi. İki takım / üç koridor / 740×360 ve 800×360 / Sv1-4-7 / güçlü önceki destek, yeni kaynak, eşzamanlı iki taraf, boş koridor, ölüm, hareket ve vuruş. Can, hareket, büyü süresi ve durum izleri eşleşti. Hareketli örnekte karşı hedef her iki sürümde 458 HP ile bitirdi.
- Rüzgâr Siperi ve Kor Yemini birlikte 14 kaydedilmiş karede tek yüzeyde birleştirildi. [Yalnız Rüzgâr eski](WIND-BASE.log) ve [yeni](WIND-NEW.log) koşuların savaş verisi ve görsel çağrı ölçüleri aynı. Küme başına normal 530, düşük 204 üçgen; cihaz FPS verisi değildir.
- [Normal](NORMAL.webp) ve [düşük grafik](LOW.webp) gerçek önce/sonra kareleri görsel olarak denetlendi. [WebGL yok](FALLBACK.log) denetiminde eski halka ve aynı mekanik, 0 3B bileşim. [Bağlam kaybı ve geri gelişi](LOSS.log) Chromium'da gerçek uzantıyla doğrulandı. [RED](RED.log) görsel kaydı kaldırılınca beklenen doğrulamayı geçmedi. 111 gömülü JS sözdizimi, kaynak kapsamı ters yama ve exact yeniden üretim başarılı.
- Aday HTML SHA256 `4617d4ffd5d14f298a624398e1fc80ded34cb46208cd88c59986b213035c8456`. Yalnız deney dalında. Kullanıcı görsel kabulü, fiziksel Android ve tam maç ayrı.
