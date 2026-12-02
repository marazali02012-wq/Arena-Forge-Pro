# Arena Forge Pro v310 — kesin devam ve devir kaydı
Tarih: 02.12.2026. Aktif dal: `experiment/v310-m01-kilicli`. Devir öncesi doğrulanan HEAD: ab99f9e77b885a41931a522812fa868929ba849c. Yeni oturumda dalın güncel HEAD'ini ve CI sonuçlarını kontrol et; bu belge bir anlık kayıt, sonraki commitleri yok sayma.

## Önce okunacak dosyalar
- AGENTS.md (varsa)
- yayin/v310-ONCELIK-LISTESI.md (ana yetkili görev listesi)
- yayin/TEKNIK_ARAC_ENVANTERI.md
- replica/59-MINYON-ANIMASYON-LISTESI.md
- yayin/v310-DAL-DENETIMI-2026-12-02.md
- qa/m01/platform-67aeba7.json
- Bu belgeden sonra gelen commitler ve test kayıtları.

## Kesin sınırlar
Bir görev bitmeden diğerine geçme. Arena Forge Pro dışında Forge Studio veya Kırık Mühür'de değişiklik yapma. Ana/varsayılan dalı, canlı servisleri, oyuncu verilerini, yayın ve Play Console'u değiştirme. Eski dalları topluca merge etme. M01 kabul edilmeden M02'ye geçme. Orijinal büyü düğmelerinin yeri, ölçüsü, tıklama alanı, cooldown ve işlevi korunacak; saha HUD'a göre uyarlanacak. Kartta yalnız enerji ve seviye. 3 koridor, güçle uyumlu minyon boyu/hızı, gerçek hareket/hasar/yetenek, şeffaf ve okunaklı efekt. Sahte ekran/sonuç yok. X10, RED TEAM, KÖK NEDEN, FACT CHECK, ALT3 gerektiğinde, TEST ve /GÖRSEL-DENETİM. Her kod değişikliğini küçük commit, gerçek test, görsel kanıt ve geri okuma ile kaydet. GitHub connector çalışıyor; yerel git DNS engelinde connector, güncel SHA, readback; çakışmada dur ve yeniden değerlendir.

## Tamamlanmış alt kabul ve kanıtlar
- 67aeba73be8899a37c03838d1853910c221a7e43: CI 46783738282 (kılıç), 46783735937 (Chromium), 46783735946 (Android) başarılı. Artifact 15557194895 ve 15556344908; aynı kaynak, fixture ve Ruul/Noella lv1. Katı kıyas 6/6, 1554/1554 kare, HP/konum/atak/yaşam/rig/hedef/HP yazımı eşit; platform başına 1770 rakipli hareket, 0 izinsiz geçiş. Bu offline emülatör/Chromium kapsamıdır; bütün M01, fiziksel telefon, online veya tüm 59 kabulü değildir.
- c9e7252dda8c95d211f72ac5a438169e7315be9d: test/v310-m01-platform-gate.py. Ham ZIP ile çalıştır; otomatik CI birleştirme henüz yok.
- Önceki farklı büyücü testi RED: Terrin şifa ve Valen/Noella farklı bağlam. Gerçek yetenekler korunmalı; ayrı pasif regresyon matrisi hâlâ gerekli.
- R3 aday 10 ortak saha, 20/20 geometri, 60/60 görsel, 48/48 büyü, 12/12 drag geçmiş kayıtlarında. Echo özel saha ayrı. Bu aday doğrudan yayın kaynağına alınmadı.
- 33 dal incelemesi raporlandı; eski nadirlik 59/59, 14/13/16/12/4 manifest eşleşmesi; eski boss, mod, HUD ve ödeme adayları yalnız uyumluluk ve test sonrası alınabilir.

## Şimdi yapılacak TEK iş — M01 normal HUD
1. Son CI: https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/46801460458 (devir anında in_progress). Logları ve varsa artifact'ı aç; sonuçtan önce yeni kör CI başlatma.
2. Önceki 46793573487 RED, artifact 15563281201: APK derleme, byte eşitliği, misafir giriş perdesi kaldırma başarılı. Ancak boş koyu ekran ve eski Arena selector'ı bulunamadı. ab99f9e ile gerçek açık ShadowRoot #af207Mount içindeki .dock [data-home-action="mode:arena"], shadow hit-test, host/ancestor ve WebView teşhisi eklendi. Boş görüntünün kök nedeni henüz bilinmiyor. Selector onarımı oyun HUD onarımı değildir.
3. test/android-m01-normal-hud.cjs ve .github/workflows/v310-m01-normal-hud.yml: izole .m01hudqa DEBUG APK, HTML normal R3 byte eşitliği, gerçek ADB tap, mevcut offline bot fallback, oyun startGame/ödül/HP zorlaması yok. 800x360, 740x360; üst portal HP, süre, enerji, 5 kart, iki büyü düğmesi, safe-area/hit-test ve gerçek ekran görüntüsü. Ekranın gerçekten dolu ve normal HUD'un okunaklı olduğu doğrulanmadan kapatma. Gerekirse WebView uyumluluğu ve gerçek giriş akışını teşhis et.
4. Sonra Echo özel saha, M01 fiziksel telefon performansı ve iki yetkili test cihazı/hesabıyla online kabul. Fiziksel erişim yoksa açık raporla; emülatörü telefon testi diye sunma.
5. M01 tamamen kabul edilince M02 ve listedeki kalan 58 minyonu tek tek yap; ana listede belirtilen sıra korunacak.

## Kullanıcı video bulguları — açık işlere bağlandı
1000046739.mp4, 82.833 s, 1280x720, CapCut dışa aktarımı. Sürüm kesin değil. 48 s sağ sohbet/duraklatma kenar kesilmesi (kurgu ihtimali açık), yakın minyon silüet örtüşmesi, küçük minyon okunabilirliği, 24–33 s hasar/yetenek yazıları örtüşmesi, kullanıcı kasma bildirimi. Bunlar 310-03/13/17/20'ye kaydedildi. Önce gerçek ham cihaz ve DOM/frame-time ölçümüyle doğrula; rastgele kalite düşürme yok. 63 s zafer: +25 kupa, +100 TP, +120 sezon XP, +100 kredi, +6 Arena Arması; 330→355 kupa. Tek maç görseli, online otorite/tek ödül kabulü değil. İlk kayıt 1000046738.mp4 yaklaşık 2:04; önceki ölçümde savaş kayıt ortalaması ~36 FPS, >100ms 41 aralık, en uzun ~451ms; ekran kaydı ve motor etkisi ayrıştırılmadı. Ham kullanıcı videoları GitHub'a kopyalanmadı; dosya boyutu/özel görüntüler nedeniyle bulgular ve referanslar burada kayıtlı.

## Sonraki teslimat sırası
Ana öncelik listesinin açık maddelerini tamamla: minyon hareket/saldırı/yetenek/efektleri, Kolosus 2v2 boss, kupa/ödül/sıralama/hile koruması, sohbet/PM ve Bayrak, sandık/parça, Pass/Kupa Yolu, etkinlik ödülü, reklamla -30 dk sandık, Google giriş, eski androidx.fragment bağımlılığı, dokuz tam maç, ödeme ve kozmetik, güvenlik/veri/performans/Android/Play kabulü. Ödeme ürünleri/fiyatları kesinleştirilmeden satış açma.
Tüm gerekli kapılar geçtiğinde v310 gerçek APK ve imzalı AAB: paket kimliği, versionCode, upload imzası, targetSdk, bundletool validate, apksigner, 16KB uyumu, gerçek kaynak hash'i, test probe ve debug sızıntısı kontrolü. Mevcut sürümün üstüne geçecek geçerli versionCode'u Play ile doğrula. İmza veya gerçek cihaz erişimi yoksa açık engel; uydurma teslimat yok. Kullanıcıya APK/AAB ve rapor ver, kendisi yayınlayacak; Play'e otomatik yükleme yok. ZIP gerekirse 30 MB sınırı/alternatif güvenli indirme; AAB'yi parçalayarak yüklenebilir dosya diye sunma.

## Devam oturumu raporu
Her tur gerçek sonuç: commit, dosya, test run/artifact ID, RED/GREEN, görsel bulgu, açık engel, tek sonraki adım. Tamamlanan işi yeniden yapma, test beklerken başka minyona geçme. Başarılı test kapsamını genişletip tüm oyun geçti iddia etme.
