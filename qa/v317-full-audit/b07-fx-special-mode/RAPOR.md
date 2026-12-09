# B07 · Örümcek Akını sonuçtan özel ekrana dönüş

Kök neden: Örümcek Akını'nın gerçek Devam düğmesi eski ana menüyü bilerek gizli tutuyor. Önceki zamanlayıcı yalnız ana menü görünürken özel yetenek şeritlerini boşaltıyordu. İki açık sonuçtan-moda dönüş çağrısına dar izin: hâlâ aktif maç, sonuç veya VS varsa şeritler dokunulmaz. Başka gizli ekranlar normal çağrıyla temizlenmez. Mevcut atlas/HD, çizim, yetenek ve ödül akışı değişmedi.

Exact eski 2ec02331… → yeni c2e79fe3… . 800×360 yerel Chromium'da gerçek Örümcek Akını maçları ve görünür Devam, boss ve saldırısı çizildi. Eski koşu 5→5; yeni koşu 2→0 (başlangıçta farklı minyonlar oynandı); ikisinde de kademe 5→6, tek zafer, +386 kredi, +8 yadigâr ve sıfır sayfa hatası. Eski ve yeni özel dönüş paneli PNG SHA aynı. Gerçek dönüş sonrası HD ve saldırı bitmap kayıtları kapanıyor. Node kontrollü RED/GREEN: açık özel dönüş, aktif tekrar ve ilgisiz gizli ekran guard'ları.

Bu toplam RAM tasarrufu veya fiziksel telefon testi değildir. Özel Kolosus çağrısı da aynı hook'u paylaşır ancak bu rapor onun doğal maçını doğrulamaz. B07/H16, canlı ve gerçek 2v2 açık. Geri dönüş bu SHA-korumalı adımı atlamaktır.
