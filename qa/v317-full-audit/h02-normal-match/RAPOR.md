# H02: İki V317 oturumuyla doğal portal sonucu

Exact geliştirme adayının HTML SHA256'sı `256c06a6432622f8907e89c71876974b161c770eae0b22eb26a2b2bcee98350e`. 740×360 ve 800×360 iki bağımsız tarayıcı; tam yerel sunucu, sahte hesap/SQL. Mevcut kuyruk işleyicisiyle eşleşme, ardından gerçek kart sürükleme. Bot, pes, süre/hasar ayarı ve son durum enjeksiyonu yok.

- İki oyuncu aynı odaya 1 ve 2. koltukta girdi. İki taraftan en az bir kart oynandı. Savaş sırasında hasar iki tarafta karşılıklı görüntülendi. Örnek ev sahibi portal değerleri: 39.819/39.819 → 36.024/31.633 → 21.863/9.669.
- Yaklaşık 45 saniyelik koşu portal yıkımıyla bitti. Bir oturumda ZAFER, diğerinde KAYBETTİN; sonuç sebepleri aynı, iki tarafta birer geçmiş ve birer makbuz. Kupa 100 → 125 ve 100 → 80; mevcut normal maç kredi ödülleri +375 ve +115. Yerel sahte SQL için tek kupa yazımı isteği. Tarayıcı hata bildirmedi.
- [Maç ve sonuç ekranı](MAC-KANIT.webp) · [Koşu ve portal ölçümleri](SONUC.json). Sonuç ekranındaki ilk sandık rehberi mevcut ve koşuda görünür; bu test yeni görsel değişiklik değildir.
- Gerçek SQL, canlı hesaplar/oyuncular, farklı normal bitişler (süre, beraberlik, uzatma), diğer modlar ve Android açık. Ana dal, Play, canlı server ve oyun kaynakları değişmedi.
- Tekrar: H02 yerel iki istemci raporundaki aynı sunucu izolasyonuyla `QA_VARIANT=fixed CHROMIUM=… python verify.py V317.html`. `capture-proof.py` koşu karelerinden kanıtı oluşturur.
