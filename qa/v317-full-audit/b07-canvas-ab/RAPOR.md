# B07: Chromium 2D Canvas hızlandırması, ayrı A/B deneyi

Tam V317 HTML (SHA-256 `12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc`), dış ağ kapalı, Chromium headless shell. İki boyut, iki seçenek; her koşulda üç kontrollü gerçek Yankı savaşı ve menü dönüşü. Maçlar sonuca kadar sürdürülmedi. Oyun kodu değiştirilmedi. Yazılım karşılaştırması sadece Chromium'un `--disable-accelerated-2d-canvas` anahtarını ekledi. Basınç deneyi ölçüm amaçlı, ürün önerisi değil.

| Boyut | Varsayılan, menü 1→3 RSS (MiB) | Yazılım, menü 1→3 RSS (MiB) |
| --- | --- | --- |
| 740×360 | 587.0→634.9 (+47.9) | 581.9→629.4 (+47.5) |
| 800×360 | 568.1→598.3 (+30.2) | 582.5→647.0 (+64.4) |

740'ta artış hemen hemen aynı; 800'de yazılım yolunda daha yüksek. Tek süreç/koşul olduğu için bu fark nedensellik veya genel FPS sonucu değildir. Başlangıçta üçüncü menüdeki PSS paylaşılmış bellek 740'ta yaklaşık 157.2/151.9 MiB ve 800'de 128.1/158.8 MiB (varsayılan/yazılım). Dört koşulda sayfa hatası yok. Savaş ve menü kareleri karşılaştırmaya eklendi. Bu veri ile Canvas hızlandırmasını kapatma önerisi **RED**. Android WebView, gerçek cihaz, FPS ve bellek kök nedeni açık. Geri alma gerekmiyor: oyun koduna veya dağıtıma değişiklik yapılmadı.
