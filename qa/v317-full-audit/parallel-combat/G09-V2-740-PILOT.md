# G09 V2 | 740×360 / 16 ms yatay kararlılık pilotu

**Yerel pilot geçti, ortak aday değil.** 800×360, kalabalık, güncel ortak aday, performans, WebGL ve fiziksel cihaz açık. 5624a5d8 önceki aday görsel RED olarak kalır.

- Kaynak b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52, V2 59ad50797a2f020ca6b1bac7947a1609e8727917cf65e4cd7a0eb860941d0d00.
- Orijinal gerçek hasar etiketi her karede özgün zaman/alpha/y/başlangıç x ve aynı kimliğe sahip. Her etiket ilk tercih ettiği yanı bellekte tutar; var olan sağlam yer korunur, gerekirse dar yatay adımlar uygulanır. Aynı yükseklikten ayrılmaz. Yer yoksa orijinali bırakır, yazıyı gizlemez; başka sahnede fallback ile sıçrama riski henüz kapanmadı.
- Gerçek Canvas 740×360: 260 eşleştirilmiş 16 ms motor adımı (4.16 sn). 988/988 aynı numara/kimlik/alpha/y; hasar, HP, poz ve deterministik oyun RNG kayıtları eşleşti. Güçlü alfa baş örtüşmesi 134→11, 113→11 etkilenmiş adım; metin-metin kesişmesi/kırpma 0. En yüksek stock-relative x farkı 16 px, mevcut etiketin ardışık ekstra adımı en çok 3.2 px (özgün 0). >3.25 px/16ms yeni sıçrama 0. Pilot ekranları 30,31,32 ve 79 gerçek kareleri içerir; örnek 30'da iki M01 yüzü okunuyor.
- Tek test vakası, simülasyona altı birim üç koridorda kontrollü yerleştirilir; bütün darbe/timerler gerçek. Ses ve duvar saati etkileri eşik farkı, oyun RNG eşit; tam kare RGB eşitliği yok. Fazladan yeni resim/efekt yok.
- Komut: `QUICK=1 STEP_MS=16 STEPS=260 CHROMIUM=/path/to/chromium python3 g09-face-v2-verify.py pinned.html out`. Önce kaynak ve aday ayrı koş, sonra `python3 g09-face-compare.py once sonra` ve `python3 g09-face-temporal.py once sonra`. Sorunlu veya eksik aday birleştirilmemeli.
