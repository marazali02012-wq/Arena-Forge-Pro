# Realme C55 · Arena giriş adayı · 3.60.326 TEST

Taban 1ba7d41. Kullanıcı Android 15 cihazda yaklaşık bir saniye takılma bildirdi. Cihaz izi yok. Eski özel HTML ile yeni adayın ilk Arena BOT girişini Chromium yazılım çiziminde karşılaştırdık.

## Bulgular

Arama → rakip bulundu → geri sayım → runLocalBotFallback → startDisguisedArena → startGame('duel') → renderBattleRoster → HUD ve updateLaneMetrics → draw(0) → tick. İlk çağrıda kart görselleri ile karakter animasyonları hazırlanıyor. Çizimde ilk WebGL yoklaması ve AFX ortak sayfalarının açılması da aynı geçişe denk geliyor. Ana iş parçacığında görsel kaynak atamaları, Canvas oluşturma, WebGL bağlamı ve zorunlu yerleşim görüldü. Çözümlemenin tümünün ana iş parçacığında çalıştığı veya cihazda tek neden olduğu kanıtlanmadı.

Aday yalnız Arena otomatik eşleştirmesinde mevcut arama süresini kullanır. Düello zemini, WebGL yoklaması, seçili desteden en fazla bir tam animasyon seti, kalan önizlemeler ve ortak efektler karelere dağıtılır. Kuyruk değişikliği, gizlenme, maç veya rakip bulunması işi keser. Erken eşleşmede eski anlık yükleme yolu korunur. Oyun tohumu, el çekimi, hasar, süre ve ödül kodları değişmedi. P2 kırpma, FL3 adım ve Astra Canvas bütçesi kodları tabanda doğrulandı ve korundu. İlk HUD yerleşimi ve sahaya özgü Canvas tahsisi devam eder.

## Ölçüm sınırları

800×360, misafir, seed 326, aynı beş kart. Her sürüm için bir soğuk giriş. Arama ve geri sayım ölçüm dışında. Senkron giriş 146 → 116 ms. İlk hazır requestAnimationFrame örneği 301 → 172 ms. Bu değer ekran sunum süresi değildir. İlk 12 kare örneğine dek Image.src ataması 39 → 10, kaynak dizesi toplamı 3.429.944 → 319.850 karakter. Bunlar ağ veya RAM baytı değildir. WebGL başlatma giriş penceresinden çıktı. Görsel incelemede harita, HUD, kartlar, 39.819 HP ve üç koridor korundu. Piksel özdeşliği iddiası yok.

Diğer sekiz mod aynı sayfada motor düzeyinde denenir. Her birinde mod kimliği, beş kart, ilk çizim hazır işareti ve çizim hatası kontrol edilir. Menü geçişi, maç sonucu ve ekonomi testi değildir. Altı kuyruk koruma deneyi ayrıca geçti.

## Yeniden üretim

Özel kaynağı Git dışında tutun. Python 3 ile patch.py BASE.html CANDIDATE.html çalıştırın. Node ve Playwright ile entry.cjs HTML OUTPUT_PREFIX, modes.cjs HTML ve guards.cjs HTML kullanın. Önceki APK ve özel taban saklıdır. Kod geri dönüşü için b63e198 değişikliğini geri alın. Bu aday sunucuya veya Play'e uygulanmadı.

## Test paketi

- ArenaForgePro-3.60.326-C55-test.apk · 92.048.570 bayt · com.arenaforgepro.game.v326test
- APK SHA-256 `8e3d50e7347304b5bc52d40818898e8efffd853c86221a1823d8c5b12b547e8e`
- Gömülü HTML SHA-256 `6acc19b7581eca8bb580b20321a59a27cfeab4b001b4399658c71bddfd7026a3`
- Önceki 326 test APK'sı ile aynı sertifika ve sürüm kodu. Temiz derleme, v2 imza, zipalign, CRC ve HTML bayt karşılaştırması geçti.
