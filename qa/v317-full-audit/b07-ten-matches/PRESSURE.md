# B07 · Belleğin ne kadarı geri bırakılabiliyor?

- Exact V317 SHA256 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc. Chromium'da her çözünürlükte üç gerçek Yankı oturumu ve kontrollü çıkış yapıldı. Menüde önce 8 sn normal bekleme, ardından Chromium test protokolüyle yalnız bu yalıtılmış testte yapay bellek baskısı ve 8 sn daha bekleme.
- 740×360: renderer RSS 612,57→473,09 MiB (−139,48), JS 63,30→63,36 MiB. 800×360: RSS 592,97→481,98 MiB (−110,99), JS 64,29→64,29 MiB. DOM ve dinleyici sayıları basınç öncesi ve sonrası aynı kaldı. İki sayfa hatasız; iki gerçek menü çifti görsel olarak incelendi, düzen ve kalite korunuyor.
- Bu, test koşusunda önemli miktarda işleyici belleğinin geri alınabildiğini gösterir. Önceki 10 oturumdaki 102,72 MiB artışı birebir bu ölçümle özdeş değildir. Yapay basınç bir oyun düzeltmesi değildir; native tahsisleri ayırmadan kalıcı sızıntı yok denemez.
- Sırada: normal koşu ile basınç öncesi/sonrası aynı native dökümde cc/image_memory, at_raster, texture ve allocator boyutlarını karşılaştır. Sonraki oyun yaması ancak belirli bir tahsisi gereksiz tuttuğu gösterilirse uygulanır. Fiziksel Realme ve FPS ölçümü açık.
