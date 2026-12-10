# Görsel geliştirme hızlandırma — uygulanan yöntemler (10.12.2026)

Yetkili AGENTS / R1.2 ve mevcut iş sırası değişmez; M01 görsel kabulü açık, M02'ye geçilmez. Aşağıdaki araçlar yalnız QA, üretim HTML'si değişmez. Yeni ücretli hizmet, motor veya varlık gerekmez.

## BATCH-VISUAL-QA (ASSET-GATE genişletmesi)
- [visual_batch_audit.py](visual_batch_audit.py), commit 7f253518bae9fd1f9843e2d026a07b0a7d232724, Git blob 43de84f9157696729896c1f9e39af87a343fe826 yerel testle eş.
- Python 3 + Pillow + NumPy. `python visual_batch_audit.py --self-test` ve `python visual_batch_audit.py index.html yeni-atlas-raporu`. Exact Faz28 ve G05–G08 birleşik aday SHA kapılı; daha yeni kaynak için yeni exact hash ve gerçek manifest/dispatch uyumu doğrulanır.
- Taban 119 gerçek atlas (113 embedded + 5 bulk + A02), 124 grup, 1212 kayıtlı kare, 23/59 minyon; 2.232 sn. Aday aynı 1212 kayıt (2.133 sn), geometri ve alfa metrikleri eş. 36 minyonun diğer rig/çizim yolları kapsam dışı. 5/5 sentetik kontrol. A02 xywh metadata önce yanlış yorumlandı (60 sahte uyarı); kaynak afA02Draw üzerinden xyxy dönüşümü düzeltildi ve tekrar çalıştırıldı. A01 32 gerçek walk kare düzeni doğru ele alındı. Embedded [top,foot,front,muzzleY] bbox olarak yorumlanmaz.
- 15 öncelikli kare: 6 atlas kenar teması, 2 metadata farkı >2 kaynak piksel, 7 düşük ardışık alfa IoU (<.35), boş kare 0. Alize 8, Donuk Mızrakçı 2, Kırık Kuklacı 2, Fırtına Bağlayıcı/Kırık Saat Efendisi/Kutup Kırıcı birer. 15 karenin kontak sayfası gözle incelendi; doğal ölüm/poz farkları uyarı üretebilir. Kesin kırpılma/hatalı animasyon veya görsel kabul iddiası yok. Metadata farkı mevcut çizim/ölçekleme yoluyla doğrulanmadan değiştirilmez; atlaslar yeniden çizilmedi.

## EVENT-FRAME (FRAME-AUDIT + TRACE-DEBUG)
- [event_frame_triage.py](event_frame_triage.py), commit bea63c586377030646397363628c163654bc5f68, blob 88d02b2be8b8a11bb59aee73a4c05a7b167dfb67 eş.
- `python event_frame_triage.py --self-test` / `python event_frame_triage.py gercek-savas.zip yeni-kare-raporu`. G02 public V310 kayıt ZIP 82f6504be58232f174a78be2a9b337ad6831cfaf1499487a039d2eb3c6dd18ab. CRC ve tüm kare/iz eşleme, boyut kontrolü. 228/228 gerçek savaş karesi decode, 52 ilk inceleme karesi (17+18+17), 1.363 sn, öncelik listesi yaklaşık %77.2 daha az. İlk/son kare, HP/yaşam/hit/DoT değişimi ±1 kare, ilk ve en büyük ayna X farkı, en büyük üç düşük çözünürlüklü piksel değişimi. Ayna ölçümü yalnız eşli 4 birimli M01 fixture için yorumlanır; genel maçlarda simetri varsayılmaz. İki sentetik seçme kontrolü PASS. Taban kontak sayfası gözle açıldı; isabet ve gövde örtüşmesi seçildi. Öncelik görsel kabul değildir, tüm kareler ve gerçek hareket kaydı zorunlu kalır. JPEG ve HUD farkı piksel skoru etkileyebilir.
- Bundan sonra gerçek savaş kaydı varsa önce EVENT-FRAME; atlas değişiminde BATCH-VISUAL-QA; ardından öncelikli kareyi tam ölçekte ve çevre kareleriyle incele, küçük onarım/önce-sonra/regresyon/gerçek tam diziyi görsel denetle. Değişmeyen sağlam varlıkları yeniden üretme. Ölçülen hız tarama süresidir, çizim üretimi veya insan onayı süre garantisi değildir.

## Sonraki aşama
- Blender CLI batch render ve aynı rig/clip için hash cache potansiyeli: erişim ve lisans doğrulanırsa tek M01 pilot; henüz uygulanmadı. RIG-PIPELINE/IK/silah socket/gerçek cihaz kabulü açık. Güncel Faz28 gerçek savaş private ortam erişimi açık; eski public V310 görselleri güncel sürüm onayı değildir.
- Kaynaklar: https://pillow.readthedocs.io/en/stable/reference/Image.html ; https://playwright.dev/docs/test-snapshots ; https://docs.blender.org/manual/en/latest/advanced/command_line/render.html
- [Drive özel QA yedeği](https://drive.google.com/file/d/1Yn5Yyc7s4uhCDEsBcAdowoVgXFZi48on/view), 1303714 bayt SHA256 dc0a0e96fc1316070286be945c6f44408b4d48de2c2cd92aaa122414a2c574aa, CRC temiz, upload başarılı, uzak hash tekrar ölçülmedi. Özel atlas görselleri yalnız Drive'da. Public GitHub'a yalnız QA kodu/özet gitti. Ana dal/canlı/Play/ortak HTML değişmedi.

## Faz 28 M01 · AF321 rig ve atlas üretim pilotu

- [Yürüyüş adayı ve üretim komutları](m01-stride/README.md). Mevcut ağırlıklı rig, doku, mesafe fazı ve ayak IK’si kullanıldı. Görsel adım frekansı yaklaşık %19 düştü. Bir vakada ortalama basış sapması arttı ve en büyük sapma 2,434 CSS px kaldı. Normal, Yan Yana ve mezarda 658 eşli motor örneği eşit. Gövde örtüşmesi sürüyor.
- `bake.cjs` tek Chromium koşusunda 88 şeffaf poz çizdi. `pack.py` BATCH-VISUAL-QA alfa ölçümüyle lossless WebP ve çıpa manifesti üretti. Tekrar çalıştırmada `CACHE_HIT` ve 88 PNG hash’i doğrulandı. EVENT-FRAME, yürüyüş ve kenar çiftlerinde 1.316 savaş karesini taradı. Atlas bağımsız üretim çıktısıdır.
- Cloud’da doğrulanmış Drive ZIP’i ve önceki GitHub Actions Playwright kayıt aracıyla Faz 28 savaşı çalıştı. G05–G08 birleşik adayının M01 normal savaş regresyonunda 456 örnek eşit. A03, A01, M03 ve Echo/Lonca hedef vakaları açık.
- [Özel Drive yedeği](https://drive.google.com/file/d/1n-sY-Bbr6g5PS9aa44CNkNgsxt_gGuwF/view). 20 eşli savaş videosu, atlas, izler ve yeniden üretim kodu. ZIP CRC temiz. Drive metadata SHA-256 `29546837782be68979255dbdf14461825da2d741ea032000495c9d59960e02bc` yerel dosyayla eş, 12.514.083 bayt, yalnız sahip erişimi.

## Faz 28 izole entegrasyon adayı

[M01 temas, AF321 atlas ve birleşik HTML kurucusu](integration-phase28/README.md). Atlas üreticisi artık uyumlu, zeminde yürüyen AF321 yakın dövüş rig’ini birim kimliğiyle seçer. Birim kimliği ve tam kaynak hash’i önbellek anahtarına katılır. M01’de 88 kare yeniden üretildi ve hash doğrulayarak önbellekten okundu. Atlas önizlemesi saldırının yeni pozlarını içerir. Dünya koordinatındaki ayak kilidi oyun çizicisinde çalışır. G03, G05–G08 ve G09’un hedef savaş kayıtları özel Cloud’da üretildi.
