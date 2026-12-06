# V310 · Kor Yemini (ru_spirit)

Deney dalı: `experiment/v310-simple-fx-cleanup`. Girdi revizyonu `4ad91bfc6ce02b9ea0e3beeef8a68bc5291d8ce0`. Ürün dalı `e19bc23033c7a80d22f2b4ec084283a6674b4b91` değiştirilmedi. Bu, yayın veya Android cihaz onayı değildir.

## Neden ve uygulama

Eski kısa ateşli açılış yerinde. Ardından bütün farklı destekler için aynı küçük altın işaret kılıç/zırh yanında zayıf okunuyordu; aynı karedeki güçlendirilmiş ve güçlendirilmemiş minyonları ayırt etmek zorlaşıyordu. VFX'in durumu anlatması ama silüeti bastırmaması için [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) ve oyun türü referansı [Heroic: Magic Duel](https://nordeus.com/press-releases/heroic-magic-duel-launches-today/) incelendi. Harici görsel, model, animasyon veya oyun kodu alınmadı.

Alternatifler: mevcut ortak işareti büyütmek (diğer destekleri karıştırır), durum sürdükçe tam gövdeyi parlatmak (renkleri ve hasar tepkisini örter), yalnız gerçek güçlendirmede ayak hizasının yanına hacimli özgün arma (seçildi). İlk 0,60 sn korunur; sonra ortadaki kor, bronz kanatlar arasında hareket eder. Blender Cycles ile sekiz şeffaf kare: 96×80, tek WebP atlas/tek Canvas çizimi, ağ isteği veya yeni oyuncu modeli yok. Düşük grafik modunda aynı dosya, düşükte saniyede yedi, normalde on bir atlas adımı; fiziksel cihaz performansı ölçülmedi.

Kaynak belleği (WeakMap) yalnız gerçekten etkilenen dost minyona yazılır. Onaylı çarpma, hedef seçimi, 1,30 saldırı gücü, Sv4 hareket desteği ve Sv1/Sv4 8 sn, Sv7 11 sn aynı. Daha güçlü mevcut çarpan 1,80 iken yeni arma kullanılmaz. Daha sonra başka buff/grow görseli alınırsa ortak işaret orijinal davranışına döner. Geçersiz WebP de eski işarete döner. Ölüm ve süre bitiminde ayrı arma yok. Orijinal 2D karakter/animasyon, HUD, hasar yolu ve dış dosyalar aynı.

## Tekrarlama

- `blender -b -t 4 -P render.py -- frames && python atlas.py` bağımsız özgün atlas üretimi.
- `sh run.sh ORIGINAL_INDEX`: exact bir önceki HTML SHA'sını ister, kontrollü gerçek `af327Cast`, 40 ms oyun tick, önce/sonra PNG'ler ve video; Chromium `B`, Playwright `NODE_PATH`, Python Pillow ve FFmpeg gerekir. Dış ağ istekleri testte kesilir. Tam maç değildir.
- `scope.py` dört görsel eklemeyi tersine çevirir ve orijinal HTML ile tam bayt eşliği ister. Hatalı kanca beklenen testi geçmemeli (RED); bozuk atlas aynı ortak işarete dönmeli.
- Geri dönüş: yeniden kurma zincirinin yalnız son Kor Yemini adımını çıkar, ardından taban HTML SHA'sını doğrula. Ana dal, Play Store, canlı, çevrimiçi maç ve fiziksel Android kapsam dışı. M03–M59 bütün normal hareket/darbe/FBX onayı değildir.

## Doğrulama

- [Normal grafik / 740×360](NORMAL.webp) ve [düşük grafik / 800×360](LOW.webp) gerçek oyun kareleri gözle karşılaştırıldı. Başlangıç ışığı, iki takımın ayrı bitişi ve hasar yazıları korunuyor; arma ayak yanında kalıyor. Video aynı canlı oyun karelerinin eş yakın çekimidir, tam maç değildir.
- [48 eşli senaryo](COMPARE.json), 14.688 motor adımı, 2.912 eşli Canvas karesi. Her iki takım/üç koridor/Sv1-4-7, boş koridor, eşzamanlı iki taraf, ölme, başka kaynakla örtüşme, güçlü önceki etki, yürüyüp vurma. 1.412 orijinal efekt çizimi aynı; 2.994 yeni arma çizimi tam aynı sayıda genel işaretin yerini aldı. Hedef, can, portal, olay kuyruğu, zaman çizelgesi, yürüme, bekleme ve büyü değerleri eş. Kontrollü hareketli örnekte ilk gerçek vuruş 4,16 sn sonunda hedefi 700'den 670'e düşürdü; bitiş canı her 4 çalıştırmada 458.
- 111 gömülü JS sözdizimi denetimi; [RED](RED.log) eksik kancaya beklenen hata; [bozuk WebP](BROKEN.log) eski çizime geri dönüyor. Kaynak kontrolü dört ekleme çıkarılınca tam byte eşleşti.
- İzole HTML SHA-256: `2764b080d49110846d182a92b002ba0206bb2f3023b995db23692d54912d5a2d`. Atlas 18.548 bayt, SHA-256 `67480f2491fb396081b90982b5ce39bd867d9af1fcdfa6a330c208d6a3ada018`. Bunlar test dalına aittir; canlıya taşınmadı.
