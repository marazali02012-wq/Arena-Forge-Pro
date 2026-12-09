# V317 · Minyon detayı: sonraki seviye farkı

Taban b343db62fb983c5808f17897758fc5b25d348b72. HTML SHA256 `64ce273d2653e53dbb0015da0650b045837eb4b17229c6d79f9a0580c5d7a720`.

Önce sadece seviye numarası değişimi vardı. Yeni görünüm, mevcut saldırı ve can sayılarının yanına bir sonraki seviyenin **mevcut değerlere göre farkını** koyar. Hesap, mevcut savaş fonksiyonunu sonraki seviyenin sıfırlanmış güç aşamasıyla salt okunur çağırır. Grup etiketi ve mevcut gösterim aynı; mevcut grup değeri ikinci kez çarpılmaz. Artmayan Güç alanına fark eklenmez; seviye 30'da önizleme gizlenir. Güç aşamaları, Geliştir, fiyat, deste ve savaş kuralları değişmedi.

- RED: 740×360 orijinal ekranda önizleme yok; test beklenen noktada kaldı.
- GREEN: 740×360 ve 800×360 Chromium dokunma. Misafir → Desteler → ilk kart → gerçek Geliştir → tekrar açış. 5/5 güç aşamasında Kılıçlı Asker saldırı 24→25, can 118→119, güç 22→22. Gerçekte çıkan artış, iki önizleme etiketine birebir uydu; 50 kredi ve 3 parça bir defa harcandı; kalıcı seviye 2 ve aynı 12 kart doğrulandı. Yetersiz kredi, başka kartta güncel önizleme, seviye 30 ve taşma kontrolü geçti. Test hesabına ön koşullar testte verildi; gerçek maç, fiziksel Android, canlı veya Play onayı değildir.
- Aynı adayda Deste regresyonu: iki genişlik, 12 merkez dokunuşu, ilk/son kart ayrıntısı, 2 büyü, savaş düğmesinin dokunma hedefi. Mevcut kart boyut sınırları geçti.
- Görsel: [üstten alta 740 önce, 740 sonra, 800 sonra](DETAY-ONCE-SONRA.webp). Var olan en üst seviye ekranındaki pasif Güçlendir düğmesi bu yamada değiştirilmedi. Üretim, Play ve paket değişmedi.

Uygulama: `python apply.py TABAN.html ADAY.html`. Aday HTML SHA256 `94775b0a6c0761c29b3c69c92c6bd3624984ae724abac1a9c48945320ab9302f`. Geri dönüş: yamayı uygulamadan hash'i sabit taban HTML'i kullan.
