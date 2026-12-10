# A04 Kehribar Şövalye — stok el/kılıç ve hasar tepkisi

Yeni çizim, varlık değişikliği ya da yayın yok. Exact V320 SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Yerel Chromium Canvas 2D, ağ kapalı gerçek motor, 16 ms kontrollü adım; geçici QA kancası yalnız çizim verisini gözledi.

36 senaryo; 740×360 ve 800×360, iki takım yönü, üç koridor ve üç hareket. Toplam 3.048 hedef çizim. İki çözünürlüğün gerçek kırpımları ve kaynak alfa hücreleri gözle denetlendi. `hover=0`, üst/orta/alt 67,06/69,85/72,65 body CSS px; çıpa ve alfa 64 altı tüm gözlemlerde koridor merkezinden 0,00 CSS px ayrılıyor. Ayrı ayak kayması fizik testi değil.

| Durum | Senaryo / çizim | Kare | Gerçek olay |
|---|---|---|---|
| Yürüyüş | 12 / 2.280 | F0–F7 | saldırı yok |
| Normal saldırı | 12 / 696 | F0–F7 | her senaryoda tek gerçek vuruş; hedef 3000→2975 |
| Hasar | 12 / 72 | yalnız F0 | her senaryoda iki gerçek gelen isabet; A04 3000→2962 |

## Çizim için doğrulanan noktalar
- Sol referans master, dost/rakip aynalanır. Tek kısa geniş metal kılıç, kehribar zırh, miğfer çıkıntıları, arka yeşil/kahve pelerin korunur. Ayrı silah/kalkan ekleme, yeniden renklendirme veya efektle kapama bu gözlemin sonucu değildir.
- F1–F2 kılıç baş üstü/arkasında: gerçek kadrajda bilek ve kabza miğfer çıkıntısına karışabiliyor. F3–F5 öne geçiş; F3 gerçek isabette parlak zemin etkisi ve rakip eli/kabzayı kısmen örter. F6–F7 bel hizasına dönüş. Kılıç kenarını, bileği ve avucu birbirinden ayır; efekt ayrı oyun katmanında kalsın. Stokta bağımsız el slotu veya anatomik sağ/sol el doğrulanmadı.
- HURT F0 stok idle F0'a yakın: aynı ham 80×80 hücre koordinatında birleşik alfa ≥64 ve premultiplied renk veya alfa farkı >0,15 olan **21/909 piksel (%2,31)**. Idle F4'e göre %4,73, diğer idle pozlarına göre %31,67–40,98; bütün geçişlerin görünmez olduğu iddia edilmez. Yeni çizim hazırlanırsa hafif ama okunur tepki doğrudan ilk kareye konmalı.
- Kehribar Muhafaza özel yeteneği, ölüm/mezar, doğal yoğun maç, fiziksel cihaz ve WebGL bu kapsamda denenmedi. Yeni çizim kabulü verilmedi.

Yeniden üretim: bu klasörde durabilen `run.py`, `fixture.js`, `alpha.py`, `summarize.py`. Ham kare/ZIP kalıcılığı yeniden bağlanan iş bilgisayarından ayrıca doğrulanmalıdır; çalışma sırasında görülen görüntülerle dosya yedeği aynı iddia değildir.
