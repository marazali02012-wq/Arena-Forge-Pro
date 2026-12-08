# B07 · V317 kaynak ömrü sayaçları

- 800×360 Chromium, ağ kapalı, exact V317, üç gerçek Yankı giriş/çıkışı. Sayım yalnız testte zayıf referanslarla eklendi; tarayıcı sayfa hatası yok.
- İlk→üçüncü savaş sonrası renderer RSS yaklaşık 563,8→593,5 MiB. 2D bağlamı 88'de, WebGL bağlamı 1'de, aktif interval 24'te sabit. Bitmap üretimi 4→7, kapanış 0→3; gözlenen net sayı 4'te kaldı. Bu kısa örnek, sürekli yeni Canvas/WebGL bağlamı, interval veya net ImageBitmap sayısıyla açıklanamayan artışı gösterir.
- WebGL context gözlendi, ancak aranan WebGL create/delete metotlarından çağrı sayacı alınmadı; texture büyümesi hakkında buradan sıfır veya kesin ret çıkmaz. Bitmap boyutu ve raster önbelleği de net nesne sayısından ölçülemez.
- Ayrı koşuda Chromium'un [simüle bellek baskısı](https://chromium.googlesource.com/chromium/src/+/HEAD/content/browser/devtools/protocol/memory_handler.cc) ile normal menü beklemesi sonrası ne kadar RSS'nin geri verilebildiği 740/800 için ölçülüyor. Bu deney oyun çözümü değildir. Görsel kalite, kaynak ve Play değişmedi.
