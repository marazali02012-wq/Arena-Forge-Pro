# G06-M02 — Ağır Zırhlı kalkan/bilek bağlantısı (V320 Canvas)

**Sonuç:** Bu kontrollü normal ve Çelik Siper animasyonunda taşınan kalkan sağ elden ayrılmadı. Oyun kodu/çizimi, kaynaklar ve diğer minyonlar değişmedi.

- Exact V320 gerçek yerel Chromium Canvas; 740×360 ve 800×360 × iki takım yönü. Orta koridorda M02–Kılıçlı Asker, başlangıç birimleri kontrollü yerleştirildi; darbe, hazırlık, etki ve toparlanma gerçek 40 ms motor tick'leriyle ilerledi. Bot/ağ yok; doğal tam maç değil.
- 440 kare: her vakada 84 normal, 13 Çelik Siper hazırlık, 4 etki ve 9 toparlanma. Sağ ekipman pivotu ve sağ alt kol projeksiyonu arasındaki mesafe normal karelerde 0, özel fazlarda en fazla 0,00000248 CSS px. 319 mesh düğümü kalkan kemiğine 0,75'ten yüksek ağırlıklı; bütün örnekler gerçek Canvas skin yolu. QA pozitif kontrolü yalnız ölçümde 5 kaynak piksel yapay ofseti yakaladı (en az 1,81 CSS px); oyun çizimi değiştirilmedi. Ölçüm bütün kalkan piksellerini ya da el parmaklarını ölçmez.
- 3.000 kontrollü azami HP ile mevcut Çelik Siper havuzu 360, hasar azaltma katsayısı 0,40, gerçek normal vuruş da gözlendi. Ekipman değişikliği ya da mekanik müdahale yok. Taşınan kalkan, ayrı yetenek siper çizgisi ve pasif savunma efektinden ayrı değerlendirildi.
- Bulut oturumu ilk görselin oluşturulmasında koptu; kaynak SHA doğrulanarak test yeniden koşturuldu ve iki çözünürlükten görseller gözle incelendi. Taşınan sağ kalkan toparlanma ve temiz örneklerde seçiliyor; bazı ilk karelerde ayrı AF273 savunma parlaması gövdenin bir kısmını geçici örtüyor. Bu ekipman kopması değil ve ona dokunulmadı. Tüm kartlar, başka koridorlar/kalabalık savaş, yerel veya canlı oyunculu maç, WebGL ve fiziksel cihaz kabulü açık. G10 altın flaş, G18/G12, A01/A08/A09/A10 ve G07 değişmedi.

Yeniden üretim: `CHROMIUM=/path/to/chromium python g06-m02-verify.py v320.html g06-m02` ve `python g06-m02-compare.py g06-m02`.

[Özel Drive görseli](https://drive.google.com/file/d/1hjc3MANEzJD2pNIygLtefb8XMX4jiY3r/view?usp=drivesdk) SHA256 `c7a9394172003f2af59e6c6eb7e8d48eea4367b715a692b7a60f37a7f094f235`.
