# Birleşik Faz 28 · Masaüstü regresyon sonucu PASS

Exact özel bileşim SHA-256 `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`. Chrome for Testing 142.0.7444.59 üzerinde arka arkaya üç test süreci, çıkış 0/0/0. Taban mmap ile salt okunur, aday gövdesi 1 MiB bloklarla yalnız loopback'e gönderildi. Aynı URL'nin tarayıcı dışı HTTP kontrolü 87.513.790 bayt ve exact combined SHA verdi. Oyun HTML'si diske/GitHub'a tekrar yazılmadı; dış ağ kapalı, özel yerel misafir profiller.

| Kapı | Doğrulanan sonuç |
| --- | --- |
| Sefer 740×360 | 46 sn doğal yenilgi → aynı aşama tekrar → 26 sn doğal zafer. Zafer ödemesi ve ekran +282 kredi/+100 TP/+120 Sezon XP. Kayıp ve zafer birer ayrı sandık. |
| Sefer 800×360 | 45 sn doğal yenilgi → aynı aşama tekrar → 24 sn doğal zafer. Aynı doğru ödeme/ekran. Sandık envanteri bu boyutta ölçülmedi. |
| İki Sefer kaydı | Cüzdan 250→290→290→572; iki yeniden açılışta 572, aşama 2, hikâye eşyası ve kayıt korundu, kupa değişmedi. İlk maçta 1 gerçek kart, sıfır büyü. |
| Yankı doğal dalga 800 | 7 kart sürükleme, 26,19 sn ile ilk dalga. Test amaçlı kart seviyeleri 20; düşman, HP ve zaman zorlanmadı. |
| Yankı duraklatılmış panel 740/800 | Tek CSS özelliğinin yokluğu simülasyonunda stok köşeleri 1/4, aday 4/4. Modern stok karşısında iki boyutta modern aday ve kısaltmasız adayın 4/4 tam ekran RGB karşılaştırmasında sıfır farklı piksel. Gerçek DEVAM ile 2/4; portal 39.819 HP ve 6 birim korundu. |

Gerçek görsel inceleme: her boyutta Sefer kayıp/tekrar/zafer ve Yankı dört durumun toplam 14 ekranı incelendi; hiçbir sayfa hatası yok. Bu sonuç birleşik adayın Sefer + Yankı yerel masaüstü kapısıdır. Dokuz mod, gerçek WebView83/C55, Android paket/sürüm, canlı veya Play doğrulanmadı. Ortak entegrasyon dalı bu çalışmada değiştirilmedi; birleştirme/terfi kararı ayrı.

## Tekrar üretim (aynı özel taban, aynı aday SHA)

```bash
export CHROME=/path/to/chrome-headless-shell CHROMIUM=/path/to/chrome-headless-shell
base=/private/phase28.html
sha=dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b
python verify-echo-stream.py "$base" /private/run/echo --natural-width 800
AFQV_EXPECT=green python verify-sefer-740-stream.py "$base" "$sha" 740 /private/run/sefer-740
AFQV_EXPECT=green python verify-sefer-800-stream.py "$base" "$sha" 800 /private/run/sefer-800
python summarize-runtime.py /private/run
```

Ham ekranlar özel kanıt ZIP'inde, sayı ve ekran SHA'ları GitHub QA kaydında. Kaynağı geri almak için `compose.py --reverse` ile özel exact kaynak evrakını kullanın; ürün dosyaları bu dalda değiştirilmedi.
