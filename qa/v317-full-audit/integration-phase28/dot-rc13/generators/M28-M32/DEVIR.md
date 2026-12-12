# Arena Forge Pro · M28 ve M32 · RC1.3 nihai kaynak devri

Taban: release/phase28-rc1 / 0994046d329baa2f7fc1700b9155242adbe82290, sürüm 3.60.325. HTML 92.547.781 bayt, SHA-256 f1fa8c4006581d935d6a198e6a17c32cb737d44a9908788c74eae742a7f5c0f5. Önceki 50bd17e8 taslağına uygulamayın. Özel arşivin 15 parçası ve birleşik SHA doğrulandı.

- M28: lav havuzu oluşmamışsa sahte etkiden kaçınır. 96 kontrollü kaynak karşılaştırması: 60 sahte etki kalktı, 12 gerçek etki kaldı, 24 kontrol aynı.
- M32: keşif işaretini yalnız gerçekten işaretlenen canlı doğru hedefe çizer. İki takım, dokuz olumsuz senaryo ve diğer efekt kontrolleri geçti.
- Birleşik aday: 1de35c88e40bb1a2c83d0afcc9a9edf09527f51452a78e1125fc582acd3eec84. Ayrı SHA'lar compat.json. Kaynak testleri, Chromium/tam maç veya yayın onayı değildir; son adayda yalnız etkilenen çizimlerin ve mekaniklerin regresyonunu doğrulayın.

`python -B APPLY.py exact-325.html` karmayı doğrular, hiçbir dosyayı yazmaz. `--only M28` veya `--only M32` ayrı aday verir; `--output aday.html` yalnız yeni dosya oluşturur ve tekrar okur. Aynı seçimle `--reverse` adaydan tam tabana döner. Testleri `bash run.sh exact-325.html` ile tekrarlayın. Test kanıtları ekli. Ana dal, canlı ve Play’e dokunmayın; özel kaynak ve arşiv herkese açılmamalı.

M28, M32 ve birleşik adayın ileri ve geri uygulaması, nihai dosya içeriğiyle bellekte birebir doğrulandı (roundtrip-execution.json).
