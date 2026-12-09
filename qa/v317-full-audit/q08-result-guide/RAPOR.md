# Sonuç ekranında sandık rehberi

Doğal Bayrak karşılaştırmasında sandık rehberi maç sonucunun üstüne geliyordu. Kök neden: sonuç HUD'u stage içinde, genel ekran rehberi dış katmanları kontrol ediyor, görünür sonuç ayrı kontrol edilmiyordu.

Yama: #end ekrandayken genel rehber kutusu, mesajı ve halkaları gizle; sonuca ait veriler ve eğitim tamamlandı kaydı korunur. Ana üsse dönüldüğünde aynı adım görünür. Savaş öğreticisi çağrısı, ödül ve ilerleme kodu değişmedi.

740×360 ve 800×360 yerel Chromium A/B. Kontrollü sonuç tetikleyicisi, oyunun gerçek sonuç çizimi, gerçek Devam ve sonra gerçek Ana ekran düğmesi. Eski aday her iki boyutta sonuç üstünde rehberi gösterdi (beklenen RED); yeni aday göstermedi; ana üs aynı 1/4 adımı, aynı rehber durumu/kredi/sandık listesi ile açıldı. Sonuçtan ana üsse geçişte ek kredi/sandık yok. 2/2 görsel çıkış 0, sayfa hatası 0. Node: sonuç/nota engeli, kapandıktan sonra devam, FTUE kaydı ve savaş rehberi yönü. Bu A/B maç sonucu kontrollü tetiklenmiştir, doğal maç değildir; doğal Bayrak doğrulaması ayrıca sürüyor.

Girdi c2e79fe3… → db3b4826… . Canlı, Play ve fiziksel cihaz yok. Geri dönüş SHA-korumalı adımı atla.
