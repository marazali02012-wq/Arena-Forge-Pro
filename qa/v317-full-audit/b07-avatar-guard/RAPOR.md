# B07: Savaş başlangıcında yinelenen portre ataması

Kök neden: `af327StartBattle` aynı `homeAvatar.src` değerini koşulsuz tekrar atıyordu. Aday sadece aynı URL'nin yinelenmesini atlar; yeni URL'yi yine atar. Tüm portre yenilemelerini kaldırmak görünüm değişikliklerini bozabilir. Genel DOM yamalarını genişletmek daha büyük risk; dar koruma tercih edildi.

- Temel HTML SHA-256: `12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc`
- Aday SHA-256: `99fc427954cc85ac7906d5cb3e8b20bb113670b957a91b9c299db3c9e3f498ca`
- RED: temel satırda 4 tetiklemede 4 yazma; beklenen 2. Adayda 2 gerekli yazma, 0 yinelenen yazma; ikinci URL ekranda korunur.
- Oyun: iki çözünürlük, her önce/sonra ikişer kontrollü Yankı savaşı. Yalnız `af327StartBattle` portre yazmaları ölçüldü. Gerçek maç sonu, farklı kostümün gerçek oyun içi kullanımı ve Android bu deneyi kapsamıyor.
- Birleşik adaya uygulanmadı. Adayı üretmek için: `python build.py V317.html candidate.html`. Geri dönüş: sağlanan temel HTML'yi kullan; `build.py` ters değişikliğin kaynakla bayt düzeyinde aynı olduğunu denetler.
- Gereksiz atamanın kalkması RAM sızıntısının çözümü veya FPS kazanımı değildir.

| Boyut | Aynı portre, temel | Aynı portre, aday | Son görünüm |
| --- | ---: | ---: | --- |
| 740×360 | 2 | 0 | Yüklü |
| 800×360 | 2 | 0 | Yüklü |

Dört koşulda yakalanan JavaScript sayfa hatası yok. Görsel kayıtlar farklı doğal savaş anlarıdır; piksel eşitliği iddiası yoktur.
