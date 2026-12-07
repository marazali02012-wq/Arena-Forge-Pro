# V315 ilk maç sahnesi
- Kanıt: 47845227166; exact V315 SHA doğrulandı. Eski WebView'da VS paneli kenarlara oturmadı. Dokunma yolunda saha panelin sağında görünürken panel kayıt zamanına göre yaklaşık 2 saniye daha kaldı. İki kayıtta tam siyah kare veya saha yükleme zemini görülmedi.
- Aday: CSS inset yerine dört açık kenar; yalnız VS giriş animasyonlarını kaldır; ilk gerçek saha boyamasından sonra paneli beklemesiz kaldır. Oyun kuralları, ana menü, saat, enerji, giriş koruması ve sunucu değişmedi. Yer tutucu görsel hazır sayılmaz; eski 3200 ms üst sınırı ve başarısız başlangıçta kapanış devam eder.
- ALT3: yalnız CSS kenarı (koyu beklemeyi çözmez); geniş ön yükleme değişikliği (bu kayıtlarda yer tutucu görülmedi); dar sunum düzenlemesi (aday).
- Aday ve kontrol, temiz misafir, otomatik ve dokunmalı VS, aynı arena, video ve zaman kaydı. Fiziksel Android veya canlı test değil.
