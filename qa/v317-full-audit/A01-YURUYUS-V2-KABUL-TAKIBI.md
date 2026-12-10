# A01 Gece Yırtıcısı yürüyüş V2: kabul bekliyor

- Geçmiş test tabanı, A07/A12/Q08 dahil: `8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351`
- Aynı taban ve önceki A01 çizimi: `06fb34214e8a5029ea49b03edecba25033b167719fa2d78a37b4b7810e72efce`
- Aynı aday ve yalnız yürüyüş V2 farkı: `c4e5166092458115ceda139239786023d073c0fefc1f26b1076b1a938a2d238e` (86.449.729 bayt).
- Kullanıcı kaynak ZIP'i SHA256 `54c99a99b3ebda90c4fbabec897a8fcea0a9b02ace79ccda1c65080472c9f8e7`, CRC doğrulandı; 1920×960 RGBA atlas SHA256 `8ec7e66ed95cf7c8a21f394a7222128918ed62d98e67ded3139aaf52bd895e93`. Beş tekil fark ileri/geri birebir. 112 görselden yalnız A01 yürüyüşü değişti; bekleme/normal/özel/hasar/ölüm ve diğerleri birebir; mezar çizim kodu, A07/A12 ortak efekt ve Q08 ilk kaynak blokları korunmuş. Tekrar kurulum: `3802d5ff6de143eae9fa7681a64565ac0e0927a0` ve `dd149498f65ac072eae19f41d6c02bd63cea251a`.
- Atlas ham çözülmüş RGBA boyut farkı +5,53 MB (+5,27 MiB) tahmini; ölçülmüş uygulama RAM artışı veya telefon performansı değildir. V2 yürüyüşü `hdUse` ImageBitmap pişirme yoluna girmez, tek yüklenmiş görüntüden 240×240 kesit çizer. Gerçek 32 hücre seçimi `drawImage` kaynak x/y ile ölçülmeli; çizicinin döndürdüğü eski 0–7 `frame` değeri V2 hücresi değildir.
- V2'nin aldığı gerçek karelerde yürüyüşten atağa baş/ışık sıçraması gözlemlendi; eşlenmiş ölçüm ayrı sürüyor. Kaynak dört pati doğrulaması değildir: uzak arka pati örtülü. Üç görünür patinin gerçek hareket, temas, geçiş ve iki çözünürlük kanıtı; soğuk açılış, sıcak kare süresi ve RAM; aktif donanım WebGL/Android koşusu ayrı tutulur. Yalnız yazılımsal WebGL veya Canvas fallback fiziksel/donanım kabulü sayılmaz.
- Durum: test adayı. `recovery` oyun çalışma zamanı, canlı, ana dal, AAB ve Play değiştirilmedi.
