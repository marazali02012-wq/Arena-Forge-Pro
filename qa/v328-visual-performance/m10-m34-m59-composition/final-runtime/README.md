# V328 — Birleşik aday üzerinde kontrollü regresyon

Kaynak, üç yamanın uygulandığı tam HTML SHA-256 `9e3423c1fe6e7d1419cdcd753ca012184bdeacae5e7d26db2e35c49c937814a6`. Önceki ayrı testlerdeki gibi bir yamayı bellekte sonradan uygulamak yerine, her koşuya zaten birleşmiş aynı özel bayt akışı verildi. M59 karşılaştırması eski davranışı yalnız izole test fonksiyonunda geri kurar.

- M10 4/4: ilk toparlanma sonrası raster; her koşulda 2 normal isabet, 39 bitmap üretimi.
- M34 48: 24 geçerli isabet halkası, 24 geçersiz durumda halka yok; ayna yönü, süre ve atış çizgisi korunuyor.
- M59 420: ek projeksiyon sonrasındaki iki kare ve dünya durumu, aynı oyunun ek projeksiyon olmayan koşusuyla eş.

`serial.cjs` özel HTML'yi stdin'den alır. Kontrollü koşuların özel rig/atlas örneği ve ölçüm girdileri depoya eklenmedi. Yerel QA çalışma kökünde bu üç betik ve serial `v328-final-runtime/` altında; `v328-next-m34/asset.json` ve `v328-m10.ui0YMl/{source.json,atlas.rgba}` gerekir. Gerçek tarayıcı, normal maç, telefon/FPS testi yapılmadı. Oyun kuralı/depo paketi değişmedi.
