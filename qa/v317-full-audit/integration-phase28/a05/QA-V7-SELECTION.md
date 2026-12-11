# A05 Sıçrayan Koçbaşı — V7 seçimi

Kullanıcının 8,5/10 kalite eşiği ve kusursuzluk için tekrar üretmeme kararı uygulanır. V8 kısa/uzun adım adayları yerine daha önce gerçek motorla sınanmış V7 seçildi. Puan ölçülmüş nesnel değer değildir. Yaklaşık 2 px hesaplanan ayak kayması küçük kusur olarak tutulur; raster teması ölçülmedi.

- Pre-A04 test girdisi: `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`.
- V7 exact çıktı: `8da50326ecf5a0969e87aedd68965f3c3600938ddf6c08230eb04e9bd47e0756`. Yeniden üretim ve byte-exact geri dönüş başarılı.
- Önceki kontrollü A/B 360/360, izole çizici 130/130. Tam bot testinde kontrollü ilk elden Koçbaşı gerçek kart komutuyla oynandı; 40.2 oyun saniyesinde mağlubiyet, 25 A05 çizim kaydı, normal/duruş/hasar/özel durumları, sıfır motor ve JS hatası. İlk testte Koçbaşı oynanmadığı için bu ilk maç A05 kanıtı sayılmadı. Tam bot testi yürüyüşü ayrıca kapsamadı; yürüyüş önceki kontrollü testte görüldü.
- Özel Drive Faz 28 / 04 · Minyon, görsel ve mekanik: `A05_V7_Secilen_Entegrasyon_QA.zip`, 9649576 bayt, SHA256 `e6c0024539fd2a170685fde583d6a84abd8a7983ade7baac44dac1a8ffdf8989`. Paket exact renderer, güvenli apply.py, QA ve tam bot kanıtı içerir.
- Güncel A04 exact SHA256 `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`. A04 girdi kapısı paket içinde hazırlanmıştır fakat A04 üzerinde çalıştırılmadı. Yerel GitHub DNS/ham dosya erişimi engellidir. A04+V7 gerçek test geçmeden aktivasyon yok. `build-p0-candidate.py`, üretim HTML, main, canlı ve Play değişmedi.
