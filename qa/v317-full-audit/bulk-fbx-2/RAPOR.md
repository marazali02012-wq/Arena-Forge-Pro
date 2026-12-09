# Arena V317 · Eski paket toplu aktarım, 2. grup

Taban `4e0232a336d37e3695f7c51e2f4f07ae1fd0d179` / HTML `d5e826e145796714862e0394daa26ca689d5ac7ef312982ac590869685f4be52`. V310 arşivi `228d032538938460a4bc9d321f2f8081afe55c32`, M22–25, M29, M37–38. `pack.json` yedi orijinal veri dosyasının sayısal tablolarını ve SHA256'larını korur. Ham FBX yeniden örneklenmedi, başka karakterin hareketi ödünç alınmadı.

- M22 Ayaz Kalkanlısı ve M23 Kehribar Şövalye: gerçek özel duruşta arşiv hazırlanma eğimi. Karşı vuruş, kalkan kırılması veya korumanın kabulü bu katmanda üretilmez.
- M24 Kutup Kırıcısı, M25 Ocak Dövücüsü, M29 Kök Titanı: normal atak veya gerçek özel fazda 2D ağırlık/kapanma eğimi. Kaynak veriyi mevcut atlas zamanına oturttuk; orijinal atlas karesi, iniş/hasar/kök sözü korunur.
- M37 El Arabalı Topçu ve M38 Donuk Mızrakçı: gerçek özel faza bağlı üst parça hareketi, ayaklar ve alt parça yerinde. Ucun görsel çizim başlangıcına aynı dönüşüm uygulanır; gerçek hedef, uçuş/hasar ve vuruş anı değişmez.
- 2D gövde değişmedi. Bu kartlar ayrı iskelet kazanmadı; dönüştürülmüş gerçek FBX eğrisi mevcut atlası hareket ettirir. Değişkenler salt görseldir. Kalan 11 dosya M49–M59 aralığıdır: efekt, el tarafındaki ışık/çekirdek, ip, tokmak, pervane ya da kanca hareketi kaynakları. Bunları gövde hareketi olarak sayma. Ekipman/efekt için olay tetikleyicileriyle ayrı doğrula.
- RED: önceki adayda bu 7 çizim yolu yoktu. GREEN ve önce/sonra sabit tohum: ölçümler SONUC.json. İki Canvas ekranı, kontrollü görsel fazlar + gerçek motor adımları. Bunlar doğal çevrim içi karşılaşma veya fiziksel Android FPS değildir.

Tekrar: `python apply.py ONCEKI_TOPLU_ADAY.html ADAY.html`. `python pack.py ESKI_ARSIV_DIZINI` ile tabloyu yeniden derle. `CHROMIUM=... EXPECT_BULK=0 python verify.py TABAN before`, `CHROMIUM=... python verify.py ADAY after`, `python compare.py before/checks.json after/checks.json`. Geri dönüş: sadece bu yamayı uygulama; önceki kesin tabanı koru. Ana dal, Play ve canlı servis değişmedi.

## Sonuç
HTML SHA256 `3b82a40dd224d7c625b50e0d4de0540aba0d3a0e23ceb785e6868d29d8ba7856`. 740×360 mavi ve 800×360 kırmızı: iki ekranda 7 gerçek çizim yolu ve 14 kontrollü karşılaşma / toplam 1.400 karşılaştırmalı motor adımı. İki tarafta da yeni çizim tetiklendi. Bekleme ve sersemleme karelerinde açık kalmadı. Can, isabet, özel faz ve konum adım adım aynı kaldı. Kehribar için yakın dost yerleştirildi ve gerçek koruma süresi iki adayda eşleşti. [Önce/sonra kareleri](GORSEL.webp), [sayısal denetim](SONUC.json). Önceki 41 ile toplam **48 kartta en az bir hareket**; 48 tam hareket seti anlamına gelmez.
