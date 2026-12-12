# RC1.2 · M32 Keşifçi · Canvas kanıtı

- Resmî girdi: `2a8a3767a2113ee4b35483c781817e3f665e5a01`, 3.60.324, HTML SHA-256 `40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e`, 92.541.377 bayt, 15 parça doğrulandı.
- İzole yerel aday: `d60a95a63947bbc4bb251aa6bd406e35e7b5330f4cb2fd93b76c14ee71fdf14c` (+313 bayt; geri alma birebir). Bu commit kaynak yaması değildir.
- Gerçek Chromium Canvas, orijinal hedef bulucu ve orijinal işaret çizicisi; birim konumları ve isabet kaydı kontrollü. 740×360 ve 800×360; iki takım, üç koridor, altı durum: **72 eşli test / 144 çizim satırı**.
- 12 geçerli işaret stokta 0, adayda hedef başına 61 piksel. Yanlış UID/takım, ölüm, süre dolması veya yeni işaretle geçersizleşen 60 eşte ve yanıltıcı komşu birimde 0 piksel. M30/M37 çizici çağrı kontrolü ve Keşifçi ok uçuşu davranışı değişmedi; bunlar tam raster regresyonu değil.
- Ham çalışma kaydı SHA-256: `d113dade8925577590570843b4750dd4842547b13d36893bcdc963832f06c142`.
- Doğal maç, fiziksel Android, performans ve yayın kabulü açık. Resmî aday, ana dal, canlı sunucu ve Google Play değişmedi.
