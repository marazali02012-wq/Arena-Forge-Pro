# B07 · Aynı boyuttaki arena tamponunu yeniden kullan

Girdi 8fa46e14… → 45f824e0… . Cache her yeniden çizimde aynı width/height değerlerini atıyor, Canvas bitmap/2D durumunu resetliyordu. Sadece boyut değişince yeniden boyutlandırılır; aynı boyutta aynı temizleme ve kopya korunur. Canlı oyun yolu, fallback, görsel ölçeği, donanım kalitesi ve düzen değişmedi.

RED Node 30 aynı ölçülü repaint'te tekrar reset; GREEN 30 repaint, hit, gerçek boyut değişimi ve fallback toparlanması. 740×360 ve 800×360 gerçek oyun Buz arenası, donuk ölçüm anında 10'ar kontrollü repaint. İki boyutta da önce 10 width + 10 height; sonra 0 + 0. Canvas PNG SHA ve tüm arka plan pikselleri aynı, hata yok. Bu toplam RAM/FPS kazanımı ya da fiziksel telefon testi değildir. Geri dönüş: SHA-korumalı adımı atla.
