# G09 V2 | 800×360 yoğun sahne görsel RED

**Aday reddedildi; ortak dala aktarılmayacak.** Exact 3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c resmi A10 (6f07423b), izole 07822200f285c860075b53fce788c7ed5b457051729c9bbd332f46e732da7282. Önceki b837 tabanındaki 740×360 pilotu aynen geçerli, genellenmedi.

- Üç koridor, 18 özgün minyon, gerçek Canvas 800×360, kontrollü simetrik başlangıç. 260×16ms motor adımı, sıra tepe 14, 2.659/2.659 gerçek çizilen hasar etiketi. Deterministik oyun RNG, HP, poz, konum, hasar ve olay sırası eş. Her etiket kimlik, özgün slot, değer, alfa ve y/şerit korundu.
- Yüksek alfa baş örtüşmeleri 459→364, yeni örtüşen baş olgusu 0; metin-metin ve ekran dışı ihlal 0→0. Statik kare t79 iyileşmeye örnek.
- Ancak 8 karede aynı etiket için yeni 12–24px/16ms yatay sıçrama var (alfa .671–.953). İlk: indeks82, ID23, -37, alfa .859, kaynak yatay hareket 0, aday 12px. En büyük: indeks249, ID68, -23, alfa .788, kaynak 0, aday 24px. Tüm hatalar `G09-V2-800-SONUC.txt` içinde. Reddedildi, hasar gizlenmedi veya değişmedi.
- Ayrı kanıt: tekrarlanmayan 740 16ms, 260 adım 988 etiket, max3.2px ve 134→11 baş örtüşmesi. 800 yoğun testteki yeni etiket komşuluğu, tutulan slotu geçersiz yapıp eski konuma tek karede dönme yaratıyor. Önceliği var olan etikete verip yeni etikete boş yatay yuva aramak sonraki **kaynak/iz** hipotezi; ek tarayıcı veya ürün değişikliği onaylanmış değil. Mevcut stok korunuyor.
- G09 çözülmedi. Paket yalnız QA. WebGL, fiziksel cihaz, canlı, ana dal ve Play'e dokunulmadı.
