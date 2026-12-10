# G16 — M01 reddedilmiş sarı kılıç izi geri dönüş koruması

**Bu G16'nın yalnız M01 alt maddesidir.** Exact V320'de kullanıcı tarafından reddedilen yeni V3 altın kılıç çizgisi görülmedi; oyun kodu veya görsel değiştirilmedi. M07 eski görsel RED ayrı ve açık.

- Eski [`a5f9292` V3 çizicisi](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/a5f9292407fc2eb271150d513d1a78e63e3342e2/onarim-v310/patch-sword-vfx.py) reddedildi. V3, M01'e özgü `AF285_VFX.bone_wall` sarıcısı ve `#613019`, `#ffb23b`, `#fff4cc` çizgileriydi. V310 devir kaydında 46819288335 önce PASS görünse de kullanıcı RED'i bunu geçersiz kıldı; 46821754878 geri dönüşte kılıç mekaniği ve sıfır yeni altın çizgi kaydedilmişti. H03 ayrı üç koridorda gerçek normal isabetleri doğrulamıştı. Bu çalışma önceki reddedilen çiziciyi yeniden etkinleştirmedi.
- Yerelde gerçek V320 Chromium Canvas: 740×360 ve 800×360 × iki takım × üç koridor, 12 vaka ve 960 adet 40 ms motor adımı. M01, bir yakın sağlıklı dost ve düşman Ağır Zırhlı sahneye kontrollü kuruldu; bot/ağ yok. Normal vuruş ve Yan Yana çalışmasını gerçek oyun motoru yürüttü; bu doğal tam maç değil.
- Her vaka üç gerçek normal vuruş (17 + 17 + 17), Yan Yana ilk gerçek özel darbesi (11) ve dostun ikinci darbesi (9). Her karenin hasar olayları hedef HP değişimiyle aynı. Kayıtlı ayak hattı, seçilen koridor merkezinin 9 CSS px bandında kaldı. Yakın dövüşten yapay ok/mermi oluşmadı. Her özel iki olay M01'e ait `bone_wall` çizim yoluna ulaşmasına rağmen reddedilen üç stroke oluşmadı; işlevde eski V3 imzası yok. Ölçülen normal kılıç izlerinde takım rengi ve mevcut beyaz çekirdek var; ekrandaki sarı halka/koruma parlamaları ayrı görsellerdir; sadece M01'in reddedilen özel çizicisi ve normal silah izleri sayıldı.
- İki çözünürlükte üç koridordan gerçek normal/özel görüntüler incelendi. Tüm kullanıcı görsel kabulü, M07, doğal/kalabalık ve canlı maç, WebGL ve fiziksel cihaz ayrı ve açık. A01/G10/G12/G18 değişmedi.

Tekrar: `CHROMIUM=/path/to/chromium python g16-verify.py v320.html g16-v320` ve `python g16-compare.py g16-v320`.

[Özel Drive görseli](https://drive.google.com/file/d/1huyStZZNO6XSNnkj9MbDWUTb2Bw9LOhV/view?usp=drivesdk) SHA256 `b4aef3e8b053d130be63d6db50215fb620be595cc79478639371ea5973c7af06`.
