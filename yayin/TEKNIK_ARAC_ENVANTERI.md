# Arena Forge Pro — teknik araç ve kaynak envanteri
Araştırma: 02.12.2026. Sadece Arena Forge Pro. Araçlar, yeni oyun motorları değildir; gerçek fayda ölçülmeden üretime alınmaz. Ücretli kaynak, canlı veri, ana dal ve mağaza yayını kullanıcı onayı olmadan değiştirilmez.

## A. Kullanılan ve CI kanıtı olan araçlar
| Araç | İş | Durum / kanıt |
|---|---|---|
| GitHub Actions | İzole derleme, CI, artifact | 46768978261 ve 46769494778 build |
| Playwright / Chromium | Gerçek dokunma, savaş, görsel | 46766222668; 46768364860 (48 büyü + 12 kart) |
| Android SDK / Gradle / adb | APK, Android emülatörü | 46768978261 R3 6/6 |
| UI Automator (adb dump) | Misafir düğmesini gerçek Android erişilebilirlik kaydından bulma | 46767727457, 46768978261 |
| WebView sayfa CDP | Kontrollü savaş ve hata raporu | 46768978261; sadece izole APK |
| apksigner / aapt / zipalign | İmza, API36, 16KB ZIP | 46769494778 build; fiziksel 16KB test değil |
| Pillow / Python / Node | Piksel ve kare-regresyonu | 46766222668, test/v310-m01-compare-traces.py |
| Superpowers / Replica yöntemi | TDD, kök neden, görsel kabul | Mevcut yöntem; bağımsız Replica eklentisi erişimi kanıtlanmadı |

## B. Resmi web kaynakları — seçici değerlendirme sırası
| ID | Araç / resmi belge | Kullanım | Durum |
|---|---|---|---|
| T01 | [SurfaceFlinger timestats](https://developer.android.com/games/optimize/vitals/slow-session) | Gerçek sunulan kare aralıkları; P90/P99, yavaş oturum | Cihaz savaşında ölçüm gerekli |
| T02 | [Android Performance Analyzer](https://developer.android.com/games/optimize/framerate) | CPU/GPU çizim darboğazı | Fiziksel cihaz ve trace gerekli |
| T03 | [Perfetto](https://perfetto.dev/docs/quickstart/android-tracing), [FrameTimeline](https://perfetto.dev/docs/data-sources/frametimeline) | Jank, CPU scheduling ve frame timeline | Cihaz/API desteği doğrula |
| T04 | [Android GPU Inspector / performans](https://developer.android.com/games/optimize/gameperformance) | GPU darboğazı analizi | GPU ve cihaz uyumu kontrolü; WebView için doğrudan destek varsayma |
| T05 | [Firebase Test Lab kota](https://firebase.google.com/docs/test-lab/usage-quotas-pricing), [cihaz listesi](https://firebase.google.com/docs/test-lab/android/available-testing-devices), [Game Loop](https://firebase.google.com/docs/test-lab/android/game-loop) | Fiziksel/sanal cihaz testleri | Bağlantı yok. Spark kotasını projede doğrula; ücretsiz sınırı aşma; normal oyun içine test hook ekleme |
| T06 | [Firebase CLI](https://firebase.google.com/docs/test-lab/android/command-line) | Yetkili cihaz test matrisi | Proje ve kimlik doğrulaması gerekli |
| T07 | [Espresso-Web](https://developer.android.com/training/testing/espresso/web.html), [UI Automator](https://developer.android.com/training/testing/other-components/ui-automator) | Native/WebView giriş ve gerçek HUD | UI Automator kullanıldı; Espresso-Web aday |
| T08 | [Chrome WebView DevTools](https://developer.chrome.com/docs/webview), [gerçek cihaz ölçümü](https://developer.chrome.com/blog/devtools-grounded-real-world) | JS, çizim, bellek, remote debugging | CDP kullanıldı; gerçek cihaz profiling açık |
| T09 | [Playwright Trace Viewer](https://playwright.dev/docs/trace-viewer), [görsel snapshot](https://playwright.dev/docs/test-snapshots) | Hatalı adımın DOM ve ekran kaydı | Mevcut Playwright ile uyumlu; kayıtları yalnız test hesabında tut |
| T10 | [Monkey](https://developer.android.com/studio/test/other-testing-tools/monkey?hl=en) | Tekrarlanabilir rastgele giriş stresi | İzole offline pakette aday; savaş doğruluğunu kanıtlamaz |
| T11 | [Canvas optimizasyonu](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas), [WebGL uygulamaları](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) | Katman/cache, bellek ve context loss | Profil sonucu varsa küçük yama; görsel kaliteyi otomatik düşürme |
| T12 | [Play ön lansman raporu](https://support.google.com/googleplay/android-developer/answer/9842757), [rapor yorumlama](https://support.google.com/googleplay/android-developer/answer/9844487) | Cihaz uyumluluğu, güvenlik, kararlılık | Yayın öncesi gerçek AAB, Console erişimi |
| T13 | [Android Vitals](https://developer.android.com/games/optimize/vitals), [Level Up](https://developer.android.com/games/guidelines) | Play kalite metrikleri ve güncel oyun önerileri | Console verisi gerekli; önerileri zorunlu yayın kuralı gibi gösterme |
| T14 | [Kapalı/iç test](https://support.google.com/googleplay/android-developer/answer/9845334) | Gerçek testçi geri bildirimi | Üretim erişimi ve test şartları hesapta doğrulanmalı |

## C. Önceden bulunan proje kaynakları
- Arena-Forge-Pro: heroic-motion, v263 VFX, 48–59 efektleri, eski Billing 8.3.0 ve PlayNativeBridge; ilgili kart/ödeme sırası gelince karşılaştır.
- arena-forge-online-server: claude/integration-billing-referee-replay; ödeme doğrulama, hak kaydı, savaş hakemi, replay ve kupa testleri. Canlı sunucuya otomatik merge yok.
- Forge 2.5D Studio: motion_lab kare karşılaştırması, silüet QA; oyun motoru değil yöntem.
- Kırık Mühür: ekran boyutu/taşma QA; dikey RPG kodu taşınmaz.
- Arena-Forge-Pro2: eski arşiv; daha güncel M01 kaynağı bulunmadı.
- Supabase/Render: yetkili test hesabı ile ileride canlı veri ve eşleşme doğrulaması. Bu tur değiştirilmedi.

## D. Sıralı kabul
1. M01 R3 normal APK smoke: 46769494778 build başarılı; native-smoke başarısız çünkü eski script yanlış APK yolunu aradı. R3 script çağrısı ve APK varlık kapısı düzeltilecek; yeni sonuç açık.
2. Normal savaş HUD ve gerçek dokunma Android; Echo ayrı arena; fiziksel telefon performansı.
3. İki yetkili hesapla canlı maç. Kupa/ödül/anti-cheat korunur.
4. M01 kesin kabulden sonra M02; 59 minyon sıra kuralı. Sonraki işlerde 310-17–21 Play kapıları.
Her yeni kaynak: URL, tarih, kullanım, lisans/ücret, erişim, uygulanan test, kanıt, geri alma yolu. Kaynak araştırması entegrasyon veya başarı anlamına gelmez.

## E. GitHub erişim ve kayıt protokolü — 02.12.2026
- Yerel ağ/DNS çalışmadığında ilk tercih yetkili GitHub bağlayıcısı: fetch_file ile aktif dalı oku; create_file / update_file ile yalnız hedef dala yaz; güncellemede güncel blob SHA kullan; commit SHA üzerinden dosyayı geri okuyarak doğrula.
- Kanıt: 6c5ef0ab5e1828c8125bd3f050d45c9582e48ca0, qa/m01/M01_DIAGNOSTIC_DEVAM.md; yazma ve geri okuma başarılı. Yerel DNS onarılmış değildir. Bağlayıcı kullanım sınırı yeniden oluşabilir; kesin erişim garantisi yoktur.
- Aktif dal experiment/v310-m01-kilicli; main, canlı servis ve Play sürümüne yazma yok. Hata durumunda kör tekrar/force push, gereksiz token değişimi veya ZIP isteme yok; eldeki çalışma korunur. Bağlayıcı yeniden kullanılabilir olduğunda önce dal ve dosya SHA kontrolü yapılır.
- M01 sırası: aynı commit ve başlangıç durumu ile platform regresyonu; ilk HP ayrışmasının kök nedeni; normal HUD; Yankı İstilası; fiziksel ve iki cihazlı online kabul. M02 başlamaz. R3 normal açılış için run 46770553146 başarılı olarak önceki oturumda raporlandı; fiziksel kabul değildir.

## F. M01 kaynak ve kanıt araçları — 02.12.2026
- GitHub Actions artifact download: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts?tool=cli ve https://cli.github.com/manual/gh_run_download . Yetkili bağlayıcıyla gerçek 15557431049, 15555718942 ve 15551508821 arşivleri indirildi. Python ZIP CRC, SHA256 ve JSON analizi kullanıldı. R3 APK'daki 69.022.736 bayt HTML SHA256 ed0378b9b0df32cf9efe88279fe5b2a4cf792b95552b065367740ed7496e02fa; iki CI giriş hash'iyle eşit.
- actionlint (MIT, https://github.com/rhysd/actionlint), ShellCheck entegrasyonu: workflow sözdizimi ve shell hataları için aday. Bu ortamda kurulu değil; doğrulanmış sabit sürüm ve izole QA olmadan üretim/CI bağımlılığı yapılmaz.
- Playwright Trace Viewer https://playwright.dev/docs/trace-viewer ve https://playwright.dev/docs/api/class-tracing : giriş/HUD hatasında ekran/DOM/aksiyon kaydı; mevcut Playwright sürümüyle uygunluğu kontrol edilecek. Tam savaşın her karesini trace etmek ek yük oluşturabilir, yalnız hedefli testte. Chrome User Timing https://developer.chrome.com/docs/devtools/performance/reference/ : performans ölçümünde aday. Yerel Chromium açıldı fakat HTTP localhost erişimi ERR_BLOCKED_BY_ADMINISTRATOR ile engellendi; yerel gerçek oyun testi yapılmadı.
- Yeni fixture HP ledger: sadece dört test birimindeki HP değişimlerini, sabit takım/sıra kimliğini, çağrı stack'ini, kahraman pasifi bağlamını ve hedefi kaydeder. QA property descriptor geri yüklenir; üretim HTML/APK'ya eklenmez. Mevcut savaş kabul koşulları ve tolerans değiştirilmedi; CI sonucu beklenir.

## G. Heroic görsel kalite referansı — 02.12.2026
- Nordeus resmi tanıtım ve iki büyü/arena yaklaşımı: https://nordeus.com/press-releases/heroic-magic-duel-launches-today/ ; 2020 güncellemesi https://nordeus.com/press-releases/major-update-for-heroic-magic-duel/ .
- 57 minyon sanat ekibi portföyü: https://nikoladamjanov.artstation.com/projects/N51EWN (Copyright by Nordeus, all rights reserved). Saha ve binaların modelleme/texture/ışık yaklaşımı: https://nex999.artstation.com/projects/A9dPwe ; arayüz ve savaş: https://dreamaze.artstation.com/projects/0XDJz5 . Kamuya açık ekran görüntüleri https://www.bluestacks.com/apps/strategy/heroic-magic-duel-on-pc.html ; https://www.pocketgamer.com/heroic-magic-duel/heroic-magic-duels-latest-update-introduces-a-pve-campaign-seasons-social-featur/ . Bunlar görsel karşılaştırma kaynakları, yeniden kullanılabilir asset lisansı değil. Video https://www.youtube.com/watch?v=J7wzqbAi1NY bulundu, hareket kareleri ölçülmedi. Heroic varlıkları alınmadı.
- Görsel hedef: okunabilir rol silüetleri ve farklı boylar, temiz alfa, zemin/ayak teması, tutarlı ışık/gölge, metal ve kumaş hacmi, zırh/silah eklem uyumu, ayırt edilebilir takım göstergesi, çevre-minyon kontrastı, etki anında okunaklı efekt ve ölümde aynı kimlik. Bunlar Arena Forge özgün kalite hedefleri; Heroic hareket zamanlarının ölçümü değildir. Orijinal büyü düğmeleri, kart ve savaş kuralları korunur. Önce mevcut işlevsel liste, sonra görsel kalite.
- experiment/v310-heroic-motion @0d0c888ebf5f47616d06ae4930e7e6f25abbe9a4: aktif dal ile ayrışmış (6 ileri,97 geri; karşılaştırma tabanı 10008c4). Eski pilot yalnız saldırı hazırlık eğrisini üç karta uygular; mevcut M01 patch zaten smoothstep kullanıyor. Toplu merge veya tekrar aynı yama yok.
- Gerçek artifact 15330750213 (CI 46311808029) indirildi, 213 dosya, ZIP CRC temiz. baseline/candidate motion-results.json karşılaştırıldı: 6/6 eşleşmede success, frames, attacks, hits, damage, initialX, finalX, actorHP, targetHP, errors, events birebir eşit. Kılıçlı Asker her yön 73 kare/23 hasar; Ağır Zırhlı 115/26; Orman Okçusu 45/23. Bu eski deneyin kanıtı, güncel M01 veya fiziksel cihaz kabulü değil.
- M01 ally 60,61,63,65,67,69,71,72. karelerinin 16 gerçek 800x360 görüntüsü bir arada incelendi. Minyonların tam ekran ölçekte çok küçük, birbirine yakın ve çevreye karışır halde olduğu; hazırlık eğrisi değişiminin tek başına belirgin kalite sıçraması sağlamadığı görüldü. Tam görsel/animasyon, FPS, ölüm ve online kabulü yok. Bu nedenle eski pilotu yeniden uygulama. 310-03/G01–G04'e bağlı kal; FBX offline retarget/atlas, gerçek aynı-sahne karşılaştırma ve fiziksel performans kapısı sonra. Aktif M01 HUD yeni CI sonucu hâlâ doğrulanmadı. Üretim kodu, ana dal, canlı servis ve diğer projeler değiştirilmedi.
