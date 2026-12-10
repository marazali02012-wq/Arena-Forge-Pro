# G08 — M02/M03 normal ölüm ve mezar (V320 Canvas)

**Sonuç:** Test edilen iki kartta eski iskelet ya da ceset kalmadı. Stok V320 zaten doğru; yeni oyun yaması veya A01 çizimi eklenmedi.

- Exact V320, gerçek yerel Chromium Canvas. M02 Ağır Zırhlı ve M03 Orman Okçusu, mavi/kırmızı taraf ve 740×360/800×360; orta koridorda 8 ayrı vaka, 114'er adım / toplam 912 kayıt. Kontrollü düşük HP (8), özel faz hazır olma süresi test dışı ve bot kapalı. M01'in gerçek normal saldırı/isabetiyle HP sıfırlandı. Kontrollü motor testi, doğal tam maç değil.
- Son 8 can aynı gerçek darbe olayında işlendi, ardından tek ölüm ve öldürme olayı. M02 ölüm 1,12 sn, M03 1,64 sn. Öldüğü karede canlı gövde listeden çıktı; aynı fazda gerçek oyun mezarı kendi kart kimliği, takımı ve dünya X konumuyla çizildi. Mezar kaydı ilk çizimde 2,41 sn kalan süre taşır (2,45 sn toplam ömür ve ilk 40 ms adım). Ölüm karesinden ilk mezarsız kareye gözlenen süre 2,44 sn.
- 8/8 vakada mezar varken ikinci mezar, canlı gövde, dead-pozlu rig veya eski iskelet çizim kaydı yok. İki çözünürlükte ölüm öncesi / mezar / sürenin bitişi görselleri incelendi. Portal 39.819, saldırgan HP'si ve özel fazlar sabit. Canlı sahneye, hasar veya süreye dokunulmadı.
- M02'nin ölümünden yaklaşık 0,20 sn sonraki karede geçici kalkan biçimli bir görsel hâlâ var; 1,08 sn sonraki karede yok. Bu, canlı gövde veya ölüm rig'i olarak kaydedilmedi. Görselin kökeni ayrıca ölçülmedi ve destek efektlerine dokunulmadı.
- İlk koşu test kancası `draw` ad çakışması yüzünden başlamadı. Test aracı düzeltildi, sonra sıfırdan tekrar koşuldu; bu bir oyun hatası olarak sayılmadı.
- Açık: diğer kartlar, kalabalık/online mezar kümeleri, ileri özel ölümler ve bosslar, WebGL ve fiziksel cihaz. G06 ve A01/G12/G18 kaynakları değişmedi.

Yeniden üretim: `CHROMIUM=/path/to/chromium python g08-verify.py v320.html g08-v320` ve `python g08-compare.py g08-v320`.

[Özel Drive görseli](https://drive.google.com/file/d/1YaI6mX_AIWkR3jaZpHOyd_E1UQefwQqB/view?usp=drivesdk) SHA256 `b17b0214f30575178dd92661be92c9c5b9c2580d1cd999ba23857c6308c33d85`.
