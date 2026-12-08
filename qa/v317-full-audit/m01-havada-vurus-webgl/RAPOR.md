# M01 havada vuruş, WebGL katman denetimi

- Önceki kırmızı: tarayıcı WebGL destekliyordu, ama motor SwiftShader gibi yazılımsal sürücüleri `software-webgl-canvas` ile Canvas'a yönlendiriyordu. Değişiklik sadece test düzeneğinde: gerçek shader ve drawElements çalıştırmak için bu engel koşullu olarak aşıldı. Oyun ve Android paketinde hiçbir ayar değiştirilmedi.
- 800×360, üç koridor, iki takım, altı kontrollü karşılaşma, 900 motor adımı. 30 isabetin altısı havadaki ilk vuruştu, kalan 24'ü yerdeydi. Altı karşılaşmanın her birinde 8/8 hava karesi çizildi. Her isabette rakibin gerçek WebGL çizim çağrıları kaydedildi. 2D kaydıyla aynı iki rotada isabet adımları eşit.
- Taş Devi olmayan, üst komşu koridorda ve alt komşu koridorda bulunan kontrollü kareler. Dev-katman.webp: sol Canvas, sağ karma WebGL. Alt koridordaki dev önde, üst koridordaki dev M01'in gövdesini kapatmıyor. Bu üç poz bütün olası örtüşmeleri ispatlamaz.
- Bu SwiftShader testi. Cihaz GPU'su, Android WebView ve gerçek FPS doğrulanmadı. M02, canlı sürüm ve Play yayını açılmadı.
- Tekrar: bu dizindeki check.py ile önce `guard`, sonra `test-gl`; overlap.py ile `test-gl`. CHROME değişkeni Chromium headless shell'i gösterir. Son argümandan önce test çıktı dizini, onun önünde önceki adımdaki havada vuruş aday HTML'i verilir. Betikleri önceki dizindeki fixture.js dosyasının bulunduğu seviyeden çalıştır.
