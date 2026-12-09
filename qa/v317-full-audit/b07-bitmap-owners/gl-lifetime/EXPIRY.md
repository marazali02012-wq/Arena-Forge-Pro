# V317 · Menüde boşta WebGL karakter kaynaklarını bırakma

RED: 740 SwiftShader test belgesinde iki kısa gerçek Doruk açılışı ve onaylı çıkıştan sonra menüde 13 sn bekleme; dört karakter dokusu ve sekiz tampon hâlâ bağlı. Bu bir GPU kaynağı yaşam döngüsü sorunudur, toplam RAM sızıntısı iddiası değildir.

Yama normal/özel sonuçtan menüye ve onaylı çıkışa 12 sn gecikmeli temizlik ekler. Oyun tekrar aktifse zamanlayıcı hiçbir şey silmez. Aynı WebGL nesli içindeki sadece minyon doku ile verteks/indeks tamponları bırakılır. Tam bağlam, görseller, mip kalitesi, animasyon ve oyun kuralları korunur. Hızlı tekrar oynama sıcak kalır; uzun aradan sonraki ilk gerçek çizim gereken kaynakları yeniden yükler. 2D yedek yolu değişmez.

740×360 ve 800×360 testlerinde iki kısa gerçek maç açılışı, görünür düğmeyle gerçek çıkış; hızlı dönüşte ilk 3 doku korundu. İkinci çıkıştan sonra 13 sn menüde sırasıyla 4 doku/8 tampon ve 5 doku/10 tampon silindi. Sonraki gerçek girişte aynı WebGL neslinde yeniden çizim başladı ve karakterler görünür. Sayfa hatası yok. Ek gerçek fonksiyon testleri: aktifken dokunmama, tek timer, eski nesle silme göndermeme, çift temizliğe dayanma.

QA'da yalnız SwiftShader'a izin verildi; bu fiziksel GPU, süreklilik, 30 FPS veya toplam RAM kabulü değildir. Tam 10 maç + doğal 60 sn menü ölçümü ayrı. B07/H16 açık. Canlı/Play/AAB yok. Geri dönüş: apply.py adımını atla, exact 7f5df725… .
