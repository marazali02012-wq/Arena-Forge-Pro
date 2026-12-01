# Arena Forge Pro v310 — Öncelik ve kabul listesi
Başlangıç: repair/v309 (309 korunacak). Dal: repair/v310. 29.11.2026.
Mevcut yayın ve oyuncu verileri değiştirilmeyecek. Sürüm ancak test kanıtıyla teslim edilecek.

## P0 — Savaş motoru
- [x] 310-01 (motor ve kaynak kabulü; cihaz/online final kabulü açık) Rakip minyonların/karakterlerin birbirinin içinden geçmesini yeniden üret; hareket, hedef seçimi, koridor, temas ve menzil kök nedenini bul; normal düşman birimlerinde geçişi engelle. Özel geçiş yetenekleri korunacak.
- [ ] 310-02 Bazı karakterlerin saldırmaması/hasar vermemesi; 59 minyon ve ilgili kahramanlar, iki takım, üç koridor, yakın/uzak menzil, bot ve online savaş. Sadece doğrudan attack() çağrısı değil, gerçek hareket ve savaş döngüsü test edilecek.
- [ ] 310-03 59 minyonun animasyonları ve özel yetenekleri; saldırı efektleri ve gerçek hasar eşleşmesi.
- [ ] 310-04 Kolosus 2v2 boss görünürlüğü, senkronizasyonu ve hasar.
## P1 — Online ve ilerleme
- [ ] 310-05 Kupa, ödül, sıralama: canlı sunucuda iki cihazla gerçek maç testi, sunucu otoritesi, tek ödül, hile koruması korunacak.
- [ ] 310-06 Sancak/Bayrak savaşı ve sohbet: maç sonucu, dünya/özel sohbetin mevcut işlevleri canlı sunucuda iki cihazla test edilecek.
- [ ] 310-07 Sandıklardan yalnızca açılmış minyon parçaları.
- [ ] 310-08 Sezon bileti: yalnızca dört özel Mitik minyon; diğer minyonlar Kupa Yolu'na taşınacak. Mevcut kazanımlar korunacak.
- [ ] 310-09 Etkinlik ödülleri.
- [ ] 310-10 Ödüllü reklam: sandık süresi 30 dakika azalacak; ödül doğrulaması olmadan süre değişmeyecek.
- [ ] 310-11 Google OAuth Android dönüşü ve iki cihazda hesap verisi koruma; Supabase ayarları kullanıcı tarafından yapıldı, cihaz testi bekliyor.
## P1 ek — Google Play ödeme ve özel minyon kostümleri (02.12.2026)
- [ ] 310-15 Mevcut ödeme altyapısını denetle; güncel uyumlu Google Play Billing entegrasyonu, Play Console ödeme profili ve ürün tanımları, sunucuda satın alma doğrulama ve tekil hak kaydı, iade/iptal ve yeniden kurulumda satın alınan kostümleri geri yükleme. Gerçek satıştan önce lisans testçisiyle test.
- [ ] 310-16 Mevcut minyonlara özel ücretli kozmetik kostüm sistemi. İlk aday M01; orijinal portre, savaş sprite/rig, animasyon, efekt, yön ve boyut uyumu, mağaza önizleme, kuşan/çıkar ve rakip cihazda doğru kostüm gösterimi. Can/hasar/hız/yetenek dengesini değiştirme. Ürün sayısı, fiyat ve görsel tasarım kesinleşmedi; öneriler kullanıcı onayına tabi. Satın alma doğrulanmadan kilit açma.
- Sıra kuralı: M01 mevcut savaş kabulü bitmeden yeni iş kalemine geçme; ödeme ve kostüm işleri yayın öncesi kabul listesinde. Ana dal, canlı ödeme, gerçek ürün fiyatları ve mevcut kullanıcı verileri değiştirilmeyecek.
## P2 — Yayın
- [ ] 310-12 Play Console uyarısı androidx.fragment:fragment:1.0.0; Gradle dependencyInsight ile kök bağımlılığı bul, uyumlu güncel kararlı sürüm, derleme/regresyon.
- [ ] 310-13 Dokuz oyun modunun başlangıçtan maç sonucuna ve ödül ekranına kadar tam maç testi; 800x360, 740x360 ve diğer mevcut ekran boyutları, gerçek görsel denetim. Test raporu ve ekran görüntüleri.
- [ ] 310-14 Sürüm kodu 310, imza kimliği korunmuş Play AAB ve test APK; bundletool validate/apksigner; kullanıcı onayı olmadan yayın yok.
## Başlangıç incelemesi
- v309 test/v309-combat.cjs 59 minyon için sabit koordinatlarda speed:0 ile attack(a,b) çağırıyor. Bu test doğrudan hasar/menzil kontrolü yapıyor ancak hareket sırasında karşılaşma ve hedef edinme hatasını kapsamıyor.
- İlk adım: gerçek savaş tick'inde iki karşıt birimi yürütüp hedef edinme, hasar ve geçişi ölçmek. 309 testinin geçtiği varsayılmayacak.
- GitHub HTML yaklaşık 69 MB; kaynak kurtarma ve v309 patch zinciri doğrulanmadan motoru düzenleme.
- Tüm maddeler açık; bu belge tamir veya test başarısı anlamına gelmez.

## Zorunlu geliştirme araçları ve çalışma yöntemi
Her yeni oturumda bu dosyayı ve son commit/test raporlarını oku; açık görevden devam et.
- Superpowers: mevcut; systematic-debugging, test-driven-development, verification-before-completion, plan ve kod inceleme becerilerini göreve uygun kullan.
- GitHub / GitHub Actions: repair/v310 dalı, küçük doğrulanabilir commitler, regresyon testleri, gerektiğinde güvenli rollback. v309 ve canlı yayın korunacak.
- Playwright / Chromium: gerçek savaş döngüsü, 59 minyon, dokuz mod, arayüz ve regresyon testleri; test ortamı Ubuntu 24.04.
- /GÖRSEL-DENETİM: gerçek oyun ekran görüntüleri ve gerektiğinde kare dizileri; 800x360 (Realme C55), 740x360 ve diğer mevcut boyutlarda taşma, hizalama, renk, animasyon, saldırı ve hareket kontrolü. Kanıtları görev numarasıyla sakla; simüle edilmiş görselleri gerçek test olarak sunma.
- TinyFish: erişim varsa canlı web oyunu ve yönetim paneli testi; fiziksel Android cihaz testinin yerine geçmez.
- Supabase: hesap, kupa, ödül, sıralama ve sohbet verilerini yetkili test hesaplarıyla doğrula; güvenlik kurallarını kapatma.
- Render: online savaş sunucusu, eşleşme, loglar, senkronizasyon ve performans.
- Android SDK, Gradle, adb, bundletool, apksigner: bağımlılık analizi, derleme, emülatör/cihaz testi, AAB/APK ve imza doğrulaması.
- Replica Skill (kullanıcı talebi; Retrica olarak da anıldı): erişilebilirliği henüz doğrulanmadı; erişim sağlanırsa referans oyunla görsel/işlevsel karşılaştırma için kullan. Yoksa Playwright ve gerçek ekran görüntüleriyle denetimi sürdür; kullanılmış gibi raporlama.
- PostHog: bağlantısı doğrulanmadı; erişim sağlanırsa mevcut hata ve performans verilerini incele. Onaysız ücretli hizmet veya yeni takip sistemi ekleme.
- X10, RED TEAM, KÖK NEDEN, FACT CHECK, gerektiğinde ALT3, TEST ve rollback: her görevde uygulanabilir kontrolleri yap. Başarısız testleri ve erişim engellerini açıkça kaydet. Görsel ve işlevsel kabul testleri tamamlanmadan görev kapatma.
- Araç erişimi, gerçek cihaz ve canlı servis testi durumlarını ayrı raporla. Kullanılmayan aracı kullanılmış, yapılmayan testi geçmiş gösterme.

## Kesin sıralı çalışma kuralı — 29.11.2026
- Kullanıcı talimatı: Bir görev bitmeden diğerine geçme. Aktif görev yalnızca 310-01. Kök neden, düzeltme, regresyon ve gerçek savaş görsel kanıtı doğrulanmadan 310-02 başlatılmayacak.
- 310-01 ilk teşhis: GitHub Actions 46295587182, 676 örnek, 11 başarılı kart oynama, 0 geçiş adayı. Ancak ekran görüntüleri giriş hikâyesi ve ücretsiz minyon eğitim ekranı gösterdi; gerçek savaş görsel kanıtı yok ve tüm karakterler kapsanmadı. Sonuç kabul testi değildir.
- 310-01 yeni teşhis: eğitim akışının tamamlanması, karşılaşma kapsamı ve gerçek motor kodunun inceleme çıktısı eklendi (74e2a3a7d8e9bdcf83659fddee6188afc23ffde1). Motor kodu henüz değiştirilmedi; görev açık.

### 310-01 — ilk ham kayıt ayrıntısı
- Run 46295587182 / artifact 15323902339: 676 kare, 46.5185 oyun saniyesi, 57 aynı koridordaki karşıt çift, 43 menzilde karşılaşan çift. Sadece 10 müttefik karakter türü (büyücü dahil), 2 rakip türü; 59 minyon kapsamı yok.
- Somut bulgu: Alize Bıçaklı (id 29) ve grunt (id 32), koridor 2. t=35.0523: x=0.912499 / 0.965; t=35.1523: ikisi de x=0.965, t=36.2524'e kadar aynı konumda. Bu aralıkta karşılıklı hasar var. Rakip sonraki örnekte ölüyor. Bu, konum çakışması kanıtıdır; normal yürüyerek geçiş ya da saldırmama kök nedeni kanıtı değildir. Özel yetenek ve sınır konumu kontrol edilecek.
- Görsel: battle-25.png ücretsiz Alize Bıçaklı eğitim ekranı; bu yüzden önceki görsel kanıt geçersiz. Yeni run 46296350378, kaynak incelemesi ve gerçek savaş gözlemi için başlatıldı. Üretim motorunda değişiklik yapılmadı.

### 310-01 — doğrulanmış hareket hatası ve aday onarım
- Run 46296350378: gerçek karşıt birim teması yok; 356 kare, 5 kart oynama, yalnız müttefikler. Görsel battle-10.png: ilk eğitim düellosu, düşman bekletiliyor. Bu nedenle test başarısız; kabul edilmedi. Artifact 15323653045 içindeki gerçek v309 motor kaynağı incelendi.
- Kök neden (normal hareket için doğrulandı): moveUnitWithSpacing içindeki `if(!hostileBarrier&&other.team!==u.team)continue;` normal rakipleri hareket çarpışmasından tamamen çıkarıyor. Kontrol edilen hareket fonksiyonu üzerinde iki takım x üç koridor, her durumda rakip geçişi yeniden üretildi (6/6).
- Alize Bıçaklı'nın Rüzgâr Kesiği özel yeteneği bilerek düşmanın yanından geçer; önceki portal kenarı konum çakışması bu özel yetenekle ilişkili olabilir, kesin neden henüz kanıtlanmadı. Özel geçiş kodu korunuyor.
- test/v310-collision.test.cjs: gerçek hareket fonksiyonunun izole VM testi, kontrollü bağımlılıklar. Yerel RED 11/23 geçti, 12/23 beklenen başarısızlık; aday patch ile GREEN 23/23 geçti. Bu, gerçek maç/telefon testi yerine geçmez.
- onarim-v310/patch-collision.py: normal rakip hareket engeli, iki tarafın saldırı mesafesini aşmayan çarpışma payı. Gizli, havada, gömülü veya esir birim ve özel saldırı istisnaları korunuyor; diğer yetenek/ödül koduna dokunulmadı. Kaynak HTML yalnız izole testte patch ediliyor; henüz APK/AAB içine alınmadı.
- Gerçek arena teşhisi eğitimden çıkmak için kaynakta mevcut afpFtueOffV1 QA anahtarını kullanıyor. CI RED/GREEN, karşılaşma izleri, mevcut 59 birim regresyonu ve ekran görüntüleri eklendi (3e9860f0562c0552412cbfb72f5e049cdd1ef33e). Normal hareket dışındaki doğrudan portal hattı, itme, özel geçiş ve ağ senkronizasyonu ayrıca doğrulanmalı. 310-01 açık; 310-02 başlatılmadı.

### 310-01 — regresyon ve genişletilmiş çarpışma matrisi
- Run 46297378230 başarıyla tamamlandı: RED 11/23, GREEN 23/23; gerçek arena 555 kare, 1884 hareket çağrısı, rakipli 655 hareket, 41 karşılaşma çifti, 0 izinsiz normal geçiş, 0 JS hatası. Artifact 15324870440 incelendi; 59/59 temel saldırı hasarı ve iki ekran boyutu regresyonu başarılı. battle-25.png görseli 800x360 gerçek savaş, üç koridor görünür. Gerçek telefon/online doğrulaması değildir.
- 59 x 59 x 3 koridor x 2 takım yönü = 20.886 kontrollü normal hareket eşleşmesi, gerçek motor ve kart değerleriyle test/v309-combat.cjs içine eklendi (5743d7848b765fc7929b08e439e48bdd7e3a8950); CI tetikleme eklendi (f63ddff504cfdac76b3758497ad258fb40601f05). Matris sonucu henüz doğrulanmadı; 310-01 açık.
- Kullanıcı talimatı: Forge 2.5D Studio ve bağlı canlı üretim hizmetleri korunacak. Arena Forge için fayda kanıtlanırsa yalnız ayrı deney dalında, Studio koduna, F01/F02 dallarına, canlı hizmet ayarlarına, kotalarına ve anahtarlarına müdahale etmeden kullan. Bu çarpışma çalışmasında Studio hizmetleri kullanılmadı. 310-02 başlatılmadı.

### 310-01 — geniş matris sonucu ve ikinci hareket yolu onarımı
- Run 46297747627 başarılı. 20.886 kart çifti/kontrol yönü eşleşmesi, 0 hata; 59/59 temel saldırı hasarı; 23/23 hareket testi. Gerçek yerel arena: 760 kare, 2657 hareket çağrısı, 845 rakipli hareket, 53 rakip çifti, 0 izinsiz geçiş, 0 JS hatası. Artifact 15324424645: trace.json, v310-pair-matrix.json, v309-59-minyon.json ve battle-25.png incelendi; 800x360 gerçek arena görseli doğrulandı.
- Kaynak incelemesi: af305HoldLine ve af331MarchOut normal yürüyüş kontrolünü atlayıp x koordinatını doğrudan değiştiriyordu. Kontrollü gerçek fonksiyon testinde 12/12 normal rakip geçişi yeniden üretildi; toplam RED 26/38 geçti. Yeni aday patch-portal-collision.py normal rakipler için menzil uyumlu sınır ekliyor; dost portal yığılması, gizli/ölü rakip geçişi ve boş koridordan çıkış korunuyor. Önceki 23 + yeni 38 izole test: yerel GREEN 61/61. İtme ve özel yetenek kodu değişmedi. Yerel test, gerçek kaynak çıktısındaki fonksiyonlarla ve kontrollü bağımlılıklarla yapıldı.
- GitHub kayıtları: test 1bc89d8a84bbe7315dda812d22626a14eab438b9, aday patch 8759df35730636b1f21cd218dadcfa75fbbf23be, CI 13edcdc273a1df5a3adabd83764bf7f3b82d22f0. Tam HTML arena/regresyon doğrulaması yeni CI'da bekliyor. Portal yolundaki gerçek maç kapsamı, online ve telefon testi henüz doğrulanmadı. 310-01 açık; 310-02 başlatılmadı. Studio ve canlı 309 değiştirilmedi.

### 310-01 — özel yetenekleri koruma şartı (kullanıcı uyarısı)
- Normal rakip içinden geçme hatası ile tanımlı özel hareket birbirine karıştırılmayacak. Yetenek adı, hasarı, animasyonu, bekleme süresi ve mevcut koşulları değiştirilmeyecek.
- Gerçek v309 motor kaynağı (artifact 15324424645): AF285_DEFS.afn_sicrayan_kocbasi Koçbaşı İnişi (sıçrayış + iniş alan hasarı); afn_bulut_dalgici Bulut Dalışı (havada kısa süre hedef alınamaz); afn_alize_bicakli Rüzgâr Kesiği (rakibin yanından geçerek keser); afn_toprak_yarici Toprak Çıkışı (yeraltı hareketi). Bunlar yeni eklenecek yetenekler değil.
- Ayrıca af265Siege(u), Sıçrayan Koçbaşı'nın arena/ranked-duel ve ayakta portal koşullarında özel kuşatma hareketini etkinleştirir. Normal hedef seçimi af265RamBlocker ile farklıdır. Yeni moveUnitWithSpacing rakip engeli bu istisnayı açıkça korumuyor; 20.886 genel hareket matrisi kuşatma istisnasının korunduğunu kanıtlamaz. 310-01 kapatılmadan kuşatma koşulları, heykel engeli ve diğer modlarda normal çarpışma ayrı RED/GREEN testleriyle doğrulanıp gerekirse hareket yaması düzeltilmeli. Özel yetenek koduna dokunma.

### 310-01 — 59 özel yetenek koruma ve grup testi (kullanıcı talimatı)
- 59 gerçek AF285_DEFS yeteneği kaynak ve mevcut 59 kart listesiyle eşleştirildi. Sırayla ikili/üçlü 20 inceleme grubu; ilk üçlü Sıçrayan Koçbaşı (Koçbaşı İnişi), Bulut Dalgıcı (Bulut Dalışı), Alize Bıçaklı (Rüzgâr Kesiği); sonraki ikili Toprak Yarıcı (Toprak Çıkışı), Gölge Suikastçı (Gölge Kesiği).
- test/v310-ability-batches.cjs: her kart için kontrollü 2v2 ve 3v3 senaryosu, gerçek AF285 plan/tetikleme/hazırlık/kullanım/etki zamanlayıcısı, hedef takım/koridor, HP/kalkan/kontrol/özel hareket, ölüm ve koşullu tetikleme, gerçek oyun çizimi ve ekran görüntüleri. 118 senaryo hedefleniyor; diğer birliklerin yetenekleri odak kart etkisini ayırmak için bu aşamada geçici olarak test ortamında bekletiliyor. Birlikte tüm yetenekleri açık maç testi ve her kartın kaynak şartlarına göre etki katsayısı/yanlış hedef/bekleme süresi değerlendirmesi ayrıca gerekli. Tetikleme sayacı tek başına başarılı yetenek kanıtı değildir; tanı sonucu incelemeye alınacak.
- Run 46300246642: portal RED 12/38 beklenen hata, ilk 23/23 yeşil; birleşik portal GREEN CI adımında çıkış kodu 1, tam sonuç logu eksik. Yerel 61/61 CI başarısı değildir. Son aday portal yaması ve Koçbaşı özel kuşatma istisnası doğrulanmadan görev kapatılmayacak.
- Yetenek test kodu fd3b057c052dd4924dbe99dbfd3bf270d8bb60b8 ve workflow b02d916ad463c86bf786c412f4324c5138778cfc. Bu aşamada hiçbir yetenek kodu, hasar, süre, animasyon veya canlı servis değişmedi. 310-01 kapsamında regresyon; 310-02/03 onarımına geçilmedi. Sonuçlar henüz yok.

### 310-01 — ilk 118 yetenek senaryosu ve görsel RED TEAM incelemesi
- Run 46301000491 / artifact 15326325701: gerçek Chromium AF285 zamanlayıcısı, 59 benzersiz seçili kart x 2 senaryo = 118, 0 otomatik uyarı, 0 JS hatası. Ham ability-results.json ve 118 görsel incelendi. Bu test diğer aktörlerin özel yeteneklerini bekletiyor; tüm aktörler aktif gerçek maç değildir.
- İlk beş özel hareketli kartın ham kayıtlarında Koçbaşı/Bulut Dalgıcı/Alize/Toprak/Gölge yetenekleri tetiklendi. Koçbaşı 2 hedefe toplam 68, Bulut Dalgıcı 28, Alize 29, Toprak Yarıcı 60, Gölge Suikastçı 36,45 yetenek hasarı kaydedildi; bu değerler kontrollü test koşullarına özgüdür. İskelet Savaşçı ölüm etkisi iki senaryoda bir kez işlendi. Kapı Ustası portalı 400'den 412'ye onardı, Sedef Pervane iki senaryoda bir mermi saptırdı.
- Görsel denetim: 118/118 dosya mevcut, ilk 9 giriş ekranına denk gelmiş, 109 savaş sahnesi önizlemesi. İlk özel hareketli kartların animasyon görseli kabul edilmedi. Samuray 3v3'te karşı vuruş 0, gelen hasar 25; kaynak af285CounterDamage menzil koşulu ve senaryonun rastgele ilk yakın saldırganı seçmesi nedeniyle test hedefi uygun olmayabilir; oyun hatası diye sınıflandırılmadı.
- 18674dfbf8f922cbe0c878fa2715ea35fffe656f: gerçek misafir butonuna basıp kapanmasını bekleyen görsel test, Samuray için menzildeki en yakın geçerli yakın saldırgan, gerçek karşı hasar/azaltma, Sedef saptırma ve portal tamir kontrolleri eklendi. Sonuç henüz alınmadı; tam animasyon ve tüm yeteneklerin birlikte kullanımını ayrıca doğrula.
- Run 46300246642 sorunu: workflow komut ekleme hatası, patch'lerin yanlış sırada uygulanması. 9f2690660cb25f482161f239c4cb63503e116ab9 ile RED/GREEN sırası ve logların saklanması düzeltildi; yerel izole kaynak üzerinde 61/61 tekrar geçti. Yeni CI 46301169043 bekliyor. Koçbaşı kuşatma istisnası ve canlı/telefon doğrulaması açık; hiçbir yetenek kodu değiştirilmedi.

### 310-01 — ikinci yetenek sonucu ve tüm yetenekler açık grup savaşı
- 46301169043: başarılı CI; 61/61 izole hareket, 20.886/20.886 normal kart eşleşmesi, 59/59 temel saldırı; 587 arena karesi, 1902 hareket, rakipli 354 hareket, 16 temas çifti, 0 izinsiz normal geçiş. Portal RED/GREEN komut sırası düzeltildi.
- 46301408437 / artifact 15325799676: 118/118 kontrollü yetenek senaryosu çalıştı, 0 otomatik uyarı. Ham kayıt yeniden incelendi. Samuray 2v2 ve 3v3: gelen 23 hasar 6'ya düştü, 21 karşı hasar gerçekleşti. İlk beş özel hareket ve Samuray için 12 görsel yeniden incelendi; 11'inde savaş sahnesi var, Koçbaşı 2v2 görselinde savaş zemini yüklenmemiş. Bu görsel kabul edilmedi. Tek kare tam animasyon kanıtı değildir.
- c730ae0eb483e71185a3ec473a7d30d7bf9842a7: gerçek arena arka planı önbelleği ve hazır sinyali bekleniyor. 25c4e8e372d865873c277540fdea172896e621f8: tüm grup üyelerinin yetenekleri açık, gerçek tick üzerinden 30 adet 2v2 ve 20 adet 3v3 kontrollü savaş; 59 kart kapsaması, hareket, hasar ve etki gözlemleri, birden fazla ekran görüntüsü; ek spawn yok, sonuçlar tanı amaçlı. f718e5d86d13ac38e0073f0082737c1e9a062f52: yeni CI adımı. Yeni testler henüz sonuçlanmadı.
- Koçbaşı özel kuşatma hedefleme kodu af265Siege/af265RamBlocker kaynakta tekrar incelendi; özel geçiş davranışına müdahale edilmedi. Kuşatma hedefleme/engel senaryosu ayrıca doğrulanacak. 310-01 açık, canlı/telefon testi yok. 309 ve Studio değiştirilmedi.
- 46301796214 yeni grup testinin hazırlığında yazım hatası (for döngüsü başlangıcı) nedeniyle başarısız; test kodunda giderildi, yeni CI sonucu bekleniyor. Oyun motoru değişmedi.

### 310-01 — özel hareket görselleri ve Koçbaşı kuşatma regresyonu
- 46301757812 / artifact 15325444486: 59 kart, 118 kontrollü senaryo, 0 otomatik uyarı ve 0 JS hatası. 118 PNG dosyası var; öncelikli 5 özel hareketli kart + Samuray için 12 görüntü yeniden incelendi. 12/12'de arena zemini ve karakterler görünür; Koçbaşı 2v2 eksik zemin sorunu giderildi. Tek kareler tam animasyon doğrulaması değildir.
- test/v310-ram-rules.test.cjs (65d759ca74cde6c3ba8d0d1dfb5ac6300f6b5b54): mevcut gerçek af265Siege/af265RamBlocker/af268PortalAim/af265RamDamage fonksiyonları izole VM'de iki takım ve üç koridorda test edildi, 6/6 geçti. Arena/ranked duel kuşatma, yakın rakip, uzak normal rakip, heykel engeli, arka rakip, portal hasarı katsayıları, eğitim ve diğer mod istisnası korundu. Bu, tam savaşta Koçbaşı davranışının kabul testi değildir. Yetenek ve üretim kodu değişmedi. CI'ya ekleme ea6e51c84007057cdf8ae0e73e552803374e1f1b; run 46302205564 devam ediyor.
- 46301889232: 118 odaklı senaryo adımı başarılı, tüm yeteneklerin açık olduğu 50 grup savaşı adımı çalışıyor; sonuç henüz yok. 310-01 açık. 310-02 başlamadı. Fiziksel telefon, online ve dağıtım entegrasyonu doğrulanmadı. 309 ve Studio korunuyor.

### 310-01 — tüm yetenekler açık grup savaşı sonuçları
- 46301889232 / artifact 15326198427 başarılı: 30 adet 2v2 + 20 adet 3v3 kontrollü savaş, 5.246 gerçek tick, 59/59 kart kapsandı ve her kartta en az bir yetenek kullanım/etki olayı gözlendi. 0 döngü hatası, 0 JS hatası, 0 beklenmedik duraklama. 46 doğal son, 4 süre sınırı (2v2 indeks 1,6,13; 3v3 indeks 19). Bunlar tam dokuz mod/online maç değildir. 119 PNG dosyası beş kontakt sayfasında önizleme düzeyinde incelendi; gerçek savaş zemini ve karakterler görünüyor, efektler gözlemlendi. Bu tek başına tüm animasyonların kare kare doğru olduğunu kanıtlamaz.
- 46302205564 / artifact 15326218366 başarılı: 67/67 hareket, portal ve Koçbaşı kural testi, 20.886/20.886 normal eşleşme, 59/59 temel saldırı; 765 arena karesi, 2449 hareket, 865 rakipli hareket, 0 normal izinsiz geçiş, 42 temas çifti.
- 43f712a5dcea69407b1ab6ca751e5dc94f74e649: grup testi süre sınırı 180'den 540 tick'e artırıldı, ilerleme ve sonuçsuz kalan eşleşmelerin ham kanıtı eklendi. Yeni CI sonucu bekleniyor. Dört eşleşme kilitlenme olarak henüz sınıflandırılmadı; süre sınırında bitmemiştir. Fiziksel Android ve online doğrulaması ile dağıtım entegrasyonu açık. 310-01 açık; diğer görevler başlatılmadı. Studio ve canlı 309 korunuyor.

### Kullanıcı ek talebi — Ruul Kızıl Kuyruk ateş topu görseli
- 4×4, 16 kare, 768×768 şeffaf WebP hazırlanmıştır; 191832 bayt. İlk 8 kare yukarıdan iniş, son 8 kare isabet sonrası patlama ve sönme. Sadece ru_lava/meteor görseli hedeflenir; hasar, hedef, enerji, bekleme süresi ve minyon yetenekleri korunur.
- onarim-v310/patch-fireball.py ve test/v310-fireball.test.cjs kaydedildi. Yerel kaynak üzerinde 32 kare çizim çağrısı, iki takım, sabit hedef x, isabet kapısı, başka büyüyü etkilememe ve yükleme fallback testi başarılı. Tam oyun/telefon testi henüz yapılmadı.
- Görselin ikili dosyası GitHub'a aktarılmadı. Gerekli yol onarim-v310/assets/fireball.webp, SHA256 c494689dc634980df12f32dbe5d7ef5c61ea82d6c883bbfa10d16c27d369566e. Dosya aktarılmadan yama derleme zincirine alınmayacak. 310-01 sırası ve mevcut çalışan sistemler korunuyor.

### Ateş topu — kullanıcı görsel talebi
- Ruul Kızıl Kuyruk (ru_lava) görseli: 4x4 16 kare, 768x768 RGBA WebP, 191832 bayt, SHA-256 c494689dc634980df12f32dbe5d7ef5c61ea82d6c883bbfa10d16c27d369566e. Yalnız görsel patch ve izole test GitHub'da mevcut. 32 çizim kontrolü iki takım yönünde yerel Node VM'de geçti. Düşüş/patlama/sönme montaj önizlemesi incelendi; gerçek oyun içi çalıştırma değildir. Chromium yerel grafik/başlatma hatası nedeniyle gerçek çizim ekran görüntüsü alınamadı. GitHub onarim-v310/assets/fireball.webp 404; asset aktarımı, patch uygulaması ve gerçek oyun içi kabul testi bekliyor. Hasar, minyon yeteneği ve 309/Studio değiştirilmedi. 310-01 açık.

### Ateş topu — dosya aktarımı tamamlandı, oyun testi
- onarim-v310/assets/fireball.webp gerçek ikili WebP dosyası (191832 bayt), ZIP CRC32 a0f71e2b ile doğrulandı, GitHub blob 6c1ea47cfbe518b96b18a0e5e8fa32a51548bf24 ve commit 0c01711dcf8d283c1a398c695025cd30f6ced4ca ile repair/v310 dalına kaydedildi. GitHub'dan base64 geri okuması 255776 karakter. SHA-256 doğrulaması patch-fireball.py içinde zorunlu.
- Yerel tarayıcı izole görsel testi çalıştı; gerçek oyun testi değildir. Google Drive üzerinde geçici özel aktarım ZIP kopyası kullanıldı; paylaşım ayarı değiştirilmedi.
- test/v310-fireball-game.cjs (91ab19df770aa5a89bcb81aa22fc223a34f03686): gerçek af327Cast, af327TickSide, draw; 2 takım x 3 koridor x 16 kare, hedef dışı dost ve rakip HP'si, isabet öncesi hasarsızlık, eski/yeni hasar ve bekleme süresi eşitliği, gerçek sprite çizim koordinatları ve ekran görüntüleri. CI .github/workflows/v310-fireball.yml (846025be17f34265c6af16b31985cd7aae04665e). Henüz CI sonucu alınmadı; dağıtım/yayın yapılmadı. 309, Studio ve diğer büyü/minyon yetenekleri değiştirilmedi.

### Ateş topu — gerçek oyun motoru doğrulaması
- Run 46309098594 / artifact 15329605253: gerçek af327Cast, af327TickSide ve draw ile 6 takım/koridor senaryosu x16 kare başarıyla geçti. İzole 32 çizim kontrolü de geçti. 36 savaş ekran görüntüsü iki takım ve üç koridorda incelendi. Dikey düşüş, hedef merkezinde patlama, sönme ve koridor hizası doğru görünüyor. İlk kare ekran üstünden giriş yapıyor; bu istenen düşüş hareketidir.
- spell-trace.json: altı senaryonun her birinde eski ve yeni oyun durumları tüm 16 karede eşit; seviye 1 testinde 0.6 saniye isabet gecikmesi, 16 saniye bekleme, iki hedefe 44'er hasar, hedef dışı rakip/dost/diğer koridorda 0 hasar. Yetenek ve savaş kuralları değiştirilmedi. Görsel CI'da onaylandı; gerçek fiziksel Android, dağıtım ve APK/AAB entegrasyonu henüz doğrulanmadı.
- 310-01 açık, canlı 309 ve Forge Studio değiştirilmedi.

### 310-01 — uzatılmış grup testi sonucu
- Run 46304412109 / artifact 15327273471, active-summary.json ve active-group-results.json: 50/50 kontrollü grup karşılaşması doğal sona ulaştı; 5932 tick, 59/59 kart yetenek olayı, 0 tamamlanmamış karşılaşma, 0 JS hatası. Önceki süre sınırına ulaşan dört eşleşme sırasıyla 536, 237, 206 ve 435 tick'te bitti. Bu dört senaryoda kalıcı kilitlenme gözlenmedi. Tam fiziksel cihaz, online ve dağıtım doğrulaması henüz yok. 310-01 açık. Ateş topu görsel CI tamamlandı, Android build iş akışı halen yalnız repair/v309 dalına bağlı; 310 dağıtımı bu aşamada yapılmadı.

### Kullanıcı talimatı — APK/AAB kesinlikle en son
- Öncelik listesi sırasıyla uygulanacak. 310-14 öncesinde APK/AAB paketleme, imzalama veya yayın yapılmayacak; fiziksel Android ve canlı kabul testlerinin paket gerektiren kısmı final kabul aşamasına kalacak ve bu testler yapılmış sayılmayacak. 310-01 için mevcut kaynak/oyun motoru kabulü ayrı, fiziksel cihaz/online kabulü ayrı raporlanacak.
- fa86d6da4dff1d499b9d8a5730d64beb562e355f: 50 aktif grup savaşının gerçek tick döngüsünde normal hareket, portal önünde bekleme ve portal çıkışı fonksiyonlarına geçiş gözlemcileri eklendi. Her yol için çağrı, rakipli çağrı ve izinsiz geçiş ayrı sayılıyor; kapsanmayan yol başarılı sayılmaz. 352d1f3d8c1734a5f21011b3031a088abb298db8: onaylı ateş topu görsel yaması aynı testin oyun HTML hazırlığına eklendi. Bu değişiklik yalnız QA; sonuç henüz yok. 310-01 açık, 310-02 başlamadı. APK/AAB üretilmedi, Studio ve 309 korunuyor.

### 310-01 — son hareket yolu kapsamı
- 46309548289: HTML hazırlığı ve 118 odaklı yetenek senaryosu başarılı, tüm yetenekler açık grup savaşları çalışıyor (son kontrol anında). Sonuç henüz alınmadı.
- 86993e2b640096c1e4ca2061e9b7779563366872: gerçek kart yarıçap/menzilleriyle portal önünde tutma ve portal çıkış hareketi için iki ayrı 20.886 eşleşmeli kontrollü matris eklendi (41.772 toplam). Gerçek fonksiyon çağrısıdır, tam maç değildir. CI sonucu alınmadan başarılı sayılmayacak. APK/AAB üretilmedi, 310-02 başlamadı.

### 310-01 — motor kabulü ve 310-02 başlangıcı
- 46309810438 başarılı: 67/67 izole test, normal hareket 20.886/20.886, portal tutma 20.886/20.886, portal çıkışı 20.886/20.886, toplam 62.658 kontrollü eşleşme, 0 hata. Gerçek arena 592 kare, 1839 hareket, 186 rakipli hareket, 0 izinsiz geçiş. Artifact 15329143528 içindeki battle-25.png gerçek arena görüntüsü incelendi.
- 46309548289 başarılı: ateş topu dahil 118 odaklı senaryo ve 50 aktif grup savaşı; normal 7.869 çağrı/7.781 rakipli, portal tutma 806 çağrı/805 rakipli, 0 izinsiz geçiş. Portal çıkışı gerçek grup savaşında tetiklenmedi (0 çağrı); ayrı gerçek fonksiyon matrisi geçti. Bu kapsam sınırı fiziksel/online final kabulünde açık tutulur.
- Motor düzeyi 310-01 kabul edildi. Kullanıcının APK/AAB en son talimatı nedeniyle fiziksel Android, gerçek online maç ve paket entegrasyonu 310-13/14 final kabulünde ayrıca doğrulanmalı; tamamlanmış sayılmaz. 310-02 (saldırmayan karakterler) artık aktif; önce gerçek tick üzerinden hedef edinme/normal saldırı/hasar kanıtı, sonra gerekiyorsa kök neden onarımı. Özel yetenekleri, 309 ve Studio'yu değiştirme.
- 310-02 ilk teşhis: da36b4d57a39a4b892554ca3c76fa733e21cbc0b, test/v310-basic-attack-diagnostic.cjs. 59 kart × iki takım × üç koridor = 354 kontrollü gerçek tick senaryosu; minyon uzaktan kendi hızıyla yaklaşır, hedef seçer, saldırı çağrısı ve HP kaybı gözlemlenir. Özel aktif yetenek yalnız test senaryosunda bekletilir, üretim kodu değişmez. Her kart için orta koridor ve başarısız senaryoların ekran görüntüsü. Hedef sabit ve saldırı bekleme süresi test izolasyonu; tam maç değildir. CI sonucu henüz alınmadı, ardından kalabalık/online senaryolar ayrıca gerekli. APK/AAB yok.

## Dal kaynak denetimi — 02.12.2026
- M01 aktif dalı a3ac96ee600f556b2c3c8b004ea88da1b9425403 ile depo dalları karşılaştırıldı. repair/v309, repair/v310, repair/v308 ve v301–306 ana düzeltme çizgisinin incelenen uçları zaten ata commitler; yeniden birleştirilmez. Eski HTML/APK kaynak olarak geri yüklenmez.
- experiment/v310-heroic-motion (0d0c888ebf): 3 kartlık özgün görsel hazırlık eğrileri ve test kanıtı. M01 smoothstep mevcut patch-m01-sword.py'de zaten var; aynı kod tekrar uygulanmaz. Ağır Zırhlı ve Orman Okçusu için ilgili kart sırası geldiğinde yalnız kart kapsamındaki eğri ve regresyon testleri değerlendirilecek. Kaynak: replica/heroic-motion-pilot.md, test/v310-heroic-motion.test.cjs.
- test/v263-vfx-readability: onarim/araclar/v263_vfx_readability_test.py eski dekoratif iz parlaklığı ve blur azaltma yaklaşımı. Global yama M01'e uygulanmaz; önce M01 gerçek Android savaş karelerinde efekt örtüşmesi ölçülür. fix/gpu-canvas-resize-v263 eski WebGL scissor/resize deneyi; eski dalda reddedildiği belirtilen GPU optimizasyonu otomatik aktarılmaz. 310 gerçek performans ve görsel doğrulaması gerekir.
- claude/birlesmis-muzik-bekleme-odalari (268e0af9): 310-15 için hazır eski Billing 8.3.0 bağımlılığı ve app/src/main/java/com/arenaforgepro/game/PlayNativeBridge.java mevcut. Ürün sorgusu, fiyat, satın alma, PENDING kontrolü, restore, account hash ve token aktarımı var. Ürün ID'leri afp_hero_skin_ember_v1, afp_minion_skin_shadow_v1, afp_portal_theme_gold_v1; Play Console'da gerçekten tanımlı olduğu doğrulanmadı. Sunucu doğrulama, acknowledgment, iade, erişim güvenliği, bağlantı/tekrar çağrı ve güncel Billing API uyumu ayrı kontrol edilecek. Eski Java/Gradle dosyası topluca kopyalanmaz; ödeme/kostüm sırası gelince yeniden kullanılır. Ödeme açılmadı.
- assets/v296-efektler-48-59: 12 şeffaf efekt varlığı (48–59); ilgili kart sırası geldiğinde dosya/oyun içi hash ve görsel uygunluk kıyası. denge/v287–290: karşı hamle, rol, koridor ve ekran boyutu testleri; eski güç değerleri aktarılmaz. ozel-kartlar/v291, ccr-0b936800-31qfp6, claude/minyon-yetenekleri-af285: boss ve yetenek/mod testi kaynak adayları; Kolosus ve diğer mod sıralarında kullanılabilir. v263 HUD/enerji ve fullscreen dalları eski arayüz denemeleri; regresyon kanıtı olmadan aktif düzen değiştirilmez.
- Aktif M01 Android WebView CI 46758739452 henüz tamamlanmadı. Dal denetimi mevcut sırayı değiştirmedi; hiçbir başka kart, canlı ödeme, ana dal veya APK dağıtımı değiştirilmedi.
