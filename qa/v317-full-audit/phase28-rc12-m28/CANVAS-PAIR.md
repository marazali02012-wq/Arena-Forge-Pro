# RC1.2 · M28 Lav Golemi · Canvas kanıtı

- Resmî girdi: `2a8a3767a2113ee4b35483c781817e3f665e5a01`, 3.60.324, HTML SHA-256 `40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e`, 92.541.377 bayt, 15 parça doğrulandı.
- İzole yerel aday: `d449e2f300ef7ab2beebbf909c52c1ece79af79fcbcc35e632b60c04a7aca0ce` (+186 bayt, tersine dönüşte resmî girdi birebir). Bu commit kaynak yaması değildir.
- Gerçek Chromium Canvas ve birebir RC WebP atlası kullanıldı, oyun kaynaklarından alınan isabet/yayınlama/çizim işlevleri kontrollü test düzeneğinde çalıştı. 740×360 ve 800×360; iki takım, üç koridor, altı durum: **72 eşli test**.
- 60 geçersiz durumda stok lav animasyonu çizdi, aday çizmedi. 12 geçerli yerleştirmede havuzun konumu ve zaman kaydı, dört çizim aşaması ve örnek PNG baytları eşleşti. Tarayıcı hatası: 0.
- Ham sonuç SHA-256: `1072080c2467543528d71f6e8296192c67dcd7d1183351b7724a826fd2783bdc`.
- Bu teste dayanarak doğal maç, fiziksel Android, performans veya yayın kabulü verilmedi. Resmî aday, ana dal, canlı sunucu ve Google Play değişmedi.
