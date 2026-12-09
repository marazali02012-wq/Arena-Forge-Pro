# V317 B07 · Bellek ayrıştırması (9 Aralık 2026)

Aynı V317 HTML (SHA256 12507864a9495000efebb4b96c3924af2e36dc51fd62e0639a4dafb5f13927fc), 800×360 yerel Chromium. Bir misafir oturumunda Doruk kat 1→5: dört tam maç, gerçek kart sürükleme ve üç Tekrar Oyna. 3/3 geçişte saldırı görsel havuzu sıfırlandı; sayfa hatası yok. Ölçümler aynı işleyicide; kaynak ve görsel kalite değişmedi.

| An | RSS MiB | PSS MiB | Anonim PSS | Paylaşılan PSS | JS yığını MiB |
|---|---:|---:|---:|---:|---:|
| Ana üs | 593,86 | 545,59 | 400,76 | 84,02 | 71,99 |
| İlk maç sonu | 789,90 | 738,88 | 523,28 | 153,09 | 66,02 |
| Dördüncü maç sonu | 829,39 | 776,57 | 539,44 | 176,47 | 67,21 |
| 8 sn doğal bekleme | 823,75 | 772,90 | 537,86 | 174,38 | 71,51 |
| Zorlanan GC sonrası | 689,89 | 639,04 | 403,99 | 174,38 | 65,76 |
| Yapay bellek baskısı sonrası | 546,00 | 495,23 | 426,18 | 8,46 | 65,74 |

İlk→dördüncü son +37,69 MiB PSS; ağırlık paylaşılan (+23,38) ve anonim (+16,16). Doğal bekleme bu belleği kayda değer boşaltmadı. GC çevresindeki düşüş JS yığınına tek başına yazılamaz. Yapay basınçtaki paylaşılan düşüş (−165,92 MiB), belleğin önemli bölümünün Chromium tarafından geri alınabildiğini gösterir; hangi görsel/tahsisin sorumlu olduğunu veya Android davranışını kanıtlamaz. Buradaki 4 maç, önceki 10 maçla aynı ölçüm serisi değildir; +149,43 MiB RSS gözlemi geçerlidir.

B07 ve H16 açık. Sonraki ayrıştırma: ilk maçta oluşan büyük tahsisi aynı adayda doğal oyun akışının bellek dökümüyle, özellikle görsel raster ile ArrayBuffer depolamasını ayrı tutarak izle. Fiziksel C55 ölçümü yok. Raporu geri almak için yalnız bu iki QA dosyası geri çevrilebilir; yayımlanan oyun etkilenmez.
