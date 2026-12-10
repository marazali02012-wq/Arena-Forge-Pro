# V320 — Boot/boşta portre ve Canvas iş sahipleri
**Karar: yama yok.** Stokta gerçekten savaş dışı çalıştırılan boss ön hazırlığı bulundu; her boss ilk karesinin korunduğu test edilmeden devreden çıkarılmayacak. AFX kaynaklarına toplu erteleme yok, önceki Yankı prototipi HOLD.

Stok SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, Chromium 142.0.7444.59, 740×360. Yerel exact HTML, tek süreç; ilk açılış kapısı → giriş ekranında 1,4 s → gerçek misafir → ana üs boşta 2,6 s. Sayfa hatası yok, dört adımda savaş pasif; gerçek ana üs karesi gözle denetlendi. Gözlemci sadece JS çağrılarının desteklenen bağlama noktalarını sayar; işçi/GPU decode, HTML/CSS yerel `img` yükleri ve CPU süresi kapsam dışı. Yeni CPU deneyi tekrarlanmadı.

| Sahip / faz | Doğrulanan çağrı |
| --- | --- |
| Boot, AF321 `build(K)` gövde/rig rasterı | 77 `drawImage` + 77 `getImageData`; 67 normal kayıt ve boss yolunun 9 ek kaydı ayrı yığında görüldü |
| Boot, `afp286Prewarm→afp286Ensure→im.onload` boss normalizasyonu | 9 kaynak görüntü isteği, 9 `getImageData`; normalizasyonun 18 `drawImage` çağrısı ve 9 AF321 kayıt çağrısı görüldü |
| Boot, bütün gözlemlenen kaynaklar | 263 inline `Image.src`, 100 `drawImage`, 86 `getImageData` ve 12 JS `decode()` isteği |
| Boot, aktif deste/ana kahraman portre ısıtma | `warmArt`: 8 inline `Image.src` ve 12 `decode()` çağrısı; yalnız düşman portresi değildir |
| Sign-in boşta, ek | 17 inline görüntü isteği ve 22 decode çağrısı: sandık 8, sonuç/ödül 9 inline; ödül mevcut DOM görselleri için 5 ek decode çağrısı |
| Misafir ve ana üs boşta, bu örnekte ek | İzlenen Canvas rasterı/JS görüntü isteği yok |
| AFX, dört savaş dışı adım | `state=0`, `requested=0`; gerçek savaş başlangıcı [ayrı kayıtta](V320-STARTUP-CONSUMER-OWNERSHIP.md) |

Kod: `afp286Prewarm` zamanlayıcısı (stok satır 17208) döngüde tüm tanımlı bossları hazırlıyor; bitişi aynı açılış penceresinde AF321 rig kaydına gidiyor. `afp286Ensure` aynı zamanda savaş çiziminin hazır geometri isteyen yola ve boss başlangıç köprüsüne bağlı. Geciktirmek mümkün olabilir ama ilk boss karesi, eski WebView ve diğer boss yolları kanıtlanmadan güvenli değildir. Stok v3.24 portreler geç gelmesin diye `warmArt` çalıştırır; kaldırma değil panel ilk-karesi ile karşılaştırma gerekir.

**Android'e tek kesin ölçü aktarımı:** [ES2015 QA gözlemcisi](webview83-stock-boot-raster-guard.js) native emülatörde sayfa öncesi CDP ile yüklenebilir. Önce ambalaj içi exact HTML SHA doğrula; açılanda `__qaWebViewRaster.read()` ile `af321Build/afp286BossNormalize/other` say, sonra ayrı başlangıç ve boşta fazı işaretle. `AFP286 QA.ready()` çağırma: kendi kendine prewarm tetikler ve ölçümü bozar. Çıkınca `stop()` çağır. Kaynak satırı farklı aday için gözlemciyi eşleştirmeden 0 sonucunu başarı sayma. Guard'ın sentetik çağrı sahipliği ve orijinal metoda geri dönüş testi geçti; gerçek eski WebView çalıştırılmadı.

[Koşucu](bench-v320-idle-raster-owners.py) · [Ham çağrı sahaları](v320-idle-raster-owner-results.json) · [Özel Drive QA ZIP](https://drive.google.com/file/d/1GrECJTO9hEqwl65lvRSo5y777TmOgtk5/view), 449.740 B, SHA256 `8e62e822e94ac25fb54898828b4345f94b72f5116156655bc31245f120db4ad3`, CRC ve owner-only Drive hash doğrulandı. Oyun, görseller, kaynak paket, recovery dalı, canlı ve Play değişmedi.
