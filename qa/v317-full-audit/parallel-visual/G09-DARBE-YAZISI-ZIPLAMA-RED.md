# G09 — bağımsız görsel ret: hareket sırasında yazı sıçraması

Exact b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52 → 5624a5d8fc16c3d54d96e71622d81e5b127c090aa71cfe0a4b4d6209981ae971. Yeni Chromium koşusu yapılmadı; mevcut gerçek Canvas kare ve çizim koordinatları bağımsız gözle ve izden karşılaştırıldı. 740/800 doğal olmadığı belirtilen yoğun yakın test ekranı; t30’da yüz daha açık, iki −23 rakamı korunmuş. Bu, bütün hareketin geçmesi değildir.

- 800 t38→39 aynı −23, y71 sabit, alfa .471→.412: stok x420.160 sabit, aday x400.160→440.160. **40 CSS px / 16 ms** yön değişimi.
- 740 t97→98→99 aynı −13, y110.856→109.776→108.696 ve alfa .588→.529→.471: stok x388.648 sabit, aday x408.648→368.648→408.648. Ardışık iki zıplama.
- Aynı sayı/sıra, azalan alfa ve sabit/çok az kayan stok X kriteri ile genişlik başına 309 muhafazakâr bitişik eş karşılaştırma; ≥8 CSS px yan ofset değişimi 740'da 19, 800'de 23. Bu sayım genel maç oranı değildir. Aldatıcı statik olarak daha iyi görünüyor.
- Sayılar gizlenmedi, azalmadı; yer yoksa aynı yükseklikte özgün konuma dönüş yasal, fakat **yaşam ortasında** yeniden taraf seçmek okunurluğu bozuyor. Doğrulanmış yeni aday yok; RED. İlk uygun yan konumu sayı ömrü boyunca tutup, yoğun yerde özgün konumu ilk anda seçme seçeneğini test et. Numarayı silme/alfa düşürme/değer veya zaman değiştirme. Bütün G09 hedefi, fiziksel cihaz, doğal maç açık.

## V2: 740 pilot düzeldi, gerçek 800 yoğun kontrol yine RED

Exact `3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c` → `07822200f285c860075b53fce788c7ed5b457051729c9bbd332f46e732da7282`. İki mevcut karşılaştırıcı ayrı çalıştırıldı; yeni tarayıcı koşusu yok. 740 pilot 260 adımda benzersiz etiketle max 3,2 CSS px, t30 yüz ve t100/101 okunabilir. Bu seyrek pilotun başarısı genişletilmiş 800 yoğun kanıtı değil.

800×360, 18 minyon, 260 gerçek adım, kuyruk en çok 14, 2.659 sayı korunmuş ve baş örtüşmesi 459→364; yeni kırpma, kayıp veya ek sayı çakışması yok. **Sekiz ayrı görünür sıçrama 12–24 CSS px/16 ms.** En belirgin id68 −23 t249, 24 CSS px, alfa .788 ve stok X aynı. id23 −37 t82 12 CSS px, alfa .859, stok sabit; id25 −23 t84 16 CSS px, alfa .953. Eski 40px sorun azaldı ama yoğun fallback yine yaşıyor. Genel V2 onaylanmadı. 
