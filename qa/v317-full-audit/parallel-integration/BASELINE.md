# V317–V320 birleştirme ön kapısı (10.12.2026)

Recovery başlangıcı: `8434410ec2164a8317757ee9ebc11161623616b2`; bu kayıt yalnız `parallel/v317-integration`. Komut merkezi, devralma, genel hata takibi, sıfırdan liste, minyon kapsamı ve V319/V320 raporu karşılaştırıldı.

## Bağımsız tam kaynak yeniden üretimi

Diskteki orijinal teslim tabanından GitHub’daki sabit yama dosyalarını, giriş ve ters dönüş doğrulamalarıyla, bağımsız Python işleminde çalıştırdım. İki zincir RAM’de ayrı kaldı; birleşik HTML üretilmedi ve bu test gerçek oyun regresyonu değildir.

| Zincir | Tam HTML SHA256 |
|---|---|
| Ortak V317 FBX59 taban | `062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a` |
| V319 | `4ede02f15b2936a894c277b66479ba7462f1e32c9ebaa38e318e9690655d51f0` |
| V320 | `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777` |
| M01 + taban | `4a4985e618bdc2553c45d2756bb54067e8a066bc392761b9e56062520ae75e63` |
| M01 + M03 | `7dab89d32344c5fd25ce786825126e145da5fbbd4ad4f1dab20b0f1a79ac161a` |
| M01 + M03 + M07 | `71e7ef104759e3c749576f60c3b3c0d0675f4dffa090b456370d126bb97f6b3b` |

- V319/V320 mevcut sıkı yamaları M07 zinciri girdisini reddetti. Bu koruma kaldırılmadı.
- M07’nin dört eski ankrajı V320’de teker bulundu; bu yalnız aday aktarım incelemesidir, çakışmazlık veya kabul kanıtı değil. Ayrı exact portu ve aynı sahne/seed/iki takım/üç koridor/740×360+800×360 koşulları gerekir. V319/V320 + M01/M03/M07 kendiliğinden birleşmez.
- Kapsam JSON: 59 benzersiz satır; 48 hareket içeren arşiv kaydı, 2 ekipman, 9 yalnız özel efekt; 0 tam set doğrulandı. Bireysel genel kabul verilmedi.
- G01 ve G02 açık. Cihaz, gerçek 4 oyunculu test ve üretim şartları için önceki sınırlamalar aynen geçerli.

## Drive kontrolü

Üç kontrol edilen dosyanın hepsi My Drive’da yalnız hesap sahibine açık (paylaşılmamış). Eski [V317 ZIP](https://drive.google.com/file/d/1LrfIGVd5t248Za5NdEOvtTSbJMY22Kzt/view) 61.182.048 bayt, Drive SHA256 `4836e11026ea25089e80f5883290a2ff98b66049229e163b05c4d16ad21f7f71`, kayıtla aynı. [V319](https://drive.google.com/file/d/1H-AWPCCuQMc4NGHHkHzVuFdUYak1z81R/view) 22.220 ve [V320](https://drive.google.com/file/d/1HYiV4eL1KBGbe0D9NxPpv5m4_UPUT1HQ/view) 3.417 bayt; bunlar **yama betikleri**, tam ZIP değil. İkisinin Drive SHA256 metadatası GitHub’dan okunan betiklerin bağımsız SHA256 ölçümleriyle birebir eşleşti. Telefona indirmenin başarıyla tamamlandığı doğrulanmış değildir.

| İş akışı | Entegrasyon durumu |
|---|---|
| G01/G02 savaş | Ajanın exact test ve yama sonucu bekleniyor |
| M08–M10 FBX | Ajanın küçük yama ve mekanik/görsel eşliği bekleniyor |
| Kare denetimi | Gerçek yeni kanıt ayıklanacak; tracker birleştirilmedi |
| Oyun sistemleri | Yerel/gerçek servis ayrımı ile test sonucu bekleniyor |
| Performans/Android | İki renderer ölçümü ve cihaz ayrımı bekleniyor |

Doğrulanmamış oyun değişikliği, başarısız aday, canlı/Play yayını, AAB veya önceki yedek silme yok. Geri dönüş: mevcut recovery HEAD’ini ve iki bağımsız zinciri koru; bu rapor runtime’ı değiştirmez.

## Paralel dal envanteri

GitHub ilk ve ikinci sayfa toplam **116 uzak dal**. Kayıtlı 109 tarihî dalın tamamı aynı HEAD’de; silinen 0, değişen 0. Ek 7: recovery dalı ve altı paralel çalışma dalı. Bu bir Git referans karşılaştırmasıdır; 116 dalda oyun çalıştırıldığı anlamına gelmez.

## M01–M07 makine kanıtlarının çapraz denetimi

Her alt grupta genişlik × takım × koridor anahtarlarının 12/12 benzersiz dağılımını eldeki gerçek test JSON'undan doğruladım. M03 özel: 12 kayıt, 13 HP ve hazırlık pozu, adayda uçan ok izi yok; toplam 2.088 mevcut eşli adım. M02/M04: 12+12 kayıt, 1.200 adım. M05/M06/M07: 5×12 grup ve 4.440 adım; M07 özelde 26 gömülü adımda çizim yok ve 30–39 kareleri ardından seçiliyor; kesintide hasar ve çıkış yok. Bu doğrulama **mevcut kanıt verisinin kontrolü**, yeni tarayıcı koşusu değildir.

Önceki V319–V320 karşılaştırma görseli [özel Drive dosyasında](https://drive.google.com/file/d/1p51DTHiO9-nnGA2NjlF0VhRccApqvKIk/view): 313.707 bayt, metadata SHA256 `3235a6768a542354ec70fe2ea2cac9ad9363367edee1e07313db24cc5d7d4af0`; sahibi dışında paylaşım yok. Yedek klasörünün erişimi de yalnız sahibine ait.
