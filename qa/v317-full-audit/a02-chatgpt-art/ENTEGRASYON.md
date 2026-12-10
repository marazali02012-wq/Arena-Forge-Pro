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
