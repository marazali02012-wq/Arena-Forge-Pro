# A02 Kök Titanı geliştirme adayı

Kaynak devri `d26ec2b` ve Faz 26 + G04 `94288aab232c8cac79231fd34aa474cab80f3d76756f90376e8cad36e0b14930`. Paket manifestindeki 76 kare ve sekiz özgün kaynak SHA-256 ile doğrulanır. Oyun atlası altı durum için 60 kare içerir. Beyaz fonlu yürüyüş yerine aynı basışları taşıyan saydam alternatif renklendirildi. Alternatif özel saldırı arşivde. Oyun, kapanışta tek gölge ve eski ölüm/mezar çizicisini kullanır.

Her hareket bir kez ölçeklenir. Basış tabanı ortak, yatay kayıt hareket boyunca sabit. Dizi yürüyüşte geçen çizim mesafesinden ilerler. Ana vuruş işaretinin tek/çift sayacı hazırlık ve toparlanmada aynı varyantı seçer. A uzak, B yakın kolu indirir. Takım aynalaması yalnız görüntüyü çevirir. Özel yeteneğin mevcut motor fazları gövde çizimine zaman verir. Zemine yapışık sarmaşık kareleri atlanır; gerçek hedefe bağlanan oyun efekti korunur. Bu iş sprite çizimidir.

Derleme, Python 3.11+, Pillow, NumPy ve SciPy ile:

```sh
python qa/v317-full-audit/q06-hit-truth/apply.py FAZ26.html G04.html
python qa/v317-full-audit/a02-chatgpt-art/build.py G04.html KAYNAK.zip index.html
python qa/v317-full-audit/a02-chatgpt-art/verify.py G04.html index.html QA
```

Aday SHA-256 `35878b950ceef49d6e8f09261504c2a43e366e81f29d948e483dc396e9c23200`. Geri dönüş G04 HTML'yi doğrudan çalıştırır. Ham çizimler ve tam oynanabilir HTML özel Drive'da tutulur. Ortak kurucu ve yayın dalları bu adaydan bağımsız.

## Son adayın doğrulaması

- Chromium Canvas, 740×360 ve 800×360, iki takım, üç koridor. 12 eşli sahnede 3.360 motor adımının HP, saldırı aralığı, isabet sayısı, konum, kök ve mezar izleri birebir. Toplam 60 normal isabetin her biri temas karesinde A→B→A→B→A sırasını verdi. Her sahnede gerçek kök ve A02 mezarı oluştu. Test son vuruşu gerçek hasar işleviyle yapar; doğal maçtan ayrı bir kontrollü karşılaştırmadır.
- İlk eşli koşunun sonuçlarına rastgele rakip komutanın takım pasifi karıştı. İki istemcide de aynı Valen pasifiyle tekrar edildi. Aday HTML değişmedi.
- Son SHA ile 800×360 Gizli Bölge tam maç, 52 sn, tek sonuç, 11 kart konuşlandırması ve sıfır JS hatası. Maç duman testi A02'nin desteden geldiğini doğrulamaz. G04 740×360, iki takım ve üç koridor 72 senaryo geçti. Aday baştan yeniden üretildi ve ilk çıktı ile bayt eşit.
- Koyu saydam yürüyüş kaynağına ortak ton düzeltmesi ve ekrandaki yürüyüş mesafesine bağlı adım aralığı uygulandı. Görsel kontrol seçili oyun kareleriyle yapıldı. Donanım WebGL, fiziksel cihaz ve piksel düzeyinde ayak kayması ölçümü açık.
- [Sahibe özel oynanabilir ZIP](https://drive.google.com/file/d/17AQyEbLdiB2aInBN1ZH4YQB9P2zRIesc/view) SHA-256 `396f98691d30f46893fffe502646fcc532597afa768236cef287bdabec30a60e`.

## Ortak Faz 27

- Yürüyüş hücresi ekranda kalırken uygulanan mesafe telafisi, kare içindeki yatay ayak kaymasını azaltır. Yürüyüşe giriş ve çıkışta gövde farkı zemine bağlı ve en fazla %8 ölçekle 100 ms içinde sönümlenir. Kareler arası anatomik basış ve cihaz görsel kabulü açık.
- Tek Canvas çiziminde atlas hücresinin çerçevesi yerine opak figürü çevreleyen dikdörtgen kullanılır. 60 kare ortalaması kaynak piksel alanı %56,2 daha az. Aynı 800×360 yerel Chromium'da 180'er sıcak motor adımı, ABBA sırası. Önce iki koşunun p95'i 17,9 ve 7,3 ms, sonra 8,4 ve 7,3 ms. Bu değişken kısa ölçüm bir FPS kazancı veya cihaz GPU/RAM sonucu kanıtlamaz.
- 12 eşli Chromium Canvas savaş sahnesi, 3.360 eş mekanik adım ve 60 gerçek normal temas. 800×360 G04 regresyonu 72/72. Ortak kurucunun çıktısı doğrudan adayla bayt eşit.
- [Ortak kurucu](../shared-playable/build_shared.py) V320 HTML, A01 V2 delta ve A02 kaynak ZIP'ini alır. Oynanabilir HTML SHA-256 `30124655affe6ff9f81e7338875607e980b59d7849b8352999ae0c5dbb6bd9f3`. [Özel ZIP](https://drive.google.com/file/d/1-dEaaxVVBMsb5ISUbrC28c1l5CDicUyU/view) SHA-256 `8e752c5e810754bde7623200abf6d302e42cdccfdac481be7376f788cc64b608`.
- [Savaş videosu](https://drive.google.com/file/d/1rzAUWC12KAdQkcLEWvlwVr8Aub-5zqUW/view), 800×360, 13,6 sn. Gerçek yerel savaş motoru, sabit adımlı kontrollü karşılaşma. Doğal tam maç veya donanım koşusu kapsamı yok. Aktarım [entegrasyon PR'ında](https://github.com/marazali02012-wq/Arena-Forge-Pro/pull/5) duyuruldu.
