# V316 yerel yükseltme şimdilik kapalı · WebView enine ayrım

[48400615797](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48400615797) iki işi başarılı tamamlamadı. SHA256/CRC sonrası:

- Android 11 / WebView **83.0.4103.106**, [kanıt 16331949641](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48400615797/artifacts/16331949641), SHA256 `844d36fd369b2d093bcdbc2bf644b2608d906e97f2f2742bd75c84dd176c2b71`: 14 XML ölçümünde aynı düğme vardı; XML öncesi/sonrası 28 karede ana üs görülüyor, yeni görsel kapı hiç dokunmadı. Sürücü 41 ile durdu. Aynı WebView’de önceki V317 kontrollü yerel A/B, `inset` kullanırken katmanın 0×0 olduğunu, dört açık kenar kullanılınca görünüp dokunulabildiğini doğruladı ([önceki A/B](../v317-android-ftue/RAPOR.md)). Doğrulanan V317 HTML'sinde bu dört açık kenar var. V316'nın davranışı bu açıklamayla uyumlu; yeni iş exact V316 CSS'yi de otomatik doğrular.
- Android 14, [kanıt 16331689952](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48400615797/artifacts/16331689952), SHA256 `154b41e7ef7fabd65dbe252cfb58579728772a2493822bac525b49dc338a1f5f`: V316 kurulup ilk açılış oldu; emülatör ADB bağlantısı koptu, test 255 ile durdu. Oyun çökmesi ya da Android 14 uyumsuzluğu kanıtı değildir.
- İki işte de V317 kurulmadı; ilerlemiş kaydın korunması hakkında hüküm yok.

Sonraki denetim: Android 12L ayrı emülatör, WebView ana sürümü **en az 87** olduğunda exact V316/V317 + aynı geçici imza + gerçek ekran kapısı. Önce dört CSS kuralını exact V316 AAB HTML'inde doğrular; destekli WebView yoksa yükseltmeye başlamaz. V316 kaynak, kayıt, savaş veya ödül değişmez. Bu yayımlama değildir, gerçek telefon kabulü değildir. Play, canlı ve ana dal değişmedi.
