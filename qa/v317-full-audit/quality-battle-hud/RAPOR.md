# Q05: Maç sayacı yerinde ve okunur

- Girdi: Q04 Delüks onarımı, SHA256 `6748de5e1b17395894f5b02b110afbc246711698b1e47d470aff9e03c4e0292c`. Çıktı: `7c8ce8badbd2c22fc9174135bd0a1cfffc70c7f767b7322e0582c0ca4e9d52fe`.
- RED: Yerel Arena açılışında motor `03:00 → 02:59` zamanını hesaplıyor, ancak eski HUD kuralı sayaç satırını son 10 saniyeye kadar `visibility:hidden` yapıyordu. 740×360 ve 800×360 ekranda aynı.
- Yalnız bu görsel engel kaldırıldı. Mevcut sayaca okunaklı koyu zemin ve mevcut son 10 saniye sınıfına sıcak renk eklendi. Kutu ölçüsünü değiştiren dolgu/kenarlık eklenmedi. Oyun süresi, uzatma, portal canı, enerji, kartlar, büyüler, üç koridor ve etkileşimler değiştirilmedi. İkinci sayaç veya sabit bir zaman yazısı yok.
- [Tarayıcıdan önce/sonra](KARSILASTIRMA.webp), [kayıt](checks.json). Kontrollü yerel Arena başlangıcında iki boyutta saat canlı ilerler, HUD'da 10 öğenin dört konum ve ölçü değeri eşleşir. Bunlar yerel maç başlangıcıdır; tam maç veya Android açılışta siyah ekran regresyonu değildir.
- Tekrar: `python apply.py GIRDI.html candidate.html`, `CHROME=/path/to/chromium python capture-entry.py GIRDI.html stock entry`, aynı komutu `candidate.html fixed entry` ile çalıştır; `python verify.py stock/entry.json fixed/entry.json`.
- Geri dönüş: Q05 aday adımını atla. Canlı sürüm, ana dal ve Google Play değişmedi. Fiziksel Android, uzatmanın doğal maç denetimi ve diğer modların regresyonu açık.
