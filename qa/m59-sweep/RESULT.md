# Son regresyon · 59 minyon, deterministik

Giriş `11ca4706…` (M10), aday `8b4465ad…`. Aynı tohum, aynı sahte saat, 740×360 ve 800×360, DPR 2.

| Genişlik | Pikseli değişen minyon | Mekanik farkı (durum, x, HP, isabet) | Sayfa hatası |
|---|---|---|---|
| 800 | M07 (298 kare), M21 (308), M29 (148), M34 (308), M40 (308), M58 (89) | 0 / 59 | 0 |
| 740 | M07 (298), M21 (308), M29 (148), M34 (308), M40 (308), M58 (89) | 0 / 59 | 0 |

- Diğer 53 minyon kare kare aynı.
- M29 ve M58'de yalnız yürüyüş kareleri değişti.
- Determinizm: aynı kaynak paralel iki koşuda M01–M59 kare kare aynı. Önceki "beklenmedik fark" bulguları gerçek saat kaynaklıydı; `performance.now` sabitlenince kayboldu.
- Ara aday `8a4b7a2d…` için ayrıca doğrulandı: M11, M12 ve M13 girişle kare kare aynı; M21, M34 ve M40 silah düzeltmesinin ilk sürümüyle aynı.

Önce/sonra GIF'leri ve kaynak paketi özel Drive klasöründe: `Arena_M59_Gorsel_Onarim_8b4465ad`.
