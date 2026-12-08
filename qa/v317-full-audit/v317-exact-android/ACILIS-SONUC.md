# Gerçek V317 · Android açılış ve misafir regresyonu

- [48114955590 ikinci koşu](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48114955590) geçti. ZIP SHA256 doğrulandı. İki gerçek 740×360 ve 800×360 PNG gözle incelendi: giriş, misafir ve Google düğmeleri görünür; yükleme veya hata perdesi yok. Her iki XML ve fatal filtreleri geçti. Activity Manager başlangıç süreleri 1642 ve 1293 ms; bunlar tam açılış süresi değildir.
- Kimlik com.arenaforgepro.game.v317test, versionCode=317, hedef API 36; HTML 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc. Debug launcher etiketi eski “V311 Test”; sürüm için manifest/versionCode esas.
- Sonraki koşu misafir düğmesine dokunur, ana üs, varsa eğitim/atlama ekranı ve force-stop sonrası görünür durumu toplar. Eğitim görünür/atlanabilir olsa bile eğitim tamamlama veya kayıt kalıcılığı kanıtı değildir. Google hesabı, Play akışı ve fiziksel Android açık.
- Testin ilk yerel doğrulamasında noktasız ı normalizasyonu gerçek hata ekranını yanlış geçirdi. Düzeltme sonrası 2 gerçek giriş kabul, 2 gerçek hata ekranı ret ve girişin ana üs sanılmaması geçti.
