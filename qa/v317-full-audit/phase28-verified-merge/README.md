# Faz 28 · Sefer + Yankı doğrulanmış kaynak bileşimi

Durum: **SOURCE + BİRLEŞİK MASAÜSTÜ TESTİ PASS.** Bkz. [yerel oyun sonucu](RUNTIME.md). Bu dal bağımsız adaydır; ortak dal, Android wrapper, Play ve canlı sistem değişmedi. R1.2 META-TEST (uygulama sırası değişmezliği), DELTA-DEBUG (iki tekil yama) ve REGRESSION-GATE uygulandı.

- Taban: entegrasyon dalının doğrulanan ucu `0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b`, özel HTML SHA `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`.
- Sefer [5bc36ac](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5bc36ac), kaynak blob `0e7078d7bb04308e05c4ba72f98f0f575ea4a479`: yalnız aktif savaş/sonuç HUD geçişindeki başlangıç gözlemi. Tekil HTML SHA `c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b`; ödeme, ödül defteri ve hesaplama değişmez.
- Yankı [2bd52b5](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/2bd52b513982d4f7903c15ee4adc0a999e3de99e), kaynak blob `4c8c6a9f59695bfc3070169bcb0be098166c33f7`: yalnız `#af203Choice` dört CSS kenar yedeği. Tekil HTML SHA `a23149d8e822ea215cb417c1a367172c2a1a9997b4a986532c854b800307ad6c`; giriş paneli, savaş, düşman ve kurallar değişmez.

Birleştirici aslını bellek eşlemesiyle salt okunur açar. Tekil Git kaynak kurallarının eşleşmeleri doğrulanır; aralıklar çakışmaz. İki ileri sıra bayt düzeyinde eş, iki ters sıra exact geri dönüş. Özel aday `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`, 87.513.790 bayt (+68). Sayısal kayıt: `result.json`. 4 kaynak testi geçti: iki yön, parçalı arama, hatalı taban/ters, tekrar/önceden uygulanmış işaret. Bu kaynak doğrulamasında tam HTML kopyası üretilmedi veya GitHub'a konmadı.

## Yeniden üretim

- Kaynak kanıtı: `python compose.py /private/phase28.html`
- Test: `PHASE28_HTML=/private/phase28.html python -m unittest -v test_compose`
- Sadece izinli özel dizinde, yeterli alanda: `python compose.py /private/phase28.html --output /private/combined.html`. Var olan hedef dosyanın üstüne yazmaz.
- Geri dönüş: `python compose.py /private/combined.html --reverse --output /private/rollback.html`. Çıktı exact taban olmalı. Git rollback yalnız bu aday dalı kaydını geri alır.

Uygulanan birleşik kapı: gerçek Sefer kayıp → aynı aşama tekrar → zafer, 740×360 ve 800×360; UI ile tek ödül ödemesi ve yeniden açılan kayıt karşılaştırması. Gerçek Yankı dalgası / DEVAM, iki ölçüde panel geometrisi; CSS `inset` yokluğu yalnız masaüstü simülasyonu. Gerçek WebView83, fiziksel C55, paket ve yayın onayı bu kayıtla verilmez.
