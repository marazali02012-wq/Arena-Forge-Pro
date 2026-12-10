# Faz 28 · İzole arayüz birleşim adayı

**Taban:** Git `614c344bb0937d5ad77a66c4d878a809a9b5d7c6`; exact özel HTML SHA256 `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`. Bu taban doğrulanmış Sefer sonuç ekranı ve Yankı rehber katmanını içerir. Önceki yedek ve ortak oyun işaretçisi değişmez.

| Tek taşınan değişiklik | Kaynak commit | Kapsam |
|---|---|---|
| Sezon Etkinliği | `b2aa59ded716e4e3630dade4c5570e579fff3d75` | Geçmiş hedef için yanıltan GİT kaldırıldı, gerçek AL korundu. |
| Kupa Yolu | `c5be1eb8868035b709441a442b60a0e0ac7682fe` | Kalıcı makbuz gerçek parça farkını adediyle gösterir. |
| Gök Adaları | `343d9c030aaee20f2fd156d8b4cdfac0284e1470` | Rehber, ada bonusu ile genel maç ödülünü ayırır. |

**Birleşik aday:** `a3fb7defeb4084006684f3438ce3f964bbcb7a198d4ac1b878b8c68de7b5c2e0`, 87.515.005 bayt. Orijinal üç yama dosyası GitHub'daki blob SHA'larıyla eş. Sekiz yeni bağ birbirine ve eski Sefer/Yankı bağlarına çakışmıyor. Altı ileri ve altı ters grup sırası bayt düzeyinde aynı; Beş grubu kanonik Faz 28 üzerinde tek akışta uygulama da aynı sonucu üretti. Sefer ve Yankı karakter dizileri aynı. Ödül değerleri, kayıt kuralları, savaş motoru ve canlı servis değiştirilmedi.

## Yeniden üretim / geri dönüş
- `python compose.py TABAN.html`: salt okunur doğrulama; giriş ya exact 614c344 özel HTML ya da exact ilk Faz 28 HTML olabilir.
- `python compose.py TABAN.html --output ADAY.html`: yalnız yeni hedefe akışla yaz.
- `python compose.py ADAY.html --reverse --output GERI.html`: önceki doğrulanmış `dc9d0b…` exact HTML'yi geri üret. Tabanın kanonik atası `d47d0712…` aynen korunur.
- `CHROME=... bash run-smoke.sh TABAN.html KANIT_DIZINI`: yerel Chromium, yedi seri ileri prova. Tam HTML ve varlıklar Git'e girmez. Yerel sunucu mmap parçalarını akışla yollar.
- R1.2: TRACE-DEBUG, FRAME-AUDIT, RED-TEST, REGRESSION-GATE. Bu izole QA dalı, ortak oyun, fiziksel Android, canlı PvP veya Play yayını değildir.

## Birleşik tarayıcı sonucu: GEÇTİ

- 740×360 ve 800×360 Sezon Etkinliği: eski hak edilmiş ödüller +350 kredi, +400 SEP ve +1 Usta Sandık; kayıt ve yenileme eşit. Kupa Yolu aynı iki boyutta dört tek/toplu ödül yolu: gerçek +75 / +325 kredi ve doğru karta +3 parça; depolama reddi, tek yazım ve yeniden alım yok.
- Gök Adaları iki boyutta doğal zafer: +265 toplam kredi, +2 Gök Kristali, iki açılışta kayıt korunuyor. Rehberin +65 ada bonusu toplam maç ödülüyle karıştırılmıyor. Sefer iki boyutta doğal kayıp → tekrar → zafer: gerçek +282/+100/+120 ekranda aynı, iki açılışta korunuyor. 740 testinde her iki sandık kaydı tek ve sınandı; 800'de ayrı sandık envanteri ölçülmedi.
- Yankı: doğal ilk dalga ve ikinci dalgaya geçiş; 740/800 örtü geometrisi geçiyor. Fiziksel Android ve çevrim içi / yayın kapısı hâlâ ayrı.
- 740'ta skor animasyonunun ortasında görülen +119, hesaplanan +120'yi değiştirmiyordu. Exact kaynak animasyonu 500 ms'de +119, 650 ms'de +120'yi yeniden üretti. Son başarılı tarayıcı testi gözlemlenebilir sayaç bitişini bekledi; ürün kodu değişmedi. Test edilen yürütücü `smoke/sefer-740-settled.py`.
- `RUNTIME.json` son kabul kaydıdır; `manifest.json` kaynak derlemesinin runtime öncesi çıktısıdır. `accept.py` eksik veya farklı pinli kanıtı reddeder.
