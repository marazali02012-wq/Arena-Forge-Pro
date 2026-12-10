# Kolosus solo çift gölge: birleştirme hazırlığı (yayın değil)

- Girdi: `6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930`, `recovery/v317-full-audit` faz 20.
- Yerel aday: `fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb`, 86.451.103 bayt. Eski canlı/online oyuna değil; yalnız çevrimdışı solo Kolosus gölgesi. Mevcut Kadim Dev koruması ayrı.
- Kaynak yama: `72d479bb9af0f7b76e3ded5d3bff7150f45b7e0f` içindeki `g14-colossus-patch.py`, yalnız `src` SHA değerini yeni girdiye al ve çıktı yazımını harici adayla sınırla. Aynı kaynak ankrajı tam bir kez bulundu; ters yama, ayrıca eksiksiz builder rollback ile birebir giriş döndü.
- GitHub’da üretim paketi paylaşılmaz. Yerel aday güncel oyun dalına henüz alınmadı; planlı 740×360 ve 800×360 gerçek Canvas oyun motoru A/B, bir gölge ve eksik atlas/global-off seçeneklerinin her ikisini de korumalı. `72d479b` testi eski tam girdide yapılmıştır; yeni girişin yerine geçmez. Yakın plan gövde örtüşmesi ayrı G03, gerçek 2v2 ve Android/WebGL ayrı.
