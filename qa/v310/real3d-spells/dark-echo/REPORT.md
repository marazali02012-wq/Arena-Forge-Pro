# Arena Forge Pro V310 / Alay’na: Karanlık Yankı (al_death)

Yalnız büyü görseli, `experiment/v310-real3d-effects`. Önceki 24 büyü `2b5fba82004225015857fa30163cbec18baa2ca4`; ürün `e19bc23033c7a80d22f2b4ec084283a6674b4b91`. Kareler Chromium test sahnesi, fiziksel Android veya kullanıcı görsel kabulü değil.

## Yerli kural ve seçim
- Hazırlık .20 sn sonra mevcut takım tokeni yazılır, sonraki kabul edilen kart tüketir. Sv1 bir kopya %50 taban istatistik, Sv4 %70, Sv7 iki kopya. Can için mevcut büyü desteği çarpanı ayrıca uygulanır. Her doğan kopya 20 sn süreli, ayrı gerçek summon; ölen birimi diriltme yok. Gerçek doğuş koridoru/konumu, canlı portal seçimi, fallback, saha kotası ve başarısız çağrı eski kurallara göre.
- ALT3: ölü birimden sahte gölge çıkarmak gerçek kurala aykırı; çağrıdan bağımsız büyük döngü yanıltır; kısa hazırlık mührü ve yalnızca gerçek kopyanın yerinde açılan ayrı 3B kapı seçildi. Hazırlık token tüketildiğinde veya değiştiğinde söner. Kopya arena kotasına takılırsa o kopyanın kapısı açılmaz. [Riot VFX](https://www.riotgames.com/en/artedu/visual-effects) durum ve eylem okunabilirliği, dış varlık yok.
- Normal/düşük 69/44 hazırlık ve 236/140 doğuş üçgeni, 7/4 eşli çizim tavanı, en çok tek WebGL kompozit; eski atlas, karakter/FBX/HUD aynı.

## Tekrar üretim
- Exact eski HTML `737b5a9ff8e3c6cebe8a35cf9cbc15366e1ff7dd295e54dd8522fde7af7f37fe`; aday `98790543609267e94e9042f894effc8a4407f9ad64eb30e660453581eed84b9b`. `python patch.py old.html new.html`; `--reverse` exact.
- `MOVIE=1 bash run.sh`; iki ayarda `python compare.py old-0/result.json new-0/result.json` ve 1; ayrıca `python boundaries.py new-0/result.json new-1/result.json`, `bash fallback.sh` ve `bash red.sh`. Önceki büyülerin ayrık fixture/ölçümleri `FIXTURES` ve `PROOFS` ile `prior-paired.sh`.

## Sonuç
- 72 eşli karşılaştırma (36 senaryo × normal/düşük; 740/800, iki takım, üç koridor). 4836 motor adımı, 2608 çizim adımı, 2684 yeni 3B çizim, 1824 tek kompozit, 1080 eski atlas çizimi. Motor ve eski atlas kayıtları iki sürümde aynı.
- Sv1/Sv4 bir kopya, Sv7 iki; iki takım, koridor dışı geçersiz kart, yetersiz enerji, saha tamamen dolu, yalnız bir kopyalık yer, kabul edilen bir sonraki kart, ikinci bağımsız kullanım ve aynı komutun tekrarı. Ortak portal HP ile iki alternatif koridor, sıfır HP fixture fallback’i ve iki kopyanın 20 sn sonunda motor tarafından kaldırılması. Test ilk denemede bağımsız portal HP varsaymıştı; kaynakta ortak HP kullanıldığı tespit edilip test **ortak HP** olarak düzeltildi. Yeniden başarılı büyü gerçekten yeni token kuruyorsa sonraki kartın yine kopyalanması korunur.
- WebGL yok / gerçek WebGL kaybı ve geri geliş / aynı karede kopyalama hatası: 3×54 adım, eski atlas ve motor aynı. RED eksik doğuş, yanlış koridor ve sahte doğuşu reddetti. 111 gömülü JavaScript parçası sözdizimi kontrolü. [Karşılaştırma](COMPARE.jsonl), [sınırlar](BOUNDARIES.log), [yedek](FALLBACK.log), [RED](RED.log).
- [Normal](NORMAL.webp) ve [düşük](LOW.webp), iki takım. MP4 720×764, 136 kare, 6,8 sn, 509468 bayt SHA256 `349ef138d0b3744eec5fd22cd9e41a6f9bf79e9b945c12b1e39d03875768b5ee`; tam çözümleme ve özel Drive checksum doğrulandı.
- Önceki 24 eşli smoke: 14 ham kayıt birebir, 10 sahne motorun ölçülen koridor çıpasına göre birebir. [Regresyon ve ölçümler](REGRESSION.log).

## Kapanış
Beş kahramanın 25 büyü efekti [test dalında listelendi](../BUYULER.md). Kullanıcı görsel kabulü ve fiziksel Android testi ayrı; ana dal, ürün dalı, canlı sunucu ve Google Play değiştirilmedi.
