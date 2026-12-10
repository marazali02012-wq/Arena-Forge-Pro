# G06 — M03 Donduran Ok, alıcı ekranı

**RED (740×360):** Yerel adayın evi 9 kare uçuş çizerken, alıcının gerçek anlık görüntü uygulama yolunda aynı Donduran Ok olayı işlendi ancak 0 uçuş karesi görüldü. Köken, efektin ev sahibindeki nesne referansına dayanmasıydı; alıcıya yalnız olayın sayısal alanları gider.

**Yama:** M03 özel atışın mevcut görsel alanlarında kaynak ve hedef birim kimliğini geçirir. Yeni kayıt, simülasyon veya ağ komutu yok. Alıcı doğru takım ve koridordaki Orman Okçusu için standart okun çıkışını ilk yay pivotuna bağlar ve aynı olay süresince sabit tutar. Maç-bağlamına özgü en fazla 32 görsel kayıt; başka kartlar, eski sarı çizgi ve normal oklar değiştirilmedi.

**Yerel iki tarayıcı rolü:** Gerçek yetkili motorun `createOnlineSnapshot` çıktısını doğrudan ikinci bağımsız Chromium sayfasının `applyOnlineSnapshot` yoluna verdik. Gerçek eşleşme sunucusu veya socket aktarımı kullanılmadı. 740×360 RED/aday, 800×360 aday, her biri 49 anlık görüntü. Adayda iki ölçüde ev sahibi 9/alıcı 9; aynı olay kimliği, kare başına tek ok, sağdan sola doğru uçuş, ilk nokta yay pivotuyla aynı, çıkış noktası sabit. Tekrarlanan anlık görüntü reddedildi. Hedef canı 2983→2971, iki rol ve adaylar aynı. Görüntülerde eski sarı düz çizgi yok. Fiziksel cihaz, yüksek gecikme/paket kaybı, canlı PvP ve WebGL açık.

`python g06-special-patch.py v320.html parent.html`, sonra `python g06-mirror-patch.py parent.html mirror.html`. Aday SHA256 `5283f97c0e5f47a192ca0b186433bc225557cc1df655e809bd4b031ab7864413`. Geri alma: ikinci adımı atla (`d708e4ce52391a949e084f8c02e1049e9d2760647a758d1862c75d8904f0766b`). Doğrulama `CHROMIUM=… python g06-mirror-verify.py parent.html red`; aday için 740 ve QA_WIDTH=800; `python g06-mirror-compare.py red after after-800`.

[Özel Drive görseli](https://drive.google.com/file/d/1SywcQOhmuNnBkahCMO66ou4-SpDUp-Mn/view) SHA256 `b6ee842eaa5ce212247615d42a66d6cb0cf19246475d58001bc6c467db38118a` geri okundu.
