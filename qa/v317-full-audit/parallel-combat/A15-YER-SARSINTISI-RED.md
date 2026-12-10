# A15 / M26 Taş Devi — Yer Sarsıntısı çıplak yumruk temas RED

V320 exact, yalnız yerel Chromium Canvas ve orta koridor, 740×360 / 800×360 × iki takım. Kaynak arşiv: `m26-fbx-stone/REPORT.md`, `keys.json`: Quaternius Yeti `Weapon` el yolu (silah taşınmıyor), `Jump_Land` gövde/ağırlık katkısı, 27 örnek, IK en çok 0,54. V320 zaten bunların tümünü `afBulkRig` altında kullanır. Ayrı normal `Punch` klibi özel saldırıya çevrilmedi.

- Stok özel klip [0,10,15,26] ve gerçek 56. motor karesinde 15. animasyon anahtarı; yere en yakın yumruğun bileği zemin çizgisinden 28,36–28,49 CSS px yukarıda.
- Kaydedilmiş en derin ham sağ bilek örneği 20. anahtar (Y=182,09). Bunu aynı gerçek vuruş anına alan yalnız QA [0,10,20,26] retimi 24,27–24,49 CSS px aralık bıraktı; hiç bir örnek 24,13 CSS px altına inmedi. Bu bilek noktasıdır, knuckle alfa sınırı değildir; gözle incelenen gerçek kesitlerde de yumruk zemine ulaşmıyor. Retim RED; oyuna işlenmez. Sahte efekt veya yeni hareket yapılmadı. Görsel uyum için ayakların yerini koruyup gövdeyi alçaltan, gerçek çıplak yumruk zemin teması üreten yeni/uygun kaynak klip gerekir. Temas mevcut motor olayına bağlanmalı.
- 720 eş mekanik kayıt (8×90 adım). 4 tam özelde tam 30 HP, .044 itme ve .42 sn sersemleme; dört hazırlık kesintisinde hasar 0, poz izleri birebir. Ayak noktaları ve oyun konumu aynı. Ürün, FBX/çizim ve ana dal değişmedi. Fiziksel cihaz/WebGL açık.

`python g06-a15-retime-test.py v320.html qa-only.html` izole retim; `CHROMIUM=… python g06-a15-verify.py [HTML] [SHA256] [OUT]` ayrı koşular; `python g06-a15-compare.py stock-out qa-out`.
[Özel Drive teması karşılaştırması](https://drive.google.com/file/d/1zH13lKxzxzboHgMs60XPoF0fvGa2hXGK/view) SHA256 `43af3812e1e01e9ffb9eeab92674c53ffa4b9d630146db585941fd863b6a0e76` geri okundu.
