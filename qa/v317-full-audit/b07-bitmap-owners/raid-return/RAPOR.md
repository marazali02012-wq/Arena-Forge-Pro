# V317 B07 · Örümcek Akını özel dönüşü

Örümcek Akını'nın sonuç DEVAM düğmesi, normal oyun menüsü temizliğini atlayarak kendi dönüş düğmesine gider. Tamamlanmış savaşta bu rota artık ortak oyun API'siyle hem HD hem saldırı atlasını temizler. API aktif savaşta kapatmaya izin vermez. Solo Kolosus'un aynı tip özel düğmesi de bağlandı; o düğmenin kapsamı ayrı test edilir.

- 800×360 yerel Chromium, seviye 5 misafir fikstürü, gerçek kart sürükleme, gerçek sonuç DEVAM ve görünür Örümcek Akını ekranı. Önce 16 MiB HD ve 5.077.568 bayt saldırı şeridi kaldı. Sonra maç sonundaki 6.291.456 ve 4.630.144 baytın ikisi de dönüşte sıfır. Birebir toplam bellek karşılaştırması değildir; maç akışları farklı.
- Her iki koşu tek zafer, kademe 5→6, toplam kredi 250→636, yadigâr 0→8, kupa aynı. Boss ve karşı saldırı görüldü; sayfa hatası yok.
- Ayrı 740 Doruk tekrar koşusu, önceki e09696b8… adayında iki normal maç, gerçek DEVAM, üçüncü maça gerçek girişte HD üretildi, onaylı çıkıştan sonra iki havuz da sıfır. Önceki kısa koşu HD üretimi gözlemlemediği için kabul sayılmadı.
- Solo Kolosus aynı exact adayda yerel 800×360: normal görünen DEVAM ile kademe 1→2 ve tek zafer; sonuç olayı +200 kredi, 10.485.760 HD + 3.530.496 saldırı baytı → 0. Eski özel dönüş düğmesi görünmüyordu; işleyicisinin iki temizliği çağırdığı kod/guard testi var ama gerçek tıklama doğrulaması yok.
- Kapsam: genuine online/Kolosus 2v2, fiziksel Realme C55, toplam RSS, WebGL ve tam yayın kapıları açık. Bu değişiklik yalnız çalışma dalında SHA-korumalı aday; Play/canlı/AAB yok.
