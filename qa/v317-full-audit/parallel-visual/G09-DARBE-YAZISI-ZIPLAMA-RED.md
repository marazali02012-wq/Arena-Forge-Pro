# G09 — bağımsız görsel ret: hareket sırasında yazı sıçraması

Exact b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52 → 5624a5d8fc16c3d54d96e71622d81e5b127c090aa71cfe0a4b4d6209981ae971. Yeni Chromium koşusu yapılmadı; mevcut gerçek Canvas kare ve çizim koordinatları bağımsız gözle ve izden karşılaştırıldı. 740/800 doğal olmadığı belirtilen yoğun yakın test ekranı; t30’da yüz daha açık, iki −23 rakamı korunmuş. Bu, bütün hareketin geçmesi değildir.

- 800 t38→39 aynı −23, y71 sabit, alfa .471→.412: stok x420.160 sabit, aday x400.160→440.160. **40 CSS px / 16 ms** yön değişimi.
- 740 t97→98→99 aynı −13, y110.856→109.776→108.696 ve alfa .588→.529→.471: stok x388.648 sabit, aday x408.648→368.648→408.648. Ardışık iki zıplama.
- Aynı sayı/sıra, azalan alfa ve sabit/çok az kayan stok X kriteri ile genişlik başına 309 muhafazakâr bitişik eş karşılaştırma; ≥8 CSS px yan ofset değişimi 740'da 19, 800'de 23. Bu sayım genel maç oranı değildir. Aldatıcı statik olarak daha iyi görünüyor.
- Sayılar gizlenmedi, azalmadı; yer yoksa aynı yükseklikte özgün konuma dönüş yasal, fakat **yaşam ortasında** yeniden taraf seçmek okunurluğu bozuyor. Doğrulanmış yeni aday yok; RED. İlk uygun yan konumu sayı ömrü boyunca tutup, yoğun yerde özgün konumu ilk anda seçme seçeneğini test et. Numarayı silme/alfa düşürme/değer veya zaman değiştirme. Bütün G09 hedefi, fiziksel cihaz, doğal maç açık.
