# V317 B07 · Sürükleme önizleme belleği

Gerçek 36 gömülü minyon resmiyle Chromium kontrollü yükleme: eski aday 36 resmi (yaklaşık 9 MiB RGBA) tutuyor; yeni aday her iki çözünürlükte en çok 12 (bu pakette 3 MiB RGBA) tutuyor. 6 MiB fark çözümlenmiş piksel tahminidir, toplam süreç/telefon RAM farkı değildir. LRU üst sınırı 12 kayıt ve 8 MiB; kullanılan tek çok büyük resim istisna. Kaynak, ölçek ve çizim değişmedi.

800×360 Cüce Savaşçı (tek figür), 740×360 Orman Okçusu (iki figür) gerçek kart sürüklemesiyle geçerli önizleme verdi; saha dışı bırakma sıfır yerleşim. İki görüntü incelendi, sayfa hatası yok. Node: büyük kaynak, sıcak önizleme, geç tamamlanan yükleme ve yeniden açma. Önceki test düzeneğinin ilk hatası tek başına RED sayılmadı; geçerli RED gerçek 36 kaydın tutulmasıydı.

Girdi dd8e57f5… → 8fa46e14… . Geri dönüş bu SHA-korumalı adımı atlamaktır. B07 genel RAM, uzun koşu ve fiziksel Realme C55 açık; yan etkisi olmayan yerel test, canlı/ana/Play/AAB yok.
