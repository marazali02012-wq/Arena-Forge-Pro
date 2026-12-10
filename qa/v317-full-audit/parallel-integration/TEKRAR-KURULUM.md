# Ortak stok ve dörtlü QA exact tekrar kurulum

Bu belge geçici bulut dizininin kaybolması halinde ortak input'u bir kez yeniden üretmek içindir. Oyun kaynağı yayımlamaz, Play ve recovery runtime değiştirmez. Taban HTML SHA256 `062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a` olan özgün V317 FBX59 yedeğidir. Taban kaydı [ilk denetim](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/853a1f37b1e64f03c8108a8bf0bcb4e732a3779e/qa/v317-full-audit/parallel-integration/BASELINE.md). Farklı kaynağa güvenme veya sabit SHA kontrollerini kaldırma.

| Yerel ad | Sabit GitHub kaynak | Script SHA256 |
|---|---|---|
| `v319.py` | [apply_v319_exact.py](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/8eaf829f277d9ccdaccbe63d4fc4c8fdde367c16/qa/v317-full-audit/v319-visual-candidate/apply_v319_exact.py) | `01f3eddfa3f2f4ef99d849c16570fccb258da6ae0b7c72243d645efda62fe9c4` |
| `v320.py` | [patch_v320.py](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/8eaf829f277d9ccdaccbe63d4fc4c8fdde367c16/qa/v317-full-audit/v319-visual-candidate/patch_v320.py) | `c82f5c9fc6327fe8508158819d000f60e04482f5cc606d196df4a3910f90b574` |
| `g12-full-rect.py` | [G12 V2](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/968bb467fa626df4a0aa56b34520c0bfdd840b7c/qa/v317-full-audit/parallel-integration/g12/g12-full-rect.py) | `00f4a249727fbcbb94206408a5fe37a4800c83f9fb37f56c3b34473916325a65` |
| `apply-g01.py` | [G01 orijinal](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/b4f50883b227636578ff3fa8e5775fe9cd2c6b7a/qa/v317-full-audit/parallel-combat/apply-g01.py) | `172fe0844db4b944c5f27ad3a680be36794e6aeec989b3b46d5e7148969450be` |
| `compose-g01-g12.py` | [G01+G12](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/968bb467fa626df4a0aa56b34520c0bfdd840b7c/qa/v317-full-audit/parallel-integration/g12/compose-g01-g12.py) | `b92a4be84396c2e182063df5f2baaea627006df90b77fdd17870f89eb2aa01bc` |
| `apply-peer-joint.py` | [Kart çekme uyum](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/4bec05a4216b09a59e64d92a0c4482d3924ff29b/qa/v317-full-audit/parallel-integration/compatibility/apply-peer-joint.py) | `189ef794b39746c6e033d3bbd89f1c9fd08369670c37388dac5585ebf366126d` |
| `compose-four-g18.py` | [G18 dörtlü](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/6d4e3042a247715631e07f1d82c8d27dd67608b3/qa/v317-full-audit/parallel-integration/four-way/compose-four-g18.py) | `71fe7512057eb7ce005a8714a84c11951f42338d3f65aa3277df7ba1a45d9dfc` |

Her dosyayı ve tabanı hash ile doğruladıktan sonra yeni, boş çıktı dizininde sırayla (bu sıra bulut sıfırlamasından sonra yeniden çalıştırılıp stok ve aday hash'leri doğrulandı):

```bash
python -B v319.py BASE.html v319.html
python -B v320.py v319.html v320.html
python -B g12-full-rect.py v320.html g12-v2.html
python -B compose-g01-g12.py g12-v2.html apply-g01.py g01-g12-v2.html
python -B apply-peer-joint.py g01-g12-v2.html g01-g12-peer.html
python -B compose-four-g18.py g01-g12-peer.html g01-g12-peer-g18.html
```
Beklenen stok `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, dörtlü `866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249`. Stok doğrulandıktan sonra tek ortak yerden salt okunur okut; her ajan yeniden üretmesin. Tarayıcı testinde aynı 84 MB input’un çok sayıda eşzamanlı kopyasını açma, uzun işler için sıralı ortak koşu planla. Geçici çalışma alanının reset nedeni bilinmiyor.

[A08 ayrı uyum](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/dc5c532d306bba391eed729adc2bd4cf930fb985/qa/v317-full-audit/parallel-integration/a08-compat/RAPOR.md) ve [G10 ayrı uyum](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/1d56324c39b5cff0bb057ce79688087760620663/qa/v317-full-audit/parallel-integration/g10-compat/RAPOR.md) birbirinin üzerine eklenmedi. Önceki SHA ve sonuçları derivasyonun ayrı sahne testi olarak koru. Git'te olan makine özetleri kalıcıdır; geçici ekran ve ham trace dosyaları yalnız özel yedekte ayrıca teyit edilirse yeniden var sayılır.
